# content/lambda-calculus/lambda-definability/fixpoints.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 1cd2075582ac9369eeeff65c94883c3125296fb5d7782de7eda220aa138dc77d.

## Preserve the definition of Mult including the argument order and plain zero · line 24

~~~tex
\fn{Mult} \ident \lambd[ab][a (\fn{Add}\, b) \num{0}]
~~~

## Translate the premise about a term representing the factorial function · line 48

~~~tex
Nanging definisi rekursif mau isih menehi pituduh. Yen f suku kang makili faktorial ing input numeral, suku
~~~

## Translate the authors’ fixed point argument without the alternate account of numeral inputs · line 52

~~~tex
kang ditrapake marang f uga makili faktorial ing input numeral. Persetujuan asil aritmetika iki dhewe ora mbuktekake yen rong suku padha nganti beta; wakil fungsi aritmetika ora kudu mung siji kelas beta. Titik tetep sintaktis saka Fac-prima iku suku f kang nyukupi $\fn{Fac}'\,f\equal[\beta]f$. Ing ngisor iki kita milih titik tetep kasebut kanthi kombinator Y, banjur mbuktekake perwakilan faktorial saka kasus nol lan langkah rekursi. Mula ora ana inferensi saka mung padha output numeral menyang ekuivalensi kabeh term.
~~~

## Preserve the wording that Yg is a redex · line 82

~~~tex
Mesthi wae, amarga $Yg$ ngemot redex, reduksi bisa terus tanpa wates:
~~~

## Retain the authors’ image of repeated self-application · line 89

~~~tex
Mula $Yg$ bisa dibayangake minangka aplikasi $g$ kang terus disarangake
tanpa wates. Yen $g$ ditrapake sepisan maneh,
~~~

## End the example at the final display without our induction argument · line 130

~~~tex
\end{align*} Runtutan pungkasan banjur direduksi dadi numeral Church enem. Kanthi umum, kasus nol milih numeral siji tanpa perlu ngevaluasi cabang rekursif, lan induksi ing input positif nggunakake hipotesis kanggo predecessor banjur perkalian total; iki mbuktekake perwakilan kabeh faktorial.
~~~

## Retain the original conclusion without a qualification about termination · line 148

~~~tex
\end{align*} Persamaan iki menehi solusi nganti beta, nanging ora dhewe menehi totalitas utawa terminasi.
~~~

## Retain the attribution to Alonzo Church in the source · line 151

~~~tex
Turing. Kombinator paradoks Curry iku versi liya kang kita
arani~$Y_C$:
~~~

## Keep the comparison with Turing in its original form · line 156

~~~tex
Kombinator Curry njamin $Y_Cg \equal[\beta] g(Y_Cg)$; unfolding maju kanthi wangun literal kang dijamin Turing ora dijamin umum dening sipat ekuivalensi iki. Kanggo g kang variabel bebas, ora $Y_Cg \bred g(Y_Cg)$.
~~~

## End the abbreviation where the original does · line 158

~~~tex
$Y_C \ident \lambd[g][VV]$, kanthi cekakan iku dimekarake
ing sangisore pengiket paramètere. Banjur
~~~

## Keep the original parentheses in the application of the fixpoint theorem · line 141

~~~tex
G \ident (Y \lambd[g][\lambd[x_1\dots x_n][N]]) & \red (\lambd[g][\lambd[x_1\dots x_n][N]])(Y \lambd[g][\lambd[x_1\dots x_n][N]])\\
~~~
