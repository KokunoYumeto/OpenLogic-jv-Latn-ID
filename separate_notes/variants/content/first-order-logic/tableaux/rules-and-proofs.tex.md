# content/first-order-logic/tableaux/rules-and-proofs.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 1c3018bd12713cc0284623e8074574cfd9136a2f0eb3ced277d6412a759e9e1d.

## Use the structure token in both readings exactly as in the original. · line 16

~~~tex
ndadekake !!a{sentence} bener utawa salah ing \iftag{FOL}{!!a{structure}}{!!a{valuation}}. Unsur
~~~

## Use the structure token in both readings exactly as in the original. · line 32

~~~tex
salah'' (ing sawijining \iftag{FOL}{!!{structure}}{!!{valuation}}).
~~~

## Use the structure token in both readings exactly as in the original. · line 65

~~~tex
kudu bener ing saben \iftag{FOL}{!!{structure}}{!!{valuation}}.
~~~

## Preserve signed in the description of the tree. · line 19

~~~tex
utawa~$\False$. !!{formula}s iki disusun dadi wit (kang tuwuh
~~~

## Restore the statement about a signed formula above the current one and the two rules per possible main operator. Keep the extra cases separately. · line 35

~~~tex
(asumsi-asumsi kasebut didhaptar ing pucuk wit), utawa ditambahaké miturut aturan inferensi kang nggunakake
!!{signed formula}s kang dibutuhake ing cabangé (ora ana kanggo
\Cut{}\iftag{FOL}{ utawa refleksivitas identitas, lan loro kanggo
substitusi identitas}{}).
Aturan logis ditrapaké marang !!a{signed formula} ing cabang kang
padha. Kanggo saben !!{main operator} kang dicakup, ana pasangan
aturan kanggo !!{formula} mau, siji kanggo tandha~$\True$ lan
~~~

## Keep the two opposite signs as the closure criterion. No extra cases for truth constants. · line 49

~~~tex
$\sFmla{\False}{!A}$ bebarengan\iftag{prvTrue}{, utawa ngemot
$\sFmla{\False}{\ltrue}$}{}\iftag{prvFalse}{, utawa ngemot
$\sFmla{\True}{\lfalse}$}{}. !!{tableau} katutup yen saben
~~~

## Use root in the definition of a closed tableau for A. · line 63

~~~tex
kang asumsi wiwitané mung $\sFmla{\False}{!A}$. Yen ana !!{tableau} katutup kaya
~~~
