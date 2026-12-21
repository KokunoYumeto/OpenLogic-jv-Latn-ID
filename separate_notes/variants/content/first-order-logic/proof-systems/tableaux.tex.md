# content/first-order-logic/proof-systems/tableaux.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 e45adb8c572140968e3521bc21a1b86de1fce764a218424128a4d8a00c93de89.

## First example of a branching rule · line 42

~~~tex
$\TRule{\False}{\land}$
~~~

## Tableau labels on the last two lines · line 61

~~~tex
        [\sFmla{\True}{\formula{A}}, just = {\TRule{\True}{\land}[2]}
          [\sFmla{\True}{\formula{B}}, just = {\TRule{\True}{\land}[2]}, close]
~~~

## Definition and origin of the next signed formula · line 24

~~~tex
\emph{asumsi}, banjur diterusake kanthi panrapan jangkep aturan inferensi
marang sawijining cabang, nganggo !!{signed formula}s kang dibutuhake lan
wis ana ing cabang iku (ora ana kanggo \Cut{}\iftag{FOL}{ utawa
refleksivitas identitas, lan loro kanggo substitusi identitas}{}). Saben aturan ngidini kita
~~~

## Subformulas and paired rules · line 33

~~~tex
Aturan kanggo konektif proposisional nambahaké formula mawa tandha kang asalé saka
subformula langsung ing !!{signed formula} kompleks.
\iftag{FOL}{Aturan kuantor nambahake instansi substitusi kang cocog saka
matriks kang dikuantifikasi. }{}
Saben konektif nduwèni pasangan aturan, siji kanggo saben tandha.
~~~

## Reading the satisfying structure from an open branch · line 83

~~~tex
logika duwe sistem !!{tableau}. !!^{tableau}s uga mbiyantu kita nemokaké \iftag{FOL}{!!{structure}s}{!!{valuation}s}
kang nyukupi (himpunan) !!{sentence}s. Yèn himpunan iku bisa dicukupi,
saben !!{tableau} kang diwiwiti saka formula-formula himpunan iku
kanthi tandha bener nduwèni paling ora siji cabang bukak.
Yèn kabèh aturan kang bisa ditrapaké ing cabang bukak wis ditindakake,
cabang iku bisa dadi dhasar kanggo mbangun
\iftag{FOL}{!!{structure}}{!!{valuation}} kang nyukupi.
~~~
