# content/second-order-logic/sol-and-set-theory/cardinalities.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 269570b52a7032bebebbf00bd118341b79249ff8ffe1769510aa515decedfa3b.

## Translate the displayed Inf formula without adding an image condition · line 22

~~~tex
\begin{multline*}
\lexists[u][(\lforall[x][(X(x) \lif X(u(x)))] \land {}
    \lforall[x][\lforall[y][(\eq[u(x)][u(y)] \lif
      \eq[x][y])]] \land {} \\
    \lexists[y][(X(y) \land \lforall[x][(X(x)
      \lif \eq/[y][u(x)])])])]
\end{multline*}
~~~

## The printed Count formula has equality and no empty case · line 35

~~~tex
\begin{multline*}
\lnot\lexists[x][X(x)] \lor {} \\
\lexists[z][\lexists[u][(X(z) \land
    \lforall[x][(X(x) \lif X(u(x)))] \land {} \\
    \lforall[Y][((Y(z) \land
      \lforall[x][(Y(x) \lif Y(u(x)))]) \lif X \subseteq Y)])]]
\end{multline*}
~~~

## End the second statement at enumerable as in the original · line 43

~~~tex
$s(X)$ iku !!{enumerable}. Klausa iki nyakup X kosong. X kalebu saben himpunan katutup kang ngemot unsur wiwitan.
~~~

## Keep the parenthetical explanation of countable with the property it explains · line 56

~~~tex
yaiku~$\aleph_1$. Iki ukuran paling cilik kang bisa
diduweni sawijining himpunan tanpa bisa dienumerasi
(yaiku, ora ukurane~$\aleph_0$). Kita bisa netepake
~~~

## The authors quantify over all subsets. The replacement by equinumerosity and comments on the whole set belong outside the text · line 61

~~~tex
$X$ ukurane $\aleph_1$ yen lan mung yen himpunan iku
ora bisa dienumerasi, lan saben subhimpunan kang ukuran
kardinale luwih cilik mung winates utawa ukurane~$\aleph_0$;
mula himpunan iku dhewe dudu ukurane~$\aleph_0$.
Kanthi tembung liya, saben subhimpunan kang ora bisa
dienumerasi padha cacahe karo himpunan asal.
Mula iki bisa dinyatakake kanthi rumus
$\fn{Aleph_1}(X) \ident \lnot \fn{Count}(X) \land
  \lforall[Y][((Y \subseteq X \land \lnot \fn{Count}(Y))
  \lif \cardeq{X}{Y})]$. Ukuran~$\aleph_2$
ditetepake kanthi cara kang padha, lan sateruse. Himpunan X uga kalebu subhimpunané dhéwé. Mula syarat tumrap saben subhimpunan kudu ditrapaké marang X uga.
~~~
