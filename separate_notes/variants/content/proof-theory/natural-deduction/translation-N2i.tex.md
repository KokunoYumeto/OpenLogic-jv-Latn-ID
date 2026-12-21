# content/proof-theory/natural-deduction/translation-N2i.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 8804546019252620690551e302a5640ecd53cfcd41bd9b6a2aa3ebdd8cd12dab.

## Keep the printed N2i in the proposition, distinct from G2i in the final sentence · line 14

~~~tex
\Gamma \Sequent !A$, banjur $\Log{G2c}\ (\Log{G2i}) + \Cut \Proves \Gamma'
~~~

## Use the printed classical cut tree including the label x in the premise and A in the conclusion · line 137

~~~tex
  \[
  \Axiom$!A \fCenter !A$
  \RightLabel{\RightR{\lnot}}
  \UnaryInf$\fCenter !A, \lnot !A$
  \AxiomC{}
  \RightLabel{$\pi_1$}
  \Deduce$\lnot !A, \Gamma' \fCenter $
  \RightLabel{\Cut}
  \BinaryInf$\Gamma' \fCenter !A$
  \DisplayProof
  \]
~~~

## The second implication case states no further falsity alternative · line 57

~~~tex
  $\Gamma' \Sequent !C$ yèn konklusiné dudu falsitas;
  yèn falsitas, suksèdené kosong lan kita ngetrapaké
  \RightR{\Weakening} dhisik. Banjur kita ngolèhaké $\pi$
~~~

## Use the original second proof without an additional case · line 77

~~~tex
  $\pi_2$ kanggo $\Gamma_2' \Sequent !B$ yèn $!B$ dudu~$\lfalse$.
  Yèn $!B \ident \lfalse$, hipotesis induksi ngasilaké
  $\Gamma_2' \Sequent \ $; kita netepaké $\pi_2$
  minangka bukti kanggo $\Gamma_2' \Sequent !B$
  sawisé \RightR{\Weakening}.
~~~

## Translate the original empty succedent and weakenings. Preserve the suggested extra cut and the additional item on other rules separately · line 105

~~~tex
  Yèn $!A \ident \lfalse$, $\pi_2$ kang wis ditemtokaké
  ing ndhuwur mbuktekaké $\Gamma_2' \Sequent !B$.
  Konstruksi ing ndhuwur menehi !!{proof}~$\pi$ kanthi
  falsitas~$!A$ ing sisih tengen. Kanthi \Cut marang aksioma
  falsitas ing sisih kiwa kang suksèdené kosong, kita ngolèhaké
  suksèden kosong kang dibutuhaké.
\item Kanggo aturan liyane, terjemahna introduksi nganggo aturan tengen
kang cocog lan eliminasi nganggo aturan kiwa kang cocog diterusaké
\Cut. Kaya ing kasus implikasi, gunakna suksèden kosong kanggo konklusi
falsitas, balèkna formula falsitas ing tengah nganggo pelemahan tengen
yèn perlu, lan gunakna pelemahan kiwa kanggo pambusakan kosong.
Terjemahna \FalseInt{} nganggo pelemahan tengen. Kontraksèkna kontèks
kang bola-bali lan, ing \Log{G2c}, suksèden sesarengan kang bola-bali
saka \LeftR{\lor}, miturut kabutuhan. Syarat variabel eigen asal tetep
lumaku sawisé label dibusak.
~~~

## Proceed from the classical falsity diagram to the induction hypothesis without extra assumptions · line 129

~~~tex
  Diagram iki kanggo kasus nalika asumsi kang dibusak ana ing
  premis. Yèn ora ana, kontèks ing premis padha karo kontèks
  dudutan; hipotesis induksi ngasilaké suksèden kosong, lan
  weakening kiwa bisa nambah negasi formula dudutan supaya
  konstruksi G2 ing ngisor iki ditrapaké.

~~~

## No extra cut after the classical argument · line 148

~~~tex
  Yèn $!A \ident \lfalse$, konstruksi iki ngasilaké
  $\Gamma' \Sequent \lfalse$; \Cut manèh nganggo aksioma
  $\lfalse \Sequent \ $ ngasilaké $\Gamma' \Sequent \ $.

~~~

## Restore the final observation about more than one formula on the right and its original consequence · line 152

~~~tex
Kabèh kasus nonklasik bisa ditindakake langsung ing $\Log{G2i}+\Cut$,
kanthi aturan \LeftR{\lor} kang suksèdené padha. Konstruksi \FalseCl
nganggo sekèn klasik kang ngemot rong formula ing sisih tengen.
Mula !!{proof} ing~\Log{N2i} diterjemahaké dadi !!{proof}
ing $\Log{G2i}+\Cut$.
~~~
