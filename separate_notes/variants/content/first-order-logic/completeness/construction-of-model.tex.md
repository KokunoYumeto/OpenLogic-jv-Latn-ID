# content/first-order-logic/completeness/construction-of-model.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 c418b8899b459ff1c45c7006157a054d6667fac5e19cfc9c124b62cf0d7801e5.

## End of the lemma on evaluating a term · line 83

~~~tex
model terma ing \olref{defn:termmodel}, banjur kanggo saben terma katutup
~~~

## Quantification in the proof of the existential case · line 142

~~~tex
    ing~$\Lang{L}$, iki bener yen lan mung yen ana pamasangan variabel~$s$ lan
~~~

## Assignment in the proof of the universal case · line 156

~~~tex
    ing~$\Lang{L}$, mula kanggo saben terma katutup~$t$ ana pangaji variabel $s$ kanthi $s(x)=t$,
    lan saben pangaji menehi sawijiné terma katutup~$t$ minangka
    nilai $s(x)$.
~~~

## Additional biconditional case between implication and the quantifiers · line 260

~~~tex
\tagitem{prvIff}{%
\iftag{probIff}{%
  \indcase!{!A}{!B \liff !C}{}}{%
  \indcase{!A}{!B \liff !C}
    {Miturut aturan proposisional lan
    \olref[ccs]{prop:ccs}\olref[ccs]{prop:ccs-prov-in}, bebarengan karo
    \olref[ccs]{prop:ccs}\olref[ccs]{prop:ccs-if} kanggo loro implikasi,
    $(!B\liff !C)\in\Gamma^*$ yen lan mung yen $!B$ lan $!C$
    kalorone kalebu ing~$\Gamma^*$ utawa kalorone ora kalebu.
    Miturut hipotesis induksi, iki lumaku yen lan mung yen $!B$ lan $!C$
    nduwèni nilai bebener kang padha ing
    \iftag{FOL}{$\Struct{M(\Gamma^*)}$}{$\pAssign{v(\Gamma^*)}$},
    yaiku persis syarat panyukupan kanggo $!B\liff !C$.}}}{}


~~~

## Last sentence in the universal case · line 284

~~~tex
      mung yen $\lforall[x][!B(x)] \in \Gamma^*$.}}}{}
~~~

## Language in the term model definition · line 41

~~~tex
saka !!{sentence}s ing basa~$\Lang L$. Basa iki ngemot saora-orané siji terma katutup,
kaya ing ekspansi Henkin. \emph{Model terma}~$\Struct
~~~

## Opening of the induction · line 182

~~~tex
Kita mbuktekaké rong arah bebarengan kanthi induksi miturut cacah konektif lan kuantor ing $!A$,
sawisé cekakan dijembaraké. Ing kasus kuantor, ngganti variabel
nganggo terma katutup ora nambah cacah simbol logis ing matriks,
mula saben instansi bisa nganggo hipotesis induksi.
~~~

## Universal case in the proof of the truth lemma · line 265

~~~tex
      lan mung yen $\Sat{M(\Gamma^*)}{!B(t)}$ kanggo kabeh terma
      katutup~$t$ (\olref{prop:quant-termmodel}). Miturut hipotesis
~~~

## Quantified case in the proof of the truth lemma · line 268

~~~tex
      kabeh terma katutup~$t$; miturut
~~~

## Quantified case in the proof of the truth lemma · line 277

~~~tex
      terma katutup~$t$ (\olref{prop:quant-termmodel}). Miturut hipotesis
~~~

## Quantified case in the proof of the truth lemma · line 279

~~~tex
      paling ora siji terma katutup~$t$. Miturut
~~~

## Retain the predicate clause as printed without a new exception for identity · line 55

~~~tex
\item Yen $R$ minangka !!{predicate} saliyané identitas kanthi $n$ panggonan, mula
~~~

## The introductory condition of the truth lemma mentions only the absence of identity · line 175

~~~tex
\ollabel{lem:truth} \iftag{FOL}{Upamana $!A$ minangka ukara kang ora ngemot~$\eq$. Banjur}{}
~~~
