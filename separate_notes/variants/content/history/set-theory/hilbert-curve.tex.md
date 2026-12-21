# content/history/set-theory/hilbert-curve.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 4bf052c5be349050a4ebc50a3de69d39f33f8ae39ca0eaa3b7b12ad934fe1416.

## Chapter in the opening reference. · line 9

~~~tex
Ing pérangan \olref[pathology]{sec}, wis kita sebutaké yèn buktiné Cantor
~~~

## Use the authors’ pointwise limit, grid diagonal and maximum distance argument, including the printed input set. Keep the alternative parametrization, limit proof and comments separate. · line 102

~~~tex
Kita netepaké parameterisasiné kanthi cetha. Wènèhana nomer marang
$4^n$ petak kisi katutup manut urutan kang diliwati ing gambar minangka
$C_{n,0},\ldots,C_{n,4^n-1}$. Urutan iki bisa ditetepaké kanthi rekursif:
wiwiti saka kothak satuan ing tataran $0$, lan ing saben tataran sambungna
papat citra saka dhaptar terurut sadurungé, kanthi urut, miturut
\begin{align*}
 S_0(u,v)&=(v/2,u/2), & S_1(u,v)&=(u/2,(v+1)/2),\\
 S_2(u,v)&=((u+1)/2,(v+1)/2), & S_3(u,v)&=(1-v/2,(1-u)/2).
\end{align*}
Mula papat anak saka saben petak dumunung kanthi urut jejer, lan petak
kang jejer nduwèni sisih bebarengan.

Pasangna petak $C_{n,j}$ karo interval parameter katutup
$I_{n,j}=[j/4^n,(j+1)/4^n]$, lan tetepna $h_n((j+1/2)/4^n)$ padha karo
titik tengah petak iku. Ing parameter $0$, gunakna $(2^{-(n+1)},0)$
kanggo $n$ ganjil lan $(0,2^{-(n+1)})$ kanggo $n$ genep; ing $1$,
gunakna pencerminané tumrap garis tengah vertikal kothak. Iki pucuk-pucuk
njaba saka rong segmen !!{colorC} ing gambar. Tindakna interpolasi linear
ing antarané nilai-nilai kang wis ditemtokaké kanthi urut iki.
Pilihan iki netepaké pemetaan poligonal kontinu $h_n$ kang jaluré pas
kaya ing gambar.

Kanggo saben $m\geq n$, $h_m(I_{n,j})\subseteq C_{n,j}$.
Pancen, kabèh titik tengah petak kang luwih alus lan kalebu interval iki
ana ing $C_{n,j}$. Ing pucuk kang dienggo bareng karo interval sabanjuré,
garis panyambung antarané titik tengah petak alus kang jejer ketemu
sisih bebarengan ing titik tengahé, kang ana ing wates $C_{n,j}$.
Ing $0$ lan $1$, pucuk !!{colorC} ana ing petak kapisan lan pungkasan.
Sipat konveks saka petak katutup banjur mènèhi inklusi kang dikarepaké.
Iki uga ngrampungaké parameter kang ana ing wates antarané petak.

Mula, kanggo kabèh $x\in\unitline$ lan $m\geq n$,
\[
 \|h_m(x)-h_n(x)\|\leq\sqrt{2}\,2^{-n}.
\]
Rerangken iki Cauchy kanthi seragam, mula kelengkapan $\Real^2$
mènèhi limit $h(x)=\lim_n h_n(x)$, kanthi
$\sup_x\|h(x)-h_n(x)\|\leq\sqrt{2}\,2^{-n}$.
Dadi limit ana lan konvergensiné seragam.

Saiki kita nuduhaké yèn kurva iki ngebaki bidang. Nalika nggambar
kurva $h_n$, kita masang kisi $2^n \times 2^n$ ing $\unitsquare$.
Miturut téoréma Pythagoras, dawa diagonal saben petak kisi yaiku:
\[
\sqrt{\left(\nicefrac{1}{2^{n}}\right)^2+\left(\nicefrac{1}{2^{n}}\right)^2} = 2^{(\frac{1}{2}-n)}
\]
lan $h_n$ ngliwati titik tengah saben petak kisi.
Kanggo titik tujuan $p\in\unitsquare$, pilih petak kang ngemot titik iku
lan tetepna $x_n$ minangka parameter titik tengah petak kasebut.
Mula $\|h_n(x_n)-p\|\leq\sqrt{2}\,2^{-n}$.
Argumèn kontinuitas ing ngisor iki nuduhaké yèn $h$ kontinu.
Amarga kekompakan $\unitline$, ana subrerangken $x_{n_k}$ kang nyedhaki
$x\in\unitline$. Mula
\[
 \|h(x)-p\|\leq
 \|h(x)-h(x_{n_k})\|+
 \|h(x_{n_k})-h_{n_k}(x_{n_k})\|+
 \|h_{n_k}(x_{n_k})-p\|\longrightarrow0.
\]
Suku kapisan nyedhaki nol amarga kontinuitas, lan rong suku liyané
amarga wates seragam lan wates kisi. Dadi $h(x)=p$, mula saben titik
ing kothak nduwèni praimaji: $h$ ngebaki bidang.
(Argumèn fungsi ing limit iki kalebu interval satuan, dudu kothak satuan.)
(Pambuktèn yèn kurva wates ngebaki bidang mbutuhaké kontrol parameterisasi lan limit. Saya cedhaké gambar marang saben titik waé durung cukup.)
~~~

## Preserve the informal description, open section, circle, largest open part and same-cell explanation. No substitute proof of continuity or concluding note. · line 177

~~~tex
Definisi iki cukup gampang dibayangaké: kurva yaiku pemetaan kontinu
saka interval satuan menyang bidang $\Real^2$. Fungsi $h$ pancèn pemetaan
saka $\unitline$ menyang $\Real^2$. Dadi kita mung kudu nuduhaké yèn $h$
kontinu. Kontinuitas wis ditetepaké ing \olref[limits]{sec} nganggo notasi
$\epsilon$/$\delta$. Tetepna sembarang $x_0\in\unitline$ lan $p=h(x_0)$.
Kanggo saben $\epsilon>0$, kita kudu nemu $\delta>0$ saéngga saben
$x\in\unitline$ kang nyukupi $|x-x_0|<\delta$ uga nyukupi
$\|h(x)-p\|<\epsilon$.
(Glos kurva ateges pemetaan menyang bidang, ora kudu surjektif marang sakabèhing bidang. Iki cocog karo definisi formal ing ndhuwur.)

Pilih $n$ kang cukup gedhé saéngga $\sqrt{2}\,2^{-n}<\epsilon/3$.
Amarga pemetaan poligonal $h_n$ kontinu, pilih $\delta>0$ saéngga
$|x-x_0|<\delta$ njalari $\|h_n(x)-h_n(x_0)\|<\epsilon/3$.
Wates seragam saiki mènèhi
\[
 \|h(x)-h(x_0)\|
 \leq\|h(x)-h_n(x)\|+\|h_n(x)-h_n(x_0)\|
       +\|h_n(x_0)-h(x_0)\|<\epsilon.
\]
Lingkungan iki relatif marang $\unitline$, mula bukti kang padha uga
nyakup $x_0=0$ lan $x_0=1$. Kanthi géometris, rong galat seragam asalé
saka petak kisi kang cilik, lan kontinuitas siji panyedhakan poligonal
ngontrol galat ing tengah. Dadi $h$ iku kurva kontinu.
(Nemokaké sawatara interval kang asilé cedhak marang titik tujuan ora padha karo njamin kontinuitas ing saben titik domain. Bukti ing ndhuwur njamin kontinuitas kanthi wates seragam lan kontinuitas panyedhakan poligonal.)
~~~
