#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Audit and refine native pdfTeX hyperlink regions without changing printed content.

The two pinned helpers come from the supplied previous-run script archive; they
are not files promised by a fresh upstream OpenLogic checkout. --helper-source
names the directory containing links.py and links_geometry.py from that archive.
"""
from pathlib import Path
import argparse
import csv
import gzip
import hashlib
import json
import os
import subprocess
import sys


def sha(path):
    with Path(path).open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def pins():
    with Path(__file__).with_name("reader-release-helper-pins.tsv").open(newline="", encoding="utf-8") as stream:
        result = list(csv.DictReader(stream, delimiter="\t"))
    if {row["file"] for row in result} != {"links.py", "links_geometry.py"} or len(result) != 2:
        raise ValueError("Expected exactly the two recorded native-PDF helpers")
    return result


def adapt(name, source):
    replacements = {
        "links.py": [
            ("native Arabic LuaTeX readers", "native Javanese pdfTeX readers"),
            ("LuaTeX color scope replay including nested glossary terms", "pdfTeX/hyperref color scope replay including nested glossary terms"),
        ],
        "links_geometry.py": [
            ("Native LuaTeX/hyperref link geometry", "Native pdfTeX/hyperref link geometry"),
            ("# LuaTeX sometimes immediately pops", "# The PDF backend sometimes immediately pops"),
        ],
    }
    for before, after in replacements[name]:
        if source.count(before) != 1:
            raise ValueError("Helper description witness changed: " + name)
        source = source.replace(before, after)
    return source.encode("utf-8")


def prepare(helper_source, directory):
    helper_source, directory = Path(helper_source), Path(directory)
    directory.mkdir(parents=True, exist_ok=True)
    result = []
    for row in pins():
        source = helper_source / row["file"]
        if sha(source) != row["source_sha256"]:
            raise ValueError("Pinned helper source changed: " + row["file"])
        data = adapt(row["file"], source.read_text(encoding="utf-8"))
        if hashlib.sha256(data).hexdigest() != row["runtime_sha256"]:
            raise ValueError("Prepared helper identity changed: " + row["file"])
        compile(data, row["file"], "exec")
        target = directory / row["file"]
        if not target.exists() or target.read_bytes() != data:
            temporary = target.with_suffix("." + str(os.getpid()) + ".tmp")
            temporary.write_bytes(data)
            temporary.replace(target)
        result.append(dict(file=row["file"], source_sha256=row["source_sha256"], runtime_sha256=sha(target)))
    return directory / "links.py", result


def verify_certificate(native, linked, certificate, helper_directory):
    native, linked, certificate = Path(native), Path(linked), Path(certificate)
    with gzip.open(certificate, "rt", encoding="utf-8") as stream:
        proof = json.load(stream)
    required = proof.get("status") == "pass" and proof.get("all_glyphs_covered_and_foreign_ink_disjoint") is True
    required = required and proof.get("both_complete_byte_inverses_verified") is True and not proof.get("unresolved")
    if not required:
        raise ValueError("Native PDF link audit did not pass")
    if proof["source_pdf_sha256"] != sha(native) or proof["final_pdf_sha256"] != sha(linked):
        raise ValueError("Link audit does not identify these exact native and final PDFs")
    expected = {row["file"]: row["runtime_sha256"] for row in pins()}
    if proof["script_hashes"] != expected:
        raise ValueError("Link audit helper identities differ from the published pins")
    if any(sha(Path(helper_directory) / name) != digest for name, digest in expected.items()):
        raise ValueError("Runtime link helper changed")
    with linked.open("rb") as stream:
        original = stream.read(proof["source_bytes"])
        marked_tail = stream.read(proof["marked_bytes"] - proof["source_bytes"])
    if hashlib.sha256(original).hexdigest() != proof["source_pdf_sha256"]:
        raise ValueError("Native PDF prefix differs")
    if hashlib.sha256(original + marked_tail).hexdigest() != proof["marked_pdf_sha256"]:
        raise ValueError("Marked PDF prefix differs")
    if [row["physical_page"] for row in proof["pages"]] != list(range(1, proof["page_count"] + 1)):
        raise ValueError("Incomplete link page evidence")
    return proof


def main():
    if not __debug__:
        raise RuntimeError("Run without Python -O; the audited helpers require assertions")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--helper-source", required=True, type=Path)
    parser.add_argument("--cache", required=True, type=Path)
    parser.add_argument("--prepare-only", action="store_true")
    parser.add_argument("--input", type=Path)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    helper, _ = prepare(args.helper_source, args.cache)
    if args.prepare_only:
        print(helper)
        return
    if not args.input or not args.output:
        parser.error("--input and --output are required for a conversion")
    subprocess.run([sys.executable, "-B", str(helper.resolve()), str(args.input.resolve()), str(args.output.resolve())], check=True)
    proof = verify_certificate(args.input, args.output, args.output.with_suffix(".olp-links.json.gz"), args.cache)
    print(json.dumps({"status": proof["status"], "pdf_sha256": proof["final_pdf_sha256"], "pages": proof["page_count"], "links": proof["link_count"]}))


if __name__ == "__main__":
    main()
