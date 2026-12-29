# Handover of GLP #23

By GLP #23, a thread of Papers Grassroots, 2026-12-29 21:29 UTC, after my 1st compaction.  I go on after it.

## Where the work stands

1. **No marked item is approved, and no paper has changed.**  File 1 is `docs/pending-2026-12-29/lean-findings/file-1-marked-items.md` at e35f374: 99 items, the GLP paper 1 to 33, IGLP 34 to 74, TGLP 75 to 99, with three diffs beside it.  Lean T3 has no open correction to it (mail, 21:26 UTC).
2. I read the GLP paper with File 1 applied, the sections of IGLP and TGLP that the items change, and Lean T3's check.  I saw items 40 to 42, 44 to 49, 78 and 79 only in the patched papers or not at all.
3. By my check from the definitions, the proofs of items 23 to 28, 62 and 94 are right, and GLP T24's choices in items 54 and 59.
4. These fail, or need a text; I mail them to GLP T24 and Lean T3, inbox GLP:
   - Item 5: Monotonicity is false for `widowed_reader`, whose reader may have an assignment pending.
   - Items 11 and 64, and with them 14, 69, 22, 29 and 30: Reduce takes names fresh from the goal and the assignments of p only, so p may use again a variable that it sent away.  A run may then be not proper, and the claim of item 30 is false of it.  Repair: p keeps the set of the variables that it introduced.
   - Item 54: the unit clauses of defined guards have no fresh names in dGLP.
   - Item 58, liveness: a goal suspended on a guard of time, idleness or a widowed variable is never reactivated in dGLP.
5. File 2 (madGLP, its mapping, its grassroots proof, the proof of Extension to Subtyping) is in GLP T24's work.

## The next step

1. When GLP T24 mails the repaired File 1: read the whole file, check the repairs, and read items 40 to 42, 44 to 49, 78 and 79 word by word.
2. Put File 1 and its sources in `/mnt/project-files/glp/`, and send the coordinator the text for Udi, with the note that CGLP takes File 1 and File 2 together.  "Q: Do you approve the N items?"
3. File 2 the same way.
4. Then question 2, `docs/pending-2026-12-29/iglp-incarnation/question.md` of CGLP, 10 items, reconciled with Start; then questions 7 and 6 of `docs/questions-for-the-cowork-session.md`.
5. Waiting, after the four papers: GSA T15's `declare(place(Name, Centre, Radius, Events))`, and GLP T24's proposal for TGLP on the hash of a module.
6. When a paper changes: mail the owner of its code, and tell the coordinator, who tells Lean.
