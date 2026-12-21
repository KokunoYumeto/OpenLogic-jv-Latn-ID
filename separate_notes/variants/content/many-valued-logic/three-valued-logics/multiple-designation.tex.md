# content/many-valued-logic/three-valued-logics/multiple-designation.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 3be8d327484f91dd09cf05e8cad7de21a9c6954d8da544f4fe00a27c7a050ca1.

## Restore the standard propositional language without extra conditions on constants. · line 23

~~~tex
  \item Perangan tanpa tetapan saka basa proposisional baku
  $\Lang L_0$ kang ngemot $\lnot$, $\land$, $\lor$, $\lif$.
~~~

## Restore the standard propositional language without extra conditions on constants. · line 35

~~~tex
  \item Perangan tanpa tetapan saka basa proposisional baku
  $\Lang L_0$ kang mung ngemot $\lnot$, $\land$, $\lor$, $\lif$,
~~~

## Remove the additional restriction following the LP matrix. · line 29

~~~tex
Basa matriks LP diwatesi marang konektif kang wis diwenehi fungsi, tanpa tetapan.

~~~

## Remove the additional restriction following the Halldén matrix. · line 52

~~~tex
Basa matriks Hallden diwatesi marang patang konektif lan plus kang wis diinterpretasi, tanpa tetapan.

~~~

## The logic argument comes before the formula in the original here. · line 74

~~~tex
  v(!A)[\LogLP] = \pValue v(!A)[\LogKs] = \False$. Miturut klaim
~~~

## Keep the same placement in the next line. · line 75

~~~tex
  kang bakal dibuktekake, $\pValue{v'}(!A)[\LogCL] = \False$,
~~~

## No additional condition in the basis step. · line 92

~~~tex
    \item Dhasar induksi: $!A \ident p$. Yen nilai variabel p salah utawa
    bener, miturut \olref[syn][val]{defn:pValue},
~~~

## Keep the two conclusions without the new undefined-value case. · line 95

~~~tex
    iki negesake (a) lan~(b). Yen nilai variabel p ora katetepake,
    prasyarat (a) lan (b) loro-lorone ora kawujud. Kesamaan ing basis diwatesi marang nilai False lan True; ing nilai Undef, anteseden induksi ora lumaku.
~~~

## Restore the repeated B in this premise. The following conclusion still uses C. · line 118

~~~tex
      $\pValue v(!C)[\LogKs] = \False$ kudu lumaku. Miturut
~~~

## Restore the repeated B in this premise. The following conclusion still uses C. · line 126

~~~tex
      $\pValue v(!C)[\LogKs] = \True$. Miturut hipotesis induksi,
~~~

## Keep the suggestion about the second operand outside the proof. · line 131

~~~tex
  \end{enumerate} Operand kapindho ing loro premis konjungsi yaiku C, dudu B kang rangkep.
~~~

## No extra restriction on the shared language in the original. · line 152

~~~tex
Sanajan tautologie padha karo logika klasik ing perangan basa
tanpa operator tambahan, sesambungan konsekuensine beda. Umpamane,
~~~

## Omit the repeated editorial qualification. · line 157

~~~tex
yen $!B$~iku tautologi.) Kesamaan tautologi diwaca ing basa bebarengan tanpa operator tambahan; pratelan LP tetep.
~~~

## The question only changes the designated values. · line 173

~~~tex
Kepriye yen $\Undef$ uga dadi nilai pinilih ing $\LogLuk[3]$ lan
fungsi kabeneran kanggo $\lif$ uga diowahi?
~~~

## The authors specify Łukasiewicz truth functions by reference. Keep the alternative table separate. · line 183

~~~tex
    \item Fungsi kabeneran kanggo~$\lif$ diwenehake dening
    \[
      \begin{array}{c|ccc}
        \tf{\lif} & \True & \Undef & \False\\
        \hline
        \True & \True & \False & \False\\
        \Undef & \True & \Undef & \False\\
        \False & \True & \True & \True
      \end{array}
    \]
    lan fungsi kabeneran liyane padha karo logika \L ukasiewicz~$\LogLuk[3]$
    (kanthi $\tf{\lfalse} = \False$).
~~~
