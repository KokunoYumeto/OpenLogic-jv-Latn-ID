# content/lambda-calculus/church-rosser/parallel-beta-eta-reduction.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 65a625aa83ad306fccbe77e617eb134be650faaa2c074e7a9bc6bda8682dfd19.

## Keep the single beta arrow in the premise of the second clause · line 27

~~~tex
    \item \ollabel{defn:beredpar2} Yen $N \beredpar N'$, mula $\lambd[x][N] \beredpar
~~~

## Use the free-variable expression as printed in the fifth clause · line 34

~~~tex
      \beredpar N'$, kanthi syarat $x \notin \FV{N}$.
~~~

## Use the original unconditional second development clause · line 54

~~~tex
    \becd{(\lambd[x][N])} &= \lambd[x][\becd{N}] && \text{yen abstraksi iki dudu redex-$\eta$} \ollabel{defn:becd2}\\
~~~

## Keep the final development equation with its original condition · line 57

~~~tex
    \becd{(\lambd[x][Nx])} &= \becd{N} && \text{yen $x\notin\FV{N}$} \ollabel{defn:becd5}
~~~

## Use the stated list of terms and variables in the substitution proof · line 73

~~~tex
  Yen aturan pungkasan \olref{defn:beredpar5}, $M=\lambd[x][Nx]$,
  $M'=N'$ kanggo sawijining $x$, $N$, lan $N'$ kanthi
  $x\notin\FV{N}$ lan $N\beredpar N'$.
~~~

## Translate the authors’ induction on the derivation and the final eta case. Keep the alternative term-size induction separate · line 89

~~~tex
  Gunakna induksi kuwat tumrap ukuran wit suku M, kanggo saben asil paralel lan wakil alfa. Panggantos jeneng pangiket ora ngowahi ukuran. Hipotesis induksi lumaku tumrap saben subsuku kang luwih cilik, kalebu premis aturan paralel. Invariansi alfa lan teorema substitusi ngidinaké pilihan pangiket seger.
  Loro fakta pambiyantu ora gumantung lemma segitiga iki. Kapisan, $A\beredpar A'$ menehi $\FV{A'}\subseteq\FV{A}$, kanthi induksi ing limang aturan. Variabel langsung; abstraksi mbusak binder saka loro himpunan; aplikasi nggunakake gabungan himpunan. Ing kontraksi beta, rumus FV substitusi menehi $\FV{\Subst{N'}{Q'}{x}}\subseteq(\FV{N'}\setminus\{x\})\cup\FV{Q'}\subseteq(\FV{N}\setminus\{x\})\cup\FV{Q}$, yaiku FV sumber. Ing kontraksi eta, FV sumber $\lambd[x][Lx]$ padha karo FV L amarga x ora bebas ing L, lan hipotesis induksi menehi FV asil minangka subhimpunane. Kapindho, $A\beredpar\becd{A}$ kanthi induksi struktural ing klausa pangembangan: variabel refleksif, abstraksi dudu eta nggunakake aturan abstraksi, aplikasi dudu beta nggunakake aturan aplikasi, redex beta nggunakake aturan kontraksi, lan redex eta nggunakake aturan eta. Mula $\FV{\becd{A}}\subseteq\FV{A}$ uga wis kabukten sadurunge lemma segitiga.

  Saiki dipriksa kabeh wangun sumber lan aturan pungkasan.
  \begin{enumerate}
  \item Yen M variabel, asil mung variabel kang padha lan langkah kang dibutuhake refleksif.
  \item Yen $M=\lambd[x][N]$ dudu redex eta, mung aturan abstraksi kang bisa dienggo: $M'=\lambd[x][N']$ kanthi $N\beredpar N'$. Hipotesis induksi menehi $N'\beredpar\becd{N}$, banjur abstraksi menehi $M'\beredpar\lambd[x][\becd{N}]=\becd{M}$.
  \item Yen $M=\lambd[x][Lx]$ kanthi $x\notin\FV{L}$, ana rong kemungkinan. Yen aturan eta pungkasan, $M'=L'$ kanthi $L\beredpar L'$, lan hipotesis induksi langsung menehi $L'\beredpar\becd{L}=\becd{M}$. Yen aturan abstraksi pungkasan, awak $Lx\beredpar S$ lan $M'=\lambd[x][S]$. Yen awak nggunakake aturan aplikasi, $S=L'x$ kanthi $L\beredpar L'$. Fakta FV njamin $x\notin\FV{L'}$, lan hipotesis induksi $L'\beredpar\becd{L}$ menehi $\lambd[x][L'x]\beredpar\becd{L}$ kanthi aturan eta. Yen awak nggunakake kontraksi beta, $L=\lambd[z][A]$ lan $S=\Subst{A'}{x}{z}$ kanthi $A\beredpar A'$. Pilih z beda x lan seger supaya panggantian aman. Amarga $x\notin\FV{L}$ lan $z\neq x$, x ora bebas ing A; fakta FV uga menehi $x\notin\FV{A'}$. Mula $\lambd[x][\Subst{A'}{x}{z}]$ padha nganti alfa karo $\lambd[z][A']$. Ana langkah $L\beredpar\lambd[z][A']$ kanthi aturan abstraksi. Amarga ukuran L luwih cilik tinimbang M, hipotesis induksi menehi $\lambd[z][A']\beredpar\becd{L}=\becd{M}$. Iki nutup kasus awak beta ing abstraksi eta.
  \item Yen $M=PQ$, aturan pungkasan bisa kontraksi beta utawa aplikasi. Kanggo kontraksi beta, $P=\lambd[x][N]$, $N\beredpar N'$, $Q\beredpar Q'$ lan $M'=\Subst{N'}{Q'}{x}$. Hipotesis induksi kanggo N lan Q, banjur \olref{lem:comp}, menehi $M'\beredpar\Subst{\becd{N}}{\becd{Q}}{x}=\becd{M}$. Kanggo aturan aplikasi, $M'=P'Q'$ kanthi $P\beredpar P'$ lan $Q\beredpar Q'$. Yen P dudu abstraksi, hipotesis induksi lan aturan aplikasi menehi $P'Q'\beredpar\becd{P}\becd{Q}=\becd{M}$, senajan P-prima bisa dadi abstraksi. Yen $P=\lambd[x][N]$ lan langkah P nggunakake abstraksi, $P'=\lambd[x][N']$ kanthi $N\beredpar N'$; hipotesis induksi lan aturan kontraksi beta menehi asil kang padha.
  Yen langkah P nggunakake eta, $P=\lambd[x][Lx]$, $P'=L'$, $L\beredpar L'$ lan $x\notin\FV{L}$. Pilih x uga seger marang Q. Fakta FV menehi $x\notin\FV{L'}$. Ana langkah $Lx\beredpar L'x$ kanthi aplikasi. Suku sumber Lx luwih cilik tinimbang M, mula induksi kuwat menehi $L'x\beredpar\becd{(Lx)}$. Hipotesis induksi kanggo Q menehi $Q'\beredpar\becd{Q}$. Kompatibilitas substitusi saiki menehi
  \[
    L'Q'=\Subst{(L'x)}{Q'}{x}
    \beredpar\Subst{\becd{(Lx)}}{\becd{Q}}{x}
    =\becd{((\lambd[x][Lx])Q)}=\becd{M}.
  \]
  Iki nutup kasus fungsi eta ing aplikasi; ora nggunakake hipotesis induksi derivasi kanggo langkah anyar tanpa alasan ukuran.
  \end{enumerate}
  Kabeh aturan pungkasan wis kacakup, mula lemma segitiga kabukten.
~~~

## Use the original one-line proof without the additional argument or external reference · line 115

~~~tex
  Yen loro langkah paralel metu saka sumber kang padha, \olref{lem:cont} menehi siji langkah saka saben asil menyang pangembangan lengkap sumber kasebut. Mula iki sipat intan kang dikarepake. Kanggo cara reduksi paralel, delengen Mario Román García, \href{https://www.its.caltech.edu/~matilde/LambdaCalculusCategoryTheory.pdf}{Category Theory and Lambda Calculus} (2018), bagean 1.1.7, Definisi 1.11 lan Lema 1.12, kaca 19--20.
~~~
