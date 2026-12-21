# content/incompleteness/arithmetization-syntax/coding-formulas.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 31874eec08f724aae373ed0be3ceb36f06d9781b75e8da0519dc7e954aa0175f.

## Keep the upper bound z less than x without the alternative sequence bound or a length condition · line 29

~~~tex
\item Ana $n$, $j < x$, lan $z \le \fn{sequenceBound}(x,k)$, ing ngendi
  $k = \len{x}$, kanthi $\len{z}=n$, saengga kanggo saben $i < n$,
~~~

## The proof ends immediately after the tagged cases · line 43

~~~tex
\end{enumerate} Kode argumentasi kudu dadi kode rerangken sah kanthi pas n suku.
~~~

## Use the plural as in the original definition of a formation sequence · line 56

~~~tex
\dots, $s_{k-1} = s$ saka !!{formula}
~~~

## Use the authors’ strict comparison with x. Translate the parenthesis as referring to the code of the sequence, as in the existing Bengali and Marathi texts. The English parenthesis reads “and indeed of the code of the sequence” before the displayed tuple. · line 59

~~~tex
pambentukan. Pilihen urutan kang mung dumadi saka subformula saka~$s$.
Kode saben $s_i$ ora ngluwihi kode~$x$ saka~$s$. Kanthi milih
urutan pambentukan kang dawané $k\leq\len{x}$, kode urutan
$\tuple{\Gn{s_0}, \dots, \Gn{s_{k-1}}}$ ora ngluwihi
$p_{k-1}^{k(x+1)}$.
~~~

## Keep the printed FreeOcc test for Sent without a further conjunct or explanation · line 104

~~~tex
\begin{multline*}
\fn{Frm}(x) \land {}\\
\bforall{i<\len{x}}{\bforall{z<x}{}}\\
(\bexists{j<z}{z=\Gn{\Obj v_j}} \lif \lnot\fn{FreeOcc}(x,z,i)).
\end{multline*} Konjungsi Frm(x) njamin input iku kode formula. Ora anané panggonan bebas waé durung cukup.
~~~
