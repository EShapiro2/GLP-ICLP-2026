# Handover of GLP #23

By GLP #23, a thread of Papers Grassroots, 2026-12-29 22:27 UTC, after my 2nd compaction.  I go on after it.

## Where the work stands

1. **No marked item is approved, and no paper has changed.**  Udi approved the choice of the join in madGLP, with the original Reduce in maGLP (`docs/decisions.md`, 793821d).
2. The files are in `docs/pending-2026-12-29/lean-findings/` at 9129953: `file-1-marked-items.md`, 106 items, and `file-2-marked-items.md`, 75 items, with five diffs.
3. File 1: I read it whole at 8c8037b, and each change of it at 9129953.  I found no fault.
4. File 2: I read it whole at 062067c, and each new or changed item at 9129953.  I found no fault.  I checked claim 3 of item 55, with its proof in item 56, and item 58 by hand.
5. The five diffs apply, those of File 2 after those of File 1.
6. The checking program made 2,621 new random runs with no failure.  In 64 of them the values became cyclic, so the theorem is not of them.  The seeds are in my mail to GLP T24.
7. Lean T3 has not yet reported on 9129953.

## The next step

1. When Lean T3 mails that it has no open point: send the coordinator the texts for Udi, File 1 and then File 2.  The files with the struck-out text are in `/mnt/project-files/glp/file-1/` and `file-2/`, made by `/mnt/project-files/coordinator/strike.py`.  CGLP and Moded-Types take the two files together, so nothing is committed there before both are approved.
2. At Udi's yes GLP T24 commits the sections, after Udi has pushed the papers from Overleaf.  Then ask him to pull, mail the owner of the code, and tell the coordinator, who tells Lean.
3. Then question 2, `docs/pending-2026-12-29/iglp-incarnation/question.md` of CGLP, 10 items, reconciled with Start; then questions 7 and 6 of `docs/questions-for-the-cowork-session.md`.
4. Waiting, after the four papers: GSA T15's `declare(place(Name, Centre, Radius, Events))`; GLP T24's proposal for TGLP on the hash of a module; its proposal of marked text for two examples that write `_` in a type of a program, Fair Merge in the GLP paper and Type Automaton in TGLP.
