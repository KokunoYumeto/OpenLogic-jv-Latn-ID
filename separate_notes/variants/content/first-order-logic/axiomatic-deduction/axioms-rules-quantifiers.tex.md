# content/first-order-logic/axiomatic-deduction/axioms-rules-quantifiers.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 e2723cd02cc507546ef4142b1dd561c8bdf7629ad02b495d20ed51c470d62536.

## The axioms end with a closed term condition, without the extra account of substitution. · line 19

~~~tex
Kanggo saben term katutup~$t$, $!B(t)$ tegesé asil ngganti saben kedadéan bébas saka $x$
ing matriks $!B$ nganggo $t$.
~~~

## Keep the added substitution convention separate from the rules. · line 24

~~~tex
Pilih konstanta $a$ kang absèn saka $\Gamma$, $!B$, lan matriks $!A(x)$.
Ing kéné $!A(a)$ yaiku asil substitusi $a$ kanggo kedadéan bébas $x$
ing matriks iku.

~~~

## Repeat the condition in each quantifier rule exactly where given. The source lists Gamma and B. · line 28

~~~tex
\item Yèn $!B \lif !A(a)$ ana ing larik sadurungé ing !!{derivation}
  saka $\Gamma$, mula $!B \lif \lforall[x][!A(x)]$ dadi langkah
~~~

## Repeat the condition in each quantifier rule exactly where given. The source lists Gamma and B. · line 31

~~~tex
\item Yèn $!A(a) \lif !B$ ana ing larik sadurungé ing !!{derivation}
  saka $\Gamma$, mula $\lexists[x][!A(x)] \lif !B$ dadi langkah
~~~

## The additional conventions on finite sets of premises go separately. · line 39

~~~tex
Ing kéné $\Gamma$ iku himpunan premis winates kang dipilih minangka saksi derivabilitas.

~~~
