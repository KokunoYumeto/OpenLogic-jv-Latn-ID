# content/proof-theory/cut-elimination/ce-topmost.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 f6a85c609e0291bc038ed54b4d8bcdda1f79eae150bf92ca8c70f66fc5b52311.

## Follow the actual displayed tree, including the comma following Gamma · line 175

~~~tex
\[
\AxiomC{}
\RightLabel{$\pi_1'$}
\Deduce$\Gamma, \Pi \fCenter \Delta', !D, \Lambda, !A$
\AxiomC{}
\RightLabel{$\pi_3'$}
\Deduce$!A, \Gamma, \Pi \fCenter \Delta', !D, \Lambda$
\RightLabel{\CutCS}
\BinaryInf$\Gamma, \Pi \fCenter \Delta', !D, \Lambda$
\RightLabel{$R$}
\UnaryInf$\Gamma \fCenter \Delta', !D, !D$
\DisplayProof
\]
~~~

## Follow the actual displayed tree, including the conclusion with Gamma prime · line 275

~~~tex
\[
\AxiomC{}
\RightLabel{$\pi_1$}
\Deduce$\lexists[x][!B(x)], \Gamma' \fCenter \Delta, !A$
\AxiomC{}
\RightLabel{$\pi_3$}
\Deduce$!A, !B(c), \Gamma' \fCenter \Delta$
\RightLabel{$\LeftR{\lexists}$}
\UnaryInf$!A, \lexists[x][!B(x)], \Gamma' \fCenter \Delta$
\RightSubproofLabel{$\pi_2$}
\RightLabel{\CutCS}
\BinaryInf$\lexists[x][!B(x)], \Gamma' \fCenter \Delta$
\DisplayProof
\]
~~~

## Follow the actual displayed tree, including the unprimed Delta in the premise · line 348

~~~tex
\[
\AxiomC{}
\RightLabel{$\pi_1''$}
\Deduce$\Gamma \fCenter \Delta', !B \land !C, !C, !A$
\AxiomC{}
\RightLabel{$\pi_4'$}
\Deduce$!A, \Gamma \fCenter \Delta', !B \land !C, !C$
\RightLabel{\CutCS}
\BinaryInf$\Gamma \fCenter \Delta', !B \land !C, !C$
\DisplayProof
\]
~~~

## Follow the actual displayed tree, including the unprimed Delta in the conclusion · line 376

~~~tex
\[
\AxiomC{}
\RightLabel{$\pi_5$}
\Deduce$\Gamma \fCenter \Delta', !B \land !C, !B$
\AxiomC{}
\RightLabel{$\pi_6$}
\Deduce$\Gamma \fCenter \Delta', !B \land !C, !C$
\RightLabel{\RightR{\land}}
\BinaryInf$\Gamma \fCenter \Delta', !B \land !C, !B \land !C$
\DisplayProof
\]
~~~

## Follow the actual displayed tree, including the original second premise of the cut · line 516

~~~tex
\[
\AxiomC{}
\RightLabel{$\pi_1'$}
\Deduce$!B, \Gamma \fCenter \Delta, !C$
\AxiomC{}
\RightLabel{$\pi_2''[!B \Sequent {}]$}
\Deduce$!C, !B, \Gamma \fCenter \Delta$
\RightLabel{\CutCS}
\BinaryInf$!B, \Gamma \fCenter \Delta$
\DisplayProof
\]
~~~

## Follow the actual displayed tree, including the original B in the last conclusion and original second premise · line 652

~~~tex
\[
\AxiomC{}
\RightLabel{$\pi_2'$}
\Deduce$\Gamma \fCenter \Delta, !B$
\AxiomC{}
\RightLabel{$\pi_1'$}
\Deduce$!B, \Gamma \fCenter \Delta, !C$
\AxiomC{}
\RightLabel{$\pi_2''[!B \Sequent {}]$}
\Deduce$!C, !B, \Gamma \fCenter \Delta$
\RightLabel{\CutCS}
\BinaryInf$!B, \Gamma \fCenter \Delta$
\RightSubproofLabel{$\pi_1''$}
\RightLabel{\CutCS}
\BinaryInf$\Gamma \fCenter \Delta$
\DisplayProof
\]
~~~

## End the overview at D. Keep the extra explanation of the two presentations separate · line 75

~~~tex
katangani déning kahanan C--E.
Versi kapisan kahanan A lan B nganggep aksiomané minangka aksioma
identitas atomik; versi alternatif ing ngisor uga nyakup aksioma falsitas.
~~~

## The second case also refers to pi sub 2 · line 121

~~~tex
Ing kahanan kapindho, $\pi_1$ iku !!a{proof} kanggo
~~~

## State the authors’ subformula description without adding a separate account of quantified matrices · line 399

~~~tex
diowahi dadi siji utawa luwih cut tumrap sub-!!{formula}s sejati
saka~$!A$ utawa instans substitusi saka matriks formula mawa kuantor,
kabèh kanthi jero luwih cilik, yaiku !!{formula}s aktif saka inferènsi-inferènsi
~~~

## Restore the original assertion about c and t instead of giving an additional renaming construction · line 590

~~~tex
Yèn $x$ ora bébas ing~$!B(x)$, pilih $t$ minangka konstanta seger;
iki ora ngowahi~$!B(t)$. Ganti jeneng saben eigenvariabel
ing~$\pi_1'$ kang ana ing~$t$ nganggo konstanta seger, tanpa
ngowahi sekèn pungkasan utawa dhuwuré bukti.
~~~

## Use the case label in the second exercise as printed · line 626

~~~tex
Priksanen subkahanan saka kahanan~C ing bukti
\olref{lem:cut-adm-G3c} nalika $!A$ dudu formula utama
ing inferènsi pungkasan~$\pi_1$ kang nganggo
~$\LeftR{\lforall}$.
~~~

## Keep the stated comparison about pi sub 1 double prime · line 671

~~~tex
tinimbang~$\pi$. Nanging bukti kang diasilaké kanthi ngilangi cut ndhuwur bisa
nduwèni !!{height} luwih gedhé, mula cut ngisor kang nganggo bukti
iku ora mesthi nduwèni !!{height} cut luwih cilik tinimbang~$\pi$. Amarga
~~~
