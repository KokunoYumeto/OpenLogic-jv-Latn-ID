# content/proof-theory/proof-search/tableaux.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 76bf993d85be6ac2a6c847834b6e18e6ca0fd76bdb4c154f6bd397c70e634d20.

## Restore each leaf, the first unchecked formula and the rule for marking it across all branches containing it · line 136

~~~tex
Ing tataran~$n+1$, tumrap saben simpul godhong kabuka, tindakna iki.
Yèn ana formula nonatomik mawa tandha kang durung dipranjang ing cabang
iku, saliyané $\sFmla{\True}{\lforall}$ utawa
$\sFmla{\False}{\lexists}$, pilih kang kapisan (paling dhuwur) lan
trapna aturan pamranjangan cabangé. Cathet pamranjangan iku ing cabang
mau. Yèn ora ana, liwati langkah iki lan terusna menyang kuantor kang
bisa dienggo bola-bali ing ngisor. Sawisé aturan ditrapaké ing saben
cabang kabuka ing sangisoré kedadéan mawa tandha iku, cèntang kedadéan
mau. (Tuladha ing ndhuwur diasilaké nganggo algoritma iki.)
~~~

## Use every branch, without a new restriction on when its formulas were introduced · line 154

~~~tex
tataran marang kabèh rumus kaya mangkono kang wis ana ing wiwitan
tataran ing saben cabang kabuka (sawisé ngurusi !!{formula}
mawa tandha paling dhuwur kang dudu wujud iki, yèn ana). Tèrma~$t$
~~~

## Separate the extra instructions for the case where no new term is available · line 163

~~~tex
durung katon ing cabang. Yèn ora ana tèrma anyar
kang cocog, aturan iki ora nambah simpul ing tataran
iku; aturan dicoba manèh nalika ana tèrma anyar.
~~~

## Translate the original node labels, rules and duplicate removal in sequence. Keep the alternative contraction argument and citation outside the book · line 183

~~~tex
Tableau ketutup kang diasilaké cara panelusuran iki bisa diterjemahaké
dadi bukti \Log{G3c} kanthi nahan formula-formula kang wis kaklumpukaké
ing cabang minangka konteks sekèn: formula bener ing kiwa, formula
salah ing tengen. Anggep simpul-simpul urut-urutan kang diasilaké déning
siji pamranjangan minangka siji kelompok. Tahan formula utama kang wis
dipranjang ing konteks, amarga penutupan tableau sabanjuré bisa isih
ngacu marang formula iku. Miwiti saka cabang-cabang ketutup. Cabang kang
ketutup déning $\sFmla{\True}{\lfalse}$ mènèhi aksioma falsitas kiwa.
Pasangan kanthi tandha ngelawan mènèhi sekèn $!A,\Pi\Sequent\Lambda,!A$;
iki aksioma identitas yèn $!A$ atomik, lan yèn ora, nduwèni bukti
identitas umum saka \olref[seq][ex]{prop:G3c-axioms}. Kanggo saben
kelompok pamranjangan, gunakna aturan \LeftR{\star} utawa
\RightR{\star} kang cocog, kanthi konteks cabang kang ditahan. Yèn
nahan formula utama njalari salinan tambahan ing konklusi, busak salinan
iku nganggo kontraksi kang admisibel. Aturan universal kiwa lan
eksistensial tengen wis nahan formula utamané. Iki mènèhi bukti sekèn
wiwitan. Kanggo tuladha ing ndhuwur, pola aturan kang padha mènèhi bukti
iki; papat sekèn paling dhuwur nganggo identitas umum nalika formula
skematisé ora atomik:
~~~

## Use the four original axiom leaves in the printed derivation · line 202

~~~tex
\begin{maxwidth}
$
\AxiomC{}
\Deduce$!A \fCenter !A, !B$
\RightLabel{\RightR{\lor}}
\UnaryInf$!A \fCenter !A \lor !B$
\AxiomC{}
\Deduce$!A \fCenter !A, !C$
\RightLabel{\RightR{\lor}}
\UnaryInf$!A \fCenter !A \lor !C$
\RightLabel{\RightR{\land}}
\BinaryInf$!A \fCenter (!A \lor !B) \land (!A \lor !C)$
\AxiomC{}
\Deduce$!B, !C \fCenter !A, !B$
\RightLabel{\RightR{\lor}}
\UnaryInf$!B, !C \fCenter !A \lor !B$
\RightLabel{\LeftR{\land}}
\UnaryInf$!B \land !C \fCenter !A \lor !B$
\AxiomC{}
\Deduce$!B, !C \fCenter !A, !C$
\RightLabel{\RightR{\lor}}
\UnaryInf$!B, !C \fCenter !A \lor !C$
\RightLabel{\LeftR{\land}}
\UnaryInf$!B \land !C \fCenter !A \lor !C$
\RightLabel{\RightR{\land}}
\BinaryInf$!B \land !C \fCenter (!A \lor !B) \land
(!A \lor !C)$
\RightLabel{\LeftR{\lor}}
\BinaryInf$!A \lor (!B \land !C) \fCenter (!A \lor !B) \land
(!A \lor !C)$
\DisplayProof$
\end{maxwidth}
~~~
