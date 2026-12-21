# content/proof-theory/sequent-calculus/rules-G3i.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 f9ce87112192892df9c0b3e26007cc6daef0819bc8607130c54ab18995d0a57c.

## Use the printed contexts on each disjunction-right premise and conclusion · line 42

~~~tex
\Axiom$\Gamma \fCenter !A$
\RightLabel{\RightR{\lor}}
\UnaryInf$ \Gamma \fCenter !A \lor !B$
\DisplayProof
\\[3ex]
\Axiom$\Gamma \fCenter !B$
\RightLabel{\RightR{\lor}}
\UnaryInf$ \Gamma \fCenter !A \lor !B$
\DisplayProof
~~~

## Preserve G1m and G1i as printed in the G3i caption · line 90

~~~tex
\Log{G3m} nganggo fragmen \Log{G3i} kanthi suksedèn ora kosong,
kanthi mbusak aturan negasi primitif lan aksioma
$\lfalse, \Gamma \Sequent \Delta$.
Ing versi minimal, $\lnot !A$ iku cekakan kanggo $!A \lif \lfalse$.
Gunakna aturan implikasi kanggo negasi ing versi iki.}
~~~
