# content/proof-theory/sequent-calculus/translations.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 3d0c9f8bbfbb0a71a4c83072bf68ff5b9aeed1fac90674e0de0152e6f8ab32da.

## The source states classical logic without a restriction on equality · line 14

~~~tex
jangkep kanggo logika klasik tanpa simbol kesamaan logis, yaiku saben kalkulus bisa mbuktekake kabeh
~~~

## Retain the authors’ affirmative G3c statement · line 33

~~~tex
$!A \Sequent !A$ ora diidini kanggo sembarang~$!A$;
formula kasebut kudu atomik. Nanging ing \olref[ex]{prop:G3c-axioms}
~~~

## Use the admissibility reference instead of supplying a different argument · line 44

~~~tex
yen aturan kasebut paling ora admisibel. Ing $\LeftR{\land}$, tambahna konjung kang durung ana ing
antesedèn nganggo pelemahan kiwa, banjur trapna aturan konjungsi
kiwa G3c. Ing $\RightR{\lor}$, tambahna disjung kang durung ana ing
suksedèn nganggo pelemahan tengen, banjur trapna aturan disjungsi
tengen G3c.
~~~

## No quantifier case after the reference to contraction in the original · line 52

~~~tex
Kanggo \LeftR{\lforall} lan \RightR{\lexists} ing \Log{G1c},
gunakna \LeftR{\Weakening} utawa \RightR{\Weakening} kang admisibel
dhisik kanggo nambah formula utama kanthi kuantor kang kudu tetep ana,
banjur trapna aturan \Log{G3c} kang cocog.

~~~

## Two rules are named in the source · line 85

~~~tex
Pangecualiane yaiku aturan \LeftR{\land}, \RightR{\lor},
\LeftR{\lforall}, lan \RightR{\lexists}, kang beda antarane
~~~

## The two additional quantifier proof trees are outside the authors’ argument · line 108

~~~tex
Formula utama kang tetep ana ing \LeftR{\lforall} lan \RightR{\lexists}
ditangani ing \Log{G1c} kanthi aturan kang cocog banjur kontraksi:
\[
  \Axiom$!A(t), \lforall[x][!A(x)], \Gamma \fCenter \Delta$
  \RightLabel{\LeftR{\lforall}}
  \UnaryInf$\lforall[x][!A(x)], \lforall[x][!A(x)], \Gamma \fCenter \Delta$
  \RightLabel{\LeftR{\Contraction}}
  \UnaryInf$\lforall[x][!A(x)], \Gamma \fCenter \Delta$
  \DisplayProof
  \qquad
  \Axiom$\Gamma \fCenter \Delta, \lexists[x][!A(x)], !A(t)$
  \RightLabel{\RightR{\lexists}}
  \UnaryInf$\Gamma \fCenter \Delta, \lexists[x][!A(x)], \lexists[x][!A(x)]$
  \RightLabel{\RightR{\Contraction}}
  \UnaryInf$\Gamma \fCenter \Delta, \lexists[x][!A(x)]$
  \DisplayProof
  \]

~~~
