# content/lambda-calculus/syntax/alpha.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 859f4e3659218e8729f7579f39d15de97b63edb185069144fd5fbadf23bc7c56.

## Only the later definitions state that the variables differ · line 23

~~~tex
  $\lambd[x][N]$, $x \neq y$,
~~~

## Translate the explanation of smallest as given after the definition · line 101

~~~tex
kang diwajibake dening refleksivitas,
transitivitas, lan $\aconvone$.
~~~

## Leave the new freshness condition outside the example · line 134

~~~tex
  kang biji $f$ lan $g$ beda. Ing conto kapindho iki, f lan g iku jeneng beda kang kalorone beda saka binder x; syarat kesegaran ing conto kapisan uga njaga f bebas.
~~~

## Restore the original step with x and its reference · line 180

~~~tex
        & = \FV{N} \setminus \{y\}
         && \text{miturut \olref[sub]{thm:notinfv}} \\
        & = \FV{N} \setminus \{x\} \\
~~~

## Keep the stated variable of the inverse lemma · line 211

~~~tex
    Kapisan, $x \notin
~~~

## Leave out the added justification of the altered variable · line 213

~~~tex
    \olref[sub]{thm:clr}, amarga
    $x \neq y$. Miturut
~~~

## Keep the remaining cases for the exercise · line 224

~~~tex
  \item Telung kasus kompatibilitas
    ngetutake hipotesis induksi.

~~~

## Translate just the appeal to the lemma · line 275

~~~tex
  Langsung saka \olref{lem:fv-one}
  lan definisi tutupan refleksif-transitif.
~~~

## Preserve the word always in the statement about substitution · line 300

~~~tex
katetepake. Asile njaga
~~~

## Keep the original exercise prompt · line 329

~~~tex
  Jlentrehna kabeh kasus induksi ing bukti \olref[lam][syn][alp]{thm:sub}.
~~~

## Keep the stated pair and primes in the corollary · line 338

~~~tex
  $M'' \aeq M$ lan $R'' \aeq R'$
  kanthi $\Subst{M''}{R''}{y}$
~~~

## Keep the new binding-tree discussion and Harper citation separate · line 346

~~~tex
  Langsung saka \olref{thm:sub}. Bukti substitusi milih pangiket seger kanggo njamin substitusi ditegesi ing awak. Keunikan nganti alfa ndhèrèk saka wit pangiket. Kanggo rujukan primer babagan substitusi nganti ekuivalensi alfa, delengen \href{https://www.cs.cmu.edu/~rwh/pfpl/supplements/ulc.pdf}{Robert Harper, Church's Lambda Calculus}, perangan 5, gladhèn 5.1, kaca 6.
~~~

## Translate the original three induction cases, its references and the displayed calculation. Keep the alternative binding-tree proof in a separate document. · line 317

~~~tex
  Kita nggunakake wit pangiket kanggo ngrampungake bukti tanpa nganggep teorema substitusi iki minangka premis. Saka wit pambentukan sawijining suku $A$, gawe $B(A)$: jeneng ing simpul abstraksi dibusak; godhong variabel bebas tetep diwenehi jeneng; godhong variabel kaiket diwenehi tandha kaiket lan cacah abstraksi ing antarane godhong lan binder paling cedhak kang ngiket. Tandha bebas lan kaiket dibedakake, mula jeneng bebas ora bisa diwaca minangka indeks kaiket.
  \begin{enumerate}
  \item Saben generator rename kaiket njaga wit iki: kemunculan kang diowahi tetep ngrujuk menyang binder padha, lan syarat kesegaran njaga kemunculan bebas. Telung aturan konteks uga njaga wit. Mula ekuivalensi alfa menehi wit padha. Kosok baline, yen rong suku nduweni wit padha, pilih jeneng beda-beda kanggo kabeh simpul abstraksi, ing njaba kabeh jeneng kang ana ing loro suku. Ganti jeneng binder saka paling njero menyang paling njaba. Nalika binder njaba diganti, kabeh binder ing awake wis nduweni jeneng seger kang beda saka jeneng lawas lan anyar, mula substitusi kanggo rename katetepake. Kaloro suku banjur dadi wakil literal padha, amarga godhong kaiket ngrujuk simpul padha lan godhong bebas nduweni jeneng padha. Dadi wit padha yen lan mung yen suku ekuivalen alfa.
  \item Kanggo anane wakil, pilih kabeh jeneng binder $M$ beda-beda lan ing njaba kabeh jeneng kang ana ing $M$, $R$, lan variabel $y$, banjur nindakake rename saka njero metu kaya ing ndhuwur. Wakil anyar $M'$ ekuivalen alfa karo $M$. Ing saben abstraksi, binder beda saka $y$ lan ora ana ing variabel bebas $R$. Kanthi induksi tumrap pambentukan wakil iki, substitusi ing variabel katetepake, ing aplikasi katetepake ing rong subsuku, lan ing abstraksi katetepake ing awak lan nyukupi syarat binder. Mula $\Subst{M'}{R}{y}$ katetepake.

      \item Kanggo keunikan, ing wit $B(A)$ ganti saben godhong bebas kanthi jeneng $y$ nganggo wit $B(C)$; godhong kaiket lan pranala menyang binder tetep. Ing wit kang dilebokake, kemunculan kaiket tetep ngrujuk binder ing wit kasebut, lan kemunculan bebas tetep bebas. Dadi asil panggantian wit iki mung gumantung marang $B(A)$, $B(C)$, lan $y$.
    Yen $\Subst{A}{C}{y}$ katetepake, wit asile persis asil panggantian iki. Iki kabukten kanthi induksi tumrap klausa substitusi, kanthi dhaptar binder njaba dijaga nalika mlebu awak: variabel $y$ diganti, variabel liyane tetep, lan aplikasi nggabungake asil rong induksi. Ing klausa abstraksi rekursif, binder beda saka $y$ lan ora bebas ing $C$, mula ora ana godhong bebas saka suku kang dilebokake kang direbut; hipotesis induksi ing awak banjur ditrapake. Argumèn iki uga lumaku kanggo substitusi parsial nalika substitusi ditegesi.
    Saiki $M'$ lan $M''$ nduweni wit padha amarga kalorone ekuivalen alfa karo $M$, lan $R$ lan $R''$ nduweni wit padha. Loro substitusi katetepake ing premis teorema, mula panggantian wit mau menehi wit asil padha. Miturut karakterisasi ing langkah kapisan, loro asil ekuivalen alfa. Iki menehi keunikan kang dibutuhake, tanpa nyimpulake kesamaan literal saka ekuivalensi alfa.
  \end{enumerate}
~~~

## Use the original notation at the opening of this case · line 167

~~~tex
    \item Yen $x \in \FV{N}$, mula:
~~~

## Use the original notation at the opening of this case · line 176

~~~tex
    \item Yen $x \notin \FV{N}$, mula:
~~~
