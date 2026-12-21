# content/intuitionistic-logic/tableaux/proofs.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 8df9e3b222470ea8d300401bde7d238ce96ea2ba03ec3cb1d006b0f0feb2c82a.

## Both closing justifications cite line 4 as printed. · line 16

~~~tex
  \begin{oltableau}
    [\pFmla{\True}{(\formula{A} \land \formula{B}) \lif \formula{C}}{1},
      just =\TAss
      [\pFmla{\False}{\formula{A} \lif (\formula{B} \lif \formula{C})}{1},
        just =\TAss
        [\pFmla{\True}{\formula{A}}{1.1},
          just = {\TRule{\False}{\lif}[2]}
          [\pFmla{\False}{\formula{B} \lif \formula{C}}{1.1},
            just = {\TRule{\False}{\lif}[2]}
            [\pFmla{\True}{\formula{B}}{1.1.1},
              just = {\TRule{\False}{\lif}[4]}
              [\pFmla{\False}{\formula{C}}{1.1.1},
                just = {\TRule{\False}{\lif}[4]}
                [\pFmla{\False}{\formula{A} \land \formula{B}}{1.1.1},
                  just = {\TRule{\True}{\lif}[1]}
                  [\pFmla{\False}{\formula{A}}{1.1.1},
                    just= {\TRule{\False}{\land}[7]}, close]
                  [\pFmla{\False}{\formula{B}}{1.1.1},
                    just= {\TRule{\False}{\land}[7]}, close]]
                [\pFmla{\True}{\formula{C}}{1.1.1},
                  just = {\TRule{\True}{\lif}[1]}, close]]
            ]
          ]
        ]
      ]
    ]
  \end{oltableau}
~~~
