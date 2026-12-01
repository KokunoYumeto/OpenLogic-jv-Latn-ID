# Javanese EPUB v0.4.3 build

Model: GPT-6 Astra Pro (OpenAI), ChatGPT Pro mode. Reasoning effort: not exposed by this runtime.

## Scope and source
The complete 722-unit Javanese reader is built from the supplied v0.4.2 tree, including the November 30 English synchronization through OpenLogic commit 2e19d095 and the upstream corrections. The source tree is immutable. `prepare.py` creates a separate build overlay and records the actual flattened input and overlay SHA-256 digests in `ADAPTER_RECEIPT.json`.

## Exact commands
Prepare the common environment described in `../records/ENVIRONMENT.md`. It supplies make4ht, TeX4ht, dvisvgm 3.4.4, TeX engines, font maps, Python/lxml/html5lib and Java 21. EPUBCheck is 5.3.0. The required physical-font Unicode mapping repair is `../ta/epub-build/install_font_unicode_maps.py`; this is also used by Tamil and is part of the common bootstrap.

From this archive root, with the supplied attachment extracted separately to INPUTS:

```sh
. /absolute/path/to/tool-install/env.sh
python jv/epub-build/rebuild.py --tree INPUTS/jv/tree --work /absolute/path/to/fresh-jv-build --output /absolute/path/to/OpenLogic-jv-Latn-ID-v0.4.3.epub --records /absolute/path/to/jv-build-records --epubcheck /absolute/path/to/epubcheck-5.3.0/epubcheck.jar
```

Repeat with another fresh `--work`, `--output` and `--records` to reproduce independently. The driver refuses a preexisting work directory. It fixes `SOURCE_DATE_EPOCH=1795996800`, `FORCE_SOURCE_DATE=1`, `TZ=UTC`, `LC_ALL=C.UTF-8`; EPUB ZIP member times and OPF modified time are 2026-11-30T00:00:00Z. XML attributes, archive entries and generated IDs are deterministic. Each conversion runs four complete TeX passes with two bibliography passes; the first DVI-to-XHTML/SVG stage disables common DOM filters, and an explicit later pass runs the corrected filter.

## Build adapters and reasons

1. Preserve OpenLogic active exclamation tokens during document content, but use normal exclamation catcode while TeX4ht reads the preamble. Disable TeX’s expanded paragraph-token context where the legacy class expects the older behavior.
2. Expand the 162 exact uppercase `!!^` token forms to the original localization’s `printtoken` and `Article` branches. TeX4ht changes the caret catcode after the original xparse test was defined, otherwise printing unresolved keys. Singular, plural and article variants retain their native definitions.
3. Remove two `maxwidth` wrappers while preserving their content. They are page-width constraints for a paginated master, not reader content.
4. Group 63 macro script arguments and one final unbraced Sigma script without changing the TeX math atoms. Group the diagonal-ellipsis base before its superscript to prevent crossed MathML closing tags. TeX4ht has no mathdots mapping and emits three baseline periods for this one source `\iddots`; the pre-DOM adapter maps that exact source-attested OLP-0216 operator to Unicode U+22F0 (⋰), retaining the complete superscript tree.
5. Project the one two-proof `align*` block into two centered proof trees; both complete proofs are still native SVG. Begin picture capture before the first `Axiom`/`AxiomC` or proof label, before TeX4ht can box premises under HTML math hooks. End exactly once at `DisplayProof`; preserve prooftree and shorthand aliases. A localized, literal image alternative cannot contain raw MathML. Eight focused TeX cases cover text/display math, adjacent proofs, labels, aliases and dotted `DeduceC` segments.
6. Center the one text-mode transition table that the source encloses in display math. Its cell formulas already have their own math delimiters; the removed outer math wrapper made TeX4ht misinterpret its generated HTML attributes.
7. Insert explicit unit markers corresponding one-to-one to the supplied `% BEGIN OLP-xxxx` comments. The packager checks all 722 markers in the exact source order.
8. Add the required November integration/rebuild attribution while retaining earlier translation, model, effort and licensing credits. This is identified as AI-built work. The runtime does not disclose its reasoning-effort setting, and none is invented.
9. Patch make4ht’s `fix_radicals` to tolerate absent children and absent sibling positions. The precise historical error was reproduced. The override must use the full Lua module key `domfilters.make4ht-mathmlfixes`; merely prepending a search path is insufficient.
10. Before DOM processing, require strict XML, expand named HTML entities safely, escape bare ampersands, turn the generated nicefrac wrapper into a bevelled MathML fraction, and replace only provably malformed generated SVG alternatives. The diagrams and all visible body tokens remain. LuaXML HTML recovery corrupts less-than operators; a separate minimal reproducer and log demonstrate this, and the driver rejects any fallback.
11. Package XHTML with stable IDs, preserved first bibliography anchors, repaired nested footnote wrappers, valid language and MathML manifest properties, a complete navigation document, referenced native SVGs and fixed archive dates. Sorting follows each document’s structural heading index; inherited math-fragment IDs do not determine chapter order.
12. Regenerate all 19 part contents from actual spine headings. The legacy generated part contents reused earlier chapter ranges and pointed to missing parent-return fragments. Chapter and section labels, including heading MathML, now come from their actual target headings; a guard proves all body text and source boundaries outside generated contents remain unchanged.
13. Preserve every visible nonwhitespace body token across structural normalization. The single explicitly logged exception restores the source-typed power-tower label `y angka 2` from TeX4ht’s erroneously italicized single identifier; its one exact old/new spelling is source-bound and NFKC-equivalent. Restore the two source-attested spaces after the literal code tags `prfSC`/`prfND` before “kanggo”. Anchor/link and MathML schema gates run separately, so a valid container is never treated as proof that a formula’s content is present.
14. Replace 298 browser-invisible MathML `mglyph` elements by visible XHTML images. Project only image-bearing layouts, including 12 mixed mathematical tables; preserve every SVG reference in order, all visible mathematical tokens, and inherited MathML display/script/style attributes. All image-free mathematical subtrees remain native MathML. CSS preserves 88 mathematical spacing elements.
15. Repair 2,787 source-attested mathematical word boundaries: 2,598 outer inline boundaries (including 11 separately classified native control-word typography repairs under D014), 96 inner MathML-style boundaries and 93 literal leading text spaces. Preserve five intentional joins. Each receipt records the actual overlay source hash, unit, line, expression and adjacent word; no unresolved source case is accepted. Copy four generated contents gaps only after equality checks against the linked heading.
16. Preserve strict XML parsing throughout packaging, prohibit remaining `mglyph` elements, and require EPUBCheck version 5.3.0 with zero fatal/error/warning counts. Retain adapter receipts and the final TeX log alongside each build’s stage records.

## Validation and reproducibility
Final metrics, SHA-256 values and repeat-build comparison are recorded in `records/`. The independent top-level audit checks all XML, SVG XML, internal links, fragment targets, navigation coverage, visible raw-TeX candidates, duplicate IDs, language properties and active content without importing this edition’s build code. EPUBCheck 5.3.0 is a separate gate. Changed-passage verification uses the November sync record and the previous release source, whose exact release.json SHA-256 is verified; it also includes earlier flattened changes absent from the sync-only ledger. Details and claim-by-claim check events are provided in the TSVs.

## Timings and failed attempts
Each build directory has `STAGE_TIMINGS.json`, stage console logs and, upon completion, `REBUILD_TIMINGS.json`. Earlier failed logs are retained as diagnostic evidence, including the reproduced Lua exception and pre-repair font mapping. They are not release validation results. The successful source-to-reader runs and their exact final hashes are identified in the final receipts. See `../records/HOW_THE_RUN_WORKED.md` for the coordinated run and checkpoint history.

## Intermediate schema-clean candidate, superseded by visual fixes

The superseded candidate contained 722 source units in 104 spine documents, 38,765 MathML roots, 879 SVG resources with 880 SVG references, and 710 navigation entries. The independent all-resource check includes 31,782 internal references, counting SVG glyph links as well as XHTML/MathML links. EPUBCheck 5.3.0 reports no fatal, error, warning or informational diagnostic.

The two complete conversion runs took 1,061.546 and 1,067.110 seconds through their first packaging/check stages. Their DVI/SVG stages took 995.534 and 1,002.600 seconds; strict XML preflight took under one second, the explicit DOM passes 37.922 and 36.827 seconds, packaging about 13 seconds, and EPUBCheck about 13–14 seconds. Five namespaced MathML links were then corrected in the packager, and each independent conversion was separately repackaged and checked with the then-current code. Those packaging-only passes were not separately timed. Both candidate files had 4,810,898 bytes and SHA-256 `bbcba97f56151b2d4180e9d33caa8c61cefd099353ec964f58490a1360e57311`.

The first package had clean EPUBCheck output but five namespaced xlink targets still used `.html`. The separate link audit exposed that defect; all `href`, `src` and namespaced xlink attributes are now rewritten and checked. Generated global contents labels also contained 50 encoded `^^hh` byte runs; they are decoded only after comparison with their actual target heading. These repairs affect generated navigation, not translated prose.

The source passage audit covers 333 units: 258 November-sync ledger entries and 75 additional flattened changes since v0.3.1. It finds 1,133 discriminating new native-prose probes and confirms absence of 898 discriminating old probes. Three probes live in linked footnotes and 16 in nested/resumed parent scopes. All 722 markers remain in order. Forty-seven selected-content rows have no discriminating literal probe and are explicitly supported by source/overlay hashes, native conditional selection, anchors and mathematical/graphic diagnostics. The targeted OLP-0669 check separately verifies the newly inserted delta-prime subscript-one premise in MathML; a generic prose phrase crossing that formula is not falsely called obsolete.

## Final measured result and rendering corrections

The delivered reader has **722 units, 104 spine documents, 38,563 MathML roots, 879 SVG resources, 880 visible SVG image references and 710 navigation entries**. Its size is **5,973,593 bytes** and its SHA-256 is:

```text
3912e3bbc74c83b489d7702aa5a93fdc95f976b5266041aba6c9dd45b9443858
```

The independent all-resource audit resolves **42,554 internal references**, including SVG glyph links. It finds no missing resource or fragment, duplicate XML ID, active content, visible raw TeX, nested math or remaining mglyph. EPUBCheck 5.3.0 reports zero fatal, error, warning and informational diagnostics. The independent reference comparison accounts for the increase from 38,303 to 38,563 MathML roots and the reduction from 880 to 879 SVG resources using content, editorial, navigation and presentation-container categories; it does not infer lost content from a raw object-count difference.

Fresh complete runs `release7` and `release8` took **1,003.586 and 1,006.221 seconds** through their first packaging/validation stages. The TeX/DVI/SVG stages took **931.467 and 933.686 seconds**. Each run used four complete TeX passes, two bibliography passes and a separate strict XML DOM pass (37.502 and 36.983 seconds). The source-bound typography adapter was finalized afterward, and the two independent conversion trees were separately packaged with exactly the same final code. Both final EPUBs match byte for byte. Final packaging timings and code hashes are recorded in `records/REPRODUCIBILITY.json` and its named receipts.

The corrected early hook reports **754 completed capture events**. This diagnostic can include TeX measuring boxes and is not asserted to be a count of unique source proofs; the source/output comparison separately accounts for every referenced SVG. Both final TeX logs are byte-identical and contain no missing characters, unresolved references/citations/tokens or fatal diagnostics. Their generic rerun-label warning persists, so one extra identical TeX-only pass was executed in an isolated copy. It left AUX, XREF, both contents files and BBL byte-identical: all 3,438 labels, 131 bibliography values, 199 citation records and 12,765 TeX4ht CrossWord records remained in the same sequence. `LABEL_STABILITY_PROBE.json` records the exact command and comparison. Remaining native font-shape substitutions are separately classified; no missing glyph is accepted.

Rendered checks use actual final EPUB subtrees, CSS and SVG assets. The selected cases cover the power tower, Seq product, transition table, counterfactual operator, paired sequent proofs, previously blank proof images, the twelve-derivation mixed table and bisimulation relation. Screenshots and exact artifact/subtree hashes accompany the independent comparison. The earlier schema-clean candidate and its logs remain explicitly superseded diagnostics.

The final source passage audit remains **333 changed units, 1,133 matched new prose probes, 898 absent obsolete probes and zero unresolved cases**. All 722 source markers stay ordered. The audit also records 154 intervals with changed rendered mathematical presentation and 278 with changed rendered prose; these are diagnostics, not replacements for source/hash/anchor and targeted-math evidence. The translated source text itself was not rewritten.

