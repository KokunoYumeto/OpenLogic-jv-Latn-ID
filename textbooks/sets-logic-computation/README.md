# Himpunan, Logika, Komputasi

[![Himpunan, Logika, Komputasi](https://github.com/KokunoYumeto/OpenLogic-jv-Latn-ID/releases/latest/download/slc-jv.png)](https://github.com/KokunoYumeto/OpenLogic-jv-Latn-ID/releases/latest/download/slc-screen-jv.pdf)

_Himpunan, Logika, Komputasi_ iku terjemahan basa Jawa saka
_[Sets, Logic, Computation](https://slc.openlogicproject.org/)_, buku ajar
pambuka ngenani metalogika anggitané Richard Zach. Buku iki ngrembug teori
himpunan naif, logika tataran kapisan, kalkulus sekuen lan deduksi alami,
teorema kelengkapan, teorema kekompakan, lan teorema Löwenheim--Skolem, mesin
Turing, sarta ora bisané diputusaké masalah mandheg lan logika tataran kapisan.
Buku iki kanggo mahasiswa sarjana kang wis duwé sawetara kawruh dhasar logika
formal, upamané kaya kang dirembug ing
_[forall x](https://forallx.openlogicproject.org)_.

- [Vèrsi kanggo layar (PDF)](https://github.com/KokunoYumeto/OpenLogic-jv-Latn-ID/releases/latest/download/slc-screen-jv.pdf)
- [Vèrsi kanggo dicithak (PDF)](https://github.com/KokunoYumeto/OpenLogic-jv-Latn-ID/releases/latest/download/slc-print-jv.pdf)
- [EPUB](https://github.com/KokunoYumeto/OpenLogic-jv-Latn-ID/releases/latest/download/slc-jv.epub)
- [Sampul (PDF)](https://github.com/KokunoYumeto/OpenLogic-jv-Latn-ID/releases/latest/download/slc-print-cover-jv.pdf)

Terjemahan iki diprodhuksi déning AI lan durung dipriksa déning manungsa.
Atur Pambuka, ringkesan bab, lan glosarium buku iki diterjemahaké lan disunting
déning OpenAI Codex, GPT-6.1 Sol (Ultra); OpenAI Codex, GPT-6.3 Astra (upaya
nalar max) nerjemahaké pérangan tambahan lan nyunting tèks; GPT-6 Astra (Ultra)
nata buku lan mbeneraké notasi. Édhisi sadurungé disiapaké déning Claude Opus
5.5 (Anthropic, max). Claude Opus 5.6 (Anthropic) kanthi upaya dhuwur (effort
high) mbandhingaké tèks-tèks iki karo tèks Inggris saiki, nulis manèh pambuka,
ringkesan, lan glosariumé manut tèks Inggris iku, lan nata tèks-tèks iki miturut wangun berkas Richard Zach.
Bab-babé asalé saka
[terjemahan basa Jawa Open Logic Project](https://github.com/KokunoYumeto/OpenLogic-jv-Latn-ID/blob/main/README.md)
(koleksi KokunoYumeto), kang README-né nyebutaké modèl-modèl kang nerjemahaké.

Folder iki mung isi berkas-berkas LaTeX lan ilustrasi kang mligi kanggo buku
iki. Materi liyané ana ing
_[Open Logic Text](https://github.com/OpenLogicProject/OpenLogic/)_ lan ing
terjemahan basa Jawané.

Kanggo ngompilasi buku iki:

- Undhuhen _Open Logic Text_ saka
  [GitHub](https://github.com/OpenLogicProject/OpenLogic/), kalebu
  [foto-foto](https://github.com/OpenLogicProject/photos) ing `assets/photos`
  lan [gambar potrèt](https://github.com/OpenLogicProject/portraits) ing
  `assets/portraits`.
- Klonen terjemahan basa Jawa dadi `locale/jv` ing njero salinan iku.
- Ing njero `locale/jv/textbooks/sets-logic-computation/`, lakokna
  `latexmk -r ../../latexmkrc slc-screen.tex`, utawa cukup `make`.

Nganggo git:
```
git clone https://github.com/OpenLogicProject/OpenLogic.git
cd OpenLogic/assets
git clone https://github.com/OpenLogicProject/portraits.git
git clone https://github.com/OpenLogicProject/photos.git
cd ../locale
git clone https://github.com/KokunoYumeto/OpenLogic-jv-Latn-ID.git jv
cd jv/textbooks/sets-logic-computation
latexmk -r ../../latexmkrc slc-screen.tex
```

`slc-screen.tex` ngasilaké vèrsi warna kang pinggirané luwih ciyut kanggo diwaca
ing layar (`slc-screen-jv.pdf`), lan `slc-print.tex` ngasilaké vèrsi ireng putih
kanggo dicithak, tanpa sampul (`slc-print-jv.pdf`). Kaloroné ngemot `slc.tex`,
kang isi tèks buku iku dhéwé; berkas iku sabanjuré nglebokaké tèks-tèks
terjemahan saka `locale/jv/content/`.

[![Lisènsi Creative Commons](https://mirrors.creativecommons.org/presskit/buttons/88x31/png/by.png)](https://creativecommons.org/licenses/by/4.0/)

_[Sets, Logic, Computation](https://slc.openlogicproject.org/)_ anggitané
[Richard Zach](https://richardzach.org/) disebaraké miturut
[Lisènsi Internasional Creative Commons Atribusi
4.0](https://creativecommons.org/licenses/by/4.0/); terjemahan iki uga nganggo
lisènsi kang padha. Gambar potrèt ing sampul lan ing ilustrasi digawé déning
Matthew Leadbeater, kanthi lisènsi
[CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/); foto-foto
nduwèni katemtuan dhéwé-dhéwé, kang kacathet ing Atribusi Foto.

---
title: 'Himpunan, Logika, Komputasi: Pambuka Kabuka kanggo Metalogika'
lang: jv-Latn-ID
author:
- Richard Zach
- Open Logic Project
description: |
  Terjemahan basa Jawa déning AI saka Sets, Logic, Computation, buku ajar kabuka anggitané Richard Zach ngenani metalogika: teori bukti lan teori modèl logika tataran kapisan, teorema kelengkapan, komputabilitas nganggo mesin Turing, lan ora bisané diputusaké logika tataran kapisan
---
