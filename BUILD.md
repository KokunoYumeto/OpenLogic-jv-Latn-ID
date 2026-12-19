# Membangun edisi Basa Jawa / Building the Javanese edition

Pandhuan iki kanggo limang sasaran: tèks lengkap, versi debug, `sets`,
`basics`, lan wacan mandiri `slc-screen`. Sawisé TeX rampung, PDF rilis
liwat pamriksan lan panyelarasan tlatah pranala nganggo piranti kang
versiné dipatok.

Use the accepted English OpenLogic source at
`a699128f273f258ed289b7219c29db3a037c4877`, with this edition at
`OpenLogic/locale/jv`. Start commands in `locale/jv` unless another working
directory is stated. The current entry points are the root drivers,
`include/`, and `content/`. The retained `edition/previous-drivers/` material and `evidence/` documents
describe earlier work and its original build context; those archived drivers
are not the current complete-reader entry point.

The five named targets are `complete`, `debug`, `sets`, `basics`, and
`slc-screen`, the latter declared as `slc-screen-pdf` by `olp-edition.toml`. The
complete driver includes all 722 registered units. The debug driver chooses
its own diagnostic contents. The Makefile's `everything` target discovers
additional standalone source files. The SLC `slc.tex` file is an included
body with no document class; its executable screen driver is `slc-screen.tex`.

## Dependencies and fonts

The native engine is **pdfLaTeX**. Use Python 3.11 or later, `latexmk`,
pdfLaTeX, and BibTeX, together with TeX Live packages providing `memoir`,
`subfiles`, `gitinfo2`, Babel with English and Javanese support, and the
packages loaded by the accepted English `sty/open-logic.sty`. Those include
the AMS packages, `extarrows`, `mathdots`, `isomath`, `mfirstuc`, `framed`,
`graphicx`, `multirow`, `longtable`, `nicefrac`, `rotating`, `natbib`, TikZ,
`tikzscale`, `adjustbox`, `bussproofs`, `prooftrees`, `wrapfig`, `catchfile`,
`tocloft`, `xcolor`, `hyperref`, `ntheorem`, `thmtools`, and `cleveref`, with
their dependencies. Keep the English `sty/`, `bib/`, and asset directories
available at their original relative locations.

The shared localized preamble selects T1 text encoding and UTF-8 input.
The **complete** driver additionally selects `mathpazo`, `helvet`, and
`courier`, with line spread 1.05. Provide the PSNFSS font metrics, virtual
fonts, encodings and mapped Type 1 fonts for those packages. The debug and
two standalone drivers retain their own default text and mathematics font
selections; this guide does not change them to the complete driver's fonts.
The actual opened font files, their family/face names and hashes are recorded
for each release build from its recorder and PDF resources. The ordinary
TeX font-map implementation of a PSNFSS family is part of that record.


The SLC class additionally requests Baskervald X (`Baskervaldx`, oldstyle
figures), `newtxmath` with its `baskervaldx` option, Helvetica at the class’s
recorded scale, Boondox calligraphic math through `mathalpha`, and `textgreek`.
Install those packages and their named fonts, plus `glossaries`,
`makeglossaries`, `pdfx` and their dependencies. The retained `nowidow` package
is available under the course’s `assets/tex/`; its original notices stay intact.

The complete driver resolves its bibliography through
`\bibliography{\olpath/bib/open-logic}`, where `\olpath` is `../..`.
This is the accepted English bibliography. The SLC screen reader uses the
same dependency through `\olpath=../../../..`; the retained
`edition/jv-open-logic.bib` is historical material, not the current driver’s
bibliography input.

The native engine recorded during preparation was pdfTeX
`3.141592653-2.6-1.40.26` from TeX Live 2025/dev/Debian, with `latexmk` 4.86.
A different installed TeX release may produce different line or page breaks;
the source archive and the release's recorded dependencies identify the
particular build. These version descriptions are not claims of a completed
page inspection.

For the release-link helper, install the pinned package in the same Python
environment that will run it:

```sh
python3 -m pip install -r tools/requirements-release-reader.txt
```

That file pins PyMuPDF 1.26.6. Run Python without `-O` or
`PYTHONOPTIMIZE`, because the supplied helpers use assertions for their
actual geometry and preservation checks.

## Coverage and the reference revision

Run the edition's own coverage generator before building, including before
a standalone command started below the root directory:

```sh
python3 -B tools/update_coverage.py --upstream ../..
```

The root `latexmkrc` also invokes that preflight when it finds the expected
English tree. After a complete build, audit the actual recorder and inclusion
headings with:

```sh
python3 -B tools/update_coverage.py --upstream ../.. --audit open-logic-complete-jv
```

A complete reader requires `PASS` and 722 completed units. A filename appearing
in a recorder alone does not establish that the unit's intended headings were
rendered.

Both root covers obtain `\gitDescribe`, `\gitBranch`, and `\gitAuthorDate`
from `gitinfo2`. A checkout with appropriate `gitinfo2` metadata can supply
these normally. The supplied history-free accepted-English snapshot records
hash `a699128f273f258ed289b7219c29db3a037c4877`, branch `master`, and author date
`2026-12-04`. It does not contain the tag history needed to reconstruct a
tag-based `git describe`. The archive build therefore uses the honest short
hash fallback `a699128f` as its description.

For an ordinary, separate history-free build copy, the following command,
run in `locale/jv`, writes exactly those five reference values. It refuses to
replace different existing metadata. If `.git` is a worktree pointer file,
use a separate ordinary build copy rather than replacing that file.

```sh
python3 - <<'PY'
from pathlib import Path

values = (
    ('AbbrevHash', 'a699128f'),
    ('Hash', 'a699128f273f258ed289b7219c29db3a037c4877'),
    ('AuthorDate', '2026-12-04'),
    ('Describe', 'a699128f'),
    ('Branch', 'master'),
)
data = ''.join('\\def\\git' + name + '{' + value + '}\n' for name, value in values)
path = Path('.git/gitHeadInfo.gin')
path.parent.mkdir(exist_ok=True)
if path.exists() and path.read_text(encoding='utf-8') != data:
    raise SystemExit('Existing revision metadata differs; use a separate build copy.')
path.write_text(data, encoding='utf-8')
PY
```

Repeat the same metadata command in the SLC course working directory when
building that standalone target from a history-free snapshot.

These values identify the English reference for the archive build. They do
not pretend to be an Javanese source commit or the date of the present
build. Keep the Javanese source hashes and synchronization/proposed-correction
records with the build evidence.

## Native TeX commands

At `locale/jv`:

```sh
latexmk -e '$max_repeat = 10;' -pdf -recorder -interaction=nonstopmode -halt-on-error open-logic-complete
latexmk -e '$max_repeat = 10;' -pdf -recorder -interaction=nonstopmode -halt-on-error open-logic-debug
```

For the two standalone targets:

```sh
cd content/sets-functions-relations/sets
latexmk -pdf -recorder -interaction=nonstopmode -halt-on-error sets
latexmk -pdf -recorder -interaction=nonstopmode -halt-on-error basics
```

For the named SLC screen reader, start again at `locale/jv`:

```sh
cd courses/sets-logic-computation
TEXINPUTS="assets/tex//:" latexmk -pdf -recorder -jobname=slc-screen-jv \
  -e '$max_repeat = 10;' \
  -e 'add_cus_dep("glo","gls",0,"olp_makeglossaries"); sub olp_makeglossaries { return system("makeglossaries", $_[0]); }' \
  -interaction=nonstopmode -halt-on-error slc-screen
```

This native target uses the course’s existing localized preambles, glossary,
book-specific material and images. `slc.tex` is loaded by the screen driver.
The custom dependency runs `makeglossaries` when the glossary input changes;
BibTeX and the final TeX passes must also settle before the reader is accepted.

The explicit `-pdf` selects the engine even when the command is started in a
content subdirectory. The local `latexmkrc` files retain the source basenames
and add `-jv` to every job name. The complete driver separately supplies its
original logical job name so that the complete-text configuration is selected.

| Target | Working directory relative to `locale/jv` | Native output |
| --- | --- | --- |
| `complete` | `.` | `open-logic-complete-jv.pdf` |
| `debug` | `.` | `open-logic-debug-jv.pdf` |
| `sets` | `content/sets-functions-relations/sets` | `sets-jv.pdf` |
| `basics` | `content/sets-functions-relations/sets` | `basics-jv.pdf` |
| `slc-screen` | `courses/sets-logic-computation` | `slc-screen-jv.pdf` |

Retain the final PDF with the log and recorder from the native run that
actually produced it. The final pass must have no TeX errors, missing
characters or glyphs, undefined references or citations, duplicate labels,
pending rerun requests, or overfull boxes larger than 2 pt. Bibliography
processing and cross-references must converge. Smaller box warnings still
identify pages that require inspection.

## Supplied native-PDF link helpers

[`tools/release_reader.py`](tools/release_reader.py) prepares and runs two
MIT-licensed helper sources:

| Helper | Purpose |
| --- | --- |
| `links.py` | Annotation refinement and checks of actions, page content and output identity |
| `links_geometry.py` | Native PDF color scopes, owned glyphs, painted bounds and foreign-ink separation |

The exact original and prepared SHA-256 values are in
[`tools/reader-release-helper-pins.tsv`](tools/reader-release-helper-pins.tsv).
The originals come from `scripts_of_the_previous_run/ar/` in the supplied
archive identified by the two source hashes. They are an explicit external snapshot
dependency: a fresh checkout of the English OpenLogic commit alone does not
supply them. Preserve their original MIT notices. Only their descriptive
engine/edition wording is adapted during Javanese preparation; the pinned
geometry algorithm is retained.

Extract the two files from that supplied archive and pass their containing
directory with **`--helper-source`**. The wrapper has no implicit dependency on
a private earlier-run cache. It checks each original digest, prepares an
isolated cache, and checks each prepared digest against the published pin
table before running.

For example, if the supplied `scripts_of_the_previous_run/ar/` directory has
been placed beneath the English checkout root, run this from `locale/jv`:

```sh
python3 -B tools/release_reader.py \
  --helper-source ../../scripts_of_the_previous_run/ar \
  --cache .reader-tools \
  --input open-logic-complete-jv.pdf \
  --output open-logic-complete-jv-release.pdf
```

Use the corresponding native input path for the other four targets. The
output must be a different file from the input. A successful run writes the
refined PDF and its adjacent `.olp-links.json.gz` certificate. It preserves
the native PDF as an exact byte prefix and checks the final pages' painted
content, extracted text, native actions, owned-ink coverage and separation
from foreign ink. An unresolved mapping or separation case is a failed run;
review its recorded case before changing any source or helper.

The distribution reader is the successfully checked output, with its own
SHA-256 and matching certificate. Inspection of that reader still covers
every complete/standalone page, and for the debug target one page in each
fifty plus pages identified by actual warnings or automatic findings. Record
only pages actually viewed, with the inspected image hashes. Generating page
images or a successful automatic link check does not itself constitute that
visual observation.
