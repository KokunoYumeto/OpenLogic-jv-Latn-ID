# content/proof-theory/normalization/reductions.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 d9af7e3f05641332585eb96e88b9aede2d4ff2c416ef2a2de6faf8797be701d5.

## Keep only the introduction and elimination pair here. The authors consider the other case later · line 15

~~~tex
konklusi inferènsi !!{introduction} utawa~\FalseInt, lan premis utama
inferènsi !!{elimination}. Dhisik kita ngrembug kasus introduksi. Ing bukti normalisasi, cut kaya iki
~~~

## Translate the stated substitution and the account of the labels and discharges. Preserve the stronger original assertion about open assumptions · line 53

~~~tex
asil saka~$\delta_2$ kanthi ngganti saben asumsi kabuka~$!B^x$ kang
dibusak déning introduksi kang ditampilaké nganggo !!{proof}~$\delta_3$
kabèh. Dhisik gantenana jeneng label asumsi kang dibusak ing bukti kang
nampa sisipan supaya ora nangkep label kabuka saka~$\delta_3$, lan
gantenana jeneng variabel eigené supaya ora ana ing asumsi kabuka iku.
Label kaiket internal lan variabel eigen ing salinan kang disisipaké
diwènèhi jeneng seger kanthi mandhiri, kanthi njaga label asumsi
kabukané. !!{proof} anyar nduwèni konklusi kang padha karo~$\delta_1$
lan mung asumsi kabuka kang wis ana ing~$\delta_1$. Himpunan asumsi
kabukané bisa luwih cilik: yèn introduksi kang ditampilaké ora mbusak
asumsi, ora ana salinan~$\delta_3$ kang disisipaké. Kanthi jeneng seger
kasebut, inferènsi pambusakan kang kari nutup persis asumsi kang
karepaké. Mliginé, asumsi saka bukti kang disisipaké ora dibusak tanpa disengaja mung amarga sawijining label dienggo manèh.
~~~

## Keep all three identifiers and the original conclusion about length and rank · line 67

~~~tex
Salinan cut kang kari, kang kabèh ana ing $\delta_2$ utawa $\delta_3$
lan ora kena wates panyambungan, nduwèni pangkat lan dawa kang padha
karo asliné. Cut kang kabèh ana ing sanjabané~$\delta_1$ ora owah.
Nanging, salinan bisa diduplikasi utawa dibuwang, lan segmen kang kena
wates panyambungan bisa owah. Mula pambusakan cut maksimal kang dipilih
mènèhi panyudaning ukuran kang dibutuhaké mung sawisé pamriksan
duplikasi lan wates ing ngisor iki.
~~~

## Restore rightmost maximal cuts and the stated reason involving delta three · line 81

~~~tex
  dicegah. Enggonen urutan pamilihan kang padha karo permutasi: ing antarané cut
  maksimal, pilihen kang kedadéan kapisané paling awal ing urutan anak
  sadurungé induk, kanthi mbukak sub-!!{proof} premis minor sadurungé
  sub-!!{proof} premis mayor ing saben eliminasi. Ing tuladha implikasi
  iki, kabèh~$\delta_3$ dibukak sadurungé konklusi introduksi kang
  dipilih. Umumé, saben sub-!!{proof} kang disalin déning reduksi ana
  ing sadhuwuré konklusi introduksi iku utawa ing premis minor kang
  dibukak luwih dhisik. Mula ora ana cut maksimal kang wiwit ing
  sub-!!{proof} kang disalin, sanajan pungkasané ana ing sanjabané.
  Iki nyegah duplikasi cut maksimal kanthi seragam kanggo kabèh
  wujud aturan; cut anyar ing wates kang dirembug sabanjuré nduwèni
  pangkat luwih cilik.
~~~

## Keep the three listed possibilities · line 95

~~~tex
  iku \Elim{\lor}, \Elim{\lexists}, \FalseInt, utawa inferènsi
~~~

## Keep the original introduction case for a new length-one cut · line 99

~~~tex
  !!a{introduction} utawa \FalseInt lan premis utama inferènsi
~~~

## Keep the extra quantifier-renaming instructions outside this section · line 119

~~~tex
Sadurungé substitusi kuantor kang ditampilaké, gantenana jeneng kabèh
variabel eigen internal supaya ora ana ing suku saksi katutup~$t$.
Trapna konvènsi panyambungan tanpa panangkepan ing ndhuwur marang
bukti asilé lan saben salinan kang disisipaké.


~~~

## Retain both x labels and the original elimination rule in the later example · line 304

~~~tex
\[
\bottomAlignProof
\AxiomC{}
\RightLabel{$\delta_2$}
\DeduceC{$\lfalse$}
\RightLabel{\FalseInt}
\UnaryInfC{$!B \lor !C$}
\AxiomC{$\Discharge{!B}{x}$}
\RightLabel{$\delta_3$}
\DeduceC{$!D$}
\AxiomC{$\Discharge{!C}{y}$}
\RightLabel{$\delta_4$}
\DeduceC{$!D$}
\DischargeRule{\Elim{\lor}}{x\,y}
\TrinaryInfC{$!D$}
\DisplayProof
\quad\text{dadi}\quad
\bottomAlignProof
\AxiomC{}
\RightLabel{$\delta_2$}
\DeduceC{$\lfalse$}
\RightLabel{\FalseInt}
\UnaryInfC{$!D$}
\DisplayProof
\]
~~~
