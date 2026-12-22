# Teori Himpunan: Pambuka Kabuka

_Teori Himpunan: Pambuka Kabuka_ iku terjemahan basa Jawa saka _[Set Theory: An Open Introduction](https://st.openlogicproject.org/)_, pambuka cekak filsafat teori himpunan anggitané Tim Button. Buku iki ditulis kanggo mahasiswa kang nduwèni sethithik kawruh latar logika, lan sawatara matématika sekolah menengah. Ing pungkasan buku iki, mahasiswa kang maca bisa uga nduwèni pangertèn bab ngapa teori himpunan muncul; kepriyé nglebokaké pérangan gedhé matématika ing njero teori himpunan + aritmetika; kepriyé nglebokaké aritmetika ing njero teori himpunan; apa tegesé konsèpsi iteratif kumulatif bab himpunan; lan kepriyé wong bisa nyoba mbeneraké aksioma-aksioma ZFC. Sapérangan gedhé materi buku iki asalé saka _Open Set Theory_ anggitané [Tim Button](http://www.nottub.com/).

Terjemahan iki diprodhuksi déning AI lan durung dipriksa déning manungsa. Bab “Babagan Buku Iki”, “Bebuka”, lan pambuka-pambuka kang mligi kanggo buku iki diterjemahaké déning Claude Opus 5.6 (Anthropic) kanthi upaya maksimal (effort max) saka draf gawéané Gemini 4 Neon (Google) kanthi upaya ekstra dhuwur (extra high effort); bab-babé asalé saka [terjemahan basa Jawa Open Logic Project](https://github.com/KokunoYumeto/OpenLogic-jv-Latn-ID) (koleksi KokunoYumeto), kang README-né nyebutaké modèl-modèl kang nerjemahaké.

Folder iki mung isi berkas-berkas LaTeX kang mligi kanggo buku iki. Materi liyané ana ing _[Open Logic Text](https://github.com/OpenLogicProject/OpenLogic/)_ lan ing [terjemahan basa Jawané](https://github.com/KokunoYumeto/OpenLogic-jv-Latn-ID).

Kanggo ngompilasi buku iki:

- Undhuhen _Open Logic Text_ saka [GitHub](https://github.com/OpenLogicProject/OpenLogic/), kalebu [foto-foto](https://github.com/OpenLogicProject/photos) ing `assets/photos` lan [gambar potrèt](https://github.com/OpenLogicProject/portraits) ing `assets/portraits`.
- Klonen terjemahan basa Jawa dadi `locale/jv` ing njero salinan iku.
- Ing njero `locale/jv/textbooks/set-theory/`, lakokna `latexmk -r ../../latexmkrc settheory-screen.tex`, utawa cukup `make`.

Nganggo git:
```
git clone https://github.com/OpenLogicProject/OpenLogic.git
cd OpenLogic/assets
git clone https://github.com/OpenLogicProject/portraits.git
git clone https://github.com/OpenLogicProject/photos.git
cd ../locale
git clone https://github.com/KokunoYumeto/OpenLogic-jv-Latn-ID.git jv
cd jv/textbooks/set-theory
latexmk -r ../../latexmkrc settheory-screen.tex
```

`settheory-screen.tex` ngasilaké vèrsi warna kang pinggirané luwih ciyut kanggo diwaca ing layar (`settheory-screen-jv.pdf`), lan `settheory-print.tex` ngasilaké vèrsi ireng putih kanggo dicithak, tanpa sampul (`settheory-print-jv.pdf`). Kaloroné ngemot `settheory.tex`, kang isi tèks buku iku dhéwé; berkas iku sabanjuré nglebokaké tèks-tèks terjemahan saka `locale/jv/content/`.

[![Lisènsi Creative Commons](https://mirrors.creativecommons.org/presskit/buttons/88x31/png/by.png)](https://creativecommons.org/licenses/by/4.0/)

_[Set Theory](https://st.openlogicproject.org/)_ anggitané [Tim Button](http://nottub.com/) disebaraké miturut [Lisènsi Internasional Creative Commons Atribusi 4.0](https://creativecommons.org/licenses/by/4.0/); terjemahan iki uga nganggo lisènsi kang padha. Gambar potrèt ing sampul lan ing ilustrasi digawé déning Matthew Leadbeater, kanthi lisènsi [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/); foto-foto nduwèni katemtuan dhéwé-dhéwé, kang kacathet ing Atribusi Foto.

---
title: 'Teori Himpunan: Pambuka Kabuka'
lang: jv-Latn-ID
author:
- Tim Button
- Open Logic Project
description: |
  Terjemahan basa Jawa déning AI saka Set Theory, buku ajar kabuka anggitané Tim Button ngenani teori himpunan lan filsafaté
---
