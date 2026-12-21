# content/intuitionistic-logic/tableaux/soundness.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 1e02ed9d23ef32e391fe28a51eef70e65f709ca8b625e84549071c16aaa68343.

## The introduction names the modal case even in the intuitionistic chapter. · line 32

~~~tex
  Kanggo ngetrapake strategi iki ing kasus intuisionistik, definisi
~~~

## Preserve the two items in the introductory statement. · line 34

~~~tex
  lan interpretasi prefiks. Kanthi definisi iku, buktine langsung.
~~~

## The definition relates a prefix to its single immediate extension. · line 42

~~~tex
  lan sawijining ekstensine $\sigma.{*}$ loro-lorone ana ing~$P$,
  mula $Rf(\sigma)f(\sigma.{*})$.
~~~

## Restore the enumeration and both properties used in the author's observation. · line 54

~~~tex
Mula, saben $\sigma$ lan $\sigma.{*}$ ana ing~$P$, kita nduweni
$Rf(\sigma)f(\sigma.{*})$; kasus ekstensi kosong uga kasimpulake saka
refleksivitas~$R$.
~~~

## The proof omits the prefix on the signed constant, although the statement includes it. · line 78

~~~tex
  ngemot $\sFmla{\True}{\lfalse}[\sigma]$ ora bisa dicukupi.
~~~

## Keep the reference to both, then the conditional. Preserve the printed relation and the repeated value at sigma. · line 80

~~~tex
  Upamane ana model~$\mModel{M}$ lan interpretasi~$f$ saka
  $P(\Gamma)$. Yen $\mSat{M}{!A}[f(\sigma)]$, miturut
  \olref[sem][rel]{prop:true-monotonic}, amarga
  $Rf(\sigma)f(\sigma.{*})$, kita entuk
  $\mSat{M}{!A}[f(\sigma.{*})]$. Mula ora bisa nduweni
~~~

## The statement has no constraint on a common root prefix or explanation of a branch invariant. · line 91

~~~tex
  Yen kabeh !!{formula}s ing $\Gamma$ nganggo prefiks~$1$ lan $\Gamma$ nduweni !!{tableau} katutup, $\Gamma$ ora bisa dicukupi.
\end{thm}
Asumsi wiwitan nganggo prefiks oyod kang padha miturut aturan penyiapan; iki njamin invarian cabang kang digunakake ing bukti.
~~~

## Remove the added argument about initial segments of prefixes. · line 109

~~~tex
Ing tableau kang kawangun miturut aturan, kabeh asumsi wiwit ing
prefiks oyod lan prefiks anyar tansah anak langsung saka prefiks
kang wis digunakake. Mula saben cabang ngemot kabeh bagean wiwitan
ora kosong saka saben prefikse.

~~~

## Keep the displayed exercise without an added prefix. · line 151

~~~tex
  $\sFmla{\False}{!B \lor !C}[\sigma] \in \Gamma$: Latihan.
~~~

## The goal adds one signed implication at the new prefix. · line 160

~~~tex
  $\mSat/{M}{!B \lif !C}[f(\sigma)]$. Kita kudu nuduhake yen
  $\Gamma \cup \{\sFmla{\True}{!B}[\sigma.n], \sFmla{\False}{!C}[\sigma.n]\}$
~~~

## The argument uses the one-step relation. Keep the alternative ancestor argument apart. · line 169

~~~tex
  $Rf'(\sigma)f'(\sigma.n)$. Saben prefiks leluhur saka prefiks anyar
  uga leluhur saka prefiks induke; transitivitas banjur menehi
  akses saka citra saben leluhur iku menyang donya anyar. Ora ana
  prefiks turunan saka prefiks anyar kang wis digunakake, amarga
  cabang ngemot kabeh bagean wiwitan ora kosong saka prefikse.
  Mula $f'$ iku interpretasi saka $P(\Gamma) \cup \{\sigma.n\}$.
~~~

## Retain the same single implication in the conclusion. · line 179

~~~tex
  $\Gamma \cup \{\sFmla{\True}{!B}[\sigma.n], \sFmla{\False}{!C}[\sigma.n]\}$.
~~~

## The authors introduce inferences with two premises here. · line 181

~~~tex
Saiki ayo nimbang aturan inferensi kang mecah cabang dadi loro.
~~~

## Use the syntactic sign in the last sentence of the proof as printed. · line 222

~~~tex
  mesthi nduweni $\Gamma \Entails !A$.
~~~
