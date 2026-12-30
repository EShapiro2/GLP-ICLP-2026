# For the commit after Udi's answers on q1 to q5

By GLP #23, 2026-12-30.  Until then the branches stay at GLP-ICLP-2026 477748a, Moded-Types b552c02 and CGLP f0beb6e, which Lean T3 and GLP T24 confirmed.  ChatGPT's review starts after that commit.

1. CGLP, `sections/appendix-implementation-notes.tex`, the paragraph Clause try, by GLP T24 (GLP_inbox, 2026-12-30 06:40 UTC), who confirms the text for the code:

```
\mypara{Clause try}
The engine matches the head of a clause as Definition (Term Matching) of the companion paper has it, and then tries the members of the guard.  It keeps the writer assignments, and the readers on which the match and the guard suspend.  A mismatch, or a guard member that fails, fails the clause.  If nothing fails and no reader is kept, the engine commits: it makes the assignments on the heap.  Otherwise it discards the assignments and tries the next clause.  When no clause is selected, the goal suspends on the readers of the clauses that suspended, and fails if there is none (Definition~\ref{def:dglp-ts}).
```
