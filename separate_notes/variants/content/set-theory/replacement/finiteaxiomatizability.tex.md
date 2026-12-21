# content/set-theory/replacement/finiteaxiomatizability.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 b0c84e1fad8151b5dd11d4b9e3c71ef2b9fc6d1c16f6321b771a075b0542625d.

## Keep the two original assertions about finite axiomatizability · line 9

~~~tex
	Yen teori iki konsisten, $\ZF$ ora bisa diaksiomatisasi kanthi winates. Luwih umum: yèn $\Th{T}$ winates lan $\Th{T} \Proves \ZF$, mula $\Th{T}$ ora konsisten.
Pratelan kapisan diwaca kanthi panganggapan konsistensi. Pratelan sabanjure ngenani teori winates kang ngakibatake kabeh aksioma tetep nuduhake inkonsistensi tanpa panganggapan kasebut.
~~~

## Use Reflection with the stated conjunction and the two existential claims in the proof · line 15

~~~tex
	Tetepna $\Th{T}$ winates kang nyukupi $\Th{T} \Proves \ZF$. Mula $\Th{T}$ mbuktèkaké Refleksi, yaiku\ \olref[sth][replacement][ref]{reflectionschema}. Amarga $\Th{T}$ winates, kita bisa nulis manèh minangka siji konjungsi, $\theta$. Kanthi nerapaké Refleksi marang formula iki ing ndhuwur tataran $0$, $\Th{T} \Proves \exists \beta(\beta>0\land(\theta \liff \theta^{V_\beta}))$. Amarga cetha $\Th{T} \Proves \theta$, kita olèh $\Th{T} \Proves \exists \beta(\beta>0\land\theta^{V_\beta})$. 
~~~

## Use the original definition of psi and the description of minimality · line 19

~~~tex
		\theta^X \land X\ne\emptyset \land X\text{ transitif lan poten} \land (\forall Y \in X)((Y\ne\emptyset\land Y\text{ transitif lan poten})\lif \lnot \theta^{Y})
~~~

## Use the original definition of psi and the description of minimality · line 21

~~~tex
kanthi kasar tegesé: $X$ iku model transitif lan poten kanggo $\theta$, lan minimal miturut $\in$ ing babagan iki. Tataran-tataran kasebut transitif lan poten; mula saka $\Th{T} \Proves \exists \beta(\beta>0\land\theta^{V_\beta})$, kanthi kasunyatan dhasar babagan rank ing $\ZF$ lan kanthi mangkono uga ing $\Th{T}$, kita olèh:
~~~

## Use the first conjunct as printed · line 25

~~~tex
	Kanthi rong konjungsi kapisan ing $\psi(X)$, saben $\Th{T} \Proves \sigma$ menehi $\Th{T} \Proves \forall X(\psi(X) \lif \sigma^X)$. Mula, miturut \eqref{Mpsi}:
~~~

## Keep the two original superscripts in the penultimate line and transitivity in the conclusion · line 31

~~~tex
		\Th{T} &\Proves \exists M(\psi(M) \land (\exists N \in M)((N\ne\emptyset\land N\text{ transitif lan poten})^M \land (\theta^N)^M))
	\intertext{Mula, kanthi panalaran dhasar babagan transitivitas lan kapotenan:}
		\Th{T} &\Proves \exists M(\psi(M) \land (\exists N \in M)(N\ne\emptyset\land N\text{ transitif lan poten} \land \theta^N))
~~~

## Keep the note on absoluteness for transitive sets · line 35

~~~tex
	Iki ndadèkaké $\Th{T}$ ora konsisten.\footnote{“Panalaran dhasar” iki mbutuhaké bukti sawetara kasunyatan “absolut” kanggo himpunan transitif lan poten.}
~~~

## End this proof at the authors’ footnote · line 37

~~~tex
Sipat himpunan njero direlativisasi marang model kang ngemot, banjur digunakake absoluté. Sipat poten digunakaké kanggo mbuktèkaké skema Pamisahan.

~~~

## Restore the proof for extensions of Z, including what the reader is asked to show · line 49

~~~tex
	Nanging, netepaké skema iki mbutuhaké gawé kang luwih akèh tinimbang ing \olref{zfnotfinitely}. Pratelan-pratelan ing skema Pamisahan pancèn kalebu ing $\Th{T}$, nanging dudu konjungsi ing $\theta$. Alangan iki bisa diatasi kanthi mbuktèkaké $\Th{T} \Proves \forall X(X\text{ transitif lan poten} \lif \sigma^X)$ kanggo saben pratelan ing skema Pamisahan $\sigma$. Buktiné kita pasrahaké marang pamaos. 
~~~

## Use the authors’ statement of the first exercise · line 53

~~~tex
	\[
	\Z \Proves \forall X(X\text{ transitif lan poten} \lif \sigma^X).
	\]
~~~
