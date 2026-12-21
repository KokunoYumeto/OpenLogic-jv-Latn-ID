# content/proof-theory/natural-deduction/sequents.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 e250e2aa507089524f534cade692b6d7d55f4dbfffb9384be9c2c4b25f32d3c5.

## Follow the initial G1c and G1i, independently of the later N1 examples · line 13

~~~tex
!!^a{proof}~$\delta$ ing \Log{N1c} utawa \Log{N1i} nuduhaké yèn
~~~

## Preserve the list of four rules and omit the extra convention for classical falsity · line 46

~~~tex
ora ana ing kontèks premis kang gegayutan. Konvènsi kang padha ditrapaké
marang \FalseCl ing~\Log{N2c}: asumsi négasi kang dituduh bisa ora
ana ing kontèks premis.
~~~

## The second direction originally states only existence here · line 144

~~~tex
  Miturut hipotesis induksi, ana !!a{proof}~$\delta_1'$ ing~\Log{N1c}
~~~

## Name the open assumption as belonging to delta prime · line 146

~~~tex
  asumsi kabuka ing~$\delta_1'$;
~~~

## Keep unprimed delta sub 1 in both final trees and translate the connecting word · line 148

~~~tex
  \[
  \bottomAlignProof
  \AxiomC{$\Discharge{!B}{x}$}
  \RightLabel{$\delta_1'$}
  \DeduceC{$!C$}
  \DischargeRule{\Intro{\lif}}{x}
  \UnaryInfC{$!B \lif !C$}
  \DisplayProof
  \quad\text{ utawa }\quad
  \bottomAlignProof
  \AxiomC{}
  \RightLabel{$\delta_1'$}
  \DeduceC{$!C$}
  \RightLabel{\Intro{\lif}}
  \UnaryInfC{$!B \lif !C$}
  \DisplayProof
  \]
~~~
