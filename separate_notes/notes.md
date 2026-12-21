# Javanese · Notes kept outside the translation

These are working annotations and suggested alternatives. They have no authority as changes to the authors’ text. A marker by itself records where to consult the earlier source comparison.

English text at 6a18673f6b91851f9e3b41088736cd8e44c5c215. Language base at 4066b3df15e90c76a9a05eaf41d76ac8f3d2e824. The comparison uses the latest local course readings.

## content/first-order-logic/axiomatic-deduction/provability.tex

### extra note environment

~~~tex
\begin{editorial}
Bagean iki nggunakake panyajian aksioma klasik kang kapisah. Ax0 dumadi
saka kabeh instansi tautologi proposisional. Ax1 dumadi saka
$\lforall[x][!A] \lif \Subst{!A}{t}{x}$, kanthi $t$ !!{free for} $x$;
Ax2 yaiku $\lforall[x][(!A \lif !B)] \lif (\lforall[x][!A] \lif \lforall[x][!B])$;
lan Ax3 yaiku $!A \lif \lforall[x][!A]$ nalika $x$ ora bébas ing $!A$.
Kabeh penutupan universal winates saka aksioma iki uga aksioma.
Yèn kuantor eksistensial primitif, lebokna uga kabeh penutupan universal
winates saka $\lexists[x][!A] \liff \lnot\lforall[x][\lnot !A]$.
Aturan inferensi siji-sijiné yaiku modus ponens. Ing kéné
$\mathsf{Thm}_\Gamma$ iku himpunan kang diasilaké saka aksioma lan
$\Gamma$ nganggo aturan iku, mula saben !!{derivation} mung nggunakake
premis kang cacahé winates. Jeneng Ax0--Ax3 lan bukti ing ngisor iki
nuding marang panyajian iki, dudu aturan kuantor ing \olref[qua]{sec}.
\end{editorial}
~~~

## content/many-valued-logic/three-valued-logics/lukasiewicz.tex

### extra footnote

~~~tex
\footnote{Kanggo taun publikasi 1920, delengen \href{https://www.scribd.com/document/359602256/J-Lukasiewicz-Selected-Works-L-Borkowski-Editor}{Selected Works, 1970}, pambuka, kaca viii.}
~~~

### date in the opening sentence

~~~tex
ing taun 1920.
~~~

## content/proof-theory/propositions-as-types/normalization.tex

### extra footnote

~~~tex
\footnote{Cakupan bukti: iki skètsa kasus kontraksi utama. Kasus redex njero liyane lan sesambungan karo konversi permutasi ora dibuktekaké ing argumen iki.}
~~~

### upstream induction and statement

~~~tex
\begin{thm}[Normalisasi ringkih jangkep]
  Saben terma bukti kang tipené bener ing fragmen proposisional kasebut
  nduwèni wujud normal jangkep. Saben deduksi intuisionistik kang cocog
  nduwèni wujud normal miturut konversi bukti jangkep.
\end{thm}

\begin{proof}
  Rekonstruksikna deduksi alami terma nganggo kontèks variabel bébasé.
  Trapna teorema normalisasi sadurungé kanggo \Log{N2i}, banjur wènèhana
  terma marang deduksi-deduksi asilé. Miturut dhefinisi konversi terma
  jangkep, saben konversi bukti diwakili konversi terma kang cocog.
  Deduksi pungkasan lan termané normal jangkep. Konversi bisa mbuwang
  asumsi kang ora dienggo; pelemahan mulihaké kontèks tipe lingkungan
  kang luwih gedhé. Iki nganggo teorema normalisasi bukti sadurungé,
  dudu lema pangkat lokal.
\end{proof}
~~~

### normal forms and computation

~~~tex
Terma $\lambd$ mawa tipe bisa dinormalisasi beta yèn
\emph{nduwèni wujud normal beta}. Yèn kita nganggep reduksi
$\beta$ tumrap terma $\lambd$ menyang wujud normal beta minangka nindakake
komputasi, lan wujud normal minangka nilai komputasi kasebut, normalisasi
beta ringkih tegesé
ana cara komputasi ing kalkulus $\lambd$ mawa tipe kang mandheg lan
ngasilaké nilai.
~~~

## content/turing-machines/machines-computations/introduction.tex

### history paragraph

~~~tex
Gatekna yèn iki limang taun sadurungé komputer guna umum kang
kapisan bisa makarya digawé ing taun 1941 déning Konrad Zuse,
wong Jerman (miturut naskah Inggris, ing ruang tamu omahé wong
tuwané). Iki uga pitung taun sadurungé Tommy Flowers nggawé
Colossus kanggo mecahaké sandhi ing Bletchley Park (1943), sangang
taun sadurungé ana ENIAC ing Amérika (1945), rolas taun sadurungé
komputer guna umum kapisan ing Inggris---Manchester Small-Scale
Experimental Machine---digawé ing Manchester (1948), lan telulas
taun sadurungé wong Amérika nyoba BINAC sepisanan (1949).
Kaluwihan Manchester SSEM yaiku dadi komputer kapisan kang
nyimpen program ing memori. Mesin-mesin sadurungé maca program saka
pita kang dibolongi utawa kudu disambung ulang nganggo tangan kanggo
saben tugas anyar.

~~~
