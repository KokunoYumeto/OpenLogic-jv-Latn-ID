# content/normal-modal-logic/tableaux/countermodels.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 b30f41f8ab0284ed2475456a3a76b9b0c29e2601e5bc1892b492324d4d9bdea0.

## Use the direction of the implication in this specific intermediate tableau, even though its neighbors differ. · line 215

~~~tex
    [\pFmla{\False}{(\Diamond p \land \Diamond q) \lif \Diamond(p \land q)}{1},
~~~

## The last prose reference to line seven gives 1.1 despite assigning 1.2 to q. · line 291

~~~tex
  ngemot $\sFmla{\True}{q}[1.2]$). Model iki kagambar ing
~~~

## Keep the quoted complete tableau without restrictions to finite premises or another explanation of the open branch. · line 43

~~~tex
  !!{tableau} katutup kanthi cara kang trep kanggo $\Gamma$ winates
  nanging nemokake cabang
  bukak lan jangkep ing !!{tableau}, kita ora mung ngerti yen $\Gamma \Entails/ !A$,
  nanging uga bisa mbangun kontramodel.
Formula kang dimaksud ditulis kanthi pepak lan kontramodel dipikolehi saka cabang bukak kang jangkep.
~~~

## Describe the construction as a closed tableau in the first example. · line 80

~~~tex
  ing larik~$2$. Kanggo mbangun tableau jangkep, aturan
~~~

## Describe the construction as a closed tableau in the second example. · line 211

~~~tex
  ing larik~$3$. Kanggo mbangun tableau jangkep, aturan
~~~

## The text describing line three gives the true diamond as printed. · line 210

~~~tex
  !!{formula} mawa prefiks $\sFmla{\False}{\Diamond(p \land q)}[1]$
~~~

## Use the true diamond rule in the same prose instruction. · line 212

~~~tex
  $\TRule{\False}{\Diamond}$ ditrapake kanggo saben prefiks kang wis
~~~

## No checkmark follows this use of the conditional rule in the third tableau. · line 244

~~~tex
  \begin{oltableau}
    [\pFmla{\False}{(\Diamond p \land \Diamond q) \lif \Diamond(p \land q)}{1},
      just = \TAss, checked
      [\pFmla{\True}{\Diamond p \land \Diamond q}{1},
        just = {\TRule{\False}{\lif}[1]}, checked
        [\pFmla{\False}{\Diamond(p \land q)}{1},
          just = {\TRule{\False}{\lif}[1]}, checked
          [\pFmla{\True}{\Diamond p}{1},
            just = {\TRule{\True}{\land}[2]}, checked
            [\pFmla{\True}{\Diamond q}{1},
              just = {\TRule{\True}{\land}[2]}, checked
              [\pFmla{\True}{p}{1.1}, 
                just = {\TRule{\True}{\Diamond}[4]}, checked
                [\pFmla{\True}{q}{1.2}, 
                  just = {\TRule{\True}{\Diamond}[5]}, checked
                  [\pFmla{\False}{p \land q}{1.1}, 
                    just = {\TRule{\False}{\Diamond}[3]}, checked
                    [\pFmla{\False}{p \land q}{1.2}, 
                      just = {\TRule{\False}{\Diamond}[3]}, checked
                      [\pFmla{\False}{p}{1.1},
                        just = {\TRule{\False}{\land}[8]}, checked, close
                      ]
                      [\pFmla{\False}{q}{1.1},
                        just = {\TRule{\False}{\land}[8]}, checked
                        [\pFmla{\False}{p}{1.2},
                          just = {\TRule{\False}{\land}[9]}, checked]
                        [\pFmla{\False}{q}{1.2},
                          just = {\TRule{\False}{\land}[9]}, checked, close]
                      ]
                    ]
                  ]
                ]
              ]
            ]
          ]
        ]
      ]
    ]
  \end{oltableau}
~~~
