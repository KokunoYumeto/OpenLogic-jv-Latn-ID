# content/lambda-calculus/lambda-definability/primitive-recursive-functions.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 f0461fa1ebbf2734a68677d9d7fa40f59af78790969472be877259dc39735b4c.

## Translate the first hypothesis without inserting a condition · line 32

~~~tex
  \ollabel{lem:comp} Upamakna fungsi total kanthi aritas $k$, yaiku $f$,
~~~

## Follow the authors’ list of component functions · line 33

~~~tex
  lan fungsi-fungsi total kanthi aritas $n$, yaiku $g_0, \dots, g_{k-1}$,
~~~

## Leave the exercise to the reader as in the original · line 45

~~~tex
  Binder input dipilih beda-beda lan seger marang F lan kabeh G, supaya ora ngrebut kemunculan bebas ing suku wakil. Kanggo input numeral, reduksi saben aplikasi G dhisik nganti numeral asil, banjur reduksi aplikasi F menyang numeral h; totalitas njamin kabeh asil kang dibutuhake ana. Verifikasi rincian kita tinggalake minangka latihan.
~~~

## Keep the original statement of the primitive recursion lemma · line 59

~~~tex
  Upamakna $f$ fungsi total kanthi aritas $n$ lan~$g$ fungsi total kanthi
~~~

## Separate the additional explanation of the template and its parameters · line 89

~~~tex
  kapindho dibalekake minangka nilai pungkasan $h$. Suku pambaru
  dimaksudake minangka cithakan kang peubah paramètere bebas lan
  kaiket nalika cithakan iki dilebokake ing suku utama. Saiki kita
  buktekake yen suku iki pancen makili rekursi primitif. Cithakan D dikembangaké ing awak H sadurungé abstraksi ing x. Pilih pangiket x, y lan p béda-béda lan seger tumrap F lan G. Pangiket pasangan uga seger. Kanthi mangkono, mung parameter cithakan kang disengaja dadi kaiket.
~~~

## Retain the authors’ alignment of the components · line 118

~~~tex
    & \redone \tuple{\fn{Succ} (\fn{Fst}\, \tuple{\num{m}, \num{h(n,m)}}),
      (G \, \num{n} (\fn{Fst}\, \tuple{\num{m}, \num{h(n,m)}}) (\fn{Snd}\, \tuple{\num{m}, \num{h(n,m)}}))}\\
~~~

## Retain the concluding closure claim without narrowing its scope · line 149

~~~tex
  lan miturut \olref{lem:comp} lan \olref{lem:prim}, kelas fungsi total kang
~~~

## Keep the parentheses, abstraction syntax and entire final display as printed · line 127

~~~tex
  \begin{align*}
    H\,\num n\,\num m &\ident (\lambd[x][\lambd[y][\fn{Snd} (y
        (\lambd[p][\tuple{\fn{Succ} (\fn{Fst}\, p), (G\, x\,
          (\fn{Fst}\, p)\, (\fn{Snd}\, p))}]) \tuple{\num{0}, F x})]])\\
    & \qquad\,\num n\, \num m\\
    & \red \fn{Snd} (\num m \,
    \underbrace{(\lambd[p][\tuple{\fn{Succ} (\fn{Fst}\, p), (G \,\num n\,
      (\fn{Fst}\, p) (\fn{Snd}\, p))}])}_{D_n} \tuple{\num{0}, F \num n})\\
    & \ident \fn{Snd} (\num m \, D_n\, \tuple{\num{0}, F \num n})\\
    & \red \fn{Snd} \,(D_n^m  \tuple{\num{0}, F \num n})\\
    & \red \fn{Snd} \,\tuple{\num{m}, \num{h(n, m)}} \\
    & \red \num{h(n,m)}. 
  \end{align*}  
~~~
