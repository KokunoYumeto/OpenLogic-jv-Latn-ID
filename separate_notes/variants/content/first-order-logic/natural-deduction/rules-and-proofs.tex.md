# content/first-order-logic/natural-deduction/rules-and-proofs.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 3010d745a73d0f3c0fd565966806db9f88dfa4b4ba821d494e138efc9dadd8aa.

## Additional abbreviations before the opening paragraph · line 15

~~~tex
Ing bab iki, $\ltrue$ iku cekakan saka $(\lfalse \lif \lfalse)$, lan
$(!A \liff !B)$ iku cekakan saka $((!A \lif !B) \land (!B \lif !A))$.
Cekakan iki kudu diudhar kanthi rekursif sadurunge ngetrapake aturan.


~~~

## Rules named in the introductory paragraph · line 24

~~~tex
\Intro{\lnot}, \Intro{\lif}, \FalseCl, \iftag{FOL}{\Elim{\lor} lan
~~~

## Definition of an assumption · line 30

~~~tex
\emph{Asumsi} yaiku !!{sentence} ing posisi paling dhuwur ing sawijining
cabang kang ora dibenerake dening inferensi tanpa premis.
~~~

## The paragraph on paired rules, premises and labels · line 34

~~~tex
!!^{derivation}s ing deduksi alami iku wit winates saka
!!{sentence}s. Saben godhong iku asumsi utawa kesimpulan inferensi
tanpa premis. Ing saben simpul kang dudu godhong, ukara ing simpul-simpul langsung ing ndhuwuré dadi premis
saka siji panrapan aturan inferensi kang bener. Panrapan iki bisa
nduwèni siji, loro, utawa telung premis. !!{sentence}s ing ndhuwur
iku \emph{premis}, lan !!{sentence} ing ngisor iku
\emph{kesimpulan}. Aturan introduksi nepungaké !!a{operator}
minangka operator utama ing kesimpulan. Aturan eliminasi migunakaké
!!a{operator} utama saka salah siji premis. Sawetara aturan
ngidini asumsi tartamtu \emph{!!{discharged}}. Label kang padha
nuduhaké asumsi endi kang !!{discharged} ing inferensi iku. Tulisen
asumsi mawa label kaya mangkéné, $\Discharge{!A}{n}$.
~~~

## Convention under the authors’ four tags · line 49

~~~tex
\iftag{defNot,defAnd,defOr,defIf}{Aturan kanggo !!{operator}s $\land$, $\lor$, $\lif$, $\lnot$, lan $\lfalse$ uga lumaku yèn lambangé ditetepaké kanthi cekakan.}{}
~~~

## Pronoun in the explanation of derivations · line 33

~~~tex
liyané, !!{sentence} iku kudu disimpulaké kanthi bener miturut aturan
~~~
