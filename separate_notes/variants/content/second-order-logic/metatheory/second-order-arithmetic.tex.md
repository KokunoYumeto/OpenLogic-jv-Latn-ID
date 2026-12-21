# content/second-order-logic/metatheory/second-order-arithmetic.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 3faf51d8c7c1ea52e19cbdc4b9b48703c0004eec078e9adac13c7158588a8248.

## Preserve x in the original recursion for addition · English line 120 · line 136

~~~tex
\[
!A_+(x,y,z) \ident \lexists[u][(u(\Obj 0)=x \land \lforall[w][u(w')=u
 (w)'] \land u(y)=z)]
\]
~~~

## Translate the schema description without added conventions · line 29

~~~tex
siji kanggo saben !!{formula}~$!A(x)$, kanthi penutupan universal tumrap parameter bebas liyane yen ana. Ing bab iki semantik tataran kapindho baku: kuantor predikat ngliputi kabeh himpunan bagean domain. Skema iki diarani
~~~

## Retain the original biconditional instead of proving a different implication · line 121

~~~tex
Cetha yen $!B(\num n, Y)$ dicukupi dening sawijining
himpunan $Y \subseteq \Nat$, mula
$\Setabs{m}{n \le m} \subseteq Y$. Kosok baline ora kudu
bener, amarga himpunan kang ngemot buntut iki durung mesthi
tutup tumrap panerus ing unsur liyane. Nanging buntut iku
dhewe ngemot titik wiwitane lan tutup tumrap panerus. Ngemot kabeh unsur wiwit n mung akibat saka klausa B, dudu syarat kang ekuivalen; himpunan buntut iku dadi saksi kanggo arah kosok baline ing definisi universal. Mula
~~~
