# content/incompleteness/arithmetization-syntax/proofs-in-ax.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 74333a274c535e8361ca492af03a4f3391eb97f7e7d79c3fed593f1dd27a423b.

## The original test of the schema uses Sent twice. · line 90

~~~tex
  \begin{multline*}
  \fn{IsAx}_{!B \lif (!C \lif !B)}(n) \defiff
    \bexists{b< n}{\bexists{c < n}{
      \fn{Frm}(b) \land \fn{Frm}(c) \land {}\\
      n = \Gn{(} \concat b \concat \Gn{\lif} \concat \Gn{(}
      \concat c \concat \Gn{\lif} \concat b \concat \Gn{))}}}.
  \end{multline*}
~~~

## Retain both bounds and the concatenation as printed, including the break. · line 105

~~~tex
  \begin{multline*}
    \fn{MP}(d, i) \defiff \bexists{j < i}{\bexists{k < i}{
      (d)_k = \Gn{(} \concat (d)_j
      \concat \Gn{\lif} \concat (d)_i \concat \Gn{)}}}
  \end{multline*}
~~~

## Use the exclusion in the enumerated condition below, which refers to B only. · line 115

~~~tex
  lan $c$ ora ana ing~$!B$ utawa~$!A(x)$. Iki lumaku yen lan mung yen
~~~

## Use the token for a sentence as in the original. · line 117

~~~tex
  \item ana !!a{formula}~$!B$ lan
~~~

## The formula has a single free variable. · line 118

~~~tex
  \item !!a{formula}~$!A(x)$ lan variabel~$x$,
~~~

## The last condition in the list names B. · line 123

~~~tex
  \item kang ora ana ing~$!B$ utawa~$!A(x)$.
~~~

## Keep the printed bound for a. Separate the added argument by cases about choosing a new constant. · line 127

~~~tex
  wilangan G\"odel saka formula ing baris~$i$. Yen $x$ ana bebas ing
  $!A(x)$, kode konstanta~$c$ luwih cilik tinimbang kode premis ing baris~$j$.
  Yen ora, kita bisa milih konstanta anyar $\Obj c_d$, amarga kabeh indeks
  simbol ing bukti kurang saka~$d$. Mula $c<1+\Gn{\Obj c_d}$ cukup ing
  rong kasus iki:
~~~

## Use the original QR bounds, Sent and Subst tests and the single symbol condition. Keep the alternative formula separately. · line 132

~~~tex
  \begin{multline*}
    \fn{QR}_1(d, i) \defiff
    \bexists{j<i}{}\bexists{b < (d)_i}{}\bexists{x < (d)_i}{}\\
    \bexists{a < (d)_i}{}\bexists{c < 1+\Gn{\Obj c_d}}{(}
        \fn{Frm}(a) \land \fn{Var}(x) \land \fn{Const}(c) \land {}\\
        (d)_i = \Gn{(} \concat b \concat \Gn{\lif}
        \concat \Gn{\lforall} \concat x \concat a
        \concat \Gn{)} \land {}\\
        (d)_j = \Gn{(} \concat b \concat \Gn{\lif}
        \concat \fn{Subst}(a,c,x) \concat \Gn{)} \land {}\\
        \fn{Frm}(b) \land {}
        \bforall{k < \len{b \concat a}}{(b \concat a)_k \neq (c)_0}).
  \end{multline*}
~~~

## Keep the printed order of terms and the test for the sole free variable. Preserve the final comparison against c. · line 145

~~~tex
  Ing kene kita nganggep $c$ lan $x$ minangka wilangan G\"odel
  saka konstanta lan variabel kang dianggep suku (dudu kode
  simbule). Kita mriksa yen $!B$ lan $!A(x)$ iku formula, lan mesthekake yen
  $c$ ora ana ing $!B$ utawa $!A(x)$ kanthi mbutuhake saben simbol ing
  rong formula iku béda karo simbol kang kodéné~$(c)_0$.
~~~

## Deriv is defined by a bounded universal alone. Separate the additional Seq test, the positive length test and their explanation. · line 155

~~~tex
  \begin{multline*}
  \fn{Deriv}(d) \defiff \fn{Seq}(d) \land \len{d}>0 \land {}\\
  \bforall{i < \len{d}}{(\fn{Frm}((d)_i) \land
    [\fn{IsAx}((d)_i) \lor \fn{MP}(d,i) \lor \fn{QR}(d, i)])}
  \end{multline*}
Seq nguji kode rerangken sah, yaiku nol utawa siji kanggo rerangken kosong, utawa produk pangkat positif prima wiwit kapisan tanpa bolong. Tes iki rekursif primitif. Saben baris kudu awujud formula sadurungé aturan modus ponens ditrapaké.
~~~

## The statement defines the relation using a derivation from Gamma. The conditional form is introduced later. · line 177

~~~tex
``$x$ iku kode saka !!a{derivation}~$\delta$ kanggo kondisional kang disusun nengen kanthi konsekuen $!A$
lan urutan anteseden winates saka~$\Gamma$, kang diturunake tanpa asumsi, lan $y$ iku wilangan G\"odel saka~$!A$''
~~~

## Keep the statement repeated at the start of the proof. · line 188

~~~tex
kode saka !!a{derivation} tanpa asumsi kanggo kondisional kang disusun nengen kanthi konsekuen~$!A$ lan urutan anteseden winates saka $\Gamma$.
~~~

## The authors describe testing against Gamma directly before proceeding to the deduction theorem. · line 196

~~~tex
nggatekake syarat yen konstanta~$c$ ora kena ana ing himpunan winates
asumsi kang digunakake saka~$\Gamma$. Himpunan winates iki bisa dikode lan
dipriksa langsung, nanging luwih gampang nggunakake $\fn{Deriv}$ lan teorema
~~~

## The extra discussion of certificates is separate from the proof. · line 234

~~~tex
Sertifikat iki awujud derivasi kondisional tanpa asumsi mbukak. Teorema deduksi njamin yen derivasi mau ana yen lan mung yen $\Gamma\Proves !A$. Tesé mriksa kode rerangken anteseden sah, ukara target lan derivasi kang isi.

~~~

## Keep the printed n index, Cond with three arguments, sequence bound and membership test. Retain the translated intertext. · line 216

~~~tex
\begin{align*}
  \fn{hCond}(s, y, 0) & = y \\
  \fn{hCond}(s, y, n+1) & = \Gn{(} \concat (s)_n \concat \Gn{\lif}
  \concat \fn{hCond}(s, y, n) \concat \Gn{)}\\
  \fn{Cond}(s, y) & = \fn{hCond}(s, y, \len{s})\\
  \intertext{Mula kita bisa netepake $\Prf[\Gamma](x, y)$ dening}
  \Prf[\Gamma](x, y) & \defiff \fn{Sent}(y) \land \len{x}>0 \land {}\\
  &\bexists{s < \fn{sequenceBound}(x,x)}{(\fn{Seq}(s) \land {}} \\
  &\qquad (x)_{\len{x}-1} = \fn{Cond}(s,y) \land {} \\
  &\qquad\bforall{i<\len{s}}{(s)_i \in \Gamma} \land {} \\
  &\qquad\fn{Deriv}(x)).
\end{align*}
~~~
