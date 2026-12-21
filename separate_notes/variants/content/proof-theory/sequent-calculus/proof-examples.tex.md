# content/proof-theory/sequent-calculus/proof-examples.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 8b96495189fdf22a0706216bdeb06666c71bb875ec1347184a383aa6aac15175.

## Preserve the proof as printed, including the rule labels, succedents and premise multiplicity · line 59

~~~tex
\[
\Axiom$!D, !C \fCenter !E, !C$
\Axiom$!D, !C \fCenter !E, !D$
\RightLabel{\RightR{\land}}
\BinaryInf$!D, !C \fCenter !E, !C \land !D$
\Axiom$!D, !C, !E \fCenter !E$
\RightLabel{\LeftR{\lif}}
\BinaryInf$ !D, !C, (!C \land !D) \lif !E \fCenter !E$
\RightLabel{\RightR{\lif}}
\UnaryInf$!C, (!C \land !D) \lif !E \fCenter !D \lif !E$
\RightLabel{\RightR{\lif}}
\UnaryInf$(!C \land !D) \lif !E \fCenter !C \lif (!D \lif !E)$
\DisplayProof
\]
~~~

## Preserve the proof as printed, including the rule labels, succedents and premise multiplicity · line 93

~~~tex
\[
\Axiom$!C \fCenter !C$
\RightLabel{\LeftR{\Weakening}}
\UnaryInf$!D, !C \fCenter !C$
\RightLabel{\RightR{\Weakening}}
\UnaryInf$!D, !C \fCenter !E, !C$
\Axiom$!D \fCenter !D$
\RightLabel{\LeftR{\Weakening}}
\UnaryInf$!D, !C \fCenter !D$
\RightLabel{\RightR{\Weakening}}
\UnaryInf$!D, !C \fCenter !E, !D$
\RightLabel{\RightR{\land}}
\BinaryInf$!D, !C \fCenter !E, !C \land !D$
\Axiom$!E \fCenter !E$
\RightLabel{\LeftR{\Weakening}}
\UnaryInf$!C, !E \fCenter !E$
\RightLabel{\LeftR{\Weakening}}
\UnaryInf$!D, !C, !E \fCenter !E$
\RightLabel{\LeftR{\lif}}
\BinaryInf$ !D, !C, (!C \land !D) \lif !E \fCenter !E$
\RightLabel{\RightR{\lif}}
\UnaryInf$!C, (!C \land !D) \lif !E \fCenter !D \lif !E$
\RightLabel{\RightR{\lif}}
\UnaryInf$(!C \land !D) \lif !E \fCenter !C \lif (!D \lif !E)$
\DisplayProof
\]
~~~

## Preserve the proof as printed, including the rule labels, succedents and premise multiplicity · line 205

~~~tex
\[
  \AxiomC{}
  \RightLabel{$\pi_1$}
  \Deduce$!B \fCenter !B$
  \RightLabel{\LeftR{\Weakening}}
  \UnaryInf$!B, !C \fCenter !B$
  \RightLabel{\LeftR{\land}}
  \UnaryInf$!B \land !C, !C\fCenter !B$
  \RightLabel{\LeftR{\land}}
  \UnaryInf$!B \land !C, !B \land !C \fCenter !B$
  \AxiomC{}
  \RightLabel{$\pi_2$}
  \Deduce$!C \fCenter !C$
  \RightLabel{\LeftR{\Weakening}}
  \UnaryInf$!B, !C \fCenter !C$
  \RightLabel{\LeftR{\land}}
  \UnaryInf$!B \land !C, !C \fCenter !C$
  \RightLabel{\LeftR{\land}}
  \UnaryInf$!B \land !C, !B \land !C \fCenter !C$
  \RightLabel{\RightR{\land}}
  \BinaryInf$!B \land !C, !B \land !C \fCenter !B \land !C$
  \RightLabel{\LeftR{\Contraction}}
  \UnaryInf$!B \land !C \fCenter !B \land !C$
  \DisplayProof
  \]
~~~

## Use the context in the text, distinct from the example below · line 25

~~~tex
menehi pilihan $\Gamma = \{(!C \land !D) \lif !E\}$,
~~~

## Retain G1c in the displayed statement · line 135

~~~tex
\[\Log{G3c} \Proves (!C \land !D) \lif !E \fCenter !C \lif (!D \lif
~~~

## The depth definition has A in the quantifier body · line 146

~~~tex
  \item Yen $!A \ident \lnot !B$, $!A \ident \lforall[x][!B]$, utawa
~~~

## The depth definition has A in the quantifier body · line 147

~~~tex
  $!A \ident \lexists[x][!B]$, mula $\depth{!A} = \depth{!B} + 1$.
~~~

## The induction example has A(x) in this body · line 178

~~~tex
  $!A \ident (!B \land !C)$, utawa $!A \ident \lforall[x][!B(x)]$.
~~~

## Keep B(x) and !B(x) in the distinct positions of the original · line 231

~~~tex
Saiki upamane $!A \ident \lforall[x][!B(x)]$.
~~~

## Keep B(x) and !B(x) in the distinct positions of the original · line 232

~~~tex
Pilih !!a{constant}~$c$ sing ora ana ing $\lforall[x][!B(x)]$.
~~~

## Keep B(x) and !B(x) in the distinct positions of the original · line 237

~~~tex
!!a{proof} kanggo $\lforall[x][!B(x)] \Sequent \lforall[x][!B(x)]$
~~~

## Keep B(x) and !B(x) in the distinct positions of the original · line 256

~~~tex
  lan $!A \ident \lexists[x][!B(x)]$.
~~~

## Keep B(x) and !B(x) in the distinct positions of the original · line 361

~~~tex
  $!A \ident \lexists[x][!B(x)]$.
~~~

## Preserve B(c) in the first depth expression · line 233

~~~tex
Mula $\depth{!B(c)} = \depth{!B(x)} < \depth{!A}$,
~~~

## Keep the stated substitution for Pi · line 317

~~~tex
lan sapisan kanggo $!D = !C$, $\Pi = !B, \Gamma$,
~~~

## The source names the constant first in the formula · line 338

~~~tex
!!a{constant}~$c$ sing ora ana ing~$\lforall[x][!B(x)]$,
~~~

## The opening uses active rather than principal · line 15

~~~tex
minangka !!{formula} utama, tulis premis aturan sing cocog ing ndhuwure,
~~~

## The opening uses active rather than principal · line 32

~~~tex
Yen gagasan iki dibaleni, kanthi $!D \lif !E$ minangka formula utama,
~~~

## Use the statement following the proof fragment · line 77

~~~tex
ing kiwa lan tengen. Nanging apa sekuen iki minangka aksioma
gumantung marang sisteme.
~~~

## Keep the statement about axioms as it stands · line 125

~~~tex
Ing \Log{G3c}, aksioma identitas minangka sekuen awujud
~~~

## Keep the two only-if conditions in the example · line 128

~~~tex
\Log{G3c} ($\Gamma = \{!D\}$; $\Delta = \{!E\}$), formula
sing padha ing loro sisih iki njamin sekuen kasebut
\emph{pancen} aksioma yen $!C$ atomik. Pecahan bukti kita
mesthi dadi bukti jangkep ing \Log{G3c} yen $!C$, $!D$,
lan $!E$ minangka !!{formula}s atomik.
~~~

## Restore the authors’ qualification · line 134

~~~tex
Kanggo mbuktèkaké
~~~

## Restore the practical conclusion and reason · line 137

~~~tex
kita njangkepi saben godhong amarga sekèn awujud $!A, \Gamma \Sequent \Delta, !A$
~~~

## Retain the unqualified comparison of depths · line 155

~~~tex
aturan logis, jerone !!{formula} utama luwih gedhe tinimbang
jerone komponen sejati, kalebu instans kuantor; formula utama
sing tetep ana ora kalebu !!{formula}s aktif sing dipecah iki.
~~~

## The authors give the empty-Delta condition and the reason for the second tree · line 272

~~~tex
Ing \Log{G1i}, suksedèn ngemot paling akèh siji !!{formula}.
Premis kapisan \LeftR{\lif} uga diowahi dadi $\Gamma \Sequent !A$,
tanpa suksedèn sisih.
Yèn derivasi identitas ing pucuk uga ana ing~\Log{G1i},
loro langkah negasi ing !!{proof} kapisan diidinaké. !!a{proof}
kapindho nganggo $!B$ lan~$\lnot !B$ ing suksedèn sing padha.
~~~

## No free-occurrence condition on the alternative proof · line 282

~~~tex
nalika $x$ ana bébas ing~$!B(x)$

~~~
