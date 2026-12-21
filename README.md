<!-- olp-0c87d6b9-banner -->
> **2026-12-21 (`OpenLogic@0c87d6b9`, `zref-clever`):** `main` now holds the uniform `locale/jv` tree on upstream `0c87d6b9` (all 722 content units, 11 photo credits, `INDEX.md`, single root `latexmkrc`, and `textbooks/sets-logic-computation/`). See [`INDEX.md`](INDEX.md) and release [`v2026-12-21`](https://github.com/KokunoYumeto/OpenLogic-jv-Latn-ID/releases/tag/v2026-12-21). The earlier `a699128f` branch is preserved at [`archive/edition-2026-12`](https://github.com/KokunoYumeto/OpenLogic-jv-Latn-ID/tree/archive/edition-2026-12). AI translation and build checks by OpenAI Codex (`GPT-6.3 Astra`, reasoning effort max); public GitHub synchronization by `Gemini 4 Neon` (Google) at extra high effort. No independent human or native-speaker review is claimed.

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

Clone upstream OpenLogic, then clone this repository as `OpenLogic/locale/jv`. Start the following commands in `locale/jv`. The root `latexmkrc` selects pdf; a command started in a content subdirectory names its engine explicitly. Install TeX Live with the packages and fonts in BUILD.md.

```sh
latexmk open-logic-complete
latexmk open-logic-debug
cd content/sets-functions-relations/sets
latexmk -pdf sets
latexmk -pdf basics
```

Use the corresponding filename for any part, chapter, or standalone section. The files in `include/` are templates loaded by content files.

Send a pull request changing a file under `content/`. For a terminology correction, consult `TERMS.tsv`, identify the token and its `set_in` location, and open an issue saying “term X should be translated as Y”. `STATUS.tsv` records the source revision and hashes. The 2e19d095 English baseline hash records that commit; separately documented proposed corrections are part of the translation's provenance.

The original credits and licenses remain in this repository. This migration and its added documentation are AI-produced by GPT-6 Astra Pro in ChatGPT; the effort setting was not exposed. No human review is claimed.

## Provenance and earlier instructions

The supplied release instructions and credits are preserved byte for byte:

- [README.md](edition/README.original.md)

The commands above use the current common layout. Historical release and packaging commands remain in those linked originals.

[Contribution guide](CONTRIBUTING.md) · [Terminology](TERMS.tsv) · [Source status](STATUS.tsv) · [Exact migration record](README_MIGRATION.json)

[Published editions](EDITIONS.tsv)

[LICENSE.md](LICENSE.md)

[Earlier migrated README, preserved exactly](edition/README.before-instruction-migration.md)

This documentation was finalized by GPT-6 Astra, ChatGPT Pro mode, OLP_WHOLE_FINISH. AI-produced; no human review is claimed. New documentation: CC BY 4.0.


## Berkas asil / Output filenames (26.12)

- `open-logic-complete-jv.pdf`
- `open-logic-debug-jv.pdf`

The source filenames stay unchanged. `latexmk` writes `<source>-jv.pdf`, including commands run in `content/`. The matching auxiliary files use the same suffix. Each driver supplies its original basename as `\oljobname`, so the complete-text tags are loaded.
