# content/first-order-logic/tableaux/derivations.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 4d054d2ad1110ab7088f45b43217baa577a97c346e2e5afb23e9013699b3578e.

## Define the finite tree by the two stated requirements. The extra construction by completed steps and cases for cut and identity are separate. · line 25

~~~tex
$\sFmla{S_n}{!A_n}$, kanthi $n \geq 1$ lan saben $S_i$ iku
$\True$ utawa $\False$, yaiku wit winates saka !!{signed formula}s
kang dibangun kanthi cara iki.
\begin{enumerate}
\item Wiwitana nganggo sawijining cabang tunggal kang isiné $n$
  asumsi mau kanthi urut, siji ing sangisoré liyané.
\item Tindakna sawatara langkah, bisa uga tanpa langkah tambahan.
  Ing saben langkah, pilih salah siji cabang lan trapna sawijining
  aturan inferensi ing pungkasan cabang iku. Saben langkah nambahaké sakabèhing formula kang diwajibaké
  déning aturan mau. Yèn aturan mbutuhaké pamisahan, tambahna
  cabang loro-loroné. Gunakna kabeh !!{signed formula}s kang dibutuhake
  ing cabang ndhuwuré (ora ana kanggo \Cut{}\iftag{FOL}{ utawa
  refleksivitas identitas, lan loro kanggo substitusi identitas}{}).
~~~

## Keep the two opposite signs as the closure criterion. No extra cases for truth constants. · line 40

~~~tex
yen ngemot $\sFmla{\True}{!A}$ lan~$\sFmla{\False}{!A}$ bebarengan\iftag{prvTrue}{,
utawa ngemot $\sFmla{\False}{\ltrue}$}{}\iftag{prvFalse}{,
utawa ngemot $\sFmla{\True}{\lfalse}$}{}, lan \emph{bukak} yen ora mangkono. !!^a{tableau} kang saben cabange
~~~

## Keep the example about every set of assumptions and the necessary condition using a pair, without added restrictions on size. · line 49

~~~tex
  Saben dhaptar winates kang ngemot saora-orané siji asumsi wis dadi
  !!a{tableau}, nanging umume
  ora katutup. (Tableau kasebut katutup persis nalika asumsi wis ngemot
  salah siji konfigurasi panutup kang nembe kasebut.)
~~~

## The rule acts on a signed formula. The authors then refer to an occurrence of A. · line 58

~~~tex
  sembarang cabang kang ngemot kedadéan $\sFmla{S}{!A}$ kang dikenani
~~~

## Keep the observation that the rule applies to only one of the additional signed formulas. The diagram itself is unchanged. · line 86

~~~tex
  Ngetrapaké $\TRule{\True}{\lnot}$ marang $\sFmla{\True}{\lnot !A}$ ing larik~$3$ ngasilaké !!{tableau} katutup iki:
~~~
