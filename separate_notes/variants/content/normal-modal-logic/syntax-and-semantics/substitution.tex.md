# content/normal-modal-logic/syntax-and-semantics/substitution.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 136084e8d49d8bb967996af9758d568252d682d58a9e9fb16dbc07936f8f8662.

## Keep the introductory description of a single variable. The simultaneous definition follows. · line 14

~~~tex
ngganti kabeh kemunculan siji utawa luwih !!{propositional variable}s ing~$!A$
nganggo !!{formula}s kang cocog, kanthi simultan. Kita kerep ngrujuk marang instansi
~~~

## Do not append an instruction to substitute in the antecedent. · line 98

~~~tex
Ing iterasi kapisan, lebokna D2 kanggo saben kedadéan p2, kalebu kedadéan ing antesèden.

~~~

## The case for box is present independently of its primitive flag. · line 60

~~~tex
    \tagitem{prvBox}{\indcase{!A}{\Box !B}{%
        $\SSubst{\indfrm}{\subst{!D_1}{p_1}, \dots, \subst{!D_n}{p_n}}$ iku
        $\Box
        \SSubst{!B}{\subst{!D_1}{p_1}, \dots, \subst{!D_n}{p_n}}.$}}{}
~~~

## Keep the printed placement of the substitution and the unevaluated antecedent in each intermediate line. · line 88

~~~tex
    \Diamond(\lnot\Box p_1 \lif p_3) & \lif \Subst{\Box(\Diamond(p_2 \lif p_3) \land p_2)}{\lnot\Box p_1}{p_2}, \text{ yaiku,}\\
~~~

## Keep the printed placement of the substitution and the unevaluated antecedent in each intermediate line. · line 93

~~~tex
    \Diamond(p_2 \lif p_3) & \lif \Subst{\Box(p_1 \land \lnot\Box p_1)}{\Diamond(p_2 \lif p_3)}{p_1}, \text{ yaiku,}\\
~~~
