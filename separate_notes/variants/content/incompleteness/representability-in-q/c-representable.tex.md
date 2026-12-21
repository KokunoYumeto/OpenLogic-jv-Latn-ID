# content/incompleteness/representability-in-q/c-representable.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 1467bd109d356d96b92bc0b9b11200ad326bf4c7cbb7daadecbd2b87f96d3bb1.

## This sentence uses function. The following example uses formula. · line 57

~~~tex
kesamaan, lan proyeksi. Ing saben kahanan, formula kang
merepresentasikaké fungsi iku gampang ditemtokaké;
~~~

## Restore the printed scope of both quantifiers across the line break in the definition by composition. · line 94

~~~tex
\begin{multline*}
  \lexists[z_0\dots][\lexists[z_{k-1}][(!A_{g_0}(x_0,\dots,x_{l-1},z_0) \land
  \dots \land !A_{g_{k-1}}(x_0,\dots,x_{l-1},z_{k-1}) \land\\
  !A_f(z_0,\dots,z_{k-1},y))]].
\end{multline*}
~~~

## The second line cites the induction hypothesis alone. · line 141

~~~tex
& \eq & (x + \num n')' \quad \text{saka hipotesis induksi lan aksioma 5}
~~~

## Place the universal conclusion at its original point before the second case. · line 168

~~~tex
$\eq/[y'][0]$, sawijining kontradiksi.
Yèn $x$ dudu $0$, miturut aksioma 3 ana $z$ saéngga
$\eq[x][z']$. Banjur kita olèh $\eq[(y' + z')][0]$.
Miturut aksioma~5, kita olèh $\eq[(y' + z)'][0]$,
kang manèh mbantah aksioma~2. Mula $\lforall[y][\eq/[(y' +x)][0]]$.
~~~

## Keep the original condition on the proof system without introducing consistency as a further condition. · line 200

~~~tex
sistem !!{derivation} kanggo téori kang konsisten, sarta konsep buktiné bisa diitung,
saben fungsi kang bisa direpresentasikaké uga bisa diitung.
Kanthi syarat konsistènsi iki, umpamané, himpunan fungsi kang bisa diitung bisa
~~~
