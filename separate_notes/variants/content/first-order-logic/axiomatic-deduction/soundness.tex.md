# content/first-order-logic/axiomatic-deduction/soundness.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 ed19f59603b7c8235b8c6b302983e30667a356cb1222cb0cfc08c64b7dbbe36a.

## Make the entire derivation system indefinite in Javanese, keeping the authors’ derivation token. No second modifier on the dependent noun · line 16

~~~tex
Sistem !!^a{derivation}, kayata deduksi aksiomatik, iku \emph{sah} yen
~~~

## Make the entire derivation system indefinite in Javanese, keeping the authors’ derivation token. No second modifier on the dependent noun · line 28

~~~tex
Iki sipat-sipat wigati saka sistem !!a{derivation}. Yen salah sijine
~~~

## Make the entire derivation system indefinite in Javanese, keeping the authors’ derivation token. No second modifier on the dependent noun · line 30

~~~tex
!!{derive} kakehan. Mula, netepake kasahihan sistem
!!a{derivation} iku wigati banget.
~~~

## Retain the first item without adding theorem, without premises, or an alternate tautology case · line 22

~~~tex
\item saben teorema $!A$ kang derivabel tanpa premis iku \iftag{FOL}{valid}{tautologi};
~~~

## Use the same assignment term as in the language glossary · line 37

~~~tex
    {$\Sat{M}{!A}[s]$ kanggo saben !!{structure}~$\Struct{M}$ lan penetapan~$s$.}
~~~

## No reformulation of entailment in the statement · line 57

~~~tex
\iftag{FOL}{Kanggo formula tataran kapisan, $\Gamma \Entails !A$ tegesé kanggo
saben struktur $\Struct{M}$ lan pangaji $s$, yèn
$\Sat{M}{!B}[s]$ kanggo saben $!B\in\Gamma$, mula $\Sat{M}{!A}[s]$.
Kanggo ukara, iki padha karo akibat semantis kang wis ditetepaké.
}{}

~~~

## Translate the actual induction basis, preserving its hypothesis and reference to the proposition. The finite witness and extension argument belong outside the book · line 66

~~~tex
\iftag{FOL}{Pilih himpunan premis winates kang dadi saksi derivabilitas,
lan sebut $\Gamma$ maneh ing induksi iki. Akibat semantis saka himpunan
winates iki uga akibat saka himpunan premis wiwitan.}{}
Kanthi induksi miturut cacah larik ing !!{derivation} kang formula
pungkasané $!A$ saka $\Gamma$. Yèn larik pungkasan iku instansi
aksioma, larik iku \iftag{FOL}{valid}{tautologi}, mula
$\Gamma \Entails !A$. Yèn $!A\in\Gamma$, saben
\iftag{FOL}{struktur lan pangaji}{valuasi} kang nyukupi premis uga
nyukupi $!A$, mula $\Gamma \Entails !A$.
\iftag{FOL}{Yèn derivasi nganggo konstanta pambantu, jembarna
struktur nganggo interpretasi sembarang kanggo konstanta mau.
Panyukupan formula ing basa wiwitan tetep padha.}{}
~~~

## Restore the parts of the derivation ending in the given formulas and both original references to semantic deduction · line 79

~~~tex
Yèn larik pungkasan saka !!{derivation} yaiku asil modus ponens,
ana larik sadurungé awujud $!B$ lan $!B\lif !A$. Hipotesis induksi
lumaku kanggo pérangan !!{derivation} kang rampung ing saben formula
mau, amarga cacah larik kang didhasaraké ing inferensi ing saben
pérangan iku suda saora-orané siji. Mula, miturut hipotesis
induksi, $\Gamma\Entails !B$ lan $\Gamma\Entails !B\lif !A$.
Mula $\Gamma\Entails !A$ \iftag{FOL}{amarga kabeneran $!B$ lan $!B\lif !A$
mènèhi kabeneran $!A$ ing struktur lan pangaji kang padha}{miturut
\olref[pl][syn][sem]{thm:sem-deduction}}.
~~~

## Translate the original proof with the arbitrary assignment s, the new structure interpreting c by s(x), both satisfaction definitions and all cited steps. The other proof uses a different assignment and premise set · line 89

~~~tex
\iftag{FOL}{Yèn larik pungkasan nganggo \QR{} universal, wujudé
$!C\lif\lforall[x][!B(x)]$, lan ing larik sadurungé
ana $!C\lif !B(c)$. Konstanta $c$ absèn saka $\Gamma$, $!C$, lan
matriks $!B(x)$. Miturut induksi, $\Gamma\Entails !C\lif !B(c)$.
Pilih $\Struct{M}$ lan pangaji $s$ kang nyukupi $\Gamma$, lan
upamakna $\Sat{M}{!C}[s]$. Kanggo saben unsur $d$ ing domain,
tetepna $s'$ padha karo $s$ kajaba $s'(x)=d$.

Tetepna $\Struct{M'}$ padha karo $\Struct{M}$ kajaba $\Assign{c}{M'}=d$.
Amarga $c$ ora muncul ing $\Gamma$ lan $!C$,
\olref[syn][ext]{prop:extensionality} njamin formula mau tetep
dicukupi ing $\Struct{M'}$ kanthi pangaji $s$. Hipotesis induksi
mènèhi $\Sat{M'}{!B(c)}[s]$. Miturut \olref[syn][ext]{prop:ext-formulas},
iki padha karo $\Sat{M'}{!B(x)}[s']$. Amarga matriks uga ora ngemot
$c$, kita nduwèni $\Sat{M}{!B(x)}[s']$. Iki lumaku kanggo saben $d$,
mula $\Sat{M}{\lforall[x][!B(x)]}[s]$ miturut
\olref[syn][ass]{prop:sat-quant}. Dadi
$\Gamma\Entails !C\lif\lforall[x][!B(x)]$.
~~~

## Restore the structure and valuation cases in the contrapositive without an added assignment parameter · line 132

~~~tex
\iftag{FOL}{pasangan !!{structure}~$\Struct{M}$ lan pangaji $s$}{!!{valuation}~$\pAssign{v}$}
kang nyukupi $\Gamma$ uga kudu nyukupi~$\lfalse$. Amarga
\iftag{FOL}{$\Sat/{M}{\lfalse}[s]$ kanggo saben !!{structure}~$\Struct{M}$
lan pangaji $s$}{$\pSat/{v}{\lfalse}$ kanggo saben !!{valuation}~$\pAssign{v}$},
\iftag{FOL}{ora ana pasangan $\Struct{M}$ lan $s$}{ora ana $\pAssign{v}$}
~~~
