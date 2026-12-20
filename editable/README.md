# Himpunan, Logika, Komputasi

Buku basa Jawa anggitané Richard Zach iki ngrembug himpunan, fungsi lan relasi, logika tataran kapisan, lan komputasi. Arsip iki ngemot tèks LaTeX kang bisa disunting, gambar lan foto, kapustakan, lan piranti kanggo ngasilaké buku HTML lan EPUB. Lisènsi tèks lan saben bahan gambar utawa font bisa diwaca ing berkas sing ngancani bahan kasebut.

## Maca buku

Kanggo maca luring ing browser, bukak arsip HTML banjur bukak `reader.html`. Folder `assets` kudu tetep ana ing sandhingé berkas iku. Kanggo maca nganggo piranti pamaca e-book, bukak berkas EPUB. Rumus-rumus ditulis nganggo MathML. Ing sangisoring diagram ana pranala menyang katrangané ing basa Jawa.

## Mbangun HTML lan EPUB

Bukak arsip sumber ing folder kosong. Piranti sing dibutuhaké yaiku Python 3.13, Pandoc, Poppler (kalebu `pdftocairo`), Java lan EPUBCheck 5.3.0. Lebokna `epubcheck.jar` lan folder `lib` saka pakèt EPUBCheck ing panggonan kang padha.

Ing PowerShell, saka folder kang ngemot `rebuild_web.py`, tindakna prentah iki.

    python -m venv .venv
    ./.venv/Scripts/python -m pip install -r requirements.txt
    ./.venv/Scripts/python rebuild_web.py --epubcheck-jar ../epubcheck-5.3.0/epubcheck.jar --out ../readers

Ing Linux utawa macOS, gunakna `.venv/bin/python` minangka ganti `.venv/Scripts/python`. Yèn EPUBCheck ana ing panggonan liya, gantinen dalan sawisé `--epubcheck-jar`. Asilé bisa diwaca ing `readers/reader.html` lan `readers/reader.epub`.

## Mbangun PDF

Buku iki nganggo pdfLaTeX, BibTeX, MakeIndex, makeglossaries lan Perl. Gunakna distribusi TeX jangkep kang ngemot Baskervald X, Nimbus Sans lan newtx. Kanggo PDF, gawé lingkungan Python kapisah saka lingkungan HTML lan EPUB. Pilih folder asil anyar ing njabané folder sumber.

    python -m venv .pdfenv
    ./.pdfenv/Scripts/python -m pip install -r requirements-pdf.txt
    ./.pdfenv/Scripts/python rebuild_pdf.py --out ../pdf-jv

Ing Linux utawa macOS, gunakna .pdfenv/bin/python. Berkas slc-screen-jv.pdf kanggo maca ing layar. Kanggo nyithak buku, gunakna slc-print-jv.pdf lan slc-print-cover-jv.pdf. Kandelé geger buku ditemtokaké saka cacahé kaca ing buku cetak.

Kanggo nyunting, delengen source/locale/jv/content lan source/locale/jv/textbooks/sets-logic-computation. Opsi --native ngasilaké PDF nganggo pranala asli saka pdfTeX. Yèn tèks disunting, cocogna manèh nomer, pranala, glosarium, katrangan gambar lan wacan rumusé. Kanggo mbangun HTML lan EPUB edhisi iki, gunakna salinan sumber kang durung disunting.

## Panganggit lan terjemahan

Tèks asli anggitané Richard Zach lan Open Logic Project. Andharan logika tataran kapisan uga nganggo karya Jeremy Avigad. Terjemahan AI déning OpenAI Codex (GPT-5.6 Sol, GPT-6 Sol lan GPT-6.1 Sol, Ultra). Tata letak, notasi, katrangan diagram lan wacan rumus déning GPT-6 Astra (Ultra). GPT-6.0 Astra lan GPT-6 Astra (ChatGPT Pro) nyelarasaké tèks Open Logic. Claude Opus 5.5 (Anthropic, max) nggabungaké bahan kanggo edhisi sadurungé. OpenAI Codex (GPT-6.3 Astra, upaya nalar max) nerjemahaké pérangan tambahan, nyunting lan nata edhisi iki.

Wacan rumus basa Jawa saka edhisi sadurungé digawé déning OpenAI Codex, GPT-6 Astra (Ultra). OpenAI Codex (GPT-6.3 Astra, upaya nalar max) nyelarasaké wacan mau karo rumus ing buku iki lan nyusun wacan tambahan.

Edhisi iki ngemot 256 usul pambeneran marang tèks basa Inggris kang isih ditliti déning panyunting Open Logic Project. Delengen [dhaptar usul](PROPOSED_CORRECTIONS_CARRIED.tsv).

## Texts, images and tools

[Richard Zach’s Sets, Logic, Computation](https://github.com/rzach/sets-logic-computation/tree/6178f32f61645f3b62ef621b4c5a88f8e67778ad) draws on [The Open Logic Text](https://github.com/OpenLogicProject/OpenLogic/tree/a699128f273f258ed289b7219c29db3a037c4877) by the Open Logic Project authors and contributors named in the front matter. The Javanese course uses the [AI-translated text](https://github.com/KokunoYumeto/OpenLogic-jv-Latn-ID/tree/4066b3df15e90c76a9a05eaf41d76ac8f3d2e824) and [course materials](https://github.com/KokunoYumeto/OpenLogic-jv-Latn-ID/tree/5103182704eb23b6cbffcd769a16d2879c31732a). OpenAI Codex (GPT-6.3 Astra, reasoning effort max) produced additional translation, editing, typesetting and formula readings. The text is licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The 176 source sections appear in the screen, print, HTML and EPUB editions.

This course carries [256 proposed corrections to the English text](PROPOSED_CORRECTIONS_CARRIED.tsv) still under review by the Open Logic Project. The Javanese locations are relative to source/locale/jv and the English locations to the linked Open Logic source.

[Matthew Leadbeater’s illustrations](https://github.com/OpenLogicProject/portraits/tree/1a92d54a0bf964d35b5300f45f1830749c462544) are © 2016 Matthew Leadbeater and licensed under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). For the [biographical photographs](https://github.com/OpenLogicProject/photos/tree/81c1990df896568410b452fea68b81cbb6ce46fa), see the credits in the book and the individual notices under source/assets/photos. Use the illustrated book noncommercially and observe the separate terms for each image, institutional mark, font and software component.

The [Javanese edition](https://github.com/KokunoYumeto/OpenLogic-jv-Latn-ID/tree/4066b3df15e90c76a9a05eaf41d76ac8f3d2e824) supplies the course layout materials. See [TeX package sources and font notices](TEX-NOTICES.md). The MIT-licensed link tools in pdf-links refine the active areas of PDF links. The PDF build requires PyMuPDF 1.26.6 for this step. The web build uses its own Python environment and the enclosed pdfTeX numbering reference. The MathML, formula readings and diagram descriptions have not been tested with a live screen reader.
