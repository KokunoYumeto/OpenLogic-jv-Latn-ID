# content/turing-machines/machines-computations/configuration.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 9194d3d378420815c6e956ab20993dc37ab2ed4e178ad996463fa630c7661fc3.

## Initial configuration as a single tuple · line 63

~~~tex
\[
\begin{cases}
\tuple{\TMendtape \frown I, 1, q_0} & \text{yen masukan ora kosong},\\
\tuple{\TMendtape \frown \TMblank, 1, q_0} & \text{yen masukan kosong}.
\end{cases}
\]
Kanggo masukan kosong, lebokna kothak kosong kapisan ing sisih tengen panandha supaya posisi sirah nomer siji sah. \end{defn}
~~~

## Definition of a run · line 101

~~~tex
yaiku rerangken maksimal konfigurasi $C_i$ saka $M$,
kanthi $C_0$ konfigurasi wiwitan $M$
kanggo masukan~$I$, lan saben $C_i$ kang duwe konfigurasi sabanjure
ngasilake $C_{i+1}$ ing siji langkah. Rerangken konfigurasi bisa winates utawa tanpa wates. Yèn winates, ing konfigurasi pungkasan ora ana instruksi kang ditegesi.
~~~

## Introduction to the output of the machine · line 110

~~~tex
\sigma)$ ora ditegesi. Ing kahanan iku, yen panandha pucuk kiwa isih ana,
~~~

## End of the definition after the parenthesis on blank symbols · line 116

~~~tex
Asil mung ditegesi nalika panandha pucuk kiwa isih ana ing kothak nol. Asil bisa kosong. Yèn isi, simbol pungkasan kudu béda karo simbol kosong. \end{defn}
~~~

## Position next to the left end marker · line 72

~~~tex
ing sisih tengen panandha pucuk kiwa.
~~~
