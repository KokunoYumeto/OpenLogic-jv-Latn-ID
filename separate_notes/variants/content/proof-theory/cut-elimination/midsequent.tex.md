# content/proof-theory/cut-elimination/midsequent.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 8a646390bdb1a86197462822ba3d32187a30534d93c1716def127e30e9a9b2ae.

## Restore the two printed axioms at the top of the Herbrand example · line 57

~~~tex
\[
\AxiomC{}
\Deduce$!B(t_1) \fCenter \lexists[x][!B(x)], !B(t_1), !B(t_2)$
\AxiomC{}
\Deduce$!B(t_2) \fCenter \lexists[x][!B(x)], !B(t_1), !B(t_2)$
\RightLabel{\LeftR{\lor}}
\BinaryInf$!B(t_1) \lor !B(t_2) \fCenter \lexists[x][!B(x)], !B(t_1), !B(t_2)$
\RightLabel{\RightR{\lexists}}
\UnaryInf$!B(t_1) \lor !B(t_2) \fCenter \lexists[x][!B(x)], !B(t_2)$
\RightLabel{\RightR{\lexists}}
\UnaryInf$!B(t_1) \lor !B(t_2) \fCenter \lexists[x][!B(x)]$
\DisplayProof
\]
~~~

## Keep pi sub 3 unprimed above the right premise of the permuted proof · line 175

~~~tex
\[
\AxiomC{}
\RightLabel{$\pi_2'$}
\Deduce$\Gamma' \fCenter \Delta', \lforall[x][!A(x)], !A(c), !B$
\AxiomC{}
\RightLabel{$\pi_3'$}
\Deduce$!C, \Gamma' \fCenter \Delta', \lforall[x][!A(x)], !A(c)$
\RightLabel{\LeftR{\lif}}
\BinaryInf$!B \lif !C, \Gamma' \fCenter \Delta', \lforall[x][!A(x)], !A(c)$
\RightLabel{\RightR{\lforall}}
\UnaryInf$!B \lif !C, \Gamma' \fCenter \Delta', \lforall[x][!A(x)], \lforall[x][!A(x)]$
\DisplayProof
\]
~~~

## The original gives conditions on the quantifiers here. Keep the matrix qualification at its later actual occurrence · line 25

~~~tex
ing ngendi matriksé tanpa kuantor lan saben $\mathsf{Q}_i$ iku $\lforall$ utawa~$\lexists$.)
~~~

## No added cross-reference for general axioms · line 55

~~~tex
!!a{proof} ing~$\Log{G3c}$ kanggo $n=2$, kanthi nganggo
\olref[seq][ex]{prop:G3c-axioms} kanggo rong sub-!!{proof} paling dhuwur:
~~~

## Keep active and pi sub 1 prime as printed · line 86

~~~tex
kang formula utamané yaiku $\lexists[x][!B(x)]$, banjur ora ana
inferènsi kuantor liya ing~$\pi_1$. Sebab, $!B(x)$
~~~

## State the topmost inference argument without the added no-quantifiers case · line 127

~~~tex
  kuantor nduwèni siji premis, yèn ana inferènsi
  kuantor, ana siji kang paling dhuwur lan premisé
  dadi sekèn tengah. Yèn ora ana inferènsi kuantor,
  sekèn pungkasané dhéwé dadi sekèn tengah.
~~~

## Keep just the weakening of pi sub 2 in the explanation · line 189

~~~tex
pelemahan nambah~$!A(c)$ ing tengen. Premis tengen anyar nganggo $\pi_3'$, kang
diolèhaké saka~$\pi_3$ kanthi pelemahan
$\lforall[x][!A(x)]$ ing tengen. (Iki ora nambah
~~~

## Preserve the assertion that no order changed · line 205

~~~tex
nambah urutan inferènsi kang isih ana: paling-paling
~~~

## Use equality with the stipulated exception · line 209

~~~tex
cacah inferènsi proposisional ing sangisoré kang ora luwih akèh
karo inferènsi kang cocog ing~$\pi_1$---kajaba
~~~
