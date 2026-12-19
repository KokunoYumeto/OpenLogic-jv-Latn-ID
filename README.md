**Naskah isih digarap · Work in progress**

[Édhisi sing wis kababar · Published editions](https://github.com/KokunoYumeto/OpenLogic-jv-Latn-ID/releases). The Javanese text and its course edition are partway through alignment with English revision [a699128f](https://github.com/OpenLogicProject/OpenLogic/tree/a699128f). Coverage and build instructions are provisional.

# Open Logic — Basa Jawa

## Mbangun lan mbenerake

Klon repositori iki dadi locale/jv ing OpenLogic. Prentah ing ngisor iki mbangun tèks lengkap, versi debug, lan siji bab. Kirim pull request kanggo berkas ing content/. Delengen TERMS.tsv kanggo tetembungan lan bukak issue “tetembungan X becik diterjemahake dadi Y”.

```sh
latexmk open-logic-complete
latexmk open-logic-debug
cd content/sets-functions-relations/sets
latexmk -pdf sets
latexmk -pdf basics
```


# Open Logic — Javanese

Check out upstream OpenLogic at `a699128f`, then clone this repository as `OpenLogic/locale/jv`. Start the following commands in `locale/jv`. The root `latexmkrc` selects pdf; a command started in a content subdirectory names its engine explicitly. Install TeX Live with the packages and fonts in BUILD.md.

```sh
latexmk open-logic-complete
latexmk open-logic-debug
cd content/sets-functions-relations/sets
latexmk -pdf sets
latexmk -pdf basics
```

Use the corresponding filename for any part, chapter, or standalone section. The files in `include/` are templates loaded by content files.

Send a pull request changing a file under `content/`. For a terminology correction, consult `TERMS.tsv`, identify the token and its `set_in` location, and open an issue saying “term X should be translated as Y”. `STATUS.tsv` records the source revision and hashes. The target English revision for this work in progress is `a699128f273f258ed289b7219c29db3a037c4877`. Retained proposals under upstream review are listed individually in [PROPOSED_CORRECTIONS_CARRIED.tsv](PROPOSED_CORRECTIONS_CARRIED.tsv).

The original credits and licenses remain in this repository. This migration and its added documentation are AI-produced by GPT-6 Astra (ChatGPT Pro mode). No human review is claimed.

## Provenance and earlier instructions

The supplied release instructions and credits are preserved byte for byte:

- [README.md](edition/README.original.md)

The commands above use the current common layout. Historical release and packaging commands remain in those linked originals.

[Contribution guide](CONTRIBUTING.md) · [Terminology](TERMS.tsv) · [Source status](STATUS.tsv) · [Exact migration record](README_MIGRATION.json)

[Published editions](EDITIONS.tsv)

[LICENSE.md](LICENSE.md)

[Earlier migrated README, preserved exactly](edition/README.before-instruction-migration.md)

This documentation was finalized by GPT-6 Astra (ChatGPT Pro mode). AI-produced; no human review is claimed. New documentation: CC BY 4.0.


## Berkas asil / Output filenames (26.12)

- `open-logic-complete-jv.pdf`
- `open-logic-debug-jv.pdf`

The source filenames stay unchanged. `latexmk` writes `<source>-jv.pdf`, including commands run in `content/`. The matching auxiliary files use the same suffix. Each driver supplies its original basename as `\oljobname`, so the complete-text tags are loaded.


## Atribusi lan sumber saiki / Credits and current source

Terjemahan, koreksi lan panyuntingan tèks Open Logic diprodhuksi AI OpenAI Codex nganggo GPT-5.6 Sol (upaya nalar Ultra), GPT-6 Sol (upaya nalar Ultra) lan GPT-6.1 Sol (upaya nalar Ultra). Bahan mligi buku Himpunan, Logika, Komputasi diterjemahaké lan disunting GPT-6.1 Sol (upaya nalar Ultra); tata letak, koreksi notasi, katrangan diagram lan wacan rumus buku iku digarap GPT-6 Astra (upaya nalar Ultra). Panyelarasan 30 November 2026 digarap GPT-6.0 Astra (ChatGPT Pro mode). EPUB sadurungé lan migrasi tata letak 26.12 digarap GPT-6 Astra (ChatGPT Pro mode). Panggabungan, panyusunan, pamriksan lan publikasi sadurungé digarap Claude Opus 5.5 (Anthropic), effort max. Panyelarasan a699128f, pamriksan lan paket rilis lokal saiki digarap GPT-6 Astra (ChatGPT Pro mode).

The Open Logic text was translated, corrected and edited in OpenAI Codex using GPT-5.6 Sol (reasoning effort Ultra), GPT-6 Sol (reasoning effort Ultra) and GPT-6.1 Sol (reasoning effort Ultra). GPT-6.1 Sol (reasoning effort Ultra) translated and edited the SLC-specific material; GPT-6 Astra (reasoning effort Ultra) prepared that book’s layout, notation corrections, diagram descriptions and formula readings. The 30 November 2026 synchronization was by GPT-6.0 Astra (ChatGPT Pro mode). The earlier EPUB and 26.12 layout migration were by GPT-6 Astra (ChatGPT Pro mode). Earlier integration, compilation, checks and publication were by Claude Opus 5.5 (Anthropic), effort max. The present a699128f synchronization, checks and local release package are by GPT-6 Astra (ChatGPT Pro mode).

These edition-specific roles are recorded in [the original README](edition/README.original.md), [the original runtime attribution](evidence/MODEL_ATTRIBUTION_RUNTIME_20260929.json), [the November synchronization](evidence/sync-20261130/README.md), [the SLC release](https://github.com/KokunoYumeto/OpenLogic-jv-Latn-ID/releases/tag/slc-2026-11-16), and [the 26.12 release](https://github.com/KokunoYumeto/OpenLogic-jv-Latn-ID/releases/tag/v0.5.0). Original human authorship, licenses and component notices are preserved. No human expert review is claimed.
