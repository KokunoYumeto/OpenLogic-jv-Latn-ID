# content/lambda-calculus/introduction/minimization.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 6ea5394157e50362d08c8361c57a04832bb7f501bfd9f53c718b0828ae2402aa.

## Begin the proof with the authors’ description of the construction · line 22

~~~tex
Kanggo mbangun wakil kang ketat tanpa bukti bunder, luwih dhisik kita nindakake kasus f rekursif primitif total. Pilih wakile minangka suku katutup kanthi ngganti variabel bebas nganggo
suku katutup; saben input numerik direduksi dadi numeral katutup, mula kabeh
nilai kang dibutuhake tetep. Bukti kasus parsial umum dijupuk sawise kesepadanan komputabilitas rampung ing pungkasan perangan iki. Gagasane kira-kira kaya mangkene. Yen
~~~

## Use the original premise of the detailed proof · line 39

~~~tex
Mangkene rinciane. Ing subkasus tes rekursif primitif total iki, $f$ iku
~~~

## Preserve the successor notation in the fixed point argument · line 52

~~~tex
H(\num{n}) \equiv D(\num{n}, H(\fn{Succ}(\num{n})), F(x, \num{n})).
~~~

## Preserve the successor notation in the fixed point argument · line 58

~~~tex
\lambd[h][\lambd[z][D(z,(h(\fn{Succ}(z))),F(x,z))]],
~~~

## Preserve the successor notation in the fixed point argument · line 73

~~~tex
& \red D(\num{n}, H(\fn{Succ}(\num{n})), F(x, \num{n})),
~~~

## Preserve the successor notation in the fixed point argument · line 82

~~~tex
$H(\fn{Succ}(\num{n}))$ yen
~~~

## Leave the added totality and combinator discussion outside the proof · line 60

~~~tex
banjur tetepna $H$ minangka suku~$YU$, kanthi Y kombinator Turing saka perangan sadurunge lan kabeh binder seger kanggo x. Bukti langsung iki kanggo tes total. Kasus parsial umum dirembug ing pungkasan.
~~~

## End the proof at the authors’ final sentence and keep the alternative argument and citation separate · line 93

~~~tex
wujud normal yen ora. Tes ing konstruksi langsung iki rekursif primitif total. Tanpa totalitas iki, sawijining awak sèlèktor kang ngemot Omega bisa ilang nalika diwènèhi numeral nol. Yèn tes total ora tau nemokaké nol, reduksi normal saka kiwa-njaba terus ngembangaké cabang panelusuran lan ora tekan wujud normal. Iki nggunakake \href{https://www.csc.kth.se/utbildning/kth/kurser/DD2471/moddb10/lankar/barendregt.94.pdf}{Teorema Normalisasi 4.22 saka Barendregt lan Barendsen, Introduction to Lambda Calculus, kaca 29}.
\par Kanggo ngrampungake arah komputabel marang definabilitas tanpa komposisi parsial kang ora ketat, gunakna Teorema Wujud Normal Kleene. Tetepna indeks program. Q minangka suku katutup kang makili tes rekursif primitif total kang mbalekake numeral nol persis nalika calon kode menehi komputasi sah kanggo input x, lan numeral siji yen ora. E minangka suku katutup kang makili pambaca asil kode rekursif primitif total kang ngasilake asil saka kode komputasi. Rekursi primitif lan komposisi fungsi total ing perangan sadurunge wis menehi rong suku iki. Kanthi binder seger, tetepna
\begin{align*}
V & = \lambd[h][\lambd[z][D(E(z),h(\fn{Succ}(z)),Q(x,z))]], \\
J & = YV, \qquad L = \lambd[x][J(\num{0})].
\end{align*}
Y ing kene kombinator Turing. Yen ana kode komputasi sah, panelusuran tekan kode sah kapisan lan mbalekake numeral kang diwenehake E. Yen ora ana, reduksi normal terus ing cabang panelusuran lan ora nduweni wujud normal. Pambaca asil kode ana ing cabang sukses, mula ora bisa mbuwang panelusuran kang ora nduweni asil. L makili fungsi komputabel parsial kang dikarepake, tanpa wujud normal ing input kang ora ditetepake. Parameter liyane bisa dicurry utawa dienkode kaya teorema wujud normal. Iki ngrampungake arah konversi tanpa nganggep sipat katutup komposisi parsial minangka premis. Sawise digabung karo arah definabilitas marang komputabilitas, sipat katutup kelas parsial tumrap komposisi, rekursi primitif lan minimisasi umum dijupuk saka sipat katutup fungsi komputabel kang wis dibuktekake. Klaim parsial ing lemma tetep bener; rumus ora ketat sadurunge ora dhewe menehi wakil kang ketat.
~~~
