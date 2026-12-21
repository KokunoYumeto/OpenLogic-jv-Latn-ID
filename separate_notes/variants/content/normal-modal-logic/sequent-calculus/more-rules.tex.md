# content/normal-modal-logic/sequent-calculus/more-rules.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 8be525dde1eb02a4de386e0fbf968c085acb618ca6c1ef5bb430ff61d8ca2700.

## The first rule in this row is the box symbol. Do not select another rule by a new conditional. · line 174

~~~tex
      $\Log{T} = \Log{KT}$ & refleksif & \iftag{prvBox}{$\Box$}{}\iftag{notprvBox,notprvDiamond}{}{, }\iftag{prvDiamond}{$\Diamond$}{},
~~~

## The first rule in this row is the box symbol. Do not select another rule by a new conditional. · line 179

~~~tex
      $\Log{D} = \Log{KD}$ & serial & \iftag{prvBox}{$\Box$}{}\iftag{notprvBox,notprvDiamond}{}{, }\iftag{prvDiamond}{$\Diamond$}{},
~~~

## The first rule in this row is the box symbol. Do not select another rule by a new conditional. · line 183

~~~tex
      $\Log{K4}$ & transitif & \iftag{prvBox}{$\Box$}{}\iftag{notprvBox,notprvDiamond}{}{, }\iftag{prvDiamond}{$\Diamond$}{},
~~~

## The first rule in this row is the box symbol. Do not select another rule by a new conditional. · line 188

~~~tex
      $\Log{B} = \Log{KTB}$ & refleksif, & \iftag{prvBox}{$\Box$}{}\iftag{notprvBox,notprvDiamond}{}{, }\iftag{prvDiamond}{$\Diamond$}{},
~~~

## The first rule in this row is the box symbol. Do not select another rule by a new conditional. · line 197

~~~tex
      $\Log{S4} = \Log{KT4}$ & refleksif, & \iftag{prvBox}{$\Box$}{}\iftag{notprvBox,notprvDiamond}{}{, }\iftag{prvDiamond}{$\Diamond$}{},
~~~

## The first rule in this row is the box symbol. Do not select another rule by a new conditional. · line 206

~~~tex
      $\Log{S5} = \Log{KT5}$ & refleksif, & \iftag{prvBox}{$\Box$}{}\iftag{notprvBox,notprvDiamond}{}{, }\iftag{prvDiamond}{$\Diamond$}{},
~~~

## The displayed proof goes directly from rule 5 to negation without another exchange. · line 270

~~~tex
    \RightLabel{\RightR{\Exchange}}
    \UnaryInf$ \fCenter \Box\lnot\Box\lnot!A, \Box\lnot!A$

~~~

## Keep the introduction of the S5 example without the added qualification. · line 296

~~~tex
Kalkulus sekuen \Log{S5} kang diwenehake ing bab iki ora jangkep tanpa aturan \Cut{};
~~~

## Keep the original assertion before the demonstration with Cut, without restricting A. · line 299

~~~tex
tanpa~\Cut yen $!A$ iku !!{propositional variable}. Ing ngisor iki
!!a{derivation} kang nganggo~\Cut lan valid kanggo $!A$ sembarang:
~~~

## Restore both original derivations with Cut, their precise exchange label and premise order, and omit two extra exchanges. · line 301

~~~tex
\begin{prooftree}
\iftag{prvBox}{\iftag{prvDiamond}{% both [] and <> primitive
\Axiom$\Box !A \fCenter \Box!A$
\RightLabel{5$\Diamond$}
\UnaryInf$\Diamond\Box!A \fCenter \Box!A$

\Axiom$!A \fCenter !A$
\RightLabel{T$\Box$}
\UnaryInf$\Box!A \fCenter !A$
\RightLabel{\Cut}
\BinaryInf$\Diamond\Box!A \fCenter !A$
\RightLabel{\RightR{\lif}}
\UnaryInf$\fCenter \Diamond\Box!A \lif !A$
}{% only [] primitive
\Axiom$\Box !A \fCenter \Box!A$
\RightLabel{\RightR{\lnot}}
\UnaryInf$\fCenter \Box!A, \lnot\Box!A$
\RightLabel{5$\Box$}
\UnaryInf$\fCenter \Box!A, \Box\lnot\Box!A$
\RightLabel{\RightR{\Exchange}}
\UnaryInf$\fCenter \Box\lnot\Box!A, \Box!A$

\Axiom$!A \fCenter !A$
\RightLabel{T$\Box$}
\UnaryInf$\Box!A \fCenter !A$
\RightLabel{\Cut}
\BinaryInf$ \fCenter \Box\lnot\Box!A, !A$
\RightLabel{\RightR{\Exchange}}
\UnaryInf$ \fCenter !A, \Box\lnot\Box!A$
\RightLabel{\LeftR{\lnot}}
\UnaryInf$\lnot\Box\lnot\Box!A \fCenter !A$
\RightLabel{\RightR{\lif}}
\UnaryInf$\fCenter \lnot\Box\lnot\Box!A \lif !A$
}}{% only <> primitive
\Axiom$!A \fCenter !A$
\RightLabel{T$\Diamond$}
\UnaryInf$!A \fCenter \Diamond!A$

\Axiom$\Diamond !A \fCenter \Diamond!A$
\RightLabel{\LeftR{\lnot}}
\UnaryInf$\lnot\Diamond!A , \Diamond!A \fCenter$
\RightLabel{5$\Diamond$}
\UnaryInf$\Diamond\lnot\Diamond!A , \Diamond!A\fCenter$
\RightLabel{\LeftR{\Exchange}}
\UnaryInf$\Diamond!A, \Diamond\lnot\Diamond!A\fCenter $

\RightLabel{\Cut}
\BinaryInf$!A, \Diamond\lnot\Diamond!A\fCenter $
\RightLabel{\LeftR{\Exchange}}
\UnaryInf$\Diamond\lnot\Diamond!A, !A\fCenter $
\RightLabel{\RightR{\lnot}}
\UnaryInf$!A \fCenter \lnot\Diamond\lnot\Diamond!A$
\RightLabel{\RightR{\lif}}
\UnaryInf$\fCenter !A \lif \lnot\Diamond\lnot\Diamond!A$
}
\end{prooftree}
~~~
