# content/proof-theory/propositions-as-types/type-preservation.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 7195fd470910963161b220822701eef2961293786a304aa520dafc438af3ad4d.

## Translate the claim about beta conversion with its precise scope · line 17

~~~tex
!!a{proof} ing \Log{tN3i}. Amarga aturan konversi terma $\lambd$
nggambarake konversi reduksi lan permutasi !!{proof}s kanthi pas,
ana akibat wigati: tipe terma $\lambd$ relatif marang konteks~$\Gamma$
tetep padha sawise konversi reduksi utawa permutasi. Sipat iki diarani
\emph{panglèstarèn tipe}. Konversi ing kéné nyakup kontraksi beta, permutasi aturan eliminasi, lan
konversi falsitas. Mula tipe uga dilestarèkaké déning subrelasi reduksi beta.
~~~

## Preserve the subterm hypothesis · line 31

~~~tex
  \Sequent N : !A$, kita bisa netepake pratelan iki: yèn $M$ iku
  kedadéan subterma saka~$N$, $\delta$ ngandhut sub-!!{proof}~$\delta_1$
~~~

## Name the reduction in the proof · line 35

~~~tex
  ngetrapaké konversi marang $\delta_1$, kita ngasilake
~~~

## Translate reductum · line 37

~~~tex
  Kanthi mriksa konversi \Log{tN3i}, $M'$ iku asil konversi saka~$M$.
~~~

## Preserve the check left to the reader. Separate the added weakening, variable, permutation and disjunction arguments. · line 90

~~~tex
  $\beta$ marang terma bukti saka !!{proof} ing kiwa. Ganti jeneng
  variabel kaiket dhisik supaya variabel sing diuculake anyar tumrap
  konteks njaba, lan pangiket njero anyar tumrap konteks njaba lan terma pangganti.
  Induksi marang dhuwure~$\delta_2$ nuduhake yen saben aksioma
  $\Gamma' \Sequent x:!B_1$ ing~$\delta_2$ diganti nganggo
  !!{proof}~$\delta_3$ saka $\Gamma \Sequent M:!B_1$, sing diwenehi
  pelemahan supaya cocog karo konteks lokal sing isih ana sawisé
  variabel sing diuculake dibusak, yaiku
  $\Gamma'\setminus\{x:!B_1\}$. Busak $x:!B_1$ saka saben konteks
  kang kena pangowahan. Aksioma variabel liyane tetep,
  lan saben aturan introduksi utawa eliminasi njaga tipe asile;
  syarat variabel anyar nyegah pangcekelan ing abstraksi lan cabang
  kasus. Iki ngasilake !!a{proof} $\Subst{\delta_2}{\delta_3}{x:!B_1}$
  saka $\Gamma \Sequent \Subst{N}{M}{x} : !B_2$.
  Ing kontraksi disjungsi, pilih bukti cabang sing cocog karo indeks
  injeksi lan substitusikaké bukti terma muatan kanggo asumsi cabang
  sing diuculaké. Lemma substitusi ing ndhuwur njaga tipe asil.
  Ing permutasi, pindhahna eliminasi njaba menyang saben cabang
  saka eliminasi disjungsi. Jeneng pangiket cabang dipilih seger,
  lan premis tambahan saka eliminasi njaba diweakaké menyang konteks
  saben cabang. Loro cabang asil nduwèni tipe konklusi eliminasi njaba
  sing padha. Eliminasi disjungsi banjur menehi konklusi mau ing
  konteks sadurungé.
~~~

## Use beta reduction in the progress conclusion · line 121

~~~tex
nganggo asil konversiné, asil sing cocog saka ngetrapaké konversi
marang~$\delta$ iku !!a{proof} saka $\Gamma \Sequent N' : !A$.
Mula saben terma $\lambd$ sing tipene bener lan durung awujud normal
nduwèni langkah konversi terma.
~~~

## Preserve the subject of the last sentence · line 127

~~~tex
Kemajuan lan panglèstarèn tipe njamin yen konversi terma $\lambd$ kang ditetepaké
~~~
