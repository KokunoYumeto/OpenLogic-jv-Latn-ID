# content/turing-machines/machines-computations/combining-machines.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 b54884d63e9ce3703a2f87799939ddab3030903d784958422a3d646f2658d679.

## First row in the combined transition function · line 48

~~~tex
      \delta(q,\sigma) & \text{yen $q \in Q$ lan transisine ditegesi}\\
~~~

## Target in machine diagram 1 · line 85

~~~tex
  \node[state]         (C) [right of=B] {$q_2$};

  \path (A) edge node {\TMtrans{\TMblank}{\TMstroke}{\TMstay}} (B)
            edge [loop above] node {\TMtrans{\TMstroke}{\TMstroke}{\TMright}} (A)
        (B) edge [loop above] node {\TMtrans{\TMstroke}{\TMstroke}{\TMright}} (B)
~~~

## Target in machine diagram 2 · line 109

~~~tex
  \node[state]         (E) [below left of=D] {$q_4$};

  \path (A) edge node {\TMtrans{\TMblank}{\TMstroke}{\TMstay}} (B)
            edge [loop above] node {\TMtrans{\TMstroke}{\TMstroke}{\TMright}} (A)
        (B) edge [loop above] node {\TMtrans{\TMstroke}{\TMstroke}{\TMright}} (B)
~~~

## Target in machine diagram 3 · line 140

~~~tex
  \node[state]         (6) [left of=5]  {$q_9$};

  \path (A) edge node {\TMtrans{\TMblank}{\TMstroke}{\TMstay}} (B)
            edge [loop above] node {\TMtrans{\TMstroke}{\TMstroke}{\TMright}} (A)
        (B) edge [loop above] node {\TMtrans{\TMstroke}{\TMstroke}{\TMright}} (B)
~~~

## Added transitions for symbols from a different alphabet · line 44

~~~tex
 Yèn alfabeté béda, tambahna transisi kang tetep ing kahanan lan posisi sirah kang padha nalika nemoni simbol asing, tanpa ngowahi simbol. Kanggo kahanan mandheg, ora ana tambahan transisi. Gunakna transisi kang wis dijembarake menyang alfabet gabungan.

~~~
