# content/normal-modal-logic/sequent-calculus/proofs-in-K.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 5539e140d504280c799aa7f1da9402905aa02f7ffbf6327fbb86f1d08de36de6.

## Keep the introductory sentence alone, without defining the biconditional by abbreviation. · line 82

~~~tex
  Iki !!a{derivation} tumrap~\Dual, kanthi nggunakake $!B \liff !C$ minangka cekakan kanggo $(!B \lif !C) \land (!C \lif !B)$.
~~~

## Retain the right negation labels and all premises, including both conditional introductions before the final conjunction. · line 83

~~~tex
  \begin{prooftree}
    \Axiom$!A \fCenter !A$
    \RightLabel{\LeftR{\lnot}}
    \UnaryInf$\lnot !A, !A \fCenter $
    \RightLabel{$\Diamond$}
    \UnaryInf$\Diamond\lnot !A, \Box !A \fCenter $
    \RightLabel{\RightR{\lnot}}
    \UnaryInf$\Box !A \fCenter \lnot\Diamond\lnot !A$
    \RightLabel{\RightR{\lif}}
    \UnaryInf$\fCenter \Box !A \lif \lnot\Diamond\lnot !A$
    \Axiom$!A \fCenter !A$
    \RightLabel{\RightR{\lnot}}
    \UnaryInf$\fCenter !A, \lnot !A $
    \RightLabel{\RightR{\Exchange}}
    \UnaryInf$\fCenter \lnot !A, !A $
    \RightLabel{$\Box$}
    \UnaryInf$\fCenter \Diamond\lnot !A, \Box !A$
    \RightLabel{\RightR{\Exchange}}
    \UnaryInf$\fCenter \Box !A, \Diamond\lnot !A$
    \RightLabel{\LeftR{\lnot}}
    \UnaryInf$\lnot\Diamond\lnot !A \fCenter \Box !A$
    \RightLabel{\RightR{\lif}}
    \UnaryInf$\fCenter \lnot \Diamond \lnot !A \lif \Box !A$
    \RightLabel{\RightR{\land}}
    \BinaryInf$\fCenter \Box !A \liff \lnot\Diamond\lnot !A$ 
  \end{prooftree}
~~~
