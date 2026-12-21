# content/intuitionistic-logic/soundness-completeness/decidability.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 d743bef4405f8fd61d464884a50b40adbb60ef663a229f56bb2316aa5982f922.

## Keep the authors’ introduction of the next proposition. · line 14

~~~tex
$\Gamma \Entails/ !A$. Teorema iki nuduhake yen kanggo mbuktekake
~~~

## P is the set of propositional variables in A. · line 23

~~~tex
  Upamane $\mModel{M}=\tuple{W, R, V}$ nyukupi $\mSat/{M}{!A}$ lan $S$
  iku himpunan kabeh !!{subformula}s saka~$!A$. Tetepa
~~~

## Translate the original construction using P and the relation of inclusion. · line 26

~~~tex
  kang $[w] = \Setabs{!B \in S}{\mSat{M}{!B}[w]}$, $R'$ iku relasi
  inklusi kang ngidini himpunan padha, lan $V'(p)=\Setabs{[w]}{p \in [w]}$.
~~~

## The proof is by induction on A. · line 31

~~~tex
  Kanthi induksi tumrap formula ing himpunan subformula iku,
  kita bisa nuduhake yen
~~~

## Use the formula in the original display. · line 34

~~~tex
    \mSat{M}{!B}[w] \text{ yen lan mung yen } \mSat{M'}{!B}[{[w]}]
~~~

## The claim concerns formulas using only variables in P. · line 36

~~~tex
  kanggo kabeh !!{formula}s $!B \in S$.
~~~

## Restore the original exercise, including both world arguments in the models. · line 42

~~~tex
yen $\mSat{M}{!B}[w]$ yen lan mung yen $\mSat{M'}{!B}[{[w]}]$
kanggo kabeh !!{formula}s~$!B \in S$.
~~~
