# content/lambda-calculus/syntax/substitution.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 8008422820562d5a0adb0078fe3f337cbf6a3648d2e96412e1cd2740ab1f3e0c.

## Preserve the wording of the binding condition · line 52

~~~tex
$\lambd[y][P]$ miturut klausa rekursif, kita uga mbutuhake
~~~

## Retain the reference to the left-hand side · line 85

~~~tex
  yen substitusine katetepake.
~~~

## The original free variable condition here mentions Q · line 99

~~~tex
    katetepake. Saka
    $x \notin \FV{M}$ lan $x \neq y$
    uga oleh $x \notin \FV{P}$.
~~~

## Keep the stated condition on the left-hand side · line 124

~~~tex
  \{x\}) \cup \FV{N}$, yen substitusine
~~~

## Use the stated variables and order in the induction argument · line 143

~~~tex
    Amarga $x \in \FV{M}$,
    mesthi $x \neq y$ lan
    $x \in \FV{P}$.
    Amarga
    $\Subst{\lambd[y][P]}{N}{x}$
    katetepake, asile
    $\lambd[y][\Subst{P}{N}{x}]$;
    $\Subst{P}{N}{x}$ katetepake
    lan $y \notin \FV{N}$.
~~~

## Preserve the reference to the right-hand side

~~~tex
  yen substitusine katetepake
~~~

## Translate the inverse substitution conclusion without adding a separate claim · line 190

~~~tex
  mula $\Subst{\Subst{M}{y}{x}}{x}{y}$
  katetepake lan
  $\Subst{\Subst{M}{y}{x}}{x}{y} = M$.
~~~

## Leave the added steps about definedness outside the argument · line 209

~~~tex
    $z \neq x$ lan $z \neq y$.
    Saka $y \notin \FV{M}$ lan
    $z \neq y$, uga oleh
    $y \notin \FV{N}$.
    Miturut hipotesis induksi, substitusi
    balike ing~$N$ katetepake. Mula:
~~~

## Retain y at the opening of the application case · line 133

~~~tex
    $\Subst{(PQ)}{N}{x}$ katetepake,
~~~

## Preserve the authors’ set expression and variable occurrences in the aligned derivation · line 158

~~~tex
      & = ((\FV{P} \setminus \{x\}) \cup \FV{N}) \setminus \{y\}
~~~

## Preserve the authors’ set expression and variable occurrences in the aligned derivation · line 161

~~~tex
       && y \notin \FV{N} \\
~~~
