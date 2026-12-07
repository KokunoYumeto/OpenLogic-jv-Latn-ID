# OpenLogic ing Basa Jawa

**Himpunan, Logika, Komputasi**. Buku metalogika anggitané Richard Zach iki ngemot 176 pérangan sumber ing 345 kaca. [Waca PDF](https://github.com/KokunoYumeto/OpenLogic-jv-Latn-ID/releases/download/slc-2026-11-16/slc-screen-jv.pdf) · [Tèks LaTeX](https://github.com/KokunoYumeto/OpenLogic-jv-Latn-ID/releases/download/slc-2026-11-16/slc-screen-jv.tex) · [Undhuh EPUB](https://github.com/KokunoYumeto/OpenLogic-jv-Latn-ID/releases/download/slc-2026-11-16/slc-screen-jv.epub) · [Waca HTML luring](https://github.com/KokunoYumeto/OpenLogic-jv-Latn-ID/releases/download/slc-2026-11-16/slc-screen-jv-html.zip) · [Sumber lan pandhuan mbangun](https://github.com/KokunoYumeto/OpenLogic-jv-Latn-ID/releases/download/slc-2026-11-16/slc-screen-jv-source.zip)

Buku anggitané Richard Zach lan para panulis Open Logic Project. Andharan logika tataran kapisan uga nganggo karya Jeremy Avigad. Ilustrasi potret déning Matthew Leadbeater. Terjemahan basa Jawa diprodhuksi AI OpenAI Codex. Pérangan Open Logic Project diterjemahaké nganggo GPT-5.6 Sol, GPT-6 Sol lan GPT-6.1 Sol. GPT-6.1 Sol nerjemahaké lan nyunting bahan kang mligi kanggo buku iki. Tata letak edhisi iki, koreksi notasi, katrangan diagram lan wacan rumus diprodhuksi nganggo GPT-6 Astra. Kabèh modhèl nganggo upaya nalar Ultra.

Wacan OpenLogic iki nyakup 722 berkas isi nganggo basa Jawa aksara Latin
(jv-Latn-ID). Ragam utama yaiku ngoko tinulis kanggo andharan akademis.
Isiné kalebu teori himpunan, logika, teori modèl, komputabilitas, teori bukti,
lan cara mbuktèkaké pratelan matématika.

## Wacan lan sumber

- [Waca PDF](https://github.com/KokunoYumeto/OpenLogic-jv-Latn-ID/releases/download/v0.4.2/OpenLogic-jv-Latn-ID-v0.4.2.pdf)
- [Waca EPUB (v0.4.3, tèks v0.4.2)](https://github.com/KokunoYumeto/OpenLogic-jv-Latn-ID/releases/download/v0.4.3/OpenLogic-jv-Latn-ID-v0.4.3.epub)
- [Undhuh LaTeX kumulatif](https://github.com/KokunoYumeto/OpenLogic-jv-Latn-ID/releases/download/v0.4.2/OpenLogic-jv-Latn-ID-v0.4.2.tex)
- [Undhuh sumber LaTeX, gambar, gaya lan kapustakan](https://github.com/KokunoYumeto/OpenLogic-jv-Latn-ID/releases/download/v0.4.2/OpenLogic-jv-Latn-ID-v0.4.2-source.zip)
- [Pandhuan ngasilaké PDF saka sumber LaTeX](BUILD.md)
- [Tetembungan lan pilihan terjemahan](translation-decisions/TRANSLATION_DECISIONS_FULL.md)
- [Tetembungan kang prelu ditimbang](translation-decisions/PRIORITY_REVIEW.md)
- [Rilis sadurungé](https://github.com/KokunoYumeto/OpenLogic-jv-Latn-ID/releases)

Sawetara pérangan menehi sketsa bukti. Ing bab proposisi minangka tipe,
pangrembugan normalisasi lan konfluensi nyakup kasus kontekstual lan permutasi
kang diandharaké ing bab mau. Sketsa bukti Lindström njlentrehaké syarat
representasi basa winates lan pérangan konstruksi kode kang dibutuhaké.

## Asal-usul lan lisènsi

Tèks asli anggitané Open Logic Project. Terjemahan, koreksi, panyuntingan lan
tata aksara diprodhuksi AI OpenAI Codex, kalebu GPT-5.6 Sol, GPT-6 Sol lan GPT-6.1 Sol.
Panyelarasan karo revisi sumber ing ngisor iki diprodhuksi GPT-6.1 Sol
kanthi upaya nalar Ultra. Wacan lan sumber asli nyebut panulis sarta komponen kang dienggo.
[Tèks Inggris OpenLogic, revisi 1e960beff9ed7835bf3e3f1335e21af3439cd107](https://github.com/OpenLogicProject/OpenLogic/tree/1e960beff9ed7835bf3e3f1335e21af3439cd107).
Edhisi v0.4.0, v0.4.1 lan v0.4.2 (30 November 2026) nggawa owah-owahan tèks Inggris nganti
[revisi 2e19d095](https://github.com/OpenLogicProject/OpenLogic/tree/2e19d0957dca5effe1e739efb13018573bbc41ce) lan 154 koreksi
tèks Inggris kang diusulaké marang Open Logic Project tanggal 29 November 2026 menyang tèks basa Jawa. Owah-owahan iki
uga diprodhuksi AI; [cathetané](evidence/sync-20261130/README.md) nyathet saben owah-owahan. v0.4.2 uga mbenerake rong
kalepatan lawas tèks Inggris kang ditiru tèks basa Jawa ([rinciané](evidence/sync-20261130/ENGLISH_ERRATA_CARRIED.tsv)). v0.4.3 ngemot EPUB kanthi tèks mau
([cathetané](evidence/epub-20261201/README.md)).

Tèks lan adaptasiné nganggo Creative Commons Attribution 4.0 International.
Saben komponen kanthi lisènsi kapisah manut kabar lisènsiné dhéwé.
[Lisènsi teks](upstream/LICENSE.md) lan [katalog terjemahan OpenLogic](https://github.com/KokunoYumeto/OpenLogic-translations).

## Mbangun lan mbenerake

Klon repositori iki dadi locale/jv ing OpenLogic. Prentah ing ngisor iki mbangun tèks lengkap, versi debug, lan siji bab. Kirim pull request kanggo berkas ing content/. Delengen TERMS.tsv kanggo tetembungan lan bukak issue “tetembungan X becik diterjemahake dadi Y”.

```sh
latexmk open-logic-complete
latexmk open-logic-debug
cd content/sets-functions-relations/sets
latexmk -pdf sets
latexmk -pdf basics
```

