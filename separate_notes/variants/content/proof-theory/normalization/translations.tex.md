# content/proof-theory/normalization/translations.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 8add3cb24d4563ffb5e634aa54523bfea1ee45c350c3064bca1a45530d01a3ec.

## Keep the original shorter name in the first paragraph, as in the other two translations · line 15

~~~tex
\Log{G2i} kang tanpa cut ngasilaké \Log{N2i}-!!{proof}s normal.
~~~

## Use the displayed judgment and N2c in the corollary without the added definition of C · line 26

~~~tex
Yèn ana bukti \Log{G2i} tanpa cut tumrap
$\Gamma \Sequent \Delta$, ana bukti \Log{N2i} normal~$\delta$
tumrap $\Gamma' \Sequent !C$. Ing kéné $!C$ iku rumus ing
$\Delta$ yèn ora kosong, lan $!C \ident \lfalse$ yèn
$\Delta$ kosong. Himpunan~$\Gamma'$ mawa
label cocog karo multihimpunan~$\Gamma$: kanggo saben
~~~

## Use the stated placement of the rules, without the additional argument about fresh assumptions · line 38

~~~tex
Iki katon saka bukti \olref[nat][tgi]{prop:G2i-to-N2i}:
aturan !!{introduction} ditambahaké ing pungkasan bukti-bukti
terjemahan. Aturan eliminasi saka terjemahan aturan kiwa nduwèni
asumsi seger minangka premis mayor, lan bukti terjemahan kang
digabungaké ana ing posisi premis minor. Mula ora ana konklusi
introduksi utawa \FalseInt kang diselehaké ing ranté premis mayor
eliminasi, lan ora ana segmen eliminasi kasus kang dadi cut.
Bukti asilé normal.
~~~

## Retain the unfinished condition without supplying an extra normality hypothesis · line 64

~~~tex
ing $\Log{G2i}+\Cut$. Nanging, yèn \Log{N2i}-!!{proof} asalé normal,
inferènsi cut iki bisa diindhari.
~~~

## Retain the original branch definition without the maximality condition · line 67

~~~tex
Dhaptar maksimal kedadéan sekèn $S_1$, \dots,~$S_n$ ing
\Log{N2i}-!!{proof} $\delta$ diarani \emph{cabang} yèn $S_1$
minangka aksioma lan, kanggo saben $i<n$, $S_i$ dadi premis utama
sawijiné inferènsi kang konklusiné~$S_{i+1}$. Mula $S_n$ iku sekèn
pungkasan utawa premis cilik inferènsi eliminasi. Tegesé, cabang
~~~

## Keep the alternative derivation of the classical case separate · line 80

~~~tex
Kanggo \Log{N2c} klasik, bukti \Log{G2c} tanpa cut ana sanajan
tanpa asumsi normalitas: gunakna \olref[nat][tni]{prop:N2-to-G2} lan
eliminasi cut klasik. Simulasi struktural antarané \Log{G2c} lan
\Log{G3c} ndadèkaké teorema iku bisa digunakaké ing kéné; simulasi iki
nambah pelemahan lan kontraksi nanging ora nambah cut. Saiki kita
mènèhi konstruksi langsung kanggo bukti normal intuisionistik.


~~~

## Keep both calculus pairs in the same proposition · line 88

~~~tex
minangka $\Log{N2i}$-!!{proof} normal tumrap
$\Gamma \Sequent !A$, ana $\Log{G2i}$-!!{proof}~$\pi$ tanpa cut tumrap
~~~

## Begin the induction with the axiom, leaving the proposed relabelling procedure separate · line 99

~~~tex
Sadurungé ngganti cabang utama, wènèhana label seger kang béda
marang saben kedadéan asumsi kang kabuka sacara global ing~$\delta$,
lan étungen maneh kontèks saka premis-premis aturan. Kedadéan kang
dibusak lan pangiketé tetep ora diowahi. Iki ora ngowahi formula utawa
cacah inferènsi lan njaga normalitas. Ing pungkasan, tindakna kontraksi
marang salinan tanpa label tambahan saka kedadéan kang wiwitané nganggo
label padha, supaya tepat~$\Gamma'$ dipulihaké.

~~~

## Keep the stated account of the changes in the left context · line 138

~~~tex
  lan \Elim{\lexists} kang mbusak asumsi saka kontèks kiwa sekèn.
  Eliminasi liyané bisa nambah asumsi kabuka saka premis ciliké. \Elim{\lor} lan \Elim{\lexists}
  mung mbusak asumsi ing
  sadhuwuré premis cilik, mula ora mbusak sumbangan kontèks saka
  premis utamané. Tegesé, yèn sekèn $S_i$ ing cabang
~~~

## Use every sequent without an added last-sequent exception · line 150

~~~tex
  $S_i$ ing cabang utama, kajaba sekèn pungkasané, dadi premis utama aturan
  !!a{elimination}, iki utamané lumaku tumrap sekèn kapisané $x:!C \Sequent !C$.
~~~

## Retain G2i as the source name in this passage · line 50

~~~tex
\Log{N2i}-!!{proof}~$\delta$. Yèn !!{proof} ing $\Log{G2i}+\Cut$ pungkasané
nganggo~\Cut{}, kanthi sub-!!{proof}s langsung $\pi_1$ lan $\pi_2$
~~~

## Retain the exact hypotheses, labels, contexts, conclusions and weakenings of the original diagram at 163 · line 193

~~~tex
  \[
  \AxiomC{}
  \RightLabel{$\pi_1$}
  \Deduce$!D, \Gamma_1' \fCenter \Delta$
  \RightLabel{\LeftR{\land}}
  \UnaryInf$!D \land !E, \Gamma_1' \fCenter \Delta$
  \DisplayProof
  \]
~~~

## Retain the exact hypotheses, labels, contexts, conclusions and weakenings of the original diagram at 173 · line 203

~~~tex
  \[
  \AxiomC{}
  \RightLabel{$\pi_1$}
  \Deduce$!D, \Gamma_1' \fCenter $
  \RightLabel{\LeftR{\land}}
  \UnaryInf$!D \land !E, \Gamma_1' \fCenter $
  \DisplayProof
  \]
~~~

## Retain the exact hypotheses, labels, contexts, conclusions and weakenings of the original diagram at 202 · line 232

~~~tex
  \[
  \AxiomC{}
  \RightLabel{$\pi_1$}
  \Deduce$!D, \Gamma_1' \fCenter \Delta$
  \AxiomC{}
  \RightLabel{$\pi_2$}
  \Deduce$!E, \Gamma_2' \fCenter \Delta$
  \RightLabel{\LeftR{\lor}}
  \BinaryInf$!D \lor !E, \Gamma_1', \Gamma_2' \fCenter \Delta$
  \DisplayProof
  \]
~~~

## Retain the exact hypotheses, labels, contexts, conclusions and weakenings of the original diagram at 217 · line 251

~~~tex
  \[
  \AxiomC{}
  \RightLabel{$\pi_1$}
  \Deduce$\Gamma_1' \fCenter $
  \RightLabel{\LeftR{\Weakening}}
  \UnaryInf$!D, \Gamma_1' \fCenter $
  \AxiomC{}
  \RightLabel{$\pi_2$}
  \Deduce$\Gamma_2' \fCenter $
  \RightLabel{\LeftR{\Weakening}}
  \UnaryInf$!E, \Gamma_2' \fCenter $
  \RightLabel{\LeftR{\lor}}
  \BinaryInf$!D \lor !E, \Gamma_1', \Gamma_2' \fCenter $
  \DisplayProof
  \]
~~~

## Retain the exact hypotheses, labels, contexts, conclusions and weakenings of the original diagram at 281 · line 319

~~~tex
  \[
  \AxiomC{}
  \RightLabel{$\pi_1$}
  \Deduce$\Gamma_1' \fCenter !D$
  \AxiomC{}
  \RightLabel{$\pi_2$}
  \Deduce$!E, \Gamma_2' \fCenter \Delta_A$
  \RightLabel{\LeftR{\lif}}
  \BinaryInf$!D \lif !E, \Gamma_1', \Gamma_2' \fCenter \Delta_A$
  \DisplayProof
  \]
~~~

## Retain the exact hypotheses, labels, contexts, conclusions and weakenings of the original diagram at 294 · line 335

~~~tex
  \[
  \AxiomC{}
  \RightLabel{$\pi_1$}
  \Deduce$\Gamma_1' \fCenter $
  \RightLabel{\RightR{\Weakening}}
  \UnaryInf$\Gamma_1' \fCenter !D$
  \AxiomC{}
  \RightLabel{$\pi_2$}
  \Deduce$!E, \Gamma_2' \fCenter $
  \RightLabel{\LeftR{\lif}}
  \BinaryInf$!D \lif !E, \Gamma_1', \Gamma_2' \fCenter $
  \DisplayProof
  \]
~~~

## Preserve the prime and remove the added note on changing the labels · line 187

~~~tex
  inferènsi ing~$\delta_1$ ditambah~$1$.
Cathetan: sadurungé ngganti formula asumsi ing cabang utama, wènèhana label seger kanggo kedadéan asumsi asal cabang iku. Kedadéan asumsi ing subbukti sisih tetep dijaga. Kontèks saben inferènsi diitung maneh saka premisé; mung sumbangan saka pérangan kang diganti kang diilangi, ora sumbangan mawa label padha saka subbukti sisih. Sawisé label dibusak kanggo kalkulus sekuèn, salinan formula tambahan digabung nganggo kontraksi supaya multihimpunan pungkasan cocog karo kontèks asal.
~~~

## Keep the premise of the conjunction case as stated in prose · line 191

~~~tex
  tumrap $!D, \Gamma_1' \Sequent \Delta$. Kita olèh
~~~

## Restore the stated insertion of right weakening · line 201

~~~tex
  Yèn $!A \ident \lfalse$, suksèdené tetep kosong,
  tanpa \RightR{\Weakening}; tuladhané,
~~~

## Give the two proofs and rule named under disjunction without the additional instructions · line 227

~~~tex
  Hipotesis induksi lumaku tumrap !!{proof}s $\delta_1$ lan $\delta_2$,
  ngasilaké bukti $!D,\Gamma_1'\Sequent\Delta$ lan
  $!E,\Gamma_2'\Sequent\Delta$. Yèn salah siji asumsi kang dibusak
  mau ora ana, tambahna dhisik nganggo \LeftR{\Weakening}.
  Trapna aturan \LeftR{\lor} kanthi suksèden kang padha:
~~~

## Restore both kinds of weakening with the two conditions as printed · line 243

~~~tex
  Iki uga lumaku yèn $!A\ident\lfalse$ lan $\Delta$ kosong.
  Tindakna kontraksi marang salinan antesèden tambahan kaya katerangan ing ndhuwur.

  Yèn $\Elim{\lor}$ ora mbusak $y: !D$ utawa $z: !E$
  (yaiku yèn salah sijiné ora ana ing kontèks premis
  tambahan), \LeftR{\Weakening} ditambahaké miturut
  kabutuhan. Yèn $!A \ident \lfalse$, suksèdené tetep
  kosong, tanpa \RightR{\Weakening}. Tuladhané,
~~~

## Retain the identifier of the proof with zero inferences as printed · line 310

~~~tex
  $\delta_2'$ ngemot $0$ inferènsi.)
~~~

## Preserve the two sequents in the induction argument and the different indices in its diagram · line 312

~~~tex
  Miturut hipotesis induksi, ana \Log{G2i}-!!{proof}s $\pi_1$
  tumrap $\Gamma_1' \Sequent \Delta_D$ lan~$\pi_2$
  tumrap $!E, \Gamma_2' \Sequent \Delta_A$. Ing kéné
  $\Delta_D$ kosong yèn $!D \ident \lfalse$ lan awujud
  $\{!D\}$ yèn ora; $\Delta_A$ ditemtokaké kanthi cara
  kang padha saka~$!A$. Kita olèh !!{proof}~$\pi$
  kanthi ngetrapaké \LeftR{\lif}:
~~~

## Keep the stated one or two weakenings · line 330

~~~tex
  Yèn $!D \ident \lfalse$, kita nambah
  \RightR{\Weakening} mung ing premis kapisan supaya
  aturan implikasi kiwa bisa ditrapaké. Yèn $!A \ident \lfalse$,
  suksèden ing premis kapindho lan konklusi tetep kosong;
  ora perlu pelemahan tengen ing konklusi. Tuladhané,
~~~

## The extra contraction instruction is not in the original

~~~tex
  Tindakna kontraksi marang salinan antesèden tambahan kaya katerangan ing ndhuwur.

~~~

## Return to the conclusion of the original subformula corollary · line 359

~~~tex
!!{formula} pungkasan utawa saka asumsi-asumsi kang isih
kabuka ing sekèn pungkasan, kalebu instansi panggantos suku
saka matriks subformula kuantor kanthi parameter bébas kang wis ana
tetep ora owah, utawa falsitas minangka formula tambahan
yèn negasi dienggo minangka operator primitif.
~~~

## Translate the original inspection of formula occurrences and the last sentence about G2i · line 370

~~~tex
  saben !!{formula} nonfalsitas ing \Log{N2i}-!!{proof} dilacak
  minangka instansi subformula ing \Log{G2i}-!!{proof}. Falsitas kang
  diwakili suksèden kosong kalebu pangecualian kang kasebut. \Log{G2i}, kang ora nganggo
  aturan \Cut{}, nduwèni sipat sub-!!{formula} kanthi instansi matriks
  kuantor kang lumrah. Iki mbuktèkaké wates mawa katrangan kasebut.
~~~
