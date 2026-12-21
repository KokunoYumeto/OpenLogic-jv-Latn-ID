# content/proof-theory/cut-elimination/ce-largest.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 ee6203bd2cc5a869153a32815240dbc9b8140c8ef901eec52d3539e2fc01f6ab.

## Translate equality of counts and ranks rather than the proposed bound · line 33

~~~tex
(b)~kanggo saben pangkat, cacah inferènsi \CutCS{} ing
~$\pi'$ (lan ing~$\pi''$) ora luwih akèh tinimbang ing~$\pi$.
~~~

## Keep the original rule name twice · line 49

~~~tex
premis-premis inferènsi pungkasan~$S$; banjur aturan
$S$ kang padha ditrapaké marang asilé.
~~~

## No added uniformity qualification · line 141

~~~tex
kanthi induksi tumrap $\pheight{\pi_2}$, kanthi seragam tumrap
kabèh bukti premis kapisan lan konteks kaya mangkono.
~~~

## Retain the two original axiom cases and unprimed Delta without an inserted case on falsity · line 145

~~~tex
formula utama, ana $\lfalse$ ing~$\Gamma$ utawa ana $!C$ atomik kang dadi !!a{element} ing~$\Gamma$
lan $\Delta$, mula $\Gamma \Sequent \Delta$ dhéwé
iku aksioma. Yèn $!A \ident \lfalse$ dadi formula utama, aksioma iku
minangka instansiasi \LeftR{\lfalse}; busaken kemunculan $\lfalse$
ing sukseden-sukseden~$\pi_1$ kang nurunaké $\lfalse$ ing sekuen
pungkasan. Iki ngasilaké bukti tanpa cut kanggo $\Gamma \Sequent \Delta$,
amarga $\lfalse$ ora tau dadi formula utama ing sisih tengen.
Yèn $!A$ dadi formula utama ing kasus liyané, banjur
$\Delta = \Delta', !A$. Ing kahanan iki, $\pi_1$ pungkasané
~~~

## Apply the cited result to the two specified proofs · line 163

~~~tex
marang~$\pi_1$ lan subbukti langsung saka $\pi_2$
kang mungkasi premis mau, kita ngolèhaké !!{proof}s
~~~

## Keep the stated contexts before inversion · line 266

~~~tex
  $\lforall[x][!B(x)], \Gamma \Sequent \Delta$. Pilih $c$ kang
  seger tumrap $\pi_1$ lan~$\pi_2$. Miturut
~~~

## Move additional freshness, closedness, renaming and preservation claims out of this place · line 269

~~~tex
  $\Gamma \Sequent \Delta, !B(c)$. Sadurungé nganggo salinan~$\pi_1'$ kanthi terma instans~$t$,
  ganti jeneng eigenvariabelé supaya ora ana ing~$t$ utawa konteks
  kang ditambahaké déning pelemahan. Terma~$t$ katutup.
  Substitusi seragam lan pelemahan njaga inferènsi \CutCS{} lan
  ora nambah jeroné formula cut. Mula argumentasi substitusi lan
  pelemahan uga lumaku kanggo bukti-bukti mawa cut pangkat luwih
  cilik iki.
~~~

## Restore the authors’ claim about origins in axioms and inactivity · line 297

~~~tex
  Yèn asilé tetep !!{proof} kang bener, bukti iki pungkasané
  ana ing~$\Gamma \Sequent \Delta$ lan bisa ngganti $\pi$.
  Mangkono siji cut pangkat maksimal wis kabusak.
~~~

## Remove added instructions on the other premise and renaming · line 326

~~~tex
  tengen saben sekèn ing sangisoré. Ing saben aturan rong premis,
  lemahna uga bukti premis pasangané nganggo konteks kang padha supaya
  konteks bebarengan tetep cocog; dhisik ganti jeneng eigenvariabel
  supaya ora ana ing konteks tambahan. Balènana nganti kabèh
~~~

## State the use of contraction as given · line 335

~~~tex
  Trapna admisibilitas kontraksi (buktiné uga lumaku kanggo !!{proof}s ing
  $\Log{G3c} + \CutCS$, tanpa nambah cut kang pangkaté luwih dhuwur) supaya dadi !!a{proof} kanggo
~~~

## Restore the statement that existing cuts remain · line 340

~~~tex
  kabèh luwih cilik. Saben salinan kang isih ana saka cut ing $\pi_1$ utawa
  $\pi_2$ uga pangkaté luwih cilik.
~~~

## Keep the extra existential case outside the authors’ enumeration · line 342

~~~tex
  \item $!A \ident \lexists[x][!B(x)]$. Dual saka kasus sadurungé:
  trapna \olref{lem:inv-G3c-cut} marang~$\pi_2$, tandhanana kemunculan
  $\lexists[x][!B(x)]$ ing~$\pi_1$ kang nurunaké formula cut,
  lan gantenana inferensi \RightR{\lexists} kang premisé ngemot $!B(t)$
  kang ditandhani nganggo cut tumrap~$!B(t)$, kang pangkaté luwih cilik.

~~~
