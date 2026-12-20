# Open Logic ing Basa Jawa

Buku iki ngemot tèks Open Logic Project ing basa Jawa aksara Latin. Ana 722 pérangan, kalebu pérangan teori bukti kang durung rampung lan isih asipat èksperimèn. Tèks Jawané ana ing source/locale/jv/content. Tèks Inggris kang dadi dhasaré ana ing source/content.

Edhisi iki ngemot 1.518 usul pambeneran marang tèks basa Inggris kang isih ditliti déning panyunting Open Logic Project. Delengen [dhaptar usul](PROPOSED_CORRECTIONS_CARRIED.tsv).

## Mbangun buku

Gunakna Python 3.13 lan distribusi TeX jangkep kang ngemot pdfLaTeX lan BibTeX. Saka folder kang ngemot rebuild_pdf.py, tindakna prentah iki. Pilih folder asil anyar ing njabané folder sumber.

    python -m venv .pdfenv
    ./.pdfenv/Scripts/python -m pip install -r requirements-pdf.txt
    ./.pdfenv/Scripts/python rebuild_pdf.py --out ../pdf-jv complete

Ing Linux utawa macOS, gunakna .pdfenv/bin/python. Asilé ana ing pdf-jv/open-logic-complete-jv.pdf. Kanggo mbangun bab himpunan utawa pérangan dhasar waé, gantinen complete nganggo sets utawa basics. Pilihan debug nampilaké jeneng berkas lan label. Opsi --native ngasilaké PDF nganggo pranala asli saka pdfTeX.

## Tèks lan gambar

Tèks asli anggitané Open Logic Project. Terjemahan AI iki digawé lan disunting nganggo OpenAI Codex (GPT-5.6 Sol, GPT-6 Sol lan GPT-6.1 Sol, upaya nalar Ultra). GPT-6.0 Astra lan GPT-6 Astra (ChatGPT Pro) nyelarasaké tèks lan nata buku. Claude Opus 5.5 (Anthropic, max) nggabungaké bahan lan nyiapaké edhisi sadurungé. OpenAI Codex (GPT-6.3 Astra, upaya nalar max) nerjemahaké pérangan tambahan, nyunting lan nata edhisi iki. Terjemahan durung dipriksa déning ahli manungsa.

[The Open Logic Text](https://github.com/OpenLogicProject/OpenLogic/tree/a699128f273f258ed289b7219c29db3a037c4877) is the work of the Open Logic Project authors and contributors credited in the book. This edition uses the [Javanese translation](https://github.com/KokunoYumeto/OpenLogic-jv-Latn-ID/tree/4066b3df15e90c76a9a05eaf41d76ac8f3d2e824). The text is licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). See the photographic credits in the book and the individual notices under source/assets/photos for the [eleven biographical photographs](https://github.com/OpenLogicProject/photos/tree/81c1990df896568410b452fea68b81cbb6ce46fa). Separate terms apply to images, fonts, software and institutional marks. See [TeX package credits](TEX-NOTICES.md). The MIT-licensed tools under pdf-links refine the active areas of hyperlinks.

The source contains 1,518 [proposed corrections to the English text](PROPOSED_CORRECTIONS_CARRIED.tsv) still under review by the Open Logic Project. The Javanese locations refer to source/locale/jv and the English ones to source. The proof theory part is incomplete and experimental.

The default command builds a separate copy of the book from the 722 Javanese sections. After editing a section, run the following command from source/locale/jv to refresh the coverage map before building again.

    python tools/update_coverage.py --locale . --upstream ../..
