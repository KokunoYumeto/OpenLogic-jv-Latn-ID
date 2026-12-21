# content/lambda-calculus/introduction/primitive-recursion.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 155d34f6d37ae1f0b0c3bda72ae2c863f51dddb612f01f941ef239e6afbce9d0.

## Use the original hypotheses and the function name from the opening paragraph · line 15

~~~tex
upamana wis ana suku $G'$ lan $H'$ kang
saben-saben !!{lambda define} fungsi total $g$
lan~$h$. Kita arep nemokake suku $F'$ kang
~~~

## Use the printed symbol for the term sought · line 25

~~~tex
lan~$H'$, cukup nemokake suku~$F'$ saengga
~~~

## Preserve the notation in the normalization claim · line 34

~~~tex
$F'(\num{n+1}, \num{\vec m})$ bakal
~~~

## End the sentence before the supplementary discussion · line 36

~~~tex
menehi asil kang bener. G-prima lan H-prima iku suku kang diwènèhaké. F-prima iku suku kang digolèki. Fungsi h nampa indeks sadurungé x. Pratelan numerik langsung iki kanggo g lan h total; kasus parsial umum dijupuk ing pungkasan \olref[min]{sec}.
~~~

## Retain the authors’ transition from the display · line 47

~~~tex
Tetepna $F'(u,\vec z)=F(u)(\vec z)$. Tegese, kanthi akal-akalan notasi lambda,
~~~

## End the discussion of extra parameters as in the source · line 50

~~~tex
ing notasi abstraksi lambda. V wis fungsi saka parameter sawise indeks dipasang, mula ora nampa indeks u maneh.
~~~

## Keep the original statement of closure · line 91

~~~tex
Fungsi total kang !!{lambda definable}
~~~

## Use the original notation for the successor · line 122

~~~tex
T(u) = \tuple{\fn{Succ}((u)_0), H((u)_0,(u)_1)}.
~~~

## Preserve the end of the proof · line 174

~~~tex
dibutuhake. Persamaan suku lumaku kanggo sembarang G lan H. Kanggo fungsi parsial, persamaan iki waé durung njamin manawa nilai kang ora ditegesi bakal tetep ora ditegesi.
~~~

## Use the original parameter in the defining equations · line 20

~~~tex
\begin{align*}
f(0, \vec z) & = g(\vec z) \\
f(x+1, \vec z) & = h(x, f(x,\vec z), \vec z).
\end{align*}
~~~

## Preserve the prime marks and equality signs as printed · line 26

~~~tex
\begin{align*}
F'(\num{0}, \vec z) & \equiv G'(\vec z) \\
F'(\overline{n+1}, \vec z) & \equiv H'(\num{n}, F'(\num{n}, \vec z), \vec z).
\end{align*}
~~~

## Retain both arguments in the displayed construction · line 45

~~~tex
H(u,v) & = \lambd[\vec z][H'(u,v(\vec z),\vec z)].
~~~
