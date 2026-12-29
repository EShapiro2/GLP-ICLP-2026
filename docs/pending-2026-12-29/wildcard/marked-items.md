# The wildcard in the types of a program | 7 items, marked

By GLP T24, 2026-12-29.

TGLP says that a program writes no `_` or `_?` in a declaration or in a type definition.
The type checker enforces it on branch `claude/glp-t24-wildcard` of GLP.  Code has not merged the branch yet.
These items bring the examples and the two sentences of the rule to it.

1. Items 1 and 4 to 7: the type `Stream` of the examples has the wildcard, so a program may not define it.
   - Item 1 has `Term`, since the goal of the example has integers and other constants.
   - Items 4, 5 and 7 have `Integer`, so that a type path ends at a primitive type.
2. Items 2 and 3: `self.glp` has one more declaration with the wildcard, `'_univ_compose'/4`.
   - This helper of `=..` has the terms of `=..`.
   - `self.glp` defines the helper by clauses, so it is not a builtin.  The catalogue does not have it.

The marks are against GLP-ICLP-2026 at 26a4b13 and Moded-Types at 95fb7ab.
None of the 7 items is of a paragraph that File 1 or File 2 changes.
The two diffs are in this folder.
`List ::= [] ; [_|List].` stays in TGLP, Section Types of logic programs (`sections/logic-programs.tex`): it is a type of a logic program, and not of GLP.

# The GLP paper

## 1. The GLP paper, Syntax, Example (Fair Merge)

**Example (Fair Merge).**  
Consider the quintessential concurrent logic program for fairly merging two streams, written in GLP: [footnote: Moded-type definitions (`T ::= ...`) and declarations (`procedure ...`) used informally in examples are formally introduced in the Typed GLP companion paper [shapiro2026types].]  
    ~~`Stream ::= [] ;[_|Stream].`~~ S̲t̲r̲e̲a̲m̲ ̲:̲:̲=̲ ̲\[̲\]̲ ̲;̲ ̲\[̲T̲e̲r̲m̲|̲S̲t̲r̲e̲a̲m̲\]̲.̲  

    `procedure merge(Stream?, Stream?, Stream).`  
    `merge([X|Xs], Ys, [X?|Zs?]) :- merge(Ys?, Xs?, Zs).`  
    `merge(Xs, [Y|Ys], [Y?|Zs?]) :- merge(Xs?, Ys?, Zs).`  
    `merge([], Ys, Ys?).`  
    `merge(Xs, [], Xs?).`  
and the goal `merge([1,2,3|Xs?],[a,b|Ys?],Zs)`, which satisfies SO; each clause satisfies SRSW. The first clause swaps inputs in the recursive call, ensuring fairness when both streams are available.  

## 2. The GLP paper, Guards, Kernel and Seam Predicates, paragraph

A program declares every procedure it defines, with no `_` or `_?` in a declaration or in a type definition; the two stand only in s̲e̲l̲f̲.̲g̲l̲p̲,̲ ̲i̲n̲ a signature of these tables that takes any term, as `run/2` and `..=` ~~do.~~ d̲o̲,̲ ̲a̲n̲d̲ ̲i̲n̲ ̲t̲h̲e̲ ̲d̲e̲c̲l̲a̲r̲a̲t̲i̲o̲n̲ ̲o̲f̲ ̲a̲ ̲h̲e̲l̲p̲e̲r̲ ̲o̲f̲ ̲s̲u̲c̲h̲ ̲a̲ ̲p̲r̲e̲d̲i̲c̲a̲t̲e̲.̲  


# TGLP

## 3. TGLP, Type Declarations, paragraph

A program declares every procedure it defines, and writes no `_` or `_?` in a declaration or in a type definition; the two wildcards stand only in ~~a system builtin of `self.glp` and~~ s̲e̲l̲f̲.̲g̲l̲p̲,̲ ̲w̲h̲e̲r̲e̲ ̲t̲h̲e̲ ̲r̲u̲n̲t̲i̲m̲e̲ ̲a̲c̲c̲e̲p̲t̲s̲ ̲a̲n̲y̲ ̲t̲e̲r̲m̲:̲ ̲i̲n̲ ̲a̲ ̲s̲y̲s̲t̲e̲m̲ ̲b̲u̲i̲l̲t̲i̲n̲,̲ in a catalogue signature of the GLP paper that takes any term, ~~where the runtime accepts any term.~~ a̲n̲d̲ ̲i̲n̲ ̲t̲h̲e̲ ̲d̲e̲c̲l̲a̲r̲a̲t̲i̲o̲n̲ ̲o̲f̲ ̲a̲ ̲h̲e̲l̲p̲e̲r̲ ̲o̲f̲ ̲s̲u̲c̲h̲ ̲a̲ ̲p̲r̲e̲d̲i̲c̲a̲t̲e̲.̲  

## 4. TGLP, Moded Paths, Example (Consistent Paths)

**Example (Consistent Paths).**  
Consider the first `merge` clause with type ~~`merge(Stream?,Stream?,Stream)`.~~ m̲e̲r̲g̲e̲(̲S̲t̲r̲e̲a̲m̲?̲,̲S̲t̲r̲e̲a̲m̲?̲,̲S̲t̲r̲e̲a̲m̲)̲,̲ ̲f̲o̲r̲ ̲s̲t̲r̲e̲a̲m̲s̲ ̲o̲f̲ ̲i̲n̲t̲e̲g̲e̲r̲s̲.̲ For the first argument, the type path ~~`(0,↓) --> merge --(1,↓)--> Stream? --(1,↓)--> "."/2 --(1,↓)--> _?`~~ (̲0̲,̲↓̲)̲ ̲-̲-̲>̲ ̲m̲e̲r̲g̲e̲ ̲-̲-̲(̲1̲,̲↓̲)̲-̲-̲>̲ ̲S̲t̲r̲e̲a̲m̲?̲ ̲-̲-̲(̲1̲,̲↓̲)̲-̲-̲>̲ ̲"̲.̲"̲/̲2̲ ̲-̲-̲(̲1̲,̲↓̲)̲-̲-̲>̲ ̲I̲n̲t̲e̲g̲e̲r̲?̲  
and term path  
`(0,↓) --> merge --(1,↓)--> "."/2 --(1,↓)--> X?` are consistent: the paths are identical until position k=4, where the term has reader `X?` and the type has ~~`_?`,~~ I̲n̲t̲e̲g̲e̲r̲?̲,̲ which are compatible.  

## 5. TGLP, Well-Typing, paragraph

For example, the input type path `(0,↓) →` `merge →` `(1,↓) →` `"."/2 →` `(1,↓) →` ~~`_?` (a non-empty first stream)~~ I̲n̲t̲e̲g̲e̲r̲?̲ ̲(̲a̲ ̲n̲o̲n̲-̲e̲m̲p̲t̲y̲ ̲f̲i̲r̲s̲t̲ ̲s̲t̲r̲e̲a̲m̲ ̲o̲f̲ ̲i̲n̲t̲e̲g̲e̲r̲s̲)̲ is accepted by the first `merge` clause (whose moded head has term path `(0,↓) →` `merge →` `(1,↓) →` `"."/2 →` `(1,↓) →` `X?`, consistent by rows 1 and 2 of the table) and by the third clause (where `X?` at position 1 matches any `↓`-mode subtree). It is not accepted by the fourth clause, whose first argument is the empty list `[]` rather than `"."/2`.[full version: The input path `(0,↓) →` `send →` `(2,↓) →` `ch →` `(2,↑) →` `[]` of `send` (Section (Parameterised Procedure Declarations)) has input prefix `(0,↓) →` `send →` `(2,↓) →` `ch`, accepted by its one clause, whose moded head has `ch` there and produces a list cell below.]  

## 6. TGLP, Parameterised Types, paragraph

~~Monomorphic `Stream` (carrying elements of type `_`)~~ A̲ ̲m̲o̲n̲o̲m̲o̲r̲p̲h̲i̲c̲ ̲s̲t̲r̲e̲a̲m̲ ̲o̲f̲ ̲e̲l̲e̲m̲e̲n̲t̲s̲ ̲o̲f̲ ̲t̲y̲p̲e̲ ̲T̲e̲r̲m̲ cannot express that `merge` preserves the element type from inputs to output; parameterised types recover this precision.  

## 7. TGLP, Type Automaton Construction, Example (Type Automaton for Stream)

**Example (Type Automaton for Stream).**  
For the type definition ~~`Stream ::= [] ; [_|Stream]`,~~ S̲t̲r̲e̲a̲m̲ ̲:̲:̲=̲ ̲\[̲\]̲ ̲;̲ ̲\[̲I̲n̲t̲e̲g̲e̲r̲|̲S̲t̲r̲e̲a̲m̲\]̲,̲ the type automaton has:  
**State `Stream`** (producer view) with transitions:  
- δ(`Stream`, (`[]`, 0, ↑)) = ✓  
- δ(`Stream`, (`"."`, 2, 1, ↑)) = ~~`_`~~ I̲n̲t̲e̲g̲e̲r̲  
- δ(`Stream`, (`"."`, 2, 2, ↑)) = `Stream`  
**State `Stream?`** (consumer view, dual) with transitions:  
- δ(`Stream?`, (`[]`, 0, ↓)) = ✓  
- δ(`Stream?`, (`"."`, 2, 1, ↓)) = ~~`_?`~~ I̲n̲t̲e̲g̲e̲r̲?̲  
- δ(`Stream?`, (`"."`, 2, 2, ↓)) = `Stream?`  
