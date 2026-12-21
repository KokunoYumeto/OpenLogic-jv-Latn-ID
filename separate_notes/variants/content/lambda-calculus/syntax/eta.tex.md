# content/lambda-calculus/syntax/eta.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 41ab740ce6294eafabd585cde7eb13f7212ab4f07c3cfcfca4c46d7580a0559d.

## Preserve the printed application · line 19

~~~tex
$(\lambd[x][(fx)])N$ lan $fN$
~~~

## Follow the original notation in the contraction rule · line 31

~~~tex
    \lambd[x][M x] \eredone M \text{ yen } x \notin \FV{M}
~~~

## Retain the authors’ conversion rule without extra conditions · line 53

~~~tex
  \lambd[x][M x] \equal M \text{ yen } x \notin \FV{M}
~~~

## Use the printed notation in the extensionality rule · line 69

~~~tex
  kanthi syarat $x \notin \FV{MN}$.
~~~

## Use the original final sentence of the example · line 23

~~~tex
ngandharake gagasan iki. Ing conto iki f lan x iku jeneng variabel beda.
~~~

## Keep the explanation of extensionality without an added qualification · line 78

~~~tex
marang argumen kang padha, ing kene variabel seger sembarang kang ora bebas ing rong suku kasebut, dudu siji nilai tartamtu.
~~~

## Use the authors’ notation for the rule · line 92

~~~tex
  aturan $\ext$ ora nambah apa-apa
~~~

## Keep the printed equivalence subscript · line 108

~~~tex
  ing $\equal[\ext]$.
~~~

## Preserve the printed notation in the closing argument · line 110

~~~tex
  $M$ kanthi $x \notin \FV{M}$,
~~~

## End the proof at the authors’ appeal to extensionality · line 115

~~~tex
  miturut aturan \ext{}. Generator eta mbutuhake variabel ora bebas ing suku fungsi, lan M makili suku sembarang. Inklusi iki dibuktèkaké kanthi induksi tumrap derivasi lan aturan kompatibilitas.
~~~
