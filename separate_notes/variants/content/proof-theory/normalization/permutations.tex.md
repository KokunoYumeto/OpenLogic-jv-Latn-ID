# content/proof-theory/normalization/permutations.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 345b9739b8bda4df8266b80bcb18328bbef89cfe86208c2a9509dfb9db252141.

## Keep the disjunction in the sentence and conjunction in the proof · line 23

~~~tex
\Elim{\land}, $!A \ident !B \land !C$, lan ana
~~~

## End with the change in length in the source · line 70

~~~tex
tegesé, saben segmen kang cocog dadi luwih cekak~$1$. Segmen kang
dadi asumsi tunggal bisa ora dadi cut manèh.
~~~

## Restore the conclusion on the lengths of the two proofs · line 78

~~~tex
anyar ora mundhak. Yèn cut kang dipermutasi maksimal, pangkat cut
suda, utawa tetep padha déné dawa cut suda.
~~~

## Restore both questions and the given estimate without the maximality and equal-rank additions · line 82

~~~tex
Sawisé konversi permutasi, paling ora siji segmen dadi luwih cekak~$1$
lan bisa ora dadi cut manèh. Anggepen \Elim{\land} dipermutasi ngliwati
\Elim{\lor} ing cut maksimal, lan pangkat cut tetep padha. Paling ora
rong segmen maksimal dadi luwih cekak utawa ilang, mula dawa cut suda
paling ora~$2$. Apa dawané bisa suda luwih saka~$2$ ing kahanan iki?
Apa permutasi kaya mangkono malah bisa nyuda \emph{pangkat} cut?
~~~

## Match the second operator and the reference to the latter case · line 321

~~~tex
\Elim{\lexists}. Terangna kena apa syarat variabel eigen ora
dilanggar ing kasus iki.
~~~

## Retain the short introduction to the second diagram · line 346

~~~tex
Sadurungé pamindhahan, gantenana jeneng label asumsi kang dibusak supaya
béda saka kabèh label kabuka kang bakal dipindhah menyang lingkupé.
Gantenana iki dadi
~~~

## Return directly to the concern about c in D · line 373

~~~tex
Ing kéné $\delta_5^{(1)}$ lan $\delta_5^{(2)}$ iku salinan kang saben-saben
diwènèhi jeneng seger kanthi mandhiri: gantenana $c$ nganggo konstanta
seger kang béda $c_1,c_2$, lan gantenana jeneng kabèh label internal kang
dibusak sarta variabel eigen kanthi konsisten, kanthi njaga label
asumsi kabuka. Kita bisa kuwatir yèn variabel eigen~$c$ ana, umpamané, ing~$!D$.
~~~

## Translate the authors’ topmost maximal cut criterion and its stated consequence instead of prescribing a traversal algorithm · line 390

~~~tex
!!{proof} anyar nduwèni rong salinan~$\delta_5$. Yèn cut maksimal
wiwit ing sub-!!{proof} iku, sanajan pungkasané ana ing sangisoré,
duplikasi bisa ngalangi panyudaning dawa cut. Mula kita milih cut
miturut kedadéan kapisané, ora mung titik pungkasané. Urutna kedadéan
formula kanthi urutan anak sadurungé induk ing wit bukti kaya mangkéné:
bukaken saben sub-!!{proof} langsung sadurungé konklusiné; ing inferènsi
!!{elimination}, bukaken kabèh sub-!!{proof} premis minor sadurungé
sub-!!{proof} premis mayor; enggonen urutan tetep kanggo premis liyane.
Ing antarané cut maksimal, pilihen kang kedadéan kapisané paling awal
ing urutan iki. Saben sub-!!{proof} sisih kang disalin ing permutasi
dibukak sadurungé kedadéan kapisan kang dipilih. Mula ora ngemot
kedadéan kapisan cut maksimal, kalebu cut kang terus ing sanjabané
sub-!!{proof} iku. Segmen kang dipilih dadi luwih cekak utawa ilang.
Segmen anyar ing konklusi eliminasi kang dipindhah nduwèni pangkat
luwih cilik (komponèn utawa instansi matriks formula kang dieliminasi),
utawa, kanggo \Elim{\lor} lan \Elim{\lexists}, wiwit ing
sub-!!{proof} minor kang disalin, mula ora bisa nduwèni pangkat maksimal.
Dadi pangkat cut suda, utawa tetep padha déné dawa cut suda. Urutan
pamilihan kang padha bakal dienggo kanggo konversi reduksi.
~~~

## Use the same variable c, discharge label z and proof delta five in both copies as printed · line 349

~~~tex
\[
\AxiomC{}
\RightLabel{$\delta_2$}
\DeduceC{$!D \lor !E$}
\AxiomC{$\Discharge{!D}{x}$}
\RightLabel{$\delta_3$}
\DeduceC{$\lexists[x][!B(x)]$}
\AxiomC{$\Discharge{!B(c_1)}{z_1}$}
\RightLabel{$\delta_5^{(1)}$}
\DeduceC{$!C$}
\DischargeRule{\Elim{\lexists}}{z_1}
\BinaryInfC{$!C$}
\AxiomC{$\Discharge{!E}{y}$}
\RightLabel{$\delta_4$}
\DeduceC{$\lexists[x][!B(x)]$}
\AxiomC{$\Discharge{!B(c_2)}{z_2}$}
\RightLabel{$\delta_5^{(2)}$}
\DeduceC{$!C$}
\DischargeRule{\Elim{\lexists}}{z_2}
\BinaryInfC{$!C$}
\DischargeRule{\Elim{\lor}}{x\,y}
\TrinaryInfC{$!C$}
\DisplayProof
\]
~~~
