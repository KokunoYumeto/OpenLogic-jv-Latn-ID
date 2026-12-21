# content/first-order-logic/sequent-calculus/provability-propositional.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 89a61f0eb6e598c43f1dc633faaa41f089f5fd762a617540e081f4d9f319de82.

## Right conjunction in the second derivation uses the two axioms as printed · line 49

~~~tex
    \begin{prooftree}
      \Axiom$!A \fCenter !A$
      \RightLabel{\LeftR{\Weakening}}
      \UnaryInf$!B, !A \fCenter !A$
      \RightLabel{\LeftR{\Exchange}}
      \UnaryInf$!A, !B \fCenter !A$
      \Axiom$!B \fCenter !B$
      \RightLabel{\LeftR{\Weakening}}
      \UnaryInf$!A, !B \fCenter !B$
      \RightLabel{\RightR{\land}}
      \BinaryInf$!A, !B \fCenter !A \land !B$
    \end{prooftree}
~~~
