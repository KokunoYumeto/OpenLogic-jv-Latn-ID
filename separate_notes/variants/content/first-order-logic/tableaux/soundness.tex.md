# content/first-order-logic/tableaux/soundness.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 5377bd59f6b192211666d910de0f0e930937afabb47ccc759a483f4e4a03c433.

## Make the entire derivation system indefinite in Javanese, keeping the authors’ derivation token. No second modifier on the dependent noun · line 16

~~~tex
Sistem !!^a{derivation}, kayata tableau, iku \emph{sah} yen ora bisa
~~~

## Make the entire derivation system indefinite in Javanese, keeping the authors’ derivation token. No second modifier on the dependent noun · line 27

~~~tex
Iki sipat-sipat wigati saka sistem !!a{derivation}. Yen salah sijine
~~~

## Make the entire derivation system indefinite in Javanese, keeping the authors’ derivation token. No second modifier on the dependent noun · line 29

~~~tex
!!{derive} kakehan. Mula, netepake kasahihan sistem !!a{derivation}
~~~

## Preserve every derivable A, without adding theorem and without premises · line 21

~~~tex
\item saben teorema $!A$ kang derivabel tanpa premis iku \iftag{FOL}{valid}{tautologi};
~~~

## Keep structure in this paragraph in both modes. Keep both language branches in the following definition · line 35

~~~tex
pisan kita nemtokaké kapan formula mawa tandha dicukupi déning sawijining
\iftag{FOL}{struktur}{valuasi}. Banjur kita mbuktekaké yèn
!!{tableau} katutup ora nduwèni \iftag{FOL}{struktur}{valuasi} kang
nyukupi kabèh asumsi. Asil (1)--(3) banjur dadi korolari.
~~~

## The authors give the incompatible pair on every branch. Keep the two single-formula alternatives separate · line 70

~~~tex
Nanging !!{tableau} katutup cetha ora bisa dicukupi: ora ana
\iftag{FOL}{struktur}{valuasi} kang bisa nyukupi $\sFmla{\True}{!A}$
lan $\sFmla{\False}{!A}$ bebarengan.
\iftag{prvTrue}{Uga ora bisa nyukupi $\sFmla{\False}{\ltrue}$.}{}
\iftag{prvFalse}{Uga ora bisa nyukupi $\sFmla{\True}{\lfalse}$.}{}
Mula saben cabang katutup ora bisa dicukupi.
~~~

## Retain the signed formula here and leave Cut to its later case · line 87

~~~tex
Tetepna $\Gamma$ minangka himpunan !!{signed formula}s ing cabang kasebut.
Saben inferensi ditrapaké nganggo sakabèhing premis kang diwajibaké saka cabang iku.
Aturan \Cut{} bisa ditrapaké tanpa premis. Yen aturan kasebut ora mecah cabang, kita kudu
~~~

## Preserve B in the specified place at source line 128, leaving the adjacent instances in A unchanged · line 133

~~~tex
  marang $\sFmla{\True}{\lforall[x][!A(x)]} \in \Gamma$: Iki
~~~

## Preserve B in the specified place at source line 136, leaving the adjacent instances in A unchanged · line 141

~~~tex
  marang $\sFmla{\False}{\lforall[x][!A(x)]} \in \Gamma$: Iki
~~~

## Preserve B in the specified place at source line 140, leaving the adjacent instances in A unchanged · line 146

~~~tex
  $\Sat/{M}{\lforall[x][!A(x)]}$. Kita kudu nuduhake yen $\Gamma \cup
~~~

## Preserve B in the specified place at source line 144, leaving the adjacent instances in A unchanged · line 151

~~~tex
  $\Sat/{M}{\lforall[x][!A(x)]}$ yen lan mung yen kanggo sawijining
~~~

## Preserve B in the specified place at source line 145, leaving the adjacent instances in A unchanged · line 152

~~~tex
  $s$, $\Sat/{M}{!A(x)}[s]$. Saiki tetepna $\Struct{M'}$ minangka
~~~
