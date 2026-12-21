# content/proof-theory/natural-deduction/rules-proofs.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 57b7c81fd35d06db0a851fb14a043be5d071e45eea49b8a68cf07b504e2a0f03.

## Restore the x label in the first introduction, with the original explanation kept separately in the prose · line 64

~~~tex
\[
\AxiomC{$\Discharge{!A}{y}$}
\RightLabel{\Intro{\lif}}
\UnaryInfC{$!B \lif !A$}
\DischargeRule{\Intro{\lif}}{y}
\UnaryInfC{$!A \lif (!B \lif !A)$}
\DisplayProof
\]
~~~

## Use all three original trees, including A sub 2 above the third rule on the right · line 150

~~~tex
  \[
  \AxiomC{}
  \RightLabel{$\delta_1$}
  \DeduceC{$!A_1$}
  \RightLabel{$R$}
  \UnaryInfC{$!A$}
  \DisplayProof
\qquad
  \AxiomC{}
  \RightLabel{$\delta_1$}
  \DeduceC{$!A_1$}
  \AxiomC{}
  \RightLabel{$\delta_2$}
  \DeduceC{$!A_2$}
  \RightLabel{$R$}
  \BinaryInfC{$!A$}
  \DisplayProof
\qquad
  \AxiomC{}
  \RightLabel{$\delta_1$}
  \DeduceC{$!A_1$}
  \AxiomC{}
  \RightLabel{$\delta_2$}
  \DeduceC{$!A_2$}
  \AxiomC{}
  \RightLabel{$\delta_3$}
  \DeduceC{$!A_3$}
  \RightLabel{$R$}
  \TrinaryInfC{$!A$}
  \DisplayProof
  \]
~~~

## The introductory paragraph has sequents and axioms before the inductive definition using formulas · line 129

~~~tex
kedadéan !!{formula} kang kawangun sacara induktif saka asumsi nganggo
~~~

## Keep exactly the two introductions in the first discharge clause · line 188

~~~tex
  mawa label~$x$ (utawa $x\, y$), kanggo \Intro{\lif},
  \Intro{\lnot}, lan (ing \Log{N1c}) \FalseCl kang dibusak yaiku kabèh asumsi kabuka
~~~

## Keep N2c and N2i and the reference to the N1 table as printed · line 202

~~~tex
\Log{N1c} lan \Log{N1i} katon ing \olref{tab:N1}.
~~~

## S is a sequent in the source height convention · line 220

~~~tex
Yèn !!a{formula}~$S$ nduwèni !!a{proof} kang dhuwuré $\le n$,
~~~

## Keep the indices 1 and 2 in the source height statement · line 248

~~~tex
$\pheight{\delta_2} = \pheight{\delta_3} = 1$.
~~~
