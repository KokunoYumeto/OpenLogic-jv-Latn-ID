# content/first-order-logic/tableaux/provability-consistency.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 49cb9318f31302e993a09ca2e68096f9f4ec58bec800d4054c7bf8f350a9535e.

## Keep n at the end of the first list, and m in the display. · line 26

~~~tex
  =\{!C_1, \dots, !C_m\} \subseteq \Gamma$ saengga
~~~

## Keep the extra instruction to rename eigenconstants outside this proof. · line 33

~~~tex
  nduwèni !!{tableau}s katutup. \iftag{FOL}{Sadurungé nyambungaké tableau siji lan sijiné,
gantinen saben eigenkonstanta kanthi seragam nganggo konstanta anyar
kang ora tinemu ing gabungan asumsi utawa ing formula kang dienggo
ing aturan \Cut{}. Amarga asumsi wiwitan ora ngemot eigenkonstanta
mau, asumsi kasebut tetep. Kabèh panganggoné aturan lan panutupan
cabang uga tetep sah.}{}
~~~

## Keep the extra instruction to rename eigenconstants outside this proof.

~~~tex
\iftag{FOL}{Sadurungé nyambungaké tableau siji lan sijiné,
gantinen saben eigenkonstanta kanthi seragam nganggo konstanta anyar
kang ora tinemu ing gabungan asumsi utawa ing formula kang dienggo
ing aturan \Cut{}. Amarga asumsi wiwitan ora ngemot eigenkonstanta
mau, asumsi kasebut tetep. Kabèh panganggoné aturan lan panutupan
cabang uga tetep sah.}{}

~~~

## Restore the proof of the converse by removing the first assumption and the results of applying the negation rule to it, then considering how each branch closed. Keep the alternative cut proof separately. · line 66

~~~tex
Kosok baliné, upamakna ana !!{tableau} katutup kanggo himpunan
kapindho. Wiwitana nganggo asumsi kapisan mau.
Banjur trapna \Cut{} ing $\lnot !A$. Ing cabang $\sFmla{\True}{\lnot !A}$,
kabèh asumsi !!{tableau} katutup mau wis cumawis. Sambungna pérangan
ing sangisoré asumsi-asumsiné kanthi tetep nganggo kabèh
!!{signed formula}s lan panganggoné aturan. Saben cabang kang
dihasilaké katutup. Ing cabang $\sFmla{\False}{\lnot !A}$, aturan
$\TRule{\False}{\lnot}$ mènèhi $\sFmla{\True}{!A}$. Cabang iki
katutup amarga ana asumsi wiwitan $\sFmla{\False}{!A}$. Dadi
himpunan kapisan uga nduwèni !!{tableau} katutup.
~~~

## Use the assumption, the argument of the rule, and n+1 as printed. Preserve the earlier alternative separately. · line 94

~~~tex
  nduwèni tableau katutup. Wiwitana nganggo $\sFmla{\True}{\lnot !A}$
  banjur $\sFmla{\True}{!B_1},\dots,\sFmla{\True}{!B_n}$.
  Trapna $\TRule{\True}{\lnot}$ marang $\sFmla{\True}{\lnot !A}$ ing larik~$1$
  kanggo ngasilaké $\sFmla{\False}{!A}$ ing larik~$n+2$. Balèni
  langkah-langkah tableau lawas, kanthi ngarahaké saben rujukan
  marang formula ing larik~$1$ lawas menyang larik~$n+2$.
  Yèn tableau lawas katutup, tableau anyar uga katutup. Iki nuduhaké
~~~

## Follow the right side of the combined tableau through the original case split and final statement on inherited signed formulas. There is no second cut here. · line 139

~~~tex
  Ing sisih tengen, kang wis ngemot $\sFmla{\False}{!A}$, trapna
  \Cut{} ing $\lnot !A$. Ing cabang $\sFmla{\True}{\lnot !A}$, kabèh
  asumsi !!{tableau} kapindho wis cumawis. Sambungna pérangan
  !!{tableau} mau ing sangisoré asumsi-asumsiné kanthi tetep nganggo
  kabèh !!{signed formula}s lan panganggoné aturan ing pérangan mau.
  Saben cabang kang diasilaké katutup. Ing cabang
  $\sFmla{\False}{\lnot !A}$, trapna $\TRule{\False}{\lnot}$ kanggo
  ngasilaké $\sFmla{\True}{!A}$, kang nutup cabang iki amarga ana
  $\sFmla{\False}{!A}$. Dadi loro sisih \Cut{} wiwitan katutup,
  nuduhaké yèn $\Gamma$ ora konsisten.
~~~
