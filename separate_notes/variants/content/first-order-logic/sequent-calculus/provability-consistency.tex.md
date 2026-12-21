# content/first-order-logic/sequent-calculus/provability-consistency.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 ba1b7f98ba768a665ea76bb94bc39b2ce6d23a93687d4977fba83f1258c42a31.

## First direction with the context as printed · line 53

~~~tex
Sepisan, upamakna $\Gamma \Proves !A$. Ana !!a{derivation}
$\pi_0$ kanggo $\Gamma_0 \Sequent !A$, kanthi $\Gamma_0$ subhimpunan
winates saka $\Gamma$. Kanthi aturan $\LeftR{\lnot}$, kita entuk
!!a{derivation} saka $\lnot !A, \Gamma_0 \Sequent \quad$.
Mula $\Gamma \cup \{\lnot !A\}$ ora konsisten.
~~~

## Converse with the same context as printed · line 59

~~~tex
Yèn $\Gamma \cup \{\lnot !A\}$ ora konsisten, jupuken subhimpunan
winates $\Gamma_1$ saka $\Gamma$ lan !!a{derivation} $\pi_1$ saka
$\lnot !A, \Gamma_1 \Sequent \quad$ banjur sawisé pelemahan lan pertukaran kiwa
yèn perlu. Wit iki mènèhi $\Gamma_1 \Sequent !A$.
~~~

## End of proof immediately after the tree · line 73

~~~tex
Amarga $\Gamma_1 \subseteq \Gamma$, kita éntuk $\Gamma \Proves !A$.

~~~

## Contexts in the proof by cut · line 63

~~~tex
\begin{prooftree}
  \Axiom$!A \fCenter !A$
  \RightLabel{\RightR{\lnot}}
  \UnaryInf$\fCenter !A, \lnot !A$
  \AxiomC{}
  \RightLabel{$\pi_1$}
  \Deduce$\lnot !A, \Gamma_1 \fCenter$
  \RightLabel{\Cut}
  \BinaryInf$\Gamma_1 \fCenter !A$
\end{prooftree}
~~~
