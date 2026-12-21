# content/normal-modal-logic/tableaux/rules-for-K.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 282441b00b7563313f38627e2859acd174e31bd20f944715e74a19ee780f7a24.

## The printed rule at the last leaf is the true negation rule. · line 196

~~~tex
  \begin{oltableau}
    [\pFmla{\True}{\lnot\Diamond\lnot \formula{A}}{1}, just = \TAss
      [\pFmla{\False}{\Diamond\formula{A}}{1}, just = \TAss
        [\pFmla{\False}{\formula{A}}{1.1}, just = {\TRule{\False}{\Diamond}[2]}
          [\pFmla{\False}{\Diamond\lnot\formula{A}}{1},
            just ={\TRule{\True}{\lnot}[1]}
            [\pFmla{\False}{\lnot\formula{A}}{1.1},
              just = {\TRule{\False}{\Diamond}[4]}
              [\pFmla{\True}{\formula{A}}{1.1},
                  just ={\TRule{\False}{\lnot}[5]}, close]
            ]
          ]
        ]
      ]
    ]
  \end{oltableau}
~~~

## Restore the printed citation of the true box rule at line 2. · line 230

~~~tex
  \begin{oltableau}
    [\pFmla{\True}{\lnot\Box\lnot \formula{A}}{1}, just = \TAss
      [\pFmla{\False}{\Box \formula{A}}{1}, just = \TAss
        [\pFmla{\False}{\formula{A}}{1.1}, just = {\TRule{\False}{\Box}[2]}
          [\pFmla{\False}{\Box\lnot\formula{A}}{1},
            just ={\TRule{\True}{\lnot}[1]}
            [\pFmla{\False}{\lnot\formula{A}}{1.1},
              just = {\TRule{\False}{\Box}[4]}
              [\pFmla{\True}{\formula{A}}{1.1},
                  just ={\TRule{\False}{\lnot}[5]}, close]
            ]
          ]
        ]
      ]
    ]
  \end{oltableau}
~~~

## Keep the parenthesis about other worlds exactly in the sense it has in the book, without the explanatory qualification. · line 19

~~~tex
bener ing~$\sigma$ (dene aturan iki ora mratelakake kabenerane ing donya
liyane). Aturan
proposisional diklumpukake ing \olref{tab:prop-rules}. Prefiks aturan nemtokake donya kang dirembug, dudu falsitas ing donya liyane.
~~~
