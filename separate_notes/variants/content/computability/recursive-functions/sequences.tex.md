# content/computability/recursive-functions/sequences.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 7c175504d91fd3f9a9d51fb8ce6bd54569969aa462bad81f6d4a9778f625de8f.

## Keep the two original codes for the empty sequence, without an additional validity test · line 26

~~~tex
kang béda. Kita bisa nggunakake $0$ utawa~$1$ kanggo
~~~

## Keep the two original codes for the empty sequence, without an additional validity test · line 28

~~~tex
nglambangake~$0$. Kode kanonik kanggo rerangken kosong dipilih nol; siji mung wakil alternatif saka rerangken kosong. Rerangken ora kosong nganggo faktor prima kang runtut wiwit prima loro, kabeh pangkate positif. Ora kabeh wilangan asli dadi kode sah; rumus operasi ing ngisor iki menehi fungsi total, nanging makna minangka operasi rerangken ditrapake marang kode sah.
~~~

## Keep the two original codes for the empty sequence, without an additional validity test · line 133

~~~tex
Ora saben wilangan asli iku kode rerangken. Predikat rekursif primitif
$\fn{Seq}(s)$ mriksa iki:
\[
\fn{Seq}(s) \defiff s=0 \lor s=\prod_{i<\len{s}} p_i^{(s)_i+1}.
\]
Asil kali kosong yaiku $1$, mula rong kode rerangken kosong kalebu.
Kesamaan iki nyingkiraké faktor prima tambahan lan sela ing rerangken
wiwitan wilangan prima.


~~~

## Use the given bound with no additional case for zero length · line 177

~~~tex
Kanthi tembung liya, kanggo dawa positif, yen
kita netepake
~~~

## Use the given bound with no additional case for zero length · line 184

~~~tex
Yen dawane nol, kita netepake nilai wates iki
dadi siji supaya uga nyakup kode nol kanggo
rerangken kosong. Rumus nganggo indeks k minus siji mbutuhaké dawa positif.
%
%

~~~

## Retain the original concatenation formula, including both quantifiers and their grouping · line 196

~~~tex
gandhengan), lan wates panggolekane. Yen $\len{t}=0$, tetepna
$\fn{concat}(s,t)=s$. Kanggo $\len{t}>0$, iki kang nyukupi:
\begin{align*}
  \fn{concat}(s,t) = {} & \bmin{v < \fn{sequenceBound}(s+t,\len{s} +
    \len{t})}{} \\
  & \quad(\len{v} = \len{s} + \len{t} \land {}\\
    & \qquad \bforall{i < \len{v}}{(p_i \mid v)} \land {} \\
    & \qquad \bforall{i < \len{s}}{((v)_i = (s)_i)} \land {} \\
      & \qquad \bforall{j < \len{t}}{((v)_{\len{s}+j} = (t)_j)})
\end{align*}
~~~

## Keep the domain wording of the original subsequence exercise · line 232

~~~tex
  unsur kaping~$i$ nalika $i+n\leq\len{s}$, lan ngasilake $0$ yen ora, iku rekursif primitif.
~~~
