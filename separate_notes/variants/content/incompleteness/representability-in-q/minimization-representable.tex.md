# content/incompleteness/representability-in-q/minimization-representable.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 03360182d7c141c03b06014cd70a03f03733b6afcab739a7088bb1f9d532013e.

## Use the same two steps after step 5 as the authors, without extra inferences or commentary · line 58

~~~tex
  \Th{Q} & \Proves \eq[(a' + \num n)'][((a + \num n)')'] \quad
  \text{hipotesis induksi lan kongruensi penerus} \ollabel{step6}\\
  \Th{Q} & \Proves \eq[((a + \num n)')'][(a + \num n')'] \quad
  \text{aksioma $!Q_5$ lan kongruensi penerus} \notag\\
  \Th{Q} & \Proves \eq[(a' + \num n')][(a + \num n')'] \quad
  \text{miturut \olref{step5}, \olref{step6} lan transitivitas.} \notag
\end{align} Langkah induksi nggunakake hipotesis kanggo n, kongruensi penerus, lan Q5 kanggo loro suku. Transitivitas banjur menehi asil kanggo n tambah siji.
~~~

## Keep the prime printed in the existential generalization · line 190

~~~tex
eksistensial marang~$c$ lan ngelingi yen $\num{m}' \ident
~~~

## Place the explanation of the witness outside the proof · line 192

~~~tex
$a < \num{m+1}$. Ing langkah Q5, pilih saksi c, kang penerusé ana ing jumlah kasebut.
~~~

## Keep the opening assumption of regularity in the introduction, without repeating it as a new hypothesis in the proposition · line 211

~~~tex
Yen fungsi kang diwakili iku reguler lan $!A_g(x, z, y)$ makili $g(x, z)$ ing~$\Th{Q}$, mula
~~~

## End the statement where the original ends · line 216

~~~tex
makili $f(z) = \umin{x}{[g(x, z) = 0]}$. Regularitas njamin anané nol kanggo saben input, mula minimisasi ngasilaké nilai kanggo saben input.
~~~
