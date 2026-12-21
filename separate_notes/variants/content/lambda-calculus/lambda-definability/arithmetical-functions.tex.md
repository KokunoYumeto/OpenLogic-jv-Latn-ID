# content/lambda-calculus/lambda-definability/arithmetical-functions.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 e94e7439094051a79d2004846d5542c9f878ba8f6c3afc130322c1eac3b3cc0f.

## Keep the stated redex · line 35

~~~tex
   \intertext{Suku sisipan $\num{n}fx$ ngemot redex,
~~~

## End the proof with the authors’ conclusion · line 42

~~~tex
Aplikasi numeral marang f lan x nggunakake rong kontraksi beta. Aplikasi marang argumen a ing tampilan sadurungé nggunakake siji kontraksi.\end{proof}
~~~

## End the proof with the authors’ conclusion · line 112

~~~tex
Aplikasi rong binder lan aplikasi numeral marang rong argumen mbutuhake luwih saka siji kontraksi; panah sawetara langkah njaga trace panjumlahan kang bener.\end{proof}
~~~

## Restore the printed reduction arrow · line 37

~~~tex
     Mula $\num{n}fx \red f^nx$,
~~~

## Restore the printed reduction arrow · line 91

~~~tex
  (\lambd[{a}{b}][\lambd[fx][{a} f ({b} f x)]])\num n\,\num m & \red
~~~

## Restore the printed reduction arrow · line 93

~~~tex
  & \red \lambd[fx][\num{n}\, f (f^m x)] \\
~~~

## Restore the printed reduction arrow · line 94

~~~tex
  & \red \lambd[fx][f^n (f^m x)] \ident \num {n+m}.
~~~

## Restore the printed reduction arrow · line 100

~~~tex
& \red \num{n}\, \fn{Succ}\, \num{m}.
~~~
