# Ora Jangkep lan Komputabilitas

_Ora Jangkep lan Komputabilitas_ iku terjemahan basa Jawa saka _[Incompleteness and Computability](https://ic.openlogicproject.org/)_, buku ajar anggitané Richard Zach ngenani teorema-teorema ora jangkep Gödel lan teori komputabilitas, kang dikembangaké kanggo kuliah Logic III ing Calgary lan adhedhasar Open Logic Project. Buku iki ngrembug teori fungsi rekursif, aritmetisasi sintaks, teorema ora jangkep kapisan lan kapindho, modèl-modèl aritmetika, logika tataran kapindho, lan kalkulus lambda.

Terjemahan iki diprodhuksi déning AI lan durung dipriksa déning manungsa. Atur Pambuka, ringkesan bab, bab ngenani derivasi, lan pérangan-pérangan liyané kang mligi kanggo buku iki diterjemahaké déning Claude Opus 5.6 (Anthropic) kanthi upaya maksimal (effort max) saka draf gawéané Gemini 4 Neon (Google) kanthi upaya ekstra dhuwur (extra high effort); bab-babé asalé saka [terjemahan basa Jawa Open Logic Project](https://github.com/KokunoYumeto/OpenLogic-jv-Latn-ID) (koleksi KokunoYumeto), kang README-né nyebutaké modèl-modèl kang nerjemahaké.

Folder iki mung isi berkas-berkas LaTeX kang mligi kanggo buku iki. Materi liyané ana ing _[Open Logic Text](https://github.com/OpenLogicProject/OpenLogic/)_ lan ing [terjemahan basa Jawané](https://github.com/KokunoYumeto/OpenLogic-jv-Latn-ID).

Kanggo ngompilasi buku iki:

- Undhuhen _Open Logic Text_ saka [GitHub](https://github.com/OpenLogicProject/OpenLogic/), kalebu [foto-foto](https://github.com/OpenLogicProject/photos) ing `assets/photos` lan [gambar potrèt](https://github.com/OpenLogicProject/portraits) ing `assets/portraits`.
- Klonen terjemahan basa Jawa dadi `locale/jv` ing njero salinan iku.
- Ing njero `locale/jv/textbooks/incompleteness-computability/`, lakokna `latexmk -r ../../latexmkrc ic-screen.tex`, utawa cukup `make`.

Nganggo git:
```
git clone https://github.com/OpenLogicProject/OpenLogic.git
cd OpenLogic/assets
git clone https://github.com/OpenLogicProject/portraits.git
git clone https://github.com/OpenLogicProject/photos.git
cd ../locale
git clone https://github.com/KokunoYumeto/OpenLogic-jv-Latn-ID.git jv
cd jv/textbooks/incompleteness-computability
latexmk -r ../../latexmkrc ic-screen.tex
```

`ic-screen.tex` ngasilaké vèrsi warna kang pinggirané luwih ciyut kanggo diwaca ing layar (`ic-screen-jv.pdf`), lan `ic-print.tex` ngasilaké vèrsi ireng putih kanggo dicithak, tanpa sampul (`ic-print-jv.pdf`). Kaloroné ngemot `ic.tex`, kang isi tèks buku iku dhéwé; berkas iku sabanjuré nglebokaké tèks-tèks terjemahan saka `locale/jv/content/`.

[![Lisènsi Creative Commons](https://mirrors.creativecommons.org/presskit/buttons/88x31/png/by.png)](https://creativecommons.org/licenses/by/4.0/)

_[Incompleteness and Computability](https://ic.openlogicproject.org/)_ anggitané [Richard Zach](https://richardzach.org/) disebaraké miturut [Lisènsi Internasional Creative Commons Atribusi 4.0](https://creativecommons.org/licenses/by/4.0/); terjemahan iki uga nganggo lisènsi kang padha. Gambar potrèt ing sampul lan ing ilustrasi digawé déning Matthew Leadbeater, kanthi lisènsi [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/); foto-foto nduwèni katemtuan dhéwé-dhéwé, kang kacathet ing Atribusi Foto.

---
title: 'Ora Jangkep lan Komputabilitas: Pambuka Kabuka kanggo Teorema-Teorema Ora Jangkep Gödel'
lang: jv-Latn-ID
author:
- Richard Zach
- Open Logic Project
description: |
  Terjemahan basa Jawa déning AI saka Incompleteness and Computability, buku ajar kabuka anggitané Richard Zach ngenani teori fungsi rekursif, teorema ora jangkep Gödel, modèl-modèl aritmetika, logika tataran kapindho, lan kalkulus lambda
---
