# content/incompleteness/representability-in-q/sigma1-completeness.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 015122fb5e02fcd6e70d62c58e44501c2e71777b7b803f57d94929cb3f6db743.

## The authors allow any term t in this definition. Set the additional restriction aside · line 26

~~~tex
$\lexists[x][(x < t \land !A(x))]$ ing ngendi $t$ iku suku kang ora ngemot $x$ kanthi bebas,
~~~

## The authors allow any term t in this definition. Set the additional restriction aside · line 30

~~~tex
$\lforall[x][(x < t \lif !A(x))]$ ing ngendi $t$ iku suku kang ora ngemot $x$ kanthi bebas,
~~~

## The identity case uses n for both numerals. Retain m in the later comparison cases · line 119

~~~tex
$\Th{Q} \Proves \eq[t_2][\num m]$.
~~~

## Match the displayed order of the addends in this step. Keep the next step as printed · line 134

~~~tex
lema iki, $\Th{Q} \Proves \eq[{\num k}' + \num n][\num m]$.
~~~

## The argument concludes with the right to left direction of Q8 · line 139

~~~tex
$\Th{Q} \Proves t_1 < t_2$. Évaluasi jumlah numeral kanthi urutan penerus k banjur numeral n. Substitusi pepadhan kanggo loro suku menehi saksi kang dibutuhaké déning Q8.
~~~

## Translate the external induction as printed using Q5 and both references to Q3, with the original inequality in the equal-index case. Keep the alternative using injectivity and other axioms separate · line 150

~~~tex
Kanthi induksi ing njaba teori marang~$m$ nganggo~$!Q_5$ lan~$!Q_1$, kita entuk
$\eq[z' + \num{n - m}][\Obj 0]$.
Yen $m = n$, mula $\eq[z'][\Obj 0]$ miturut~$!Q_4$, kang menehi kontradiksi
liwat~$!Q_2$. Yen $m < n$, mula
$\eq[(z' + \num{n - m - 1})'][\Obj 0]$ miturut~$!Q_5$ maneh,
kang menehi kontradiksi liwat~$!Q_2$.
Dadi $\Th{Q} \Proves \lnot(t_1 < t_2)$. Q1 mbatalaké penerus. Q4 menehi jumlah karo nol, lan Q2 nyegah penerus padha karo nol.
~~~

## Use the induction on formula complexity as printed. Leave the added reduction of connectives, logical constants and account of numeral substitution outside the book · line 217

~~~tex
Pangubung proposisional liyane luwih dhisik diganti nganggo ungkapan lumrah
kanthi $\lnot$, $\land$, lan $\lor$; konstanta kabeneran ditangani nganggo
logika. Kita nggunakake induksi marang cacahe pangubung iki lan kuantor
winates. Substitusi numeral ora ngowahi cacah iki.
~~~
