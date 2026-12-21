# content/turing-machines/undecidability/verification.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 22068689d2fede5561d39c7612645e38af4005c6a8d2f5d54130326db33c7f08.

## Letter in the description of the converse · line 74

~~~tex
yen lan mung yen $M$, sawisé lumaku
~~~

## Rightmost non-blank square · line 100

~~~tex
tengen kang dicakup masukan awal, kalebu simbol kosong pungkasan, ing wektu~$0$,
~~~

## End of the definition · line 103

~~~tex
wae kang luwih gedhé. Kothak masukan kapisan wis ditekani ing wektu nol, mula wates prefiks paling sithik siji. Simbol kosong ing pucuk masukan ora nyuda wates iki.
~~~

## State and symbol in the disjunction · line 132

~~~tex
amarga $\Obj Q_q(\num{m}, \num{n}) \land \Obj S_\sigma(\num{m},
\num{n}) \Entails \bigvee_{\tuple{q', \sigma'} \in X} (\Obj Q_{q'}(\num{m},
\num{n}) \land \Obj S_{\sigma'}(\num{m}, \num{n}))$,
amarga $\tuple{q,\sigma} \in X$.
~~~

## Time condition in the configuration lemma · line 149

~~~tex
mandheg sadurunge $n$ langkah, mula
~~~

## Scope of induction basis · line 154

~~~tex
Landhesan induksi: Yen $n = 0$ lan $w$ ora kosong, konjungsi-konjungsi
~~~

## End of the induction basis · line 156

~~~tex
mula bisa didudut saka iku. Kanggo masukan kosong, simbol kosong ing kothak siji ndhèrèk saka aksioma penerus lan klausa pita kosong. Saka transitivitas dipikolehi klausa tumrap kothak sawisé kothak siji. Induksi uga tekan konfigurasi mandheg kapisan. Saben langkah nggunakake hipotesis manawa mesin durung mandheg ing wektu sadurungé.
~~~

## Premises of the exercise · line 314

~~~tex
lan $!A(\num{m}, \num{n})$, bebarengan karo aksioma tuwuhe penerus lan transitivitas kanggo $<$ ing $!T(M,w)$ (kanthi nganggep $i \neq m$,
~~~

## Range of times in the proof of validity · line 337

~~~tex
Miturut \olref{lem:config}, kanggo saben
wektu~$n$ kang dicakup lumakune mesin, kalebu konfigurasi mandheg, andharan~$!C(M, w, n)$
~~~

## Description of the model in the converse proof · line 390

~~~tex
saben langkah. Yen mesin wis mandheg, gunakna konfigurasi pungkasan kang padha kanggo interpretasi wektu sabanjure; ora ana instruksi kang cocog, mula klausa transisi ora njaluk owah anyar. Kanthi klausa iki,
~~~

## Time in the induction step · line 166

~~~tex
Upamane $n \ge 0$ lan sawisé $n$ langkah,
~~~

## Conjunction after moving right · line 212

~~~tex
& \Obj Q_{q'}(\num{m}', \num{n}') \land \Obj S_{\sigma'}(\num{m},
  \num{n}') \land {}\\
& \qquad \bigwedge_{\substack{0\le i\le k\\ i\neq m}}\Obj S_{\sigma_i}(\num{i},\num{n}') \land {}\\
~~~

## Instruction for moving left · line 266

~~~tex
  S_{\sigma'}(x', y') \land !A(x', y))) \land {}\\
& \lforall[y][((\Obj Q_q(\num{0}, y) \land \Obj S_{\sigma}(\num{0},
    y)) \lif {}]\\
& \qquad (\Obj Q_{q'}(\num{0}, y') \land \Obj S_{\sigma'}(\num{0}, y')
  \land !A(\num{0}, y)))
~~~

## Instance of the first conjunct · line 279

~~~tex
\num{n}') \land !A(\num{l}', \num{n}))
~~~

## Instance of the second conjunct · line 284

~~~tex
& ((\Obj Q_q(\num{0}, \num{n}) \land \Obj S_{\sigma}(\num{0}, \num{n})) \lif {}\\
& \qquad   (\Obj Q_{q'}(\num{0}, \num{n}') \land \Obj S_{\sigma'}(\num{0}, \num{n}') \land
~~~

## Conjunction after moving left · line 288

~~~tex
&  \Obj Q_{q'}(\num{l}, \num{n}') \land \Obj S_{\sigma'}(\num{m},
  \num{n}') \land {}\\
& \qquad \bigwedge_{\substack{0\le i\le k\\ i\neq m}}\Obj S_{\sigma_i}(\num{i},\num{n}') \land {}\\
~~~

## Range of times at the end of the induction · line 303

~~~tex
Kita wis nuduhake yen kanggo sembarang~$n$ kang dicakup lumakune mesin, kalebu konfigurasi mandheg kapisan,
~~~
