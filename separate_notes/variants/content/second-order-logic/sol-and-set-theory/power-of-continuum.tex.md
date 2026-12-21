# content/second-order-logic/sol-and-set-theory/power-of-continuum.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 089d6b1bfa31e1256b9024134edc387d2ab8987c271ebf6839ceeaae94eb745d.

## Keep the printed grouping of the two quantified conditions in Pow · line 78

~~~tex
\begin{multline*}
  \fn{Pow}(Y, R, X) \ident \\
  \lforall[Z][(Z \subseteq X \lif \lexists[x][(Y(x) \land
    \fn{Codes}(x, R, Z))])] \land {} \\
  \lforall[x][(Y(x) \lif
    \lforall[Z][(\fn{Codes}(x, R, Z) \lif Z \subseteq X)])]
\end{multline*}
~~~

## The text says the domain of any relation. Move the alternative about elements of Y outside · line 96

~~~tex
yen ora ana fungsi !!{injective} saka himpunan
unsur kang dadi kode kanggo himpunan pangkat
saka~$X$ menyang~$X$ dhewe. Sing dibandhingake iku unsur kode ing Y, dudu sakabehe domain relasi R.
~~~

## Keep any set Y as stated · line 124

~~~tex
padha cacahe karo sawijining himpunan~$Y$
~~~

## No uniqueness condition in this sentence. The authors discuss it in their proof · line 126

~~~tex
kang ukurane~$\aleph_0$, kanthi saben unsur Y ngodhe subhimpunan kang beda. Mung nyebut Y ngodhe kabeh subhimpunan durung cukup kanggo mesthekake Y ukurane kontinuum yen ana kode kang padha bola-bali; syarat unik ana ing rumus Cont. (Yen domaine ora
~~~

## The proof says countable · line 149

~~~tex
  tanpa wates lan bisa dienumerasi. Dadi $s(Y)$ paling ora
~~~

## The last sentence of the proof refers to the value of Z in the original · line 155

~~~tex
  $s(Y)$ lan subhimpunan saka $s(X)$ lumantar
~~~

## Restore the quantified sentence with X, Y, R, the two original conjuncts and the displayed implication · line 161

~~~tex
\begin{multline*}
  \Sat{M}{\lexists[Y][(\fn{Cont}(Y) \land {} \\
          \lexists[u][(\lforall[x][\lforall[y][(\eq[u(x)][u(y)] \lif \eq[x][y])]] \land \lforall[x][Y(u(x))])])]}.
\end{multline*}
~~~
