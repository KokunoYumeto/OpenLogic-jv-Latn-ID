# content/proof-theory/normalization/introduction.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 356aefd5d2120c3b538dc86f7303c99c6a65346371af34908bb3b03900189de6.

## Repeat the identifier for the proof of the conditional as printed · line 16

~~~tex
kanggo~$!A$. !!{proof} sampeyan kanggo~$!A \lif !B$
~~~

## Restore the authors’ comparison of the subformula properties without the alternative qualifications · line 57

~~~tex
Ing deduksi alami intuisionistik, sipat sub-!!{formula}, yaiku yèn
sampeyan tansah bisa !!{prove} sawijining asil nganggo mung
sub-!!{formula}s saka asumsi kang isih kabuka utawa saka asilé,
kalebu instansi panggantos suku kanggo subformula kuantor lan
falsitas minangka formula tambahan kanggo negasi primitif, ing
!!{proof} sampeyan, ndhèrèk saka normalisasi, kaya déné sipat iku
ndhèrèk saka penghilangan cut kanggo kalkulus sekèn. Versi klasik
mbutuhaké katrangan watesan kang cocog kanggo asumsi négasi kang
dienggo déning reductio klasik.
~~~

## Keep the two delta two labels in the original diagram · line 21

~~~tex
\[
\AxiomC{$\Discharge{!A}{x}$}
\RightLabel{$\delta_2$}
\DeduceC{$!B$}
\DischargeRule{\Intro{\lif}}{x}
\UnaryInfC{$!A \lif !B$}
\AxiomC{}
\RightLabel{$\delta_1$}
\DeduceC{$!A$}
\RightLabel{\Elim{\lif}}
\BinaryInfC{$!B$}
\DisplayProof
\]
~~~
