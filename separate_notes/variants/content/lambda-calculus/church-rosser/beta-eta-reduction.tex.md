# content/lambda-calculus/church-rosser/beta-eta-reduction.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 196322970b2b93eac49bec18f25a482fd135d85fcdb62d816c3ece9ca035978a.

## Keep the new compatibility notation separate from the statement · line 17

~~~tex
Tulis $M\beredone N$ yen $M\bredone N$ utawa $M\eredone N$;
mula $\beredone$ iku gabungan rong relasi kontraksi saklangkah kang kompatibel.

~~~

## Keep the source’s displayed reduction and its short explanation · line 28

~~~tex
  Yen $M \eredone M'$
  lumantar kontraksi-$\eta$ ing pucuk
  (yaiku
  \olref[syn][eta]{defn:beredone}),
  gunakake
  \olref[pbe]{thm:refl}
  kanggo badan suku banjur
  aturan kontraksi eta paralel.
  Kontraksi ing konteks kaangkat
  dening aturan kompatibilitas.
~~~

## Preserve the condition in the final rule · line 58

~~~tex
  $x \notin \FV{N}$ lan
~~~

## The proof ends with the induction hypothesis · line 70

~~~tex
  Patang kasus liyane
  ngetutake pola simulasi
  reduksi paralel sadurunge.

~~~

## Keep the additional discussion of the eta arrow outside the proof · line 94

~~~tex
  Panah ing kasus eta yaiku kontraksi eta. Gunakna refleksivitas awak, banjur aturan eta paralel. Aturan kompatibilitas ngangkat kontraksi menyang konteks.

~~~
