# content/incompleteness/arithmetization-syntax/proofs-in-nd.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 e08551e7b5123245f989c5d19619d14e8f631e25d602ce60b82411266c3e76bf.

## Original inductive definition without preliminary relabelling of assumptions · line 25

~~~tex
  Sadurungé ngode !!a{derivation}~$\delta$ ing deduksi natural, gantenana label wilangan
  positif supaya inferensi pambebasan kang béda nduwé label kang béda.
  Label ing asumsi ngrujuk inferensi kasebut lan mung ana ing premis kang
  ngidinaké pambebasan miturut aturané. Pangowahan jeneng iki ora ngowahi
  formula utawa sesambungan pambebasan. Banjur $\Gn{\delta}$
  ditemtokake kanthi induktif kaya mangkene:
~~~

## The authors proceed directly to the proposition without inserting a Node predicate or extra tests on each subderivation · line 109

~~~tex
Upamana $\fn{Node}(d)$ predikat rekursif primitif
\[
\fn{Seq}(d)\land
[((d)_0=0\land\len{d}=3)\lor
 ((d)_0\leq3\land\len{d}=(d)_0+4)].
\]
Predikat iki mriksa wujud tupel kang pas kanggo asumsi utawa inferensi.
Saben tes aturan ing ngisor iki uga mbutuhake $\fn{Node}(d)$ lan
$\fn{Node}((d)_i)$ kanggo saben subderivasi langsung, $1\leq i\leq(d)_0$.


~~~

## The sequence length has the stated bound d · line 143

~~~tex
    sub-!!{derivation}s saka~$d$ (kanthi dawa kang uga rekursif primitif).
~~~

## Use the bound i less than d, with no paragraph about a different bound · line 145

~~~tex
    \begin{multline*}
    \fn{Assum}(x, d, n) \defiff {}\\
    \bexists{i<\len{\fn{SubtreeSeq}(d)}}{(\fn{SubtreeSeq}(d))_i =
      \tuple{0, x, n}}.
    \end{multline*}
Dhaptar saka SubtreeSeq bisa ngemu ulangan. Wates ing Assum yaiku dawa dhaptar kang nyata, sawijining wates rekursif primitif.
~~~

## Keep the transition to the condition on y in the authors’ sentence · line 154

~~~tex
    G\"odel~$x$, iku rekursif primitif. Relasi iki bener yen lan mung yen
~~~

## No additional restriction on n in implication introduction · line 216

~~~tex
  !!{formula} pungkasane $\delta_1$ yaiku~$!B$, lan nalika ana
  pambebasan, saben asumsi ing~$\delta$ kanthi label~$n$
  awujud~$!A$. Yen label pambebasan nol, ora ana asumsi kang
  dibebasake. Iki bisa
~~~

## Keep the identity case without inserting a last-rule test · line 206

~~~tex
  \begin{multline*}
    (d)_0 = 0 \land \fn{DischargeLabel}(d) = 0 \land \fn{LastRule}(d)=15 \land {}\\
    \bexists{t<d}{(\fn{ClTerm}(t) \land 
      \fn{EndFmla}(d) = {}\\
      \Gn{{\eq}(} \concat t \concat \Gn{,} \concat t \concat \Gn{)})}.
  \end{multline*}
~~~

## Keep the stated discharge condition in implication introduction without additional tests or a separate zero case · line 221

~~~tex
  \begin{multline*}
    (d)_0 = 1 \land \fn{LastRule}(d)=5 \land {}\\
    \bexists{a<d}{
      \fn{Sent}(a) \land (\fn{DischargeLabel}(d) = 0 \lor
       \fn{Discharge}(a, (d)_1, \fn{DischargeLabel}(d))) \land {}\\
      (\fn{DischargeLabel}(d)=0 \lor
       \fn{Assum}(a,(d)_1,\fn{DischargeLabel}(d))) \land {}\\
      \fn{EndFmla}(d) = (\Gn{(} \concat a \concat \Gn{\lif}
      \concat \fn{EndFmla}((d)_1) \concat \Gn{)})}
  \end{multline*}
Label nol ngidinaké introduksi implikasi tanpa asumsi kang dibebasaké.
~~~

## Use the existential introduction condition as printed · line 241

~~~tex
  \begin{multline*}
    (d)_0 = 1 \land \fn{DischargeLabel}(d) = 0 \land \fn{LastRule}(d)=13 \land {} \\
    \bexists{a < d}{\bexists{x<d}{\bexists{t<d}{
          (\fn{Frm}(a) \land \fn{ClTerm}(t) \land \fn{Var}(x)  \land {}}}}\\
    \fn{Subst}(a,t,x) = \fn{EndFmla}((d)_1) \land
    \fn{EndFmla}(d) = (\Gn{\lexists} \concat x \concat a)).
  \end{multline*}
~~~

## Keep the authors’ disjunction, the scope of Sent and the bounds in the assumption case · line 250

~~~tex
  \begin{multline*}
    \fn{Seq}(d) \land {}\\
    [((d)_0=0 \land \len{d}=3) \lor
    ((d)_0\le3 \land \len{d}=(d)_0+4)] \land {}\\
    \fn{Sent}(\fn{EndFmla}(d)) \land [\\
    (\fn{LastRule}(d) = 1 \land
    \fn{FollowsBy}_{\Intro\land}(d)) \lor \dots \lor {}\\
    (\fn{LastRule}(d) = 16 \land \fn{FollowsBy}_{\Elim\eq}(d)) \lor {}\\
    \bexists{n<d}{\bexists{x<d}{(d = \tuple{0, x, n})}}].
  \end{multline*}
~~~

## Keep the reference to the first line · line 260

~~~tex
  Tes Sent mesthekake yen !!{formula} pungkasane~$d$ iku
~~~

## The proposed account of Seq and zero to three premises is separate · line 262

~~~tex
Seq mriksa kode rerangken sah kanthi faktorisasi prima winates, kalebu kode kosong nol lan siji. Dawa tupel nemtokaké kasus asumsi lan aturan mawa nol nganti telung premis.

~~~

## Deriv uses Correct on the subtree sequence, with no Labels conjunct or argument about node occurrences · line 295

~~~tex
  \[
  \fn{Labels}(d)\land\bforall{i<\len{\fn{SubtreeSeq}(d)}}{\fn{Correct}((\fn{SubtreeSeq}(d))_i)}.
  \]
Ing kéné $\fn{Labels}(d)$ mriksa konvensi pelabelan ing definisi
pangodean. Label inferensi positif mung kena ana ing aturan pambebasan, lan
saben label iku kagungané siji kemunculan inferensi waé. Saben asumsi kanthi
label iku kudu ana ing ndhuwur inferensi kasebut, ing premis kang ngidinaké
pambebasan miturut aturané: kanggo $\Elim{\lor}$ yaiku premis kapindho lan
katelu, lan kanggo $\Elim{\lexists}$ yaiku premis kapindho. Asumsi kanthi
label positif kang ora nduwé inferensi cocog ing wit isih kabuka ing
subderivasi iki. Tes iki rekursif primitif: enumerasikna kemunculan simpul
nganggo jalur indeks anak kang dawané paling akeh $d$, banjur bandhingna
label lan jalur leluhuré. Kode anak kang sah luwih cilik tinimbang kode
induk, mula wates iki nyakup saben kemunculan. Bédané karo dhaptar subwit
kumulatif, jalur kemunculan mbedakaké salinan kapisah saka sawijining subwit.
~~~

## Retain if in the statement introducing OpenAssum · line 314

~~~tex
  kang bener yen lan mung yen $z$ iku wilangan G\"odel saka asumsi~$!A$
~~~

## Preserve the label n without qualifying its sign · line 321

~~~tex
  label positif~$n$ ing sub-!!{derivation} saka~$\delta$ kang dipungkasi
~~~

## There is no zero case in the condition on sequences · line 333

~~~tex
  pambebasan~$n$ kanggo label positif, utawa yen label mau nol, mula $!A$ iku asumsi kang !!a{undischarged}
~~~

## Use the stated subderivation index j · line 344

~~~tex
  $\bexists{j<(d')_0}{d = (d')_{j+1}}$. Mula
~~~

## Retain Subseq and the strict bound by SubtreeSeq with the final discharge inequality, without a separate argument justifying an alternative test · line 346

~~~tex
  \begin{multline*}
    \bexists{s\le\fn{SubtreeSeq}(d)}{
      \fn{Seq}(s) \land \len{s}>0 \land {}\\
      \fn{Subseq}(s, \fn{SubtreeSeq}(d))
      \land (s)_0 = d \land {}\\
      \bexists{n<d}{(s)_{\len{s} \tsub 1} = \tuple{0, z, n} \land {}\\
        \bforall{i<(\len{s} \tsub 1)}{
          \fn{Subderiv}((s)_{i+1}, (s)_i) \land
          (n=0 \lor \fn{DischargeLabel}((s)_i) \neq n)}}}.
  \end{multline*}
Label nol ora mbebasaké asumsi. Jalur kang labelé nol bisa ngliwati aturan kanthi label nol. Tes kasebut uga mriksa manawa kode jalur sah lan jaluré isi.
Kode jalur bisa padha karo kode SubtreeSeq yèn kabèh dhaptar iku sawijining jalur.
Tes $\fn{Subderiv}$ kang kapisah netepaké urutan jalur. Watesé cukup
amarga saben jalur saka oyod menyang godhong nduwé kemunculan kang njaga
urutan ing dhaptar subwit kumulatif, mula kode pangkat primané ora ngluwihi
kode dhaptar kasebut.
~~~
