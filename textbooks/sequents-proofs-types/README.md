# Sekuen, Bukti, Tipe

_Sekuen, Bukti, Tipe_ iku terjemahan basa Jawa saka _[Sequents, Proofs, Types](https://builds.openlogicproject.org/textbooks/sequents-proofs-types/)_, buku ajar ngenani teori bukti kang adhedhasar Open Logic Project. Buku iki pancèn isih sajroning panggarapan.

Terjemahan iki diprodhuksi déning AI lan durung dipriksa déning manungsa. Atur pambuka, pambuka, lan judhul-judhul ing buku iki diterjemahaké déning Claude Opus 5.6 (Anthropic) kanthi upaya maksimal (effort max) saka draf gawéané Gemini 4 Neon (Google) kanthi upaya ekstra dhuwur (extra high effort); bab-babé asalé saka [terjemahan basa Jawa Open Logic Project](https://github.com/KokunoYumeto/OpenLogic-jv-Latn-ID) (koleksi KokunoYumeto), kang README-né nyebutaké modèl-modèl kang nerjemahaké.

Folder iki mung isi berkas-berkas LaTeX kang mligi kanggo buku iki. Materi liyané ana ing _[Open Logic Text](https://github.com/OpenLogicProject/OpenLogic/)_ lan ing [terjemahan basa Jawané](https://github.com/KokunoYumeto/OpenLogic-jv-Latn-ID).

Kanggo ngompilasi buku iki:

- Undhuhen _Open Logic Text_ saka [GitHub](https://github.com/OpenLogicProject/OpenLogic/), kalebu [foto-foto](https://github.com/OpenLogicProject/photos) ing `assets/photos` lan [gambar potrèt](https://github.com/OpenLogicProject/portraits) ing `assets/portraits`.
- Klonen terjemahan basa Jawa dadi `locale/jv` ing njero salinan iku.
- Ing njero `locale/jv/textbooks/sequents-proofs-types/`, lakokna `latexmk -r ../../latexmkrc spt-screen.tex`, utawa cukup `make`.

Nganggo git:
```
git clone https://github.com/OpenLogicProject/OpenLogic.git
cd OpenLogic/assets
git clone https://github.com/OpenLogicProject/portraits.git
git clone https://github.com/OpenLogicProject/photos.git
cd ../locale
git clone https://github.com/KokunoYumeto/OpenLogic-jv-Latn-ID.git jv
cd jv/textbooks/sequents-proofs-types
latexmk -r ../../latexmkrc spt-screen.tex
```

`spt-screen.tex` ngasilaké vèrsi warna kang pinggirané luwih ciyut kanggo diwaca ing layar (`spt-screen-jv.pdf`), lan `spt-print.tex` ngasilaké vèrsi ireng putih kanggo dicithak, tanpa sampul (`spt-print-jv.pdf`). Kaloroné ngemot `spt.tex`, kang isi tèks buku iku dhéwé; berkas iku sabanjuré nglebokaké tèks-tèks terjemahan saka `locale/jv/content/`.

[![Lisènsi Creative Commons](https://mirrors.creativecommons.org/presskit/buttons/88x31/png/by.png)](https://creativecommons.org/licenses/by/4.0/)

_[Sequents, Proofs, Types](https://builds.openlogicproject.org/textbooks/sequents-proofs-types/)_ anggitané [Richard Zach](https://richardzach.org/) disebaraké miturut [Lisènsi Internasional Creative Commons Atribusi 4.0](https://creativecommons.org/licenses/by/4.0/); terjemahan iki uga nganggo lisènsi kang padha. Gambar potrèt ing sampul lan ing ilustrasi digawé déning Matthew Leadbeater, kanthi lisènsi [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/); foto-foto nduwèni katemtuan dhéwé-dhéwé, kang kacathet ing Atribusi Foto.

---
title: 'Sekuen, Bukti, Tipe: Pambuka Kabuka kanggo Teori Bukti'
lang: jv-Latn-ID
author:
- Open Logic Project
description: |
  Terjemahan basa Jawa déning AI saka Sequents, Proofs, Types, buku ajar ngenani teori bukti kang adhedhasar Open Logic Project
---
