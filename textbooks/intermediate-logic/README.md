# Logika Madya

_Logika Madya_ iku terjemahan basa Jawa saka _[Intermediate Logic](https://builds.openlogicproject.org/textbooks/intermediate-logic/)_, buku ajar anggitané Michael Hallett lan Richard Zach ngenani teori himpunan dhasar, logika tataran kapisan, lan teorema-teorema ora jangkep Gödel, kang dikembangaké kanggo kuliah Intermediate Logic ing McGill lan adhedhasar Open Logic Project.

Terjemahan iki diprodhuksi déning AI lan durung dipriksa déning manungsa. Bab “Babagan Buku Iki”, ringkesan bab 15 lan 18, pérangan ngenani Teorema Tarski lan Teorema Löb, lan judhul-judhul ing buku iki diterjemahaké déning Claude Opus 5.6 (Anthropic) kanthi upaya maksimal (effort max) saka draf gawéané Gemini 4 Neon (Google) kanthi upaya ekstra dhuwur (extra high effort); ringkesan bab 14, 16, 17, lan 19 sarta lampiran ngenani derivasi ing teori-teori aritmetika padha karo kang ana ing _Ora Jangkep lan Komputabilitas_ lan diterjemahaké déning modèl-modèl kang padha; ringkesan bab 1–12 padha karo ringkesan ing _Himpunan, Logika, Komputasi_ lan dijupuk saka terjemahan buku iku déning OpenAI Codex (GPT-6.1 Sol (Ultra); tambahan lan panyuntingan déning GPT-6.3 Astra kanthi upaya nalar max); bab-babé asalé saka [terjemahan basa Jawa Open Logic Project](https://github.com/KokunoYumeto/OpenLogic-jv-Latn-ID) (koleksi KokunoYumeto), kang README-né nyebutaké modèl-modèl kang nerjemahaké.

Folder iki mung isi berkas-berkas LaTeX kang mligi kanggo buku iki. Materi liyané ana ing _[Open Logic Text](https://github.com/OpenLogicProject/OpenLogic/)_ lan ing [terjemahan basa Jawané](https://github.com/KokunoYumeto/OpenLogic-jv-Latn-ID).

Kanggo ngompilasi buku iki:

- Undhuhen _Open Logic Text_ saka [GitHub](https://github.com/OpenLogicProject/OpenLogic/), kalebu [foto-foto](https://github.com/OpenLogicProject/photos) ing `assets/photos` lan [gambar potrèt](https://github.com/OpenLogicProject/portraits) ing `assets/portraits`.
- Klonen terjemahan basa Jawa dadi `locale/jv` ing njero salinan iku.
- Ing njero `locale/jv/textbooks/intermediate-logic/`, lakokna `latexmk -r ../../latexmkrc il-screen.tex`, utawa cukup `make`.

Nganggo git:
```
git clone https://github.com/OpenLogicProject/OpenLogic.git
cd OpenLogic/assets
git clone https://github.com/OpenLogicProject/portraits.git
git clone https://github.com/OpenLogicProject/photos.git
cd ../locale
git clone https://github.com/KokunoYumeto/OpenLogic-jv-Latn-ID.git jv
cd jv/textbooks/intermediate-logic
latexmk -r ../../latexmkrc il-screen.tex
```

`il-screen.tex` ngasilaké vèrsi warna kang pinggirané luwih ciyut kanggo diwaca ing layar (`il-screen-jv.pdf`), lan `il-print.tex` ngasilaké vèrsi ireng putih kanggo dicithak, tanpa sampul (`il-print-jv.pdf`). Kaloroné ngemot `il.tex`, kang isi tèks buku iku dhéwé; berkas iku sabanjuré nglebokaké tèks-tèks terjemahan saka `locale/jv/content/`.

[![Lisènsi Creative Commons](https://mirrors.creativecommons.org/presskit/buttons/88x31/png/by.png)](https://creativecommons.org/licenses/by/4.0/)

_[Intermediate Logic](https://builds.openlogicproject.org/textbooks/intermediate-logic/)_ anggitané [Michael Hallett](https://www.mcgill.ca/philosophy/michael-frank-hallett) lan [Richard Zach](https://richardzach.org/) disebaraké miturut [Lisènsi Internasional Creative Commons Atribusi 4.0](https://creativecommons.org/licenses/by/4.0/); terjemahan iki uga nganggo lisènsi kang padha. Gambar potrèt ing sampul lan ing ilustrasi digawé déning Matthew Leadbeater, kanthi lisènsi [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/); foto-foto nduwèni katemtuan dhéwé-dhéwé, kang kacathet ing Atribusi Foto.

---
title: 'Logika Madya: Pambuka Kabuka'
lang: jv-Latn-ID
author:
- Michael Hallett
- Richard Zach
- Open Logic Project
description: |
  Terjemahan basa Jawa déning AI saka Intermediate Logic, buku ajar kabuka anggitané Michael Hallett lan Richard Zach ngenani teori himpunan dhasar, logika tataran kapisan, lan teorema-teorema ora jangkep Gödel
---
