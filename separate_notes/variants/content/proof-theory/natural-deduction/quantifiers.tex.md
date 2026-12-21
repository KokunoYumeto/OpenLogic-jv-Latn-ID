# content/proof-theory/natural-deduction/quantifiers.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 a2484cd289a8e26918509e01c24edbff98abe3c8c3f04f66c57562e518abf94d.

## The lemma requires a term without the specified eigenvariables and imposes no closedness condition · line 38

~~~tex
ing~$\delta$, sarta $t$~suku katutup kang ora ngemot variabel
~~~

## The original repeats its universal-introduction display here. Keep the alternative existential tree separate · line 132

~~~tex
    \[
    \AxiomC{}
    \RightLabel{$\Subst{\delta_1'}{t}{c}$}
    \DeduceC{$\lexists[x][!A(x,t)]$}
    \AxiomC{$\Discharge{!A(a,t)}{x}$}
    \RightLabel{$\Subst{\delta_2'}{t}{c}$}
    \DeduceC{$\Subst{!C}{t}{c}$}
    \DischargeRule{\Elim{\lexists}}{x}
    \BinaryInfC{$\Subst{!C}{t}{c}$}
    \DisplayProof
    \]
~~~

## Keep c in the existential and C as printed · line 127

~~~tex
    kanggo $\lexists[x][!A(x,t)]$ lan
    $\Subst{!C}{t}{c}$ saka asumsi kabuka~$!A(a,t)$.
~~~

## Follow the authors’ stated condition on C and the open assumptions · line 144

~~~tex
    \Subst{!A(a,c)}{t}{c}$, lan konklusi
    ~$\Subst{!C}{t}{c}$ sarta kabèh asumsi kang isih kabuka
    ora ngemot~$a$.
~~~

## Limit the stated difference to replacement of eigenvariables · line 155

~~~tex
variabel eigen lan ngganti jeneng label asumsi kang dibusak kanthi
konsisten.
~~~

## Remove added preliminary relabelling procedure · line 160

~~~tex
Dhisik gantenana jeneng label asumsi kang dibusak kanthi konsisten,
supaya label pambusakan ora dienggo manèh ing sanjabané asumsi kang
dibusak déning inferènsiné. Iki njaga kabèh asumsi kabuka lan
struktur bukti, sarta nyegah substitusi lokal sabanjuré ngasilaké
formula kang ora cocog nanging labelé padha.

~~~

## Translate the immediate subproof without adding premise-specific conditions · line 169

~~~tex
kang nuju premis cilik kanggo eliminasi eksistensial, utawa
premis tunggal kanggo introduksi universal; yèn ora, sebut \emph{reged}.
~~~

## Select a highest eigenvariable inference as printed · line 177

~~~tex
inferènsi variabel eigen reged kang paling dhuwur,
~~~

## Restore the absence of any such inference as the reason · line 191

~~~tex
Bukti $\delta_2$ reguler, amarga saben inferènsi
variabel eigen ing kono resik. Kajaba iku, $c$ dudu variabel eigen
ing $\delta_2$, amarga inferènsi ndhuwur kaya mangkono uga bakal reged.
~~~

## Keep fewer than n in the induction argument · line 214

~~~tex
nganggo~$a$. Bukti asilé nduwèni paling akèh $n-1$
~~~

## Follow the exercise on the topmost inference · line 221

~~~tex
nalika inferènsi variabel eigen reged kang paling
~~~
