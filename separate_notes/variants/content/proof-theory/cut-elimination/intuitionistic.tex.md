# content/proof-theory/cut-elimination/intuitionistic.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 f213c04fd275a460444552e81caf333d7a695e4ba425039e4debcce6cb77d167.

## Keep the extra derivation of the persistent implication rule outside this fragment · line 1

~~~tex
Ing kéné aturan \LeftR{\lif} kang njaga formula utama dienggo minangka
aturan turunan saka~\Log{G3c}: lemahna premis kapindho nganggo
$!B \lif !C$, trapna aturan \LeftR{\lif} lumrah, banjur kontraksèkna
rong salinan $!B \lif !C$ ing konklusi.


~~~

## Restore the displayed contexts including copy counts and B on the left of the conclusion · line 64

~~~tex
\[
\AxiomC{}
\RightLabel{$\pi_1''$}
\Deduce$\Gamma, \Pi \fCenter \Delta, \Lambda, !B$
\AxiomC{}
\RightLabel{$\pi_2'''$}
\Deduce$!B, \Gamma, \Pi \fCenter \Delta, \Lambda$
\RightLabel{\Cut}
\BinaryInf$\Gamma, \Gamma, \Pi, \Pi \fCenter \Delta, \Delta, \Lambda, \Lambda$
\DisplayProof
\]
~~~

## Retain the two copies of each context printed in this sentence · line 61

~~~tex
$!B, \Gamma, \Pi \fCenter \Delta, \Lambda$.
~~~

## Use the exact original count in the last prose sequent · line 76

~~~tex
!!a{proof} kanggo $\Gamma, \Gamma, \Pi, \Pi \fCenter
\Delta, \Delta, \Lambda, \Lambda$. Kita ngolèhaké
~~~
