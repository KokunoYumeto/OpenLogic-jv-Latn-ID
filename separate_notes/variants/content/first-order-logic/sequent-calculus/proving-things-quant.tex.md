# content/first-order-logic/sequent-calculus/proving-things-quant.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 29a0fd96f42edc271a488e230edc211a7e2c1c5692a3b7bd60c467bfce5bbdd3.

## The choice of a common term and the stated consequence of different terms · line 23

~~~tex
kasus iki, wujude kudu kaya $!A(a) \Sequent !A(a)$. Pilih konstanta $a$ kang ora muncul ing sekuen-pungkasan.
Konstanta iku dadi eigenvariabel kanggo aturan $\lexists$ lan terma
katutup kanggo aturan $\lforall$. Kanthi milih terma kang padha, kita
entuk sekuen wiwitan mau. Kanthi rong terma béda, kita bisa entuk
$!A(a) \Sequent !A(b)$, kang ora mesthi sah.
~~~

## Steps as printed in the intermediate proof tree · line 46

~~~tex
\begin{prooftree}
\AxiomC{}
\UnaryInf$\lforall[x][!A(x)] \fCenter !A(a)$
\RightLabel{\LeftR{\lnot}}
\UnaryInf$\lnot !A(a), \lforall[x][!A(x)] \fCenter $
\RightLabel{\LeftR{\Exchange}}
\UnaryInf$\lforall[x][!A(x)], \lnot !A(a) \fCenter $
\RightLabel{\RightR{\lnot}}
\UnaryInf$ \lnot !A(a) \fCenter \lnot \lforall[x][!A(x)]$
\RightLabel{\LeftR{\lexists}}
\UnaryInf$ \lexists[x][\lnot !A(x)] \fCenter \lnot \lforall[x][!A(x)]$
\end{prooftree}
~~~

## Name and role of the next rule · line 58

~~~tex
Saiki kita ngetrapaké aturan
\LeftR{\lforall}. Amarga aturan iki ora kaiket watesan eigenvariabel,
~~~

## Notation of the rule in the concluding paragraph · line 79

~~~tex
\LeftR{\lexists}, lan eigenvariabel~$a$ ora muncul ing sekuen ngisore
~~~

## Authors’ requirement in the last exercise · line 105

~~~tex
Nalika nggoleki bukti kanggo sekuen-sekuen iki, coba gunakna
$\RightR{\Contraction}$ kanggo njaga salinan formula ing sukseden.
~~~

## Symbol used in the description of the left rule · line 35

~~~tex
Kita bisa ngetrapake aturan \LeftR{\lexists} utawa aturan
~~~

## Symbol used in the description of the left rule · line 36

~~~tex
\RightR{\lnot}. Amarga aturan \LeftR{\lexists} kaiket syarat
~~~
