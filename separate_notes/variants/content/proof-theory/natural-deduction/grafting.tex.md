# content/proof-theory/natural-deduction/grafting.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 c922dd93081b21b71f2213964556d5d3f1991a74d59fd2d841c9f0eac0633cb3.

## Keep the implication B to C in the authors’ tree, distinct from the surrounding B to A · line 28

~~~tex
\UnaryInfC{$!B \lif !A$}
~~~

## Keep the two original conditions, combined open assumptions and explanation for subproofs · line 57

~~~tex
Yèn $\delta_1$ lan $\delta_2$ ora migunakaké label asumsi kang padha,
lan ora ana asumsi kabuka ing~$\delta_2$ kang ngemot
variabel eigen saka~$\delta_1$, banjur
$\Subst{\delta_1}{\delta_2}{!B^x}$ iku !!{proof}
kang bener, kanthi asumsi kabuka saka $\delta_1$ kajaba asumsi
kanthi label kang diganti, lan saka~$\delta_2$. Nalika nyambung !!{proof}s,
syarat iki lumrahé kacukupan. Syarat kapisan bisa kacukupan kanthi ngganti label supaya seger.
Sanadyan $\delta_1$ lan $\delta_2$ subbukti saka !!{proof}
kang luwih gedhé, labelé durung mesthi kapisah. Yèn syarat kapindho durung kacukupan,
variabel eigen ing~$\delta_1$ bisa diganti jenengé
supaya syarat mau kacukupan. Yèn perlu, gantenana label internal kang
dibusak ing salinan kang disisipaké nganggo label seger, kanthi
njaga label kabukané.
~~~

## Restore N1 for the second proof, replace every such axiom and add the context as printed · line 76

~~~tex
lan $\delta_2$ iku \Log{N2c}-!!{proof}
(\Log{N2i}-!!{proof}) kanggo~$\Gamma_2 \Sequent !B$,
banjur $\Subst{\delta_1}{\delta_2}{x:!B}$ iku asil
saka ngganti saben aksioma $x:!B \Sequent !B$
kang cocog karo asumsi kabuka kang dituduh nganggo~$\delta_2$, ngilangi $x:!B$ saka kontèks turunan aksioma kang diganti,
lan nambah $\Gamma_2$ ing kontèks saben sekèn ing sangisoré
aksioma mau. Label asumsi kang dibusak diganti jenengé dhisik
miturut kabutuhan, supaya kedadéan kang wis dibusak ora kliru
dianggep minangka asumsi kabuka kang dituduh.
~~~

## Keep just the original eigenvariable condition in the proposition · line 93

~~~tex
ing~$\Gamma_2$, lan label asumsi bukti kang disisipaké wis
dipilih seger tumrap label ing bukti asal.
~~~

## Restore the one-sentence proof and its original height variable · line 99

~~~tex
  Kanthi induksi tumrap $\pheight{\delta_1}$. Ing aksioma kang
  dituduh, enggonen $\delta_2$; aksioma liyane tetep. Ing inferènsi,
  trapna hipotesis induksi marang sub-!!{proof} langsungé, banjur
  balènana inferènsi kanthi kontèks kang dianyari. Syarat label
  nyegah pambusakan kang ora dimaksudaké, lan syarat variabel eigen
  tetep kacukupan amarga asumsi kabuka anyar ora ngemot variabel
  eigen saka~$\delta_1$.
~~~
