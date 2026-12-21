# content/model-theory/models-of-arithmetic/introduction.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 3a73b787714de6ec1c6c35844e1521e1ea207f31244858a00e312a94850f9ef5.

## Reproduce the two arguments and the four rows in the original interpretation on strings · line 43

~~~tex
\begin{align*}
  \Assign{\Obj{0}}{M} & = \emptyset\\
  \Assign{\prime}{M}(s) & = s \concat a\\
  \Assign{+}{M}(a^n, a^m) & = a^{n + m}\\
  \Assign{\times}{M}(a^n, a^m) & = a^{nm}
\end{align*}
Ing modèl standar, relasi luwih cilik manut urutan wilangan asli. Ing modèl urutan simbol, relasi iki mbandhingaké dawa urutan. Pemetaan dawa urutan njaga relasi iki.
~~~

## Keep the scope of the non-standard model assertion exactly as introduced · line 80

~~~tex
Nanging kanggo model kang nyukupi aritmetika Robinson Q, ora kaya mangkono
ing model nonstandar:
~~~

## Remove a counterexample and discussion added to the introductory paragraph · line 86

~~~tex
kanggo saben~$n$. Syarat nyukupi Q perlu. Modèl kanthi unsur tunggal kang dadi nilai saben numeral nyukupi teori kosong, nanging ora isomorfis karo modèl standar. Kosok baliné, proposisi sabanjuré nggunakake modèl Q kang domainé mung nilai numeral.
~~~

## Keep the argument list of the proof predicate at this occurrence · line 125

~~~tex
$\lexists[x][\OPrf[\Th{PA}](x, \gn{\lfalse})]$
~~~
