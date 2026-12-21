# content/computability/recursive-functions/primes.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 c3fbe1eb9916649df4ab209a8f53cf5a63bdd9e3a5941513628f2ddbfca0b34f.

## Translate the two division statements in their original order and retain the universal witness bound · line 16

~~~tex
$x \mid y$ bener yen $y$ iku asil ping-pingan
sawenehing wilangan wutuh karo~$x$. Yen $x>0$, iki ateges
$y$ dipara~$x$ tanpa turah. (Yen $x \mid y$ ora bener,
yaiku yen turahan nalika $y$ dipara $x$ iku $> 0$,
kita nulis $x \nmid y$.)
%
%
Kanthi tembung liya, $x \mid y$ yen lan mung yen ana~$z$
kanthi $x \cdot z = y$. Kita bisa milih saksi~$z$
kang $\leq y$ yen saksi ana. Dadi $x \mid y$
~~~

## The zero example is separate from the conclusion · line 34

~~~tex
Mula kita wis nuduhake yen $x \mid y$ rekursif primitif. Nalika loro input padha karo nol, saksi nol nyukupi wates.
~~~

## Keep the text of the test with the inequality in the subsequent formula · line 40

~~~tex
Sawise mriksa yen input paling ora loro, kanggo mriksa apa $x$~prima, kita mung perlu mriksa
~~~

## Begin the argument with the largest prime as in the original · line 80

~~~tex
teorema Euclid. Kanggo wilangan asli luwih gedhe
tinimbang siji, upamana $p_n$ prima paling gedhe
kang $\le x$, lan gatekna asil kali $p =
p_0\cdot p_1 \cdot \dots \cdot p_n$ saka kabeh
prima~$\le x$. Yen wilangan asline nol utawa siji,
prima loro langsung menehi kesimpulan kang padha.
~~~
