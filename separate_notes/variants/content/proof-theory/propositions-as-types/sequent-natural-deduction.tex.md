# content/proof-theory/propositions-as-types/sequent-natural-deduction.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 85fa4a131c960d8295d2bc3f8087f48f5a79077ebe9b16d599450b1c30e15b21.

## Gamma denotes the open assumptions themselves · line 14

~~~tex
kanthi $\Gamma$ minangka konteks sing ngemot asumsi !!{undischarged}, lan $!A$ minangka
~~~

## Repeat the original description of assumptions · line 113

~~~tex
sing !!{derive}, nanging uga konteks asumsi !!{undischarged} kanggo
!!{derive} kasebut.
~~~

## Keep the repeated A in the first description, distinct from the restatement · line 20

~~~tex
Gatekna yen kita nduweni $\Gamma \Sequent !A \land !B$, tegese ana
~~~

## Keep the repeated A in the first description, distinct from the restatement · line 22

~~~tex
$!A \land !B$ minangka !!{formula} pungkasan. Kanthi ngetrapake
~~~

## Preserve the proof tree, premise order, arrows and parentheses as in the actual source · line 116

~~~tex
\begin{prooftree}
  \Axiom$!B \fCenter !B$
  \Axiom$!B \fCenter !B$
  \Axiom$!A \fCenter !A$
  \UnaryInf $!A \fCenter !A \lor (!A \lif \lfalse)$
  \BinaryInf$!A, !B \fCenter \lfalse$
  \UnaryInf$!B \fCenter !A \lif \lfalse$
  \UnaryInf$!B \fCenter !A \lor (!A \lif \lfalse)$
  \BinaryInf$!B \fCenter \lfalse$
  \UnaryInf$\fCenter !B \lif \lfalse$
\end{prooftree}
~~~
