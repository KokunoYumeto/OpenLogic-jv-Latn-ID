# content/first-order-logic/natural-deduction/identity.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 7a7fb262a51f7195045f2cf4d36761217761f3457bd504daf5b8b27de7169dc3.

## Opening of the backward construction of the derivation · line 67

~~~tex
Pilih konstanta $a$, $b$, lan $c$ béda-béda lan absèn saka premis
ing ndhuwur lan saka $!A(x)$. Kita ngembangaké !!{derivation} iki saka kesimpulan.
~~~

## Placement of the bracket in the discharged sentence in the first tree using c · line 85

~~~tex
\AxiomC{$\Discharge{\lforall[y][(!A(y) \lif \eq[y][c])]}{2}$}
\noLine
~~~

## Placement of the bracket in the discharged sentence in the second tree using c · line 103

~~~tex
\AxiomC{$\Discharge{\lforall[y][(!A(y) \lif \eq[y][c])]}{2}$}
\RightLabel{\Elim{\lforall}}
~~~
