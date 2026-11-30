# Edhisi v0.4.0: owah-owahan tèks Inggris ing tèks basa Jawa

Terjemahan basa Jawa iki digawé saka revisi Inggris
[1e960bef](https://github.com/OpenLogicProject/OpenLogic/tree/1e960beff9ed7835bf3e3f1335e21af3439cd107). Wiwit iku tèks
Inggris owah kanthi rong cara. Open Logic Project ngowahi sawetara pérangan nganti
[revisi 2e19d095](https://github.com/OpenLogicProject/OpenLogic/tree/2e19d0957dca5effe1e739efb13018573bbc41ce) tanggal
24 November 2026. Lan 154 koreksi tèks Inggris, saka kaluputan kang ditemokaké déning terjemahan-terjemahan ing koleksi
iki, diusulaké marang Open Logic Project tanggal 29 November 2026 (panjaluk gabung
[nomer 451](https://github.com/OpenLogicProject/OpenLogic/pull/451) nganti
[460](https://github.com/OpenLogicProject/OpenLogic/pull/460)). Edhisi v0.4.0 nggawa kabèh owah-owahan iku menyang tèks
basa Jawa, lan ora ana liyané.

## Apa kang digarap

- **Owah-owahan tèks** diprodhuksi AI: GPT-6.0 Astra (OpenAI), mode ChatGPT Pro, wiwit 29 November 2026 jam 20.44 UTC
  nganti 30 November 2026 watara jam 01.56 UTC, kanggo rolas terjemahan bebarengan. Kanggo basa Jawa, saben owah-owahan
  tèks Inggris ing 537 berkas kang kena duwé siji larik ing [`PROPAGATION.tsv`](PROPAGATION.tsv): 486 ditrapaké, 812 wis
  padha ing terjemahan, 242 mung babagan tembung Inggris (ejaan, tata basa utawa ukara kang ora ana ing tèks basa Jawa),
  8 pérangan kang ilang saka tèks basa Jawa diterjemahaké lan dilebokaké manèh. 259 berkas owah. Saben berkas wis lulus
  pamriksan kang diwènèhaké karo tugas iki, utawa saben cathetan pamriksan diterangaké ing [`CHECKS.tsv`](CHECKS.tsv).
  Pamriksan pratelan ana ing [`CHECK_EVENTS.tsv`](CHECK_EVENTS.tsv), 30 tetembungan lan sumberé ing
  [`TERMS_USED.tsv`](TERMS_USED.tsv), lan perkara kang ora diputusaké déning pandhuan ing
  [`OPEN_DECISIONS.md`](OPEN_DECISIONS.md) (padha kanggo rolas tèks).
- **Panggabungan, panyusunan lan pamriksan** digarap Claude Opus 5.5 (Anthropic), upaya max, 30 November 2026.
  Repositori iki wis owah sawisé v0.3.2 (kanggo buku *Himpunan, Logika, Komputasi*), mula owah-owahan mau digabung karo
  owah-owahan iki. Sanga berkas mbutuhaké panggabungan tembung siji-siji utawa kanthi tangan; saben kacathet ing
  [`REPO_MERGE_NOTES.tsv`](REPO_MERGE_NOTES.tsv). Tèks lengkap ing `edition/jv-complete-body.tex` dianyari saka owah-owahan
  saben berkas. Dandanan nalika nyusun ana ing [`BUILD_REPAIRS.tsv`](BUILD_REPAIRS.tsv): rujukan `\olref[qua]{}` saka
  koreksi Inggris kita ora nuduhaké label apa-apa (uga wis didandani ing hulu); rujukan bagéan alpha, beta lan eta
  dibeneraké; larik kang nglebokaké téori bukti ing buku lengkap, kang ditambahaké hulu, ora dijupuk, amarga wacan iki
  wis ngemot pérangan-pérangan mau. Ing tèks lengkap, pérangan provabilitas kang lawas (OLP-0643) nganggo jeneng
  `prv-alt`, mula rujukan gladhen marang proposisi anyar `provability-properties` dadi `[fol][axd][prv-alt]` ing
  kana; ing v0.4.0 rujukan iki durung katemtokaké, v0.4.1 mbenerake.

Pangilon Inggris ing `upstream/` tetep revisi 1e960bef, dhasaré terjemahan iki.
[`ENGLISH_ERRATA_NEW.tsv`](ENGLISH_ERRATA_NEW.tsv) ngemot sepuluh cathetan bab tèks Inggris kang wis dikoreksi, kang
ditemokaké nalika nggarap iki (padha kanggo rolas tèks).

Tèks asli anggitané Open Logic Project lan para panyengkuyungé (lisènsi CC BY 4.0); jeneng panulis saben bab ana ing
wacan.

## v0.4.2: kalepatan lawas ing tèks Inggris

Saka sepuluh cathetan ing [`ENGLISH_ERRATA_NEW.tsv`](ENGLISH_ERRATA_NEW.tsv), enem (EN-002, EN-003, EN-007, EN-008,
EN-009, EN-010) iku kalepatan tèks Inggris kang wis ana sadurungé koreksi kita; ing Open Logic Project wis dibeneraké
ing panjaluk gabung [nomer 456](https://github.com/OpenLogicProject/OpenLogic/pull/456) lan [460](https://github.com/OpenLogicProject/OpenLogic/pull/460). Tèks basa Jawa ngetutaké loro ing antarané,
lan v0.4.2 mbenerake kaya ing basa Inggris, ing bagéan “Nerjemahaké Antarane N2i-bukti Normal lan G2i”:

- saben S_i ing cabang utama, kajaba sekèn pungkasané (sekèn pungkasan bukti), dadi premis utama aturan eliminasi;
  bukti mung butuh iki tumrap sekèn kapisané (EN-007);
- ing kasus konjungsi, formula kontèks x : D ∧ E ora owah ing sadawaning cabang utama (EN-008).

Patang liyané wis bener ing basa Jawa. Siji unit diowahi
(`translation/content/proof-theory/normalization/translations.tex`), uga tèks kumulatif `edition/jv-complete-body.tex`;
rinciané ana ing [`ENGLISH_ERRATA_CARRIED.tsv`](ENGLISH_ERRATA_CARRIED.tsv). Dibeneraké déning Claude Opus 5.5
(Anthropic), effort max, 30 November 2026.
