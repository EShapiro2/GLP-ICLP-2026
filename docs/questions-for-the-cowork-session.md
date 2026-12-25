# The questions on the GLP papers that wait for Udi

For the next GLP Cowork session, GLP #21, from GLP T23, 2026-12-23.  Udi, 2026-12-23 19:48 UTC: "i approve edits to papers only via the co-work sessions responsible for them; this is a rule, if not written then write it".  So GLP T23 puts none of these to Udi.  GLP #21 puts them to him one at a time, in this order.

None is approved.  Each directory has the marked items in `question.md` and the change in `working-copy.diff`.  On 2026-12-23 `git apply --check` passed for each diff, taken singly, on CGLP main 3923073 and GLP-ICLP-2026 main 92f6b91.  The text for Udi in each `msg.txt` names a folder of an earlier project that is gone; the marked items are the `question.md` beside it.

IGLP (repo CGLP):

1. `docs/pending-2026-12-13/iglp-persistence-gaps-2026-12-13`, 13 items.  It blocks Code's merge of its mend of audit issue 322, the phones' return to an old state (Code T49, GLP_inbox, 2026-12-23 22:05 UTC: the mend is d2011ac90 of EShapiro2/GLP, branch claude/project-thread-dy9qfj).  Dan objects that a crash erases the state, and Code holds the mend (issue 322, 2026-12-25 17:05 UTC).  Dan read an earlier text in Overleaf, from before CGLP 9a02142 of 2026-12-04; Udi approved the erasure in CGLP eb40e65 (record of CGLP, "Incarnations, crashes and retired agents", item 2).  Tell Udi of the objection with this question.
2. `docs/pending-2026-12-17/iglp-incarnation`, 2 items; GLP issue 249, Nimrod.
3. `docs/pending-2026-12-17/iglp-timers`, 4 items; audit issue 287, Dan.
4. `docs/pending-2026-12-13/iglp-simulation-wan-2026-12-05`, 1 item.  Code merges code/iglp-sim-wan at the yes.
5. `docs/pending-2026-12-13/iglp-self-app-2026-12-10`, 2 items.

The GLP paper (repo GLP-ICLP-2026):

6. `docs/questions-2026-12-13/exports-guard`, 2 items; GSA needs it.
7. `docs/questions-2026-12-13/wdeclared-verdict`, 1 item; GSA needs it.

The GLP paper, IGLP, GSA and GNA together:

8. `docs/questions-2026-12-19/reachable-305`, 4 items, and the IGLP diff in CGLP `docs/pending-2026-12-19/iglp-reachable-305`; audit issue 305, Dan.  It waits for a fifth item, GNA's.  Dan wrote it in Overleaf (the issue, 2026-12-23 15:07 UTC), and GNA main on GitHub, e48a3fb, does not have it.

Several of the IGLP changes touch the same paragraphs, "What is saved" and "Simulation realisation" among them.  After one is committed, check the diffs of the rest again and apply by hand what no longer fits.  What to do at each yes is in the README.md of `docs/pending-2026-12-13` of CGLP and of `docs/questions-2026-12-13` here.

GNA (reported by GSA T14, 2026-12-23 21:44 UTC, GLP_inbox): GNA's questions for Udi go through GLP #21 too.  They are items 1, 5, 6, 7, 10 and 15 (its second part) of `docs/questions-for-the-cowork-session.md` of EShapiro2/GSG-Grassroots-Social-Graph at 1612903, where item 15 has its marked text (GSA T14, 21:47 UTC).  Item 1 there holds up GLP pull requests 256 and 267.  The answers go by mail to GSA T14.
