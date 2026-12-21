# content/first-order-logic/natural-deduction/proving-things-quant.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 e39c495c7c1f7cbb6ee686e0b8eb2fa6c7e94fcb74662d5d6c01537f15fe6338.

## Eigenvariable condition and parenthetical sentence in the first example · line 38

~~~tex
syarat eigenvariabel. Konstanta $a$ kudu anyar tumrap premis utama,
yaiku $\lexists[x][\lnot !A(x)]$, kesimpulan $\lnot \lforall[x][!A(x)]$,
lan kabeh asumsi kang tetep mbukak. Sanadyan matriks $!A(x)$ ngemot
!!{constant}s, kita bisa milih konstanta kang ora muncul ing kono.
~~~

## Choice for universal elimination · line 71

~~~tex
universal nganggo sembarang terma katutup, luwih trep yen kita
~~~

## Added selection of a constant before the tree · line 116

~~~tex
Pilih $a$ béda saka $b$ lan absèn saka asumsi loro lan kesimpulan.

~~~

## First assumption in the tree that uses conjunction elimination · line 126

~~~tex
bisa migunani yen \Elim{\land} ditrapake kanggo misahake~$!B(a)$.
\begin{prooftree}
\AxiomC{$\lexists[x][(!A(x) \land !B(x))]$}
~~~

## Explanation of the last use of existential elimination · line 91

~~~tex
\Elim{\lexists}, lan eigenvariabel~$a$ ora ana ing premis eksistensial,
kesimpulan utawa kabèh asumsi kang isih mbukak sawisé inferensi iki,
~~~

## Keep the parenthetical requirement on all the exercises without qualifying it as schematic · line 252

~~~tex
Minangka skema, telung pratelan iki mbutuhaké aturan klasik~$\FalseCl$.
~~~
