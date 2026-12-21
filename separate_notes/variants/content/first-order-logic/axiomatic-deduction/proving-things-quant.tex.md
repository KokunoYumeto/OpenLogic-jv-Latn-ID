# content/first-order-logic/axiomatic-deduction/proving-things-quant.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 5bd0099661adf3803bc14de2d2bd44362d7198285d15d8db6b96e8bb7275d104.

## Keep the free-variable, substitution and freshness remarks apart from the example. · line 17

~~~tex
Upamakna variabel kang bisa bébas ing $!A(x)$ lan $!B(y)$ mung $x$
lan $y$, kanthi urut.
Pilih konstanta $a$ kang absèn saka loro matriks.
Upamakna substitusi $x$ kanggo $y$ ing $!B(y)$ bebas saka
panangkepan variabel, lan $x$ ora muncul bébas ing panggonan liya ing
matriks iku. Jenengna konjungsi ing sisih kiwa minangka $!D$.

~~~

## Preserve the two applications of modus ponens, the displayed conjunction and the quantifier rule. Separate the expanded derivation and extra axiom references. · line 35

~~~tex
    \intertext{bisa diderivasi miturut \olref[pro]{prop:chain}.
    Instansi \olref[prp]{ax:land3} menehi $!A(a)\lif(!B(a)\lif(!A(a)\land !B(a)))$.
    Kanthi ngrantai iki karo $!D\lif !A(a)$, diduwèni}
    !D &\lif (!B(a)\lif(!A(a)\land !B(a)))\\
    \intertext{banjur nganggo instansi saka \olref[prp]{ax:lif2} lan \MP{} kanggo ngasilaké}
    (!D\lif !B(a)) &\lif (!D\lif(!A(a)\land !B(a)))\\
    \intertext{Amarga $!D\lif !B(a)$ wis derivabel, \MP{} mènèhi}
    !D &\lif (!A(a)\land !B(a))\\
    \intertext{Saiki trapna \QR{} kanggo konstanta anyar $a$ supaya entuk}
~~~
