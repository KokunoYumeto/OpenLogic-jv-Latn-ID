# content/incompleteness/arithmetization-syntax/proofs-in-lk.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 2cc8755a65d0eb78f721e95095ebb5e6d0441c6b8aba11968ae662b68aa0fadf.

## Both immediate subproofs are named together here without a separate clause for binary inferences · line 42

~~~tex
  nduweni $\Gamma \Sequent \Delta$ minangka konklusi, lan $\pi_1$
  (lan $\pi_2$ ing kasus rong premis) iku subbukti langsung kang pungkasane
  premis inferensi pungkasan manut urutané, $\Gn{\pi}$ yaiku
~~~

## Keep the first projection name as printed. Leave EndSequent in the later tests · line 101

~~~tex
$\fn{EndSequent}(p) = (p)_{(p)_0+1}$ menehi wilangan G\"odel
~~~

## Keep the extra coding convention for Seq separate · line 115

~~~tex
Seq nampa kode kosong nol utawa siji. Kode liya kudu nduwèni faktor prima kanthi pangkat positif saka prima kapisan nganti pungkasan tanpa bolong.

~~~

## Keep the remarks on new code and tuple conditions outside the translation · line 230

~~~tex
Klausa eksistensial tengen mriksa jinis kode. Tes wujud tupel ing Correct mriksa dawa pas miturut cacah anak.

~~~

## Keep the authors’ length and concatenation test for Sequent · line 105

~~~tex
\begin{multline*}
  \fn{Seq}(s) \land \len{s} = 2 \land
  \fn{Seq}((s)_0) \land \fn{Seq}((s)_1) \land {}\\
  \bforall{i<\len{(s)_0} + \len{(s)_1}}{\fn{Sent}(((s)_0 \concat (s)_1)_i)}
\end{multline*}
~~~

## The authors say term without an extra closedness condition · line 127

~~~tex
  $!A \Sequent !A$, utawa ana suku katutup~$t$ saengga $\Gamma \Sequent
~~~

## The authors say term without an extra closedness condition · line 195

~~~tex
!!a{formula}~$!A$, variabel~$x$, lan suku katutup~$t$, saengga sekuen
~~~

## Use the two initial sequent clauses in the original, including Term in the reflexivity clause. Keep the two optional cases outside · line 130

~~~tex
  \begin{align*}
  \bexists{x < s}{} (\fn{Sent}(x) & \land
  s = \tuple{\tuple{x},\tuple{x}})
  \lor {}\\
  \bexists{t<s}{} (\fn{ClTerm}(t) & \land
  s = \tuple{0, \tuple{\Gn{{\eq}(} \concat t \concat \Gn{,} \concat t \concat \Gn{)}}})
  \iftag{prvTrue}{\\ {}\lor s &= \tuple{0,\tuple{\Gn{\ltrue}}}}{}
  \iftag{prvFalse}{\\ {}\lor s &= \tuple{\tuple{\Gn{\lfalse}},0}}{}.
  \end{align*}
\iftag{prvTrue}{Sekuen wiwitan kanggo $\ltrue$ uga dilebokaké.}{}
\iftag{prvFalse}{Sekuen wiwitan kanggo $\lfalse$ uga dilebokaké.}{}
~~~

## Restore the exact definition for existential right, with the original five witnesses · line 200

~~~tex
\begin{align*}
  & \bexists{g<p}{\bexists{d<p}{\bexists{a<p}{\bexists{x<p}{\bexists{t<p}{\quad}}}}}\\
  & \qquad \fn{EndSequent}(p) = 
  \tuple{
    g,
    d \concat \tuple{\Gn{\lexists} \concat x \concat a}
  } \land {}\\
  & \qquad \fn{EndSequent}((p)_1) = 
  \tuple{
    g,
    d \concat \tuple{\fn{Subst}(a, t, x)}
  } \land {}\\
  & \qquad \fn{Frm}(a) \land {}\\
  & \qquad \fn{Var}(x) \land \fn{ClTerm}(t) \land {}\\
  & \qquad (p)_0 = 1 \land \fn{LastRule}(p) = 18.
\end{align*}
~~~

## The test for Correct starts with Sequent, without a new code or arity test · line 217

~~~tex
\begin{multline*}
  \fn{Seq}(p) \land {}\\
  [((p)_0=0 \land \len{p}=2) \lor ((p)_0=1 \land \len{p}=4)
  \lor ((p)_0=2 \land \len{p}=5)] \land {}\\
  \fn{Sequent}(\fn{EndSequent}(p)) \land {}\\ 
  [(\fn{LastRule}(p) = 1 \land 
  \fn{FollowsBy}_{\LeftR\Weakening}(p)) \lor \dots \lor {}\\
  (\fn{LastRule}(p) = 20 \land \fn{FollowsBy}_{\eq}(p)) \lor {}\\
  (p)_0 = 0 \land \fn{InitSeq}(\fn{EndSequent}(p))]
\end{multline*}
~~~

## The explanation of the first line refers to d · line 227

~~~tex
Tes sekuen mesthekake yen sekuen pungkasane~$p$ pancen
~~~

## Preserve the printed argument d preceding the condition on subtrees of p · line 260

~~~tex
  Mula $\fn{Deriv}(p)$ bener yen lan mung yen
~~~

## Keep x in this prose formula before the final display with y · line 293

~~~tex
y$. Sisih kiwa sekuen pungkasane $\pi$ mesthi winates;
~~~
