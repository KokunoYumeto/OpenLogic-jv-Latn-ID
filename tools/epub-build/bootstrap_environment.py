#!/usr/bin/env python3
"""Install the recorded OpenLogic reader tool overlay without root privileges.

Model: GPT-6 Astra Pro (OpenAI). Mode: ChatGPT Pro. Reasoning effort: not exposed.
The host TeX engines, base TeX trees, Node and Java remain prerequisites.
Every downloaded archive is verified against TOOL_DOWNLOADS.json before use.
"""
from __future__ import annotations
import argparse
import hashlib
import importlib.metadata
import json
import os
from pathlib import Path
import shlex
import shutil
import subprocess
import sys
import tarfile
import tempfile
import time
import urllib.request
import zipfile

HERE = Path(__file__).resolve().parent
EPOCH = "1795996800"
PYTHON_PACKAGES = {
    "lxml": "6.1.1", "html5lib": "1.1", "fonttools": "4.61.1",
    "pypdf": "6.21.4", "PyMuPDF": "1.26.6", "six": "1.17.0", "webencodings": "0.6.1",
}
PROOFTREES_SHA = "01e284e7f7e0df94052cbccc18fed1b2287e8cbd9eb80fb668ac554177f6ce88"
DEBIAN = [
    "libwoff1.deb", "dvisvgm.deb", "texlive-fonts-recommended.deb",
    "texlive-plain-generic.deb", "texlive-luatex.deb", "texlive-science.deb",
]
CTAN = [
    "tex4ht.tar.xz", "lua-uni-algos.tar.xz", "lualibs.tar.xz",
    "luaotfload.tar.xz", "luaxml.tar.xz", "extarrows.tar.xz",
    "mathdots.tar.xz", "thmtools.tar.xz", "newtx.tar.xz",
    "cmbright.tar.xz", "hfbright.tar.xz",
]
REQUIRED_COMMANDS = [
    "dpkg-deb", "pdftex", "xetex", "luatex", "luahbtex", "texlua",
    "latex", "pdflatex", "xelatex", "dvilualatex", "lualatex", "bibtex",
    "tex4ht", "t4ht", "kpsewhich", "mktexlsr", "vftovp", "tftopl",
    "pdftotext", "gs", "node", "java", "fc-match",
]


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def check_host_fonts():
    """Verify selected host faces by bytes, independently of install paths.

    Debian ownership is diagnostic: this runtime has no package database, and
    an unprivileged font installation does not register a Debian package.
    The lock identifies verified equivalent .deb contents without claiming
    that those packages were installed by the host image's package manager.
    """
    lock_path = HERE / "HOST_FONT_LOCK.json"
    lock = json.loads(lock_path.read_bytes())
    report = {
        "status": "PASS", "bootstrap_script_sha256": digest(__file__),
        "host_font_lock_sha256": digest(lock_path),
        "acceptance": "Each Fontconfig-selected file must match the locked size and SHA-256; paths and package ownership may differ.",
        "faces": [], "issues": [],
    }
    if not shutil.which("fc-match"):
        report["status"] = "FAIL"
        report["issues"].append("Fontconfig fc-match is missing; install the documented baseline first.")
        return report
    version = subprocess.run(["fc-match", "-V"], capture_output=True, text=True, timeout=30)
    report["fontconfig"] = (version.stdout + version.stderr).strip()
    for face in lock["faces"]:
        row = {"id": face["id"], "query": face["fontconfig_query"], "status": "PASS",
               "expected_sha256": face["sha256"], "expected_bytes": face["bytes"]}
        try:
            match = subprocess.run(["fc-match", "-f", "%{file}\\n%{family}\\n%{style}\\n", face["fontconfig_query"]],
                                   check=True, capture_output=True, text=True, timeout=30)
            fields = match.stdout.splitlines()
            if len(fields) != 3:
                raise ValueError("Expected one file, family and style from fc-match")
            path = Path(fields[0])
            row.update(path=str(path), family=fields[1], style=fields[2],
                       bytes=path.stat().st_size, sha256=digest(path))
            if row["bytes"] != face["bytes"] or row["sha256"] != face["sha256"]:
                raise ValueError("The selected face differs from the locked font; install the verified baseline face or resolve a competing font selection.")
            if shutil.which("dpkg-query"):
                owner = subprocess.run(["dpkg-query", "-S", str(path)], capture_output=True, text=True, timeout=30)
                row["dpkg_ownership_observation"] = {"exit_code": owner.returncode,
                    "stdout": owner.stdout.strip(), "stderr": owner.stderr.strip()}
                if owner.returncode == 0:
                    package = owner.stdout.splitlines()[0].split(": ", 1)[0]
                    package_info = subprocess.run(["dpkg-query", "-W", "-f=${binary:Package}\\t${Version}\\t${Architecture}\\n", package],
                                                  capture_output=True, text=True, timeout=30)
                    row["dpkg_package_observation"] = {"exit_code": package_info.returncode,
                        "stdout": package_info.stdout.strip(), "stderr": package_info.stderr.strip()}
        except (OSError, ValueError, subprocess.SubprocessError) as error:
            row["status"] = "FAIL"
            row["issue"] = str(error)
            report["issues"].append(face["id"] + ": " + str(error))
        report["faces"].append(row)
    if report["issues"]:
        report["status"] = "FAIL"
    return report


def merge_tree(source, destination):
    """Merge package data without dereferencing package-internal symlinks."""
    for path in sorted(source.iterdir()):
        dest = destination / path.name
        if path.is_symlink():
            dest.parent.mkdir(parents=True, exist_ok=True)
            if dest.exists() or dest.is_symlink():
                if dest.is_dir() and not dest.is_symlink():
                    raise ValueError("Refusing to replace a directory with a symlink: " + str(dest))
                dest.unlink()
            dest.symlink_to(os.readlink(path))
        elif path.is_dir():
            dest.mkdir(parents=True, exist_ok=True)
            merge_tree(path, dest)
        else:
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(path, dest)


def expand_archive(archive, destination):
    destination.mkdir(parents=True, exist_ok=True)
    if archive.suffix == ".zip":
        with zipfile.ZipFile(archive) as z:
            for member in z.infolist():
                target = (destination / member.filename).resolve()
                if not target.is_relative_to(destination.resolve()):
                    raise ValueError("Unsafe ZIP member: " + member.filename)
            z.extractall(destination)
    else:
        with tarfile.open(archive) as t:
            t.extractall(destination, filter="data")


def construct_maps(prefix, texlive, texmf):
    lock = json.loads((HERE / "FONT_MAP_LOCK.json").read_bytes())
    roots = {"overlay": prefix / "texmf", "texlive": texlive, "texmf": texmf}
    contents = []
    for row in lock["source_maps"]:
        kind, relative = row["location"].split(":", 1)
        path = roots[kind] / relative
        if digest(path) != row["sha256"]:
            raise ValueError("Pinned base/font map differs: " + str(path))
        contents.append({hashlib.sha256(line.encode()).hexdigest(): line
                         for line in path.read_text().splitlines() if line.strip()})
    selected = {}
    for row in lock["selection"]:
        line = contents[row["source_map"]][row["line_sha256"]]
        assert line.split()[0] == row["font_key"]
        selected[row["font_key"]] = line
    data = ("\n".join(selected[key] for key in sorted(selected)) + "\n").encode()
    assert len(selected) == lock["entries"] == 1545
    assert hashlib.sha256(data).hexdigest() == lock["output_sha256"]
    target = prefix / "texmf/fonts/map/dvips/local"
    target.mkdir(parents=True, exist_ok=True)
    for name in ["pdftex.map", "psfonts.map"]:
        (target / name).write_bytes(data)
    return {"entries": len(selected), "sha256": lock["output_sha256"], "source_maps": len(contents)}


def environment(prefix, texlive, texmf, python_venv=False):
    env = os.environ.copy()
    additions = [prefix / "bin", prefix / "pandoc-3.9.0.2/bin", prefix / "local/usr/bin"]
    if python_venv:
        additions.insert(0, prefix / "venv/bin")
    env.update(
        OLP_TOOLS=str(prefix),
        PATH=os.pathsep.join(map(str, additions)) + os.pathsep + env["PATH"],
        TEXMF="{" + ",".join(map(str, [prefix / "texmf", texlive, texmf])) + "}",
        TEXMFVAR=str(prefix / "texmf-var"),
        TEXMFCONFIG=str(prefix / "texmf-config"),
        TEXMFCACHE=str(prefix / "texmf-var"),
        TEXFORMATS=str(prefix / "formats") + "//:",
        LD_LIBRARY_PATH=str(prefix / "local/usr/lib/x86_64-linux-gnu") + ":" + env.get("LD_LIBRARY_PATH", ""),
        SOURCE_DATE_EPOCH=EPOCH, FORCE_SOURCE_DATE="1", TZ="UTC",
        TEX4HTENV=str(prefix / "texmf/tex4ht/base/unix/tex4ht.env"),
    )
    return env, additions


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--prefix", type=Path, help="New, empty private installation directory; required except with --check-host-fonts")
    parser.add_argument("--check-host-fonts", action="store_true", help="Only check the seven pinned host font faces; do not install anything")
    parser.add_argument("--host-font-report", type=Path, help="Optional destination for the host-font preflight JSON")
    parser.add_argument("--cache", type=Path, help="Verified download cache; defaults to PREFIX/downloads")
    parser.add_argument("--offline", action="store_true", help="Require all needed archives already in cache")
    parser.add_argument("--system-texlive", type=Path, help="Existing TeX Live distribution tree; required for installation")
    parser.add_argument("--system-texmf", type=Path, help="Existing supplementary TeX tree; required for installation")
    parser.add_argument("--python-mode", choices=["check", "venv"], default="check")
    args = parser.parse_args()
    if not args.check_host_fonts and args.prefix is None:
        parser.error("--prefix is required unless --check-host-fonts is selected")
    if not args.check_host_fonts and (args.system_texlive is None or args.system_texmf is None):
        parser.error("Supply --system-texlive and --system-texmf for the installed baseline trees")
    font_report = check_host_fonts()
    if args.check_host_fonts and args.host_font_report:
        args.host_font_report.parent.mkdir(parents=True, exist_ok=True)
        args.host_font_report.write_text(json.dumps(font_report, indent=2) + "\n")
    if args.check_host_fonts:
        print(json.dumps(font_report, indent=2))
        return 0 if font_report["status"] == "PASS" else 1
    if font_report["status"] != "PASS":
        raise ValueError("Host fonts differ; see records/ENVIRONMENT.md and HOST_FONT_LOCK.json: " + "; ".join(font_report["issues"]))
    prefix = args.prefix.resolve()
    if prefix.exists() and any(prefix.iterdir()):
        raise ValueError("Choose a new empty --prefix; existing installations are never overwritten")
    missing = [name for name in REQUIRED_COMMANDS if not shutil.which(name)]
    if missing:
        raise ValueError("Install the documented baseline commands first: " + ", ".join(missing))
    if sys.version_info[:2] != (3, 12):
        raise ValueError("This recorded recipe requires Python 3.12; tested patch version is 3.12.14")
    if not args.system_texlive.is_dir() or not args.system_texmf.is_dir():
        raise ValueError("Both documented baseline TeX data trees must exist")
    prefix.mkdir(parents=True, exist_ok=True)
    logs = prefix / "bootstrap-records"
    logs.mkdir()
    if args.host_font_report:
        args.host_font_report.parent.mkdir(parents=True, exist_ok=True)
        args.host_font_report.write_text(json.dumps(font_report, indent=2) + "\n")
    cache = (args.cache or prefix / "downloads").resolve()
    cache.mkdir(parents=True, exist_ok=True)
    manifest = {row["file"]: row for row in json.loads((HERE / "TOOL_DOWNLOADS.json").read_bytes())}
    (logs / "HOST_FONT_CHECK.json").write_text(json.dumps(font_report, indent=2) + "\n")
    receipt = {"python": sys.version, "bootstrap_script_sha256": digest(__file__), "archive_manifest_sha256": digest(HERE / "TOOL_DOWNLOADS.json"), "font_map_lock_sha256": digest(HERE / "FONT_MAP_LOCK.json"), "host_font_lock_sha256": digest(HERE / "HOST_FONT_LOCK.json"), "host_font_check": "HOST_FONT_CHECK.json", "steps": []}

    def run(command, log, cwd=None, env=None):
        start = time.monotonic()
        with (logs / log).open("w") as out:
            result = subprocess.run(list(map(str, command)), cwd=cwd, env=env, stdout=out, stderr=subprocess.STDOUT)
        row = {"command": list(map(str, command)), "log": log, "seconds": round(time.monotonic() - start, 3), "exit_code": result.returncode}
        receipt["steps"].append(row)
        (logs / "BOOTSTRAP_RECEIPT.json").write_text(json.dumps(receipt, indent=2) + "\n")
        print(json.dumps(row), flush=True)
        if result.returncode:
            raise RuntimeError("Bootstrap command failed; inspect " + str(logs / log))

    needed = DEBIAN + CTAN + ["pandoc-3.9.0.2.tar.gz", "epubcheck-5.3.0.zip", "make4ht.zip"]
    verified = []
    for filename in needed:
        row = manifest[filename]
        path = cache / filename
        if not path.exists():
            if args.offline:
                raise FileNotFoundError("Offline cache lacks " + str(path))
            request = urllib.request.Request(row["url"], headers={"User-Agent": "OpenLogic-rebuild/20261130"})
            temp = path.with_suffix(path.suffix + ".partial")
            with urllib.request.urlopen(request, timeout=60) as response, temp.open("wb") as out:
                shutil.copyfileobj(response, out)
            temp.replace(path)
        if path.stat().st_size != row["bytes"] or digest(path) != row["sha256"]:
            raise ValueError("Archive changed; no unpinned fallback is allowed: " + str(path))
        verified.append({"file": filename, "sha256": row["sha256"]})
    receipt["verified_archives"] = verified
    local = prefix / "local"
    for filename in DEBIAN:
        run(["dpkg-deb", "--extract", cache / filename, local], filename + ".extract.log")
    texroot = prefix / "texmf"
    texroot.mkdir()
    for relative in ["usr/share/texlive/texmf-dist", "usr/share/texmf"]:
        source = local / relative
        if source.exists():
            merge_tree(source, texroot)
    for filename in CTAN:
        with tempfile.TemporaryDirectory(dir=prefix, prefix="unpack-") as scratch:
            source = Path(scratch)
            expand_archive(cache / filename, source)
            if (source / "texmf-dist").is_dir():
                merge_tree(source / "texmf-dist", texroot)
            else:
                merge_tree(source, texroot)
    # The downloaded newer standalone prooftrees package was a rejected trial.
    # Preserve the matching Debian v0.9 implementation used by these readers.
    old_prooftrees = local / "usr/share/texlive/texmf-dist/tex/latex/prooftrees/prooftrees.sty"
    assert digest(old_prooftrees) == PROOFTREES_SHA
    shutil.copy2(old_prooftrees, texroot / "tex/latex/prooftrees/prooftrees.sty")
    receipt["prooftrees_sha256"] = PROOFTREES_SHA
    (texroot / "web2c").mkdir(exist_ok=True)
    shutil.copy2(texroot / "tex4ht/base/unix/tex4ht.env", texroot / "web2c/tex4ht.env")
    for filename in ["pandoc-3.9.0.2.tar.gz", "epubcheck-5.3.0.zip"]:
        expand_archive(cache / filename, prefix)
    with tempfile.TemporaryDirectory(dir=prefix, prefix="unpack-") as scratch:
        expand_archive(cache / "make4ht.zip", Path(scratch))
        (texroot / "scripts/make4ht").mkdir(parents=True, exist_ok=True)
        merge_tree(Path(scratch) / "make4ht", texroot / "scripts/make4ht")
    (prefix / "bin").mkdir()
    launcher = prefix / "bin/make4ht"
    launcher.write_text("#!/bin/sh\nexec texlua " + shlex.quote(str(texroot / "scripts/make4ht/make4ht")) + ' "$@"\n')
    launcher.chmod(0o755)
    if args.python_mode == "venv":
        run([sys.executable, "-m", "venv", prefix / "venv"], "python-venv.log")
        python = prefix / "venv/bin/python"
        offline = ["--no-index", "--find-links", str(cache / "wheels")] if args.offline else []
        run([python, "-m", "pip", "install", *offline, *[key + "==" + value for key, value in PYTHON_PACKAGES.items()]], "python-install.log")
    else:
        python = Path(sys.executable)
        actual = {name: importlib.metadata.version(name) for name in PYTHON_PACKAGES}
        if actual != PYTHON_PACKAGES:
            raise ValueError("Python package versions differ; use --python-mode venv: " + json.dumps(actual))
    receipt["python_packages"] = PYTHON_PACKAGES
    for name in ["formats", "texmf-var", "texmf-config"]:
        (prefix / name).mkdir(exist_ok=True)
    env, additions = environment(prefix, args.system_texlive.resolve(), args.system_texmf.resolve(), args.python_mode == "venv")
    lines = ["# Generated by bootstrap_environment.py; source this file before every build."]
    for key in ["OLP_TOOLS", "TEXMF", "TEXMFVAR", "TEXMFCONFIG", "TEXMFCACHE", "TEXFORMATS", "SOURCE_DATE_EPOCH", "FORCE_SOURCE_DATE", "TZ", "TEX4HTENV"]:
        lines.append("export " + key + "=" + shlex.quote(env[key]))
    lines.append("export PATH=" + shlex.quote(os.pathsep.join(map(str, additions))) + ':"$PATH"')
    lines.append("export LD_LIBRARY_PATH=" + shlex.quote(str(prefix / "local/usr/lib/x86_64-linux-gnu")) + ':"${LD_LIBRARY_PATH:-}"')
    (prefix / "env.sh").write_text("\n".join(lines) + "\n")
    receipt["font_maps"] = construct_maps(prefix, args.system_texlive.resolve(), args.system_texmf.resolve())
    helper = HERE.parent / "ta/epub-build/install_font_unicode_maps.py"
    receipt["physical_font_helper_sha256"] = digest(helper)
    run([python, helper, "--texmf", texroot, "--record", logs / "PHYSICAL_FONT_UNICODE_MAPS.json"], "physical-font-unicode-maps.log", env=env)
    run(["mktexlsr", texroot], "mktexlsr.log", env=env)
    # LuaHBTeX refuses a LuaTeX-written format. Initialize the named lualatex
    # format with the engine behind that actual host entry point.
    lua_pdf_engine = Path(shutil.which("lualatex")).resolve().name
    if lua_pdf_engine not in {"luatex", "luahbtex"}:
        raise ValueError("Unexpected lualatex engine: " + lua_pdf_engine)
    for engine, name, etex in [("pdftex", "latex", True), ("pdftex", "pdflatex", True), ("xetex", "xelatex", True), (lua_pdf_engine, "lualatex", False), ("luatex", "dvilualatex", False)]:
        command = [engine, "-ini", "-interaction=nonstopmode", "-halt-on-error"]
        if etex:
            command.append("-etex")
        command += ["-jobname=" + name, "-progname=" + name, name + ".ini"]
        run(command, name + "-format.log", cwd=prefix / "formats", env=env)
    for command in [["pandoc", "--version"], ["make4ht", "--version"], ["dvisvgm", "--version"], ["java", "-version"], ["node", "--version"], ["kpsewhich", "prooftrees.sty"], ["kpsewhich", "pdftex.map"]]:
        run(command, command[0] + "-" + command[-1].replace("/", "_") + ".log", env=env)
    receipt["status"] = "complete"
    receipt["format_files"] = {path.name: digest(path) for path in sorted((prefix / "formats").glob("*.fmt"))}
    receipt["env_file"] = str(prefix / "env.sh")
    (logs / "BOOTSTRAP_RECEIPT.json").write_text(json.dumps(receipt, indent=2) + "\n")
    print(json.dumps({"status": "complete", "environment": str(prefix / "env.sh"), "receipt": str(logs / "BOOTSTRAP_RECEIPT.json")}), flush=True)


if __name__ == "__main__":
    sys.exit(main())
