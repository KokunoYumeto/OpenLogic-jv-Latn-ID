# content/first-order-logic/axiomatic-deduction/provability.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 b4552b59e1db75643de54b8b1c01da5694981849281f333c7a884ec0696688a6.

## In the second derivation preserve the assumption with negation and all four lines as printed, including the conclusion. Keep the alternative proof separate. · line 79

~~~tex
\item Anggepen $\Gamma_0 \cup\{!A\} \Proves \lfalse$.

\begin{derivation} 
1. & $\Gamma_0 \cup\{!A\} \Proves \lfalse$ & asumsi \\ 
2. & $\Gamma_0 \Proves !A \lif \lfalse$ & Téoréma Deduksi\\
3. & $\Gamma_0 \Proves (!A \lif \lfalse) \lif \lnot !A$ & Ax0\\ 
4. & $\Gamma_0 \Proves \lnot !A$ & MP 2, 3 \\ 
~~~

## The first premise in the next sentence has no subscript. The derivation below uses a subscript. · line 88

~~~tex
\item Anggepen $\Gamma_0 \cup \{ !A \} \Proves \lfalse$ lan
~~~

## The original third line in the conjunction case contains the disjunction, as in Bengali and Marathi. Retain the prose following it. · line 127

~~~tex
3. & $\Gamma_0 \Proves !A$ & MP 1, 2 \\ 
~~~

## Both assumptions and all three lines in this derivation use subscript zero. The sentence after it uses the union. · line 138

~~~tex
Pilih subhimpunan winates $\Gamma_0,\Gamma_1 \subseteq \Gamma$
saéngga $\Gamma_0 \Proves !A$ lan $\Gamma_1 \Proves !A \lif !B $.
~~~

## Both assumptions and all three lines in this derivation use subscript zero. The sentence after it uses the union. · line 143

~~~tex
2. & $\Gamma_1 \Proves !A \lif !B $ & asumsi\\ 
3. & $\Gamma_0 \cup \Gamma_1 \Proves !B$ & MP 1, 2\\
~~~

## First item in the weak generalization proof has an unindexed A. · line 205

~~~tex
$i=1,\ldots,n$: \begin{itemize} \item yèn $!A_i$ iku aksioma,
~~~

## Keep x in the opening of the proof and c in the lemma and the following line. · line 238

~~~tex
\begin{proof} Yèn $x$ ora !!{free for} $y$ ing
$\Subst{!A}{y}{c}$, mula ana kemunculan bebas saka $y$ ing
~~~
