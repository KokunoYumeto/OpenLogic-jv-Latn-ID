# content/proof-theory/propositions-as-types/normalization.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 fc1313537661c9238debfc324ef8b0b3c69207347e8c849029e1feb73b91a9dd.

## Opening and scope of normalization · line 13

~~~tex
Bagean iki ngrembug terma kang tipené bener ing fragmen proposisional
kanthi $\land$, $\lor$, $\lif$, lan $\lfalse$. Kita mbédakaké relasi
beta utama $\redone[\beta]$ saka relasi konversi terma jangkep $\redone$,
kang uga makili permutasi bukti lan konversi falsitas. Wiwitané kita
nliti pangkat redex beta lokal. Normalisasi ringkih jangkep ndhèrèk saka
teorema normalisasi deduksi alami sadurungé lan korespondhensi proposisi
minangka tipe. Sipat normalisasi beta kuwat kang lumrah diandharaké
kapisah nalika ngrembug komputasi lan konfluensi.
~~~

## Definition of length · line 24

~~~tex
\begin{align*}
  \len{p} &= 0\\
  \len{\lfalse} &= 0\\
  \len{!A \land !B} &= \len{!A} + \len{!B} + 1\\
  \len{!A \lor !B} &= \len{!A} + \len{!B} + 1 \\
  \len{!A \lif !B} &= \len{!A} + \len{!B} + 1.
\end{align*}
~~~

## Types and ranks in the third equation · line 33

~~~tex
\begin{align*}
  \cutrank{(\lambd[\typeof{x}{!A}][\typeof{N}{!B}])Q} &=
  \len{!A} + \len{!B} + 1 \\
  \cutrank{\ande{i}{\andi{\typeof{M}{!A}}{\typeof{N}{!B}}}} &=
  \len{!A} + \len{!B} + 1 \\
  \cutrank{\ore{\ori{i}{!A_{3-i}}{\typeof{M}{!A_i}}}
    {\typeof{x_1}{!A_1}}{\typeof{N_1}{!C}}
    {\typeof{x_2}{!A_2}}{\typeof{N_2}{!C}}} &=
  \len{!A_1} + \len{!A_2} + 1
\end{align*}
~~~

## Maximum cut rank · line 43

~~~tex
Kerumitan terma bukti diukur kanthi redex beta utama sing paling ruwet ing terma
kasebut, lan regane $0$ yèn terma iku beta-normal:
\[
  \maxrank{M} = \max (\{0\} \cup \{\cutrank{N} | N \text{ iku subterma saka } M \text{
    lan minangka redex beta utama}\})
\]
~~~

## Substitution lemma, third case · line 57

~~~tex
\ore{x}{x_1}{P_1}{x_2}{P_2}
~~~

## Fourth case and binder · line 60

~~~tex
    $\lambd[y][P]$, sawisé milih pangiket seger yèn perlu
~~~

## Rank in the projection case · line 89

~~~tex
        dawa tipe variabel sing diganti, yaiku $\len{!A}$.
~~~

## Second case of the contraction proof · line 112

~~~tex
    utawa redex iku disalin saka argumen $Q$ lan pangkat cute luwih cilik
    miturut asumsi sing padha, utawa pangkat cute padha karo $\len{!A}$,
~~~

## Third case of the contraction proof · line 125

~~~tex
    asumsi; utawa redex iku disalin saka terma injeksi $N$ lan pangkat cute
    luwih cilik miturut asumsi sing padha; utawa pangkat cute padha karo
~~~

## Term for redex throughout the proof · line 149

~~~tex
Redèks kaya mangkono
~~~

## Question about the value of the computation and Church-Rosser property · line 184

~~~tex
Komputasi beta kang béda saka terma kang padha lan tipené bener
ngasilaké wujud normal kang padha, nganti panggantos jeneng variabel
kaiket. Relasi siji langkah $\redone[\beta]$ nduwèni normalisasi kuwat,
lan panutupan refleksif transitifé $\red[\beta]$ konfluen: yèn
$N\red[\beta]N_1$ lan $N\red[\beta]N_2$, ana $N'$ kanthi
$N_1\red[\beta]N'$ lan $N_2\red[\beta]N'$. Yèn kaloro asil iku
beta-normal, reduksi pungkasan iki njupuk nol langkah, mula kaloro wujud
normal padha nganti panggantos jeneng variabel kaiket. Mandhegé reduksi
iku ngenani relasi siji langkah, dudu panutupan refleksifé. Ing ngisor
iki kita mbuktèkaké konfluensi mung kanggo reduksi beta; ora perlu
pratelan konfluensi kanggo relasi konversi bukti jangkep kang luwih amba.
~~~

## Weak Church-Rosser property · line 199

~~~tex
\begin{prop}[Sipat Church-Rosser Ringkih kanggo reduksi beta]
Yèn $N \redone[\beta] N_1$ lan $N \redone[\beta] N_2$, ana terma $N'$ kanthi
$N_1 \red[\beta] N'$ lan $N_2 \red[\beta] N'$.
~~~

## Overlap · line 207

~~~tex
ora bisa tumpang tindih mung saweneh.
~~~

## Outcome of the projection example and end of proof · line 220

~~~tex
  iki uga direduksi dadi~$O_1'$. Yèn redex njero dumunung ing komponen
  sing dibuwang, loro urutan kasebut tetep ngasilaké komponen kapisan.
  
~~~

## Newman’s lemma · line 226

~~~tex
Yèn relasi siji langkah $\redone[\beta]$ nduwèni normalisasi kuwat
lan sipat Church-Rosser ringkih, panutupan refleksif transitifé
$\red[\beta]$ konfluen.
~~~

## Reduction sequences and indices · line 232

~~~tex
  Normalisasi kuwat saka $\redone[\beta]$ njamin yèn saben terma
  nduwèni wujud normal. Wujud normal tunggal yèn lan mung yèn $\red[\beta]$
  konfluen. Mula upamane sawijining terma $N$ nduwèni rong wujud normal
  sing béda, yaiku $N'$ lan $N''$, minangka asil saka urutan reduksi
  \begin{align*}
  N & = N_0' \redone[\beta] N_1' \redone[\beta] N_2' \redone[\beta] \dots \redone[\beta] N_k' = N' \text{ lan}\\
  N & = N_0'' \redone[\beta] N_1'' \redone[\beta] N_2'' \redone[\beta] \dots \redone[\beta] N_l'' = N''
  \end{align*}
~~~

## Common reduct · line 245

~~~tex
  ringkih ana asil reduksi bebarengan. Kanthi normalisasi kuwat, asil
  kasebut nduwèni wujud normal $N'''$, mula $N_1' \red[\beta] N'''$ lan
  $N_1'' \red[\beta] N'''$. Amarga $N' \neq N''$, salah siji saka
~~~

## Last reduction sequence · line 251

~~~tex
  $N_1$ kanthi $N \redone[\beta] N_1$ lan $N_1$ nduwèni rong wujud normal
  sing béda. Kita bisa nerusake lan ngasilaké $N \redone[\beta] N_1
  \redone[\beta] N_2 \redone[\beta] \dots$, nanging iki mokal amarga $\redone[\beta]$
  nduwèni normalisasi kuwat.
~~~
