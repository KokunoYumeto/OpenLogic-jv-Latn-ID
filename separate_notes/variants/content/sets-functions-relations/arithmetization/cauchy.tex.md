# content/sets-functions-relations/arithmetization/cauchy.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 007527b55c48d5a96d092ccc7bd30be2e965f2d1018fc56c7fd83189fa7cf24f.

## Preserve the qualification on the definition of the reals · line 117

~~~tex
Wilangan real yaiku kelas-kelas ekuivalensi miturut $\Realequiv$
saka rerangken Cauchy $\Nat \to \Rat$.
~~~

## The check is left to the reader without specifying an exercise · line 139

~~~tex
$(f\times g)$ iku rerangken Cauchy nalika $f$ lan $g$ rerangken Cauchy. Pambuktèné kalebu gladhen ing ngisor.
~~~

## The theorem and exercise both name the relation under which the classes are formed · line 154

~~~tex
Kelas-kelas ekuivalensi rerangken Cauchy mbentuk lapangan katata.
~~~

## The theorem and exercise both name the relation under which the classes are formed · line 162

~~~tex
Buktekna yèn kelas-kelas ekuivalensi rerangken Cauchy mbentuk lapangan katata.
~~~

## Use the set of sequences in the completeness statement and the proof · line 169

~~~tex
Saben himpunan kelas ekuivalensi rerangken Cauchy kang ora kosong lan
~~~

## Match the quantification and comparison with r in the proof sketch · line 174

~~~tex
Anggepen $S$ iku sembarang himpunan kelas ekuivalensi rerangken Cauchy
kang ora kosong lan nduwèni wates ndhuwur. Mula ana $p\in\Rat$
saéngga $p_\Real$ dadi wates ndhuwur kanggo $S$. Pilihen $R\in S$;
banjur ana $q\in\Rat$ saéngga $q_\Real<R$. Dadi, yen wates ndhuwur
~~~

## Keep the two initial values on successive lines · line 185

~~~tex
\begin{align*}
 f(0)&=p, & g(0)&=q.
\end{align*}
~~~

## Introduce the two defining cases · line 188

~~~tex
Saben langkah nganggo titik tengah $a_n=\frac{f(n)+g(n)}{2}$.\footnote{Iki
~~~

## Retain both original comparisons, with equality included in the second case · line 191

~~~tex
\begin{align*}
 f(n+1)&=
 \begin{cases}
  a_n &\text{yèn }(\forall H\in S)H\leq(a_n)_\Real\\
  f(n)&\text{yèn ora}
 \end{cases}\\
 g(n+1)&=
 \begin{cases}
  a_n &\text{yèn }(\exists H\in S)H>(a_n)_\Real\\
  g(n)&\text{yèn ora}.
 \end{cases}
\end{align*}
~~~

## Use the sequence h under the quantifier as printed · line 209

~~~tex
kanggo $S$, yaiku $(\forall H\in S)H\leq\equivrep{f}{}$.
~~~

## Use the sequence h under the quantifier as printed · line 211

~~~tex
Pilihen $H\in S$ lan jupuken wakilé $h$. Anggepen, kanggo ngasilaké
kontradiksi, yèn $\equivrep{f}{}<H$, saéngga
~~~

## Use the sequence h under the quantifier as printed · line 217

~~~tex
 (f(n))_\Real=\equivrep{c_{f(n)}}{}<\equivrep{f}{}+\equivrep{(h-f)}{}=H,
~~~

## Use the sequence h under the quantifier as printed · line 219

~~~tex
kang nalisir kasunyatan yèn, miturut pambangunan, $H\leq(f(n))_\Real$.
~~~

## Quantify over the sequence j and reproduce each step of the final comparison · line 222

~~~tex
wates ndhuwur \emph{paling cilik} kanggo $S$. Anggepen
$J<\equivrep{g}{}$ lan jupuken wakilé $j$. Kanthi alesan kang padha
karo ing ndhuwur (nganggo kasunyatan yèn $g$ \emph{mundhak}), ana
$n\in\Nat$ saéngga $J<(g(n))_\Real$. Miturut pambangunan, ana
$H\in S$ kang ngluwihi $(g(n))_\Real$, mula $J<H$ lan $J$ dudu
wates ndhuwur kanggo $S$.
~~~
