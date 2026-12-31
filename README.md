# Open Logic Text: terjemahan basa Jawa

Iki terjemahan basa Jawa saka [Open Logic Text](https://openlogicproject.org/), buku logika kang bébas lan modular kanggo mahasiswa kang wis nempuh kuliah pambuka logika formal. Isiné: himpunan, relasi, lan fungsi; logika proposisional lan logika tataran kapisan; teori model; komputabilitas; mesin Turing; ora jangkep; logika tataran kapindho; kalkulus lambda; logika mawa akèh nilai, logika modal, logika intuisionistik, lan kontrafaktual; teori bukti; teori himpunan; metodhe pambuktèn; lan sajarah logika.

**[Undhuh tèks jangkep (PDF)](https://github.com/KokunoYumeto/OpenLogic-jv-Latn-ID/releases/latest/download/open-logic-complete-jv.pdf)**

**Buku ajar:**

- _[Himpunan, Logika, Komputasi](textbooks/sets-logic-computation)_, terjemahan buku _Sets, Logic, Computation_ anggitané Richard Zach: [kanggo maca ing layar (PDF)](https://github.com/KokunoYumeto/OpenLogic-jv-Latn-ID/releases/latest/download/slc-screen-jv.pdf), [kanggo dicithak (PDF)](https://github.com/KokunoYumeto/OpenLogic-jv-Latn-ID/releases/latest/download/slc-print-jv.pdf), [sampul cithak (PDF)](https://github.com/KokunoYumeto/OpenLogic-jv-Latn-ID/releases/latest/download/slc-print-cover-jv.pdf), [EPUB](https://github.com/KokunoYumeto/OpenLogic-jv-Latn-ID/releases/latest/download/slc-jv.epub).
- _[Ora Jangkep lan Komputabilitas](textbooks/incompleteness-computability)_ (_Incompleteness and Computability_): [kanggo maca ing layar (PDF)](https://github.com/KokunoYumeto/OpenLogic-jv-Latn-ID/releases/latest/download/ic-screen-jv.pdf), [kanggo dicithak (PDF)](https://github.com/KokunoYumeto/OpenLogic-jv-Latn-ID/releases/latest/download/ic-print-jv.pdf), [sampul cithak (PDF)](https://github.com/KokunoYumeto/OpenLogic-jv-Latn-ID/releases/latest/download/ic-print-cover-jv.pdf), [EPUB](https://github.com/KokunoYumeto/OpenLogic-jv-Latn-ID/releases/latest/download/ic-jv.epub).
- _[Kothak lan Wajik](textbooks/boxes-and-diamonds)_ (_Boxes and Diamonds_): [kanggo maca ing layar (PDF)](https://github.com/KokunoYumeto/OpenLogic-jv-Latn-ID/releases/latest/download/bd-screen-jv.pdf), [kanggo dicithak (PDF)](https://github.com/KokunoYumeto/OpenLogic-jv-Latn-ID/releases/latest/download/bd-print-jv.pdf), [sampul cithak (PDF)](https://github.com/KokunoYumeto/OpenLogic-jv-Latn-ID/releases/latest/download/bd-print-cover-jv.pdf), [EPUB](https://github.com/KokunoYumeto/OpenLogic-jv-Latn-ID/releases/latest/download/bd-jv.epub).
- _[Teori Himpunan: Pambuka Kabuka](textbooks/set-theory)_ (_Set Theory: An Open Introduction_): [kanggo maca ing layar (PDF)](https://github.com/KokunoYumeto/OpenLogic-jv-Latn-ID/releases/latest/download/settheory-screen-jv.pdf), [kanggo dicithak (PDF)](https://github.com/KokunoYumeto/OpenLogic-jv-Latn-ID/releases/latest/download/settheory-print-jv.pdf), [sampul cithak (PDF)](https://github.com/KokunoYumeto/OpenLogic-jv-Latn-ID/releases/latest/download/settheory-print-cover-jv.pdf), [EPUB](https://github.com/KokunoYumeto/OpenLogic-jv-Latn-ID/releases/latest/download/settheory-jv.epub).
- _[Logika Madya](textbooks/intermediate-logic)_ (_Intermediate Logic_): [kanggo maca ing layar (PDF)](https://github.com/KokunoYumeto/OpenLogic-jv-Latn-ID/releases/latest/download/il-screen-jv.pdf), [kanggo dicithak (PDF)](https://github.com/KokunoYumeto/OpenLogic-jv-Latn-ID/releases/latest/download/il-print-jv.pdf), [sampul cithak (PDF)](https://github.com/KokunoYumeto/OpenLogic-jv-Latn-ID/releases/latest/download/il-print-cover-jv.pdf), [EPUB](https://github.com/KokunoYumeto/OpenLogic-jv-Latn-ID/releases/latest/download/il-jv.epub).
- _[Kepriyé Yèn?](textbooks/what-if)_ (_What If?_): [kanggo maca ing layar (PDF)](https://github.com/KokunoYumeto/OpenLogic-jv-Latn-ID/releases/latest/download/wi-screen-jv.pdf), [kanggo dicithak (PDF)](https://github.com/KokunoYumeto/OpenLogic-jv-Latn-ID/releases/latest/download/wi-print-jv.pdf), [sampul cithak (PDF)](https://github.com/KokunoYumeto/OpenLogic-jv-Latn-ID/releases/latest/download/wi-print-cover-jv.pdf), [EPUB](https://github.com/KokunoYumeto/OpenLogic-jv-Latn-ID/releases/latest/download/wi-jv.epub).
- _[Sekuen, Bukti, Tipe](textbooks/sequents-proofs-types)_ (_Sequents, Proofs, Types_): [kanggo maca ing layar (PDF)](https://github.com/KokunoYumeto/OpenLogic-jv-Latn-ID/releases/latest/download/spt-screen-jv.pdf), [kanggo dicithak (PDF)](https://github.com/KokunoYumeto/OpenLogic-jv-Latn-ID/releases/latest/download/spt-print-jv.pdf), [sampul cithak (PDF)](https://github.com/KokunoYumeto/OpenLogic-jv-Latn-ID/releases/latest/download/spt-print-cover-jv.pdf), [EPUB](https://github.com/KokunoYumeto/OpenLogic-jv-Latn-ID/releases/latest/download/spt-jv.epub).

## Ngompilasi

Repositori iki nganggo tata letak lokalisasi OpenLogic ([LOCALIZATION.md](https://github.com/OpenLogicProject/OpenLogic/blob/master/locale/LOCALIZATION.md)): klonen dadi `locale/jv` ing sajroning repositori OpenLogic. Butuh distribusi TeX kang anyar mawa latexmk. Berkas `latexmkrc` milih pdfLaTeX lan nambahi `-jv` ing jeneng PDF.

```sh
git clone https://github.com/OpenLogicProject/OpenLogic
cd OpenLogic/assets
git clone https://github.com/OpenLogicProject/photos
git clone https://github.com/OpenLogicProject/portraits
cd ../locale
git clone https://github.com/KokunoYumeto/OpenLogic-jv-Latn-ID jv
cd jv
latexmk open-logic-complete
cd content/first-order-logic/completeness
latexmk -r ../../../latexmkrc completeness
```

Rong larik pungkasan ngompilasi siji bab. Pérangan liyané dikompilasi kanthi cara kang padha.

*In English:* this repository has the layout of an OpenLogic localization. Clone it as `locale/jv` of an OpenLogic checkout and run `latexmk` (pdfLaTeX) as above, on the complete text or on any section, chapter or part. Corrections are welcome as pull requests to the files in `content/`, or as remarks on a term (“X should be translated as Y”) in an issue.

## Mbeneraké

Kirimna koreksi tèks minangka *pull request* kanggo berkas ing `content/`. Yèn ana tetembungan kang becik diterjemahaké dadi tembung liya, bukaken *issue*: “tetembungan X becik diterjemahaké dadi Y”. Istilah-istilahé ana ing `open-logic-config.sty` lan [TERMS.tsv](TERMS.tsv). Ing [TERMS.tsv](TERMS.tsv) kacathet asalé saben istilah: saka tulisan basa Jawa, saka buku lan bahan kuliah basa Indonesia (kanggo tembung silihan), utawa gawéané dhéwé.

## Krédit lan lisènsi

Tèks asliné anggitané [Open Logic Project](https://openlogicproject.org/) lan para panyumbangé. Asal-usul saben pérangan kacathet ing berkas-berkas ing `content/`.

Terjemahan, panyuntingan, lan tata letaké digarap déning kacerdhasan gawéan (koleksi KokunoYumeto); durung ana manungsa kang mriksa.

- Terjemahan lan panyuntingan sadurungé: OpenAI Codex (GPT-5.6 Sol, GPT-6 Sol, lan GPT-6.1 Sol, reasoning effort ultra)
- Panyelarasan karo tèks Inggris lan tata letak: GPT-6.0 Astra lan GPT-6 Astra (ChatGPT Pro)
- Panggabungan bahan lan pamriksan: Claude Opus 5.5 (Anthropic, effort max)
- Terjemahan, panyuntingan, lan tata letak miturut tèks Inggris revisi `0c87d6b9`: OpenAI Codex (GPT-6.3 Astra, reasoning effort max)
- Pambandhingan karo tèks Inggris, sarta mbusak koreksi lan tambahané kita dhéwé supaya terjemahan mung manut tèks Inggris: Claude Opus 5.6 (Anthropic, effort high)
- Maca sakabèhé terjemahan saka wiwitan nganti pungkasan, mbandhingaké saben ukara karo tèks Inggris, lan mbeneraké kang kliru (23 Desèmber 2026): Claude Opus 5.6 (Anthropic, effort high); nglarasaké istilah ing kabèh tèks: Claude Opus 5.6 (Anthropic, effort max)
- Maca lan ndandani manèh pambuka, sajarah, pambukaning bab, lan katrangan kanggo pamaca, supaya swarané panulis krungu (23 Desèmber 2026): Claude Opus 5.6 (Anthropic, effort high)
- Tèks khusus *Sets, Logic, Computation*: OpenAI Codex (GPT-6.1 Sol lan GPT-6 Astra, reasoning effort ultra; GPT-6.3 Astra, reasoning effort max), dibandhingaké karo tèks Inggris saiki déning Claude Opus 5.6 (Anthropic, effort high); tèks khusus enem buku ajar liyané: Claude Opus 5.6 (Anthropic, effort max), saka draf gawéané Gemini 4 Neon (Google, effort extra high)
- Nglebokaké owah-owahan tèks Inggris nganti 23 Desèmber 2026 (revisi `1e06e297`) ing terjemahan: Claude Opus 5.6 (Anthropic, effort max)
- Nglebokaké owah-owahan tèks Inggris nganti 27 Desèmber 2026 (revisi `b7816c38`) ing terjemahan: Claude Opus 5.6 (Anthropic, effort high); diwaca karo dicocogaké tèks Inggris: Claude Opus 5.6 (Anthropic, effort medium)
- Nerjemahaké owah-owahan tèks Inggris nganti 29 Desèmber 2026 (revisi `f7981a64`): GPT-6.2 Sol (OpenAI, reasoning effort max); nglebokaké ing terjemahan lan mriksa: GPT-6.3 Astra (OpenAI, reasoning effort max); diwaca karo dicocogaké tèks Inggris: Claude Opus 5.6 (Anthropic, effort max)
- Nerjemahaké owah-owahan tèks Inggris tanggal 31 Desèmber 2026 (revisi `38dc3088`) lan maca kaping pindho: Gemini 4 Carbon (Google, effort high); nglebokaké ing terjemahan, mriksa, lan maca karo nyocogaké tèks Inggris: Claude Opus 5.6 (Anthropic, effort max)
- Tata letak saiki, kompilasi, lan pamriksan: Claude Opus 5.6 (Anthropic, effort max)
- Terbitan sadurungé, 21 Desèmber 2026: Gemini 4 Neon (Google, effort extra high)
- Koordinasi: Floris Alderliefste

Andharan logika tataran kapisan uga nganggo karya Jeremy Avigad. Pethikan layang Hilbert marang Frege kapethik saka terjemahan basa Inggris déning Hans Kaal (*Philosophical and Mathematical Correspondence*, 1980, kaca 39–40).

Édhisi sadurungé, cathetan, lan rekamané ana ing cabang [archive/codex-layout-2026-12-21](https://github.com/KokunoYumeto/OpenLogic-jv-Latn-ID/tree/archive/codex-layout-2026-12-21) lan [archive/edition-2026-12](https://github.com/KokunoYumeto/OpenLogic-jv-Latn-ID/tree/archive/edition-2026-12), sarta ing kaca [rilis](https://github.com/KokunoYumeto/OpenLogic-jv-Latn-ID/releases).

Tèks iki diterbitaké miturut [lisènsi Creative Commons Atribusi 4.0 Internasional](https://creativecommons.org/licenses/by/4.0/). [Foto-foto](https://github.com/OpenLogicProject/photos) duwé katemtuan dhéwé-dhéwé, kang kacathet ing Atribusi Foto ing pungkasané buku.

[Terjemahan liyané](https://kokunoyumeto.github.io/OpenLogic-translations/)
