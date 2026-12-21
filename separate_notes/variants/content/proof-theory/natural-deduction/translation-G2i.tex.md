# content/proof-theory/natural-deduction/translation-G2i.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 99a4f3c1e0736d092edecec197476ca9eede3105cd0e2add157108adc5e8de63.

## Start with the authors’ antecedents comparison. Keep the introductory G2i restrictions and additional left-disjunction rule separately · line 13

~~~tex
Ing kéné \Log{G2i} iku varian intuisionistik saka \Log{G2c}:
saben sekèn nduwèni paling akèh siji formula ing sisih tengen.
Kajaba iku, gantenana aturan \LeftR{\lor} nganggo aturan kang suksèdené padha
\[
\Axiom$!A,\Gamma_1 \fCenter \Delta$
\Axiom$!B,\Gamma_2 \fCenter \Delta$
\RightLabel{\LeftR{\lor}}
\BinaryInf$!A\lor !B,\Gamma_1,\Gamma_2 \fCenter \Delta$
\DisplayProof
\]
ing ngendi $\Delta$ kosong utawa himpunan siji anggota. Aksioma lan
aturan liyane padha karo \Log{G2c}, kanthi watesan suksèden kang padha.


~~~

## Keep the printed right weakening label below the left weakening item · line 82

~~~tex
    \[
    \AxiomC{}
    \RightLabel{$\pi_1$}
    \Deduce$\Gamma \fCenter \Delta$
    \RightLabel{\LeftR{\Weakening}}
    \UnaryInf$!A, \Gamma \fCenter \Delta$
    \DisplayProof
    \]
~~~

## Copy the original conclusion without adding a context to the implication-elimination tree · line 152

~~~tex
    \[
    \Axiom$x: !A \lif !B \fCenter !A \lif !B$
    \AxiomC{}
    \RightLabel{$\delta_1$}
    \Deduce$\Gamma_1' \fCenter !A$
    \RightLabel{\Elim{\lif}}
    \BinaryInf$x: !A \lif !B, \Gamma_1' \fCenter !B$
    \DisplayProof
    \]
~~~

## Use the exact published alternatives for the empty and singleton cases · line 38

~~~tex
kanthi $!C \ident \lfalse$ yèn $\Delta$ kosong, déné $!C \ident !A$ yèn
$\Delta = \{!A\}$, lan
~~~

## Use G2ci as in this line of the proof · line 45

~~~tex
  $\Gamma \Sequent \Delta$ ing \Log{G2i} ditambah aturan~\Cut,
~~~

## Preserve N2c in the induction discussion · line 59

~~~tex
  aturan mau ing~\Log{N2i}. Kita bisa nganggep kabèh label
~~~

## Keep the result of induction unnamed here · line 105

~~~tex
    Hipotesis induksi kanggo $\pi_1$ ngasilaké !!a{proof}~$\delta_1$
~~~

## Follow all four occurrences of pi sub 1 in the contraction discussion · line 108

~~~tex
    !!{formula}s mawa label $y:!A$ ing~$\delta_1$ dadi $x:!A$.
    Amarga $x$~katon ing kontèks sekèn pungkasan saka~$\delta_1$,
    kita bisa nganggep ora ana inferènsi ing~$\delta_1$ kang
    mbusak !!a{formula} kang wujudé~$x:!B$; tegesé, ora ana
    $x:!B$ ing sisih kiwa sekèn ing~$\delta_1$ kang aktif.
~~~

## Translate the direction of the original extension of delta · line 125

~~~tex
    kanthi $\Gamma'$ cocog karo~$\Gamma$. Bukti~$\delta_1$
    bisa ditambahi kanggo ngasilaké~$\delta$ kanthi panrapan
    \Intro{\lif}.
~~~

## Relabel in pi sub 1 as printed · line 145

~~~tex
    label formula lan label pambusakan ing~$\delta_1$ supaya
~~~

## Use the original replacement without a context change or new renaming instructions · line 161

~~~tex
    sarta gantenana $x:!B$ ing saben kontèks kang kena panggantos
    ing~$\delta_2$ nganggo $x:!A \lif !B,\Gamma_1'$, kaya ing definisi
    panyambungan. Sadurungé nyambung, gantenana jeneng variabel eigen
    saka~$\delta_2$ supaya ora ana ing asumsi kabuka kang disisipaké;
    label internal kang dibusak lan variabel eigen ing salinan kang
    disisipaké diganti nganggo jeneng seger, kanthi njaga label asumsi
    kabukané. Asilé $\Subst{\delta_2}{\delta_3}{x:!B}$
~~~

## Keep the second A in the induction step for right conjunction · line 184

~~~tex
    $\Gamma_2' \Sequent !B$. Kanthi ngowahi label formula
~~~

## The sentence refers to pi sub 2 as printed · line 185

~~~tex
    lan label pambusakan ing~$\delta_2$, kita bisa njamin ora ana
~~~

## End after Cut without appending extra rule translations · line 239

~~~tex
Aturan logis tengen liyane diterjemahaké nganggo introduksi kang
cocog. Kanggo saben aturan kiwa liyane, gabungna asil induksi karo
eliminasi kang cocog saka asumsi seger kanggo formula utamané, kanthi
nyambung ing asumsi aktif kang dienggo lan njaga bukti tanpa owah-owahan
yèn asumsi iku ora dienggo. Pambusakan bisa kosong. Syarat variabel eigen
asal tetep lumaku kanggo kontèks terjemahan kang luwih cilik. Sadurungé
saben panyambungan, gantenana jeneng variabel eigen internal supaya ora
ana ing asumsi kang disisipaké, lan enggonen konvènsi label kang kasebut.

~~~
