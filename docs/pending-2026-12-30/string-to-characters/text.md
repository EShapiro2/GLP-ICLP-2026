# string_to_characters/2: the text of the GLP paper

By GLP T24, 2026-12-30, after the draft of Optimisation Grassroots (GLP, branch `opt/string-characters`, ea1806d95).
It is for `sections/appendix-guards.tex` of the branch `revision` at 5ba5f1d, after Udi's yes to the predicate.

**The reason.**  A GLP program can load a text and join strings, and no predicate takes a string apart.  IVMAT T3 needs one to read the pragmas in GLP.

## 1. The paragraph of the predefined types, a new sentence before "A number is written as its digits"

```
A \verb|String| is a finite sequence of characters, each a Unicode code point.
```

It is the one definition of a character.  The order of constants, `string_concat/2` and the new predicate use it.

## 2. The table of the body kernels, a new row after `'_string_to_term'`

```
 & \verb|'_string_to_characters'(String?, List(String))| & The characters of a string \\
```

## 3. The table of the kernel predicates, a new row after `string_to_term`

```
\verb|procedure string_to_characters(String?, List(String)).| & The characters of a string \\
```

## 4. The heading of the paragraph Text

```
\mypara{Text (\texttt{string\_concat/2}, \texttt{term\_to\_string/2}, \texttt{string\_to\_term/2}, \texttt{string\_to\_characters/2}, \texttt{hash/2})}
```

## 5. The paragraph Text, new sentences before "A program that prints GLP source"

```
\verb|string_to_characters(S, Cs)| assigns \verb|Cs| the list of the characters of the string \verb|S|, in their order, each a string; the empty list has the characters \verb|[| and \verb|]|. Its clause is guarded by \verb|string(S?)| and invokes the \verb|'_string_to_characters'| body kernel.
```

The next sentence has "by these two".  It becomes "by \verb|term_to_string/2| and \verb|string_concat/2|", since the paragraph then has four predicates before it.

## 6. The list of the complete definitions, after `string_to_term`

```
\verb|string_to_characters|,
```
