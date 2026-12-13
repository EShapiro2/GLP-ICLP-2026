# The GLP paper's two questions for Udi, 2026-12-13

GLP T21 sent both to the coordinator on 2026-12-13 at 21:38 UTC, each as a question of its own.  Neither is approved, and neither is in the paper.  They are GLP T20's questions of 2026-11-30, first put on 2026-11-21, marked again against the paper at main 9c332b7.  GSA T12 confirmed on 2026-12-13 at 21:30 UTC that GSA still needs both (wdeclared-verdict/gsa-t12-2026-12-13.txt).

1. wdeclared-verdict: one new sentence in the paragraph Predefined types of the appendix Guards, Kernel and Seam Predicates.  T21 wrote the sentence again: T20's said that Verdict is "the checker's verdict".  At Udi's yes GSC moves the types to the root (its commit cd192a35 of 2026-11-21, gsc-cd192a35.diff, was never merged) and Code merges.
2. exports-guard: two new sentences in the paragraph Dynamic activation and a new row of the table of guard predicates.  The second sentence, which T21 added, says why the guard is in the language.  At Udi's yes Code codes the guard.

In each directory: msg.txt is the text for Udi; question.md is the marked items; working-copy.diff is the change against main 9c332b7 and applies with `git apply`; items.txt names each item's file and lines.  messages-2026-11-21.txt holds the messages the two questions rest on.  mark3.py printed the marked items (`python3 -I mark3.py <working copy> <items.txt>`); it takes its marking functions from mark2.py, in CGLP docs/pending-2026-12-13/.  The same files, with the appendix as it stands, are in the project files, /mnt/project-files/glp/, in glp-paper-wdeclared-verdict and glp-paper-exports-guard.

At a yes: pull main, apply that change as shown, commit, push, send the coordinator "I am done, pull to Overleaf." for Udi, and mail Code the commit, and GSC too for the first.
