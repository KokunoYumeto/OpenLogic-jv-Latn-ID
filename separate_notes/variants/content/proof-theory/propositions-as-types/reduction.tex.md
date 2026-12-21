# content/proof-theory/propositions-as-types/reduction.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 9d69fab3436321089f95e514886595ae719589042548c7394cb491e698aaa0fc.

## Keep the exact operands, indices and reduction arrow in the text · line 99

~~~tex
\begin{gather*}
  \dcase{\inj[!A_{3-i}]{i}{M}}{x_1}{N_1}{x_2}{N_2} \redone[\beta] \Subst{N_i}{M}{x_i}
\end{gather*}
~~~

## Keep the exact operands, indices and reduction arrow in the text · line 134

~~~tex
\begin{gather*}
  (\lambd[\typeof{x}{!A}][N]M)
  \redone[\beta] \Subst{N}{M}{x}
\end{gather*}
~~~

## Keep the order and bracing of the injection arguments · line 60

~~~tex
nggunakake $\pair{N}{M}$, $\proj{i}{N}$, $\inj[!A]{i}{N}$,
~~~

## Give the source statement without adding a condition on the major premise · line 13

~~~tex
Ing !!{derivation}s dedhuksi alami, aturan !!{introduction} kang konklusiné langsung dienggo
minangka premis utama aturan !!{elimination} kang cocog iku dalan mubeng sing bisa ``direduksi''.
~~~

## Keep the closing reference to redexes and put the new definitions outside · line 61

~~~tex
$\dcase{N}{x_1}{M_1}{x_2}{M_2}$, lan $\abort{!A}{N}$.
Kita nulis $\redone[\beta]$ kanggo panutupan kompatibel saka telung
kontraksi beta utama: aplikasi abstraksi, proyeksi pasangan, lan analisis
kasus injeksi. Konstruktor abort ora nduwèni kontraksi beta ing oyod.
Relasi tanpa tandha $\redone$ nuduhaké relasi kang luwih amba kang
dipindhah saka konversi bukti \Log{N2i} proposisional, kalebu konversi
permutasi lan falsitas. Mula saben langkah beta iku langkah~$\redone$,
nanging kosokbalèné durung mesthi. Kabèh substitusi lan konversi ora
nangkep variabel bébas, kanthi ngganti jeneng variabel kaiket yèn perlu.
~~~

## Use the exact original description of substitution · line 105

~~~tex
variabel~$x$ ing $M$ nganggo~$N_i$, kanthi ngganti jeneng variabel
kaiket dhisik yèn perlu supaya variabel bébas ora kacekel.
~~~

## Restore delta as the name of the proof · line 183

~~~tex
Yèn terma bukti saka sakabèhé bukti introduksi disjungsi, $\delta_1$,
~~~

## Keep beta reduction at subterms · line 194

~~~tex
marang sub-!!{proof} sing pungkasané dalan mubeng. Saben relasi konversi terma kang dinyatakaké katutup tumrap
panggantos subterma. Yèn $N$ iku
~~~

## Keep both occurrences of M_2 · line 198

~~~tex
nulis $M \redone M'$. Yèn ana urutan $M = M_1 \redone M_2 \redone
~~~

## Use the final definition with no second notion of normality · line 202

~~~tex
Tulisen $\red[\beta]$ kanggo nol utawa luwih langkah beta. Terma
diarani \emph{beta-normal} yèn ora ana langkah $\redone[\beta]$
kang bisa ditrapaké. Bukti, utawa terma kang cocog, diarani
\emph{normal jangkep} yèn ora ana konversi bukti jangkep kang bisa
ditrapaké; kanggo terma, iki ateges ora ana langkah $\redone$.
Pangertèn loro iki béda nalika ana konversi permutasi utawa falsitas.
~~~
