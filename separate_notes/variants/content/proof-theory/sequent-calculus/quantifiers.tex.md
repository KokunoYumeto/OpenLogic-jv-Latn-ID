# content/proof-theory/sequent-calculus/quantifiers.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 61aa3ec0529d4693c1a0f4a45996e98718c1fd594dee12c71ac4535a0d3f9f2f.

## No closedness condition on the source term · line 35

~~~tex
eigenvariabel ing~$\pi$, lan $t$~minangka terma katutup sing ora
~~~

## Restore the lemma without adding variable commentary · line 38

~~~tex
nganggo~$t$ tanpa panangkepan variabel minangka !!{proof} reguler.
Terma katutup ora ngenalaké variabel bébas anyar. Sekuen pungkasan
~~~

## End the lemma at the authors’ notation · line 42

~~~tex
\Setabs{!A(t)}{!A(c) \in \Gamma}$. Notasi pangumpul iki
diwaca minangka multiset: saben kedadeyan asal menehi
siji kedadeyan sawise substitusi.
~~~

## Preserve the eigenvariable explanation without an extra proof about trees · line 115

~~~tex
  nganggo terma~$t$. Wangun wit lan dhuwuré padha. Substitusi njaga
saben eigenparameter lan ora ngenalaké kedadéan anyar saka
eigenparameter kasebut. Papan kedadéan saben eigenparameter tetep ing subwit cakupané.
  Jeneng eigenparameter ing $\pi$ lestari amarga $t$ ora ngemot
  eigenparameter saka~$\pi$. Mula eigenvariabel $\Subst{\pi}{t}{c}$
  padha, lan sekèn pungkasan anyar ora ngemot eigenvariabel $\Subst{\pi}{t}{c}$.
~~~

## The text says induction · line 141

~~~tex
kuwat tumrap~$n$ yen $\pi$~bisa diowahi dadi
~~~

## Keep the stated choice of inference · line 146

~~~tex
reged sing paling ndhuwur, upamane \RightR{\lforall}.
~~~

## The authors state that there are no eigenvariable inferences in this proof · line 160

~~~tex
amarga kabeh inferensi eigenvariabele resik lan
ora ana sing nggunakake konstanta sing dipilih
minangka eigenvariabel. Pilih $a$ minangka
~~~

## Preserve the exact count · line 182

~~~tex
sing cacahe kurang saka $n$, lan asil sing
~~~

## Preserve the authors’ right rule label in this tree as distinct from the surrounding prose · line 86

~~~tex
    \[
    \AxiomC{}
    \RightLabel{$\pi'$}
    \Deduce$!A(s(c),c), \lforall[x][!A(x,c)], \Gamma(c) \fCenter \Delta'(c)$
    \RightLabel{\LeftR{\lforall}}
    \UnaryInf$\lforall[x][!A(x,c)], \Gamma(c) \fCenter \Delta'(c)$
    \DisplayProof
    \]
~~~

## Preserve the authors’ right rule label in this tree as distinct from the surrounding prose · line 98

~~~tex
    \[
    \AxiomC{}
    \RightLabel{$\Subst{\pi'}{t}{c}$}
    \Deduce$!A(s(t),t), \lforall[x][!A(x,t)], \Gamma(t) \fCenter \Delta'(t)$
    \RightLabel{\LeftR{\lforall}}
    \UnaryInf$\lforall[x][!A(x,t)], \Gamma(t) \fCenter \Delta'(t)$
    \DisplayProof
    \]
~~~
