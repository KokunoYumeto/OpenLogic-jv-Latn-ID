Model: GPT-6 Astra (ChatGPT Pro mode).

# Recreating the reader build environment

`bootstrap_environment.py` recreates the private tool overlay used for these readers. It verifies the recorded archive digests, extracts Debian packages without installing them system-wide, applies the CTAN package precedence described below, reconstructs the font maps, derives the two physical-font Unicode maps, and builds all five TeX formats in the chosen private directory. The script does not copy an existing installation or require root access.

The supported recipe is Linux amd64 with an existing TeX/Java/Node baseline. It was exercised on Debian GNU/Linux 13 (trixie), version 13.7. It is a complete recipe for the additions and repairs made during this run; it is not an operating-system installer. TeX binaries, the base TeX trees and their shared libraries must be available before running it. The document below distinguishes these prerequisites from the downloaded overlay.

## Start from the release directory

The release directory contains `records/`, `ta/`, `pnb/`, `id/` and `jv/`. Keep those directories together: the bootstrap calls Tamil's supplied physical-font mapping helper by a relative path.

```bash
python3.12 records/bootstrap_environment.py \
  --prefix /absolute/path/olp-tools \
  --cache /absolute/path/olp-download-cache \
  --system-texlive TEXLIVE_TREE --system-texmf TEXMF_TREE \
  --python-mode venv

. /absolute/path/olp-tools/env.sh
```

Choose a new, empty installation directory. The bootstrap deliberately refuses to overwrite an existing installation. Its generated `env.sh` contains the selected absolute installation path, so no path from this workspace needs to be reproduced.

The default `--python-mode check` verifies that the current interpreter already has the exact package versions below. `--python-mode venv` creates a private Python environment and installs those versions there. Neither mode modifies system Python.

For an existing verified archive cache and an interpreter that already has the required Python packages, the following is the offline path tested during this run:

```bash
python3.12 records/bootstrap_environment.py \
  --prefix /absolute/path/new-olp-tools \
  --cache /absolute/path/verified-download-cache \
  --system-texlive TEXLIVE_TREE --system-texmf TEXMF_TREE \
  --offline --python-mode check
```

For `--offline --python-mode venv`, also put compatible wheels for the pinned Python distributions in `CACHE/wheels`; pip then runs with `--no-index` and that local wheel directory.

Every archive is checked for both exact size and SHA-256 before extraction. A changed CTAN mirror response is a failure, not a reason to silently use a newer release. Some recorded CTAN URLs are rolling distribution addresses; retain the verified download cache when long-term offline rebuilding is needed. An alternate mirror or archive is acceptable only if its bytes match the recorded digest. The release contains recipes and provenance rather than installed tool binaries.

## Baseline requirements and observed versions

| Component | Version or requirement used here |
|---|---|
| Python | 3.12.14; bootstrap requires Python 3.12 |
| Node.js | 24.22.3 |
| Java | OpenJDK 21.0.13.1, build `21.0.13.1+2-1-deb13u1-Debian` |
| pdfTeX | `3.141592653-2.6-1.40.26`, TeX Live 2025/dev/Debian |
| XeTeX | `3.141592653-2.6-0.999996`, TeX Live 2025/dev/Debian |
| LuaTeX | 1.18.0, development id 7611, TeX Live 2025/dev/Debian |
| LuaHBTeX | Host executable behind `lualatex`; the corresponding LuaHBTeX engine is required |
| kpathsea | 6.4.0/dev |
| TeX4ht executable | `tex4ht.c (2023-10-13-15:32 kpathsea)`; this executable has no conventional `--version` option |
| Base TeX trees | The installed TeX Live distribution and supplementary TeX trees; supply their locations explicitly with `--system-texlive` and `--system-texmf` |
| Forest | 2.1.5, dated 2017-07-14; used with the pinned prooftrees 0.9 |
| Supporting host tools | `dpkg-deb`, `bibtex`, `texlua`, `tex4ht`, `t4ht`, `kpsewhich`, `mktexlsr`, `vftovp`, `tftopl`, `pdftotext`, Ghostscript; Fontconfig `fc-match` (observed version 2.15.0) and `fc-cache` for a new user-font installation |
| Engine entry points | `latex`, `pdflatex`, `xelatex`, `dvilualatex`, `lualatex`, plus `pdftex`, `xetex`, `luatex`, `luahbtex` |
| Native shared libraries | The libraries required by those host engines and dvisvgm, including kpathsea and Ghostscript; the missing WOFF library is supplied by the pinned local Debian package |

The baseline must contain the base LaTeX classes and packages used by the supplied trees, including AMS mathematics, Babel, fontspec/polyglossia, PGF/TikZ, Forest, Bussproofs, Latin Modern and the base Type 1 fonts. The downloaded packages supplement that baseline; they do not replace a complete TeX distribution. In a newly provisioned Debian environment these are normally provided by the TeX Live binaries, base, LaTeX recommended/extra, pictures, XeTeX, language and font packages. The exact observed baseline font-map contents are pinned independently in `FONT_MAP_LOCK.json`, so an incompatible base installation fails explicitly.

PowerShell is not required by the delivered Linux rebuild drivers. Tamil and Punjabi retain the supplied PowerShell recipes in their original input trees, while the delivered Python drivers implement the same conversion and packaging stages on this platform.

### Host fonts required by the Tamil build

`HOST_FONT_LOCK.json` pins seven TrueType files by size, SHA-256, font family, style, name-table version and PostScript name. The actual current-source Tamil PDF embeds all seven; its digest and `pdffonts` output are recorded in the lock and `HOST_FONT_PDF_EVIDENCE.txt`. These faces support the complete Tamil rebuild, including its native PDF reference. The adapter selects Noto Sans Tamil for Tamil main/sans text, DejaVu Serif for Latin fallback and adapted source styles, and DejaVu Sans Mono for monospace text. Tamil italic uses the regular Noto face with `FakeSlant=0.15`; there is no separate Noto italic font requirement.

| Verified Debian package | Version | Required faces supplied |
|---|---|---|
| `fonts-noto-core` | `20201225-2` | Noto Sans Tamil Regular and Bold, font version 2.001 |
| `fonts-dejavu-core` | `2.37-8` | DejaVu Serif Book and Bold, font version 2.37 |
| `fonts-dejavu-extra` | `2.37-8` | DejaVu Serif Italic and Bold Italic, font version 2.37 |
| `fonts-dejavu-mono` | `2.37-8` | DejaVu Sans Mono Book, font version 2.37 |

The host image omits its dpkg database, so its installed package versions cannot be recovered with `dpkg-query`. The package identities above were instead established by downloading those exact Debian archives, reading their control metadata with `dpkg-deb`, and comparing each required font member byte for byte with the host file. The lock records this limitation, original download URLs, archive digests and member paths. It does not claim that the host package manager installed those versions. No font or package binary is bundled in this release.

The bootstrap checks the selected faces before creating its installation directory and stops on a substituted or changed font. This focused command performs only that check:

```bash
python3.12 records/bootstrap_environment.py --check-host-fonts \
  --host-font-report /absolute/path/HOST_FONT_CHECK.json
```

For a host without these fonts, the following optional baseline setup downloads and verifies the four recorded archives, extracts them without root privileges, and installs only the seven pinned faces in the current user's font directory. Run it from the release directory before creating a fresh tool prefix. It refuses to overwrite a different file in its dedicated font directory.

```bash
python3.12 - <<'PY'
import hashlib, json, os, shutil, subprocess, urllib.request
from pathlib import Path
lock = json.loads(Path('records/HOST_FONT_LOCK.json').read_text())
cache = Path('font-baseline-cache').resolve()
stage = cache / 'extracted'
fontdir = Path(os.environ.get('XDG_DATA_HOME', str(Path.home() / '.local/share'))) / 'fonts/openlogic-20261130'
cache.mkdir(parents=True, exist_ok=True)
fontdir.mkdir(parents=True, exist_ok=True)
def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
for row in lock['archives']:
    archive = cache / row['file']
    if not archive.exists():
        with urllib.request.urlopen(row['url'], timeout=60) as response, archive.open('wb') as output:
            shutil.copyfileobj(response, output)
    if archive.stat().st_size != row['bytes'] or sha(archive) != row['sha256']:
        raise SystemExit('Archive differs: ' + str(archive))
    subprocess.run(['dpkg-deb', '--extract', str(archive), str(stage)], check=True)
for row in lock['faces']:
    source, target = stage / row['archive_member'], fontdir / row['file']
    if sha(source) != row['sha256'] or (target.exists() and sha(target) != row['sha256']):
        raise SystemExit('Font differs: ' + row['file'])
    shutil.copyfile(source, target)
subprocess.run(['fc-cache', '-f', str(fontdir)], check=True)
PY

python3.12 records/bootstrap_environment.py --check-host-fonts
```

The archive retrieval, extraction and seven file comparisons were exercised during this run. The optional copy into a new user's font directory was not needed on this host. A competing face elsewhere on a new host can still affect family-name selection; the subsequent check must pass before rebuilding. Installation paths and dpkg ownership may differ, but the selected bytes must match. These requirements add no optional diagnostic fonts: the earlier font-map probe uses the separately pinned TeX fonts, and browser fallback fonts are not embedded build assets.

### Python packages

The bootstrap pins these installed distributions:

```text
lxml==6.1.1
html5lib==1.1
fonttools==4.61.1
pypdf==6.21.4
PyMuPDF==1.26.6
six==1.17.0
webencodings==0.6.1
```

`lxml` supplies strict XML checks and DOM operations. `html5lib` is used only by the documented packaging normalization paths; the final Javanese TeX4ht DOM stage separately rejects the unsafe LuaXML HTML fallback. FontTools supports the Punjabi glyph helpers, pypdf supports the Tamil assembly's PDF reference operation, and PyMuPDF (`fitz`) exports Punjabi's diagram PDF pages to vector SVG. The two final packages are the pinned html5lib dependencies. MathJax 3.2.2 is already vendored in the Indonesian source package; that build does not install a different npm version.

## Archive installation order

`TOOL_DOWNLOADS.json` is the download authority. It records original addresses, exact sizes and SHA-256 values for Pandoc, EPUBCheck, make4ht, the required TeX packages, dvisvgm and the WOFF library. The `newtx`, `cmbright` and `hfbright` records were already present and were verified against the actual downloaded archives; no guessed URL was added.

1. Extract `libwoff1.deb`, `dvisvgm.deb`, `texlive-fonts-recommended.deb`, `texlive-plain-generic.deb`, `texlive-luatex.deb` and `texlive-science.deb` into `PREFIX/local` with `dpkg-deb --extract`. Merge their TeX data into `PREFIX/texmf`.
2. Overlay the pinned CTAN packages in the script's recorded order: TeX4ht, Lua Unicode algorithms, lualibs, luaotfload, LuaXML, extarrows, mathdots, thmtools, newtx, cmbright and hfbright. Archives that contain a `texmf-dist/` prefix have that directory merged into the same local TeX tree; TDS-style archives are merged directly.
3. Restore `prooftrees.sty` from the pinned Debian science package. The active file is prooftrees 0.9, dated 2024-10-23, SHA-256 `01e284e7f7e0df94052cbccc18fed1b2287e8cbd9eb80fb668ac554177f6ce88`. The newer standalone CTAN prooftrees archive remains in the historical download record because it was investigated, but the bootstrap does not activate it. That newer package required a Forest tagging extension absent from the installed Forest version.
4. Extract Pandoc 3.9.0.2 and EPUBCheck 5.3.0, and place make4ht v0.4e under `PREFIX/texmf/scripts/make4ht`. The generated launcher uses the host `texlua` and this exact script directory.
5. Generate the font maps and physical-font HTF mappings, rebuild the local TeX search database, and generate the five formats below.

This order matters. The reader uses the selected CTAN TeX4ht/Lua fixes and the font packages, while retaining the compatible Debian prooftrees implementation. It never installs the downloaded Debian packages into the host package database.

## Font maps and physical Unicode maps

The working installation required complete font maps rather than the sparse defaults available in the initial runtime. Both `pdftex.map` and `psfonts.map` contain 1,545 entries, 115,852 bytes, SHA-256:

```text
44ccf51c398823404abde73a9de3ad2643e19b917a6dfb00768a8a4c1f532880
```

The inputs are 24 source maps: local newtx, txfonts, stmaryrd and hfbright; the six system AMS maps; PSNFSS/pazo and base35 maps; and Latin Modern maps from the system TeX tree. The original construction merged entries by their first whitespace token, sorted those keys for output, and applied the full `ps2pk35.map` embedding entries after resident base35 choices. Each final line was independently matched to an unchanged installed source-map line.

`FONT_MAP_LOCK.json` records source-map digests and the digest of the selected line for every key. This makes the precedence choices explicit without bundling the source maps. `construct_maps()` validates the 24 inputs and reconstructs the exact 1,545 selected lines, then verifies the complete output digest before writing either map. A host map from a different font release is not silently substituted.

Next the bootstrap calls:

```bash
python ta/epub-build/install_font_unicode_maps.py \
  --texmf /absolute/path/olp-tools/texmf \
  --record /absolute/path/olp-tools/bootstrap-records/PHYSICAL_FONT_UNICODE_MAPS.json
```

That helper derives physical `txsyc` and `txbsyc` HTF mappings from TeX4ht's correct `ntxsyc.htf` mapping. The newtx virtual fonts delegate the same character slots to those physical fonts, which are the fonts TeX4ht actually reads. Only the font identifiers and CSS font names change. The helper records original, source and derived hashes. This is the documented recovery for the missing or incorrect physical mappings; it does not change translated text or substitute a character picture by position.

## Private formats and environment variables

The script generates these formats in `PREFIX/formats` under `SOURCE_DATE_EPOCH=1795996800`, `FORCE_SOURCE_DATE=1` and `TZ=UTC`:

| Format | Init engine and input |
|---|---|
| `latex.fmt` | `pdftex -ini -etex -jobname=latex -progname=latex latex.ini` |
| `pdflatex.fmt` | `pdftex -ini -etex -jobname=pdflatex -progname=pdflatex pdflatex.ini` |
| `xelatex.fmt` | `xetex -ini -etex -jobname=xelatex -progname=xelatex xelatex.ini` |
| `lualatex.fmt` | The engine behind the host `lualatex` entry point: here `luahbtex -ini -jobname=lualatex -progname=lualatex lualatex.ini` |
| `dvilualatex.fmt` | `luatex -ini -jobname=dvilualatex -progname=dvilualatex dvilualatex.ini` |

All commands additionally use `-interaction=nonstopmode -halt-on-error`. The script invokes `mktexlsr` only for the private tree. No `fmtutil-sys`, system `updmap` operation or root-owned cache is required.

The script resolves the actual host `lualatex` entry point and initializes its named format with that engine. A functional probe established why this is necessary: the host LuaHBTeX entry point rejected the historical LuaTeX-written `lualatex.fmt`. Reinitializing that one cache with LuaHBTeX resolved the mismatch. `dvilualatex` continues to use LuaTeX. The receipt preserves the original bootstrap and the exact corrective command. Generated format caches are not canonical deliverables: Lua cache hashes can vary with the installation directory or initialization context. The receipt records the actual hashes, while the required reproducibility comparison is between complete reader artifacts.

The generated environment places the private make4ht launcher, exact Pandoc and extracted dvisvgm before host programs. `TEXMF` searches the private tree before the two baseline trees. `TEXMFVAR`, `TEXMFCONFIG` and `TEXMFCACHE` all stay inside the installation. `TEXFORMATS` selects the private format directory and permits the normal fallback search. `TEX4HTENV` explicitly selects the installed Unix TeX4ht environment file. `LD_LIBRARY_PATH` exposes the extracted amd64 WOFF library to dvisvgm. The generated file appends to, rather than discarding, the caller's executable and library search paths.

## Verification and limits

The supplied script was run into a fresh private directory using only the recorded local archive cache, without modifying the working tool installation or source trees. `bootstrap-check-console.log` and `bootstrap-check/BOOTSTRAP_RECEIPT.json` record the actual commands and exits. The evidence directory retains format-generation logs, the derived HTF record, executable version output and the comparison against the working overlay. Generated format files, installed binaries and copied package data are kept outside the release.

The font-map reconstruction is byte-identical to the maps used in the edition builds. The edition-specific `BUILD.md` files describe which conversion adapter and validator to run after sourcing the environment. Their reproducibility records establish byte equality for two complete reader builds. A successful dependency bootstrap is a separate check; it does not by itself claim another complete build of every book.

The overlay comparison additionally checks every common installed file against the working installation. The omitted newer prooftrees debug file and TeX Live package-manager metadata belong to the rejected candidate or package bookkeeping; they are not loaded by the reader builds. The duplicate Unix `tex4ht.env` lookup file under `web2c/` is regenerated from the same pinned environment file, as in the working installation.

The final comparison found 15,210 common overlay files byte-identical, zero different files and zero additional files. The functional font probe passed in pdfLaTeX, LuaLaTeX and LaTeX with no missing-font or missing-character findings. Its DVI converted successfully through dvisvgm, and its PDFs exported through PyMuPDF. The first Lua font-name database initialization is recorded as normal cache creation. A direct `dvisvgm --pdf` diagnostic also established that the installed Ghostscript 10.05.1 is unsupported for that optional mode; the delivered pipelines use dvisvgm for DVI/IDV and PyMuPDF for Punjabi PDF diagrams.

The final host-font preflight was added after the complete private-overlay installation test. `HOST_FONT_CHECK.json` records its separate focused execution against all seven actual faces and binds the final bootstrap script and lock digests. The guard changes no installed tool data or edition output; the earlier full-bootstrap receipt retains the exact script digest that was executed at that time. A full reinstall was not repeated for this prerequisite check.

The recipe deliberately stops if an archive hash, baseline font map, selected host font, required command, pinned Python distribution or format generation differs. A later operating system or TeX distribution can be investigated, but passing a modified toolchain requires new reader audits and two fresh complete builds. Retain the pinned cache and the original supplied edition trees for the documented reproduction path.
