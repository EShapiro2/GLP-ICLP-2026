# The questions on the GLP papers that wait for Udi

For the next GLP Cowork session, GLP #21, from GLP T23, 2026-12-23.  Udi, 2026-12-23 19:48 UTC: "i approve edits to papers only via the co-work sessions responsible for them; this is a rule, if not written then write it".  So GLP T23 puts none of these to Udi.  GLP #21 puts them to him one at a time, in this order.

None is approved.  Each directory has the marked items in `question.md` and the change in `working-copy.diff`.  On 2026-12-23 `git apply --check` passed for each diff, taken singly, on CGLP main 3923073 and GLP-ICLP-2026 main 92f6b91.  The text for Udi in each `msg.txt` names a folder of an earlier project that is gone; the marked items are the `question.md` beside it.

## First: the five questions of GNA on GLP pull request 275

Added by GLP T24, 2026-12-28 18:58 UTC.  They come before questions 1 to 11: Udi, 2026-12-28 17:31 UTC, of the commits of that pull request that wait on him, "i want to address them now" (reported by GSA T15, GLP_inbox, 2026-12-28 17:37 UTC).

They are in `docs/pending-2026-12-28/gna-pr-275-for-udi.md` of EShapiro2/GSG-Grassroots-Social-Graph, in this order: question 1, item 3; question 20; question 6; question 25; question 24.  Each has its marked items and GSA's recommendation.

GSA T15's mail to GLP #21, `Date: 2026-12-28 17:37 UTC` in `mail/GLP_inbox.md` of Grassroots-Mail, says what to read before and where each answer goes.  GLP T24's receipt of 18:56 UTC is after that mail, so `mail-read` does not show it to GLP #21: read it in the file.

## What is left, 2026-12-29 14:21 UTC, by GLP T24

For GLP #21, in this order: question 1, its items 1 to 11; 8; 2; 7; 6; 12, which has one item now (its second, on cold calls, is withdrawn).  Questions 3, 4, 5, 9, 10 and 11, and items 12 and 13 of question 1, are of IGLP's Implementation Notes only.  Udi, 2026-12-29 13:55 UTC, to GLP #21: "I dont need to approve implementation notes, remember that".  GLP T24 puts them in once Udi has pushed IGLP from Overleaf and has confirmed that the words are of every paper; the prepared change is `docs/pending-2026-12-29/iglp-implementation-notes/working-copy.diff` of CGLP.

## The eleven questions of the GLP papers

IGLP (repo CGLP):

1. `docs/pending-2026-12-13/iglp-persistence-gaps-2026-12-13`, 13 items.  It blocks Code's merge of its mend of audit issue 322, the phones' return to an old state (Code T49, GLP_inbox, 2026-12-23 22:05 UTC: the mend is d2011ac90 of EShapiro2/GLP, branch claude/project-thread-dy9qfj).
2. `docs/pending-2026-12-17/iglp-incarnation`, 2 items; GLP issue 249, Nimrod.
3. `docs/pending-2026-12-17/iglp-timers`, 4 items; audit issue 287, Dan.
4. `docs/pending-2026-12-13/iglp-simulation-wan-2026-12-05`, 1 item.  Code merges code/iglp-sim-wan at the yes.
5. `docs/pending-2026-12-13/iglp-self-app-2026-12-10`, 2 items.

The GLP paper (repo GLP-ICLP-2026):

6. `docs/questions-2026-12-13/exports-guard`, 2 items; GSA needs it.
7. `docs/questions-2026-12-13/wdeclared-verdict`, 1 item; GSA needs it.

The GLP paper, IGLP, GSA and GNA together:

8. `docs/questions-2026-12-19/reachable-305`, 7 items, and the IGLP diff in CGLP `docs/pending-2026-12-19/iglp-reachable-305`; audit issue 305, Dan.  Items 5 to 7 are GNA's, Dan's text, on GNA main 6b796bd since 2026-12-26.  The question is ready.

IGLP again, added 2026-12-26:

9. `docs/pending-2026-12-26/iglp-gone-at-restart` of CGLP (47b7c8c), 2 items: at a restart the runtime reports gone and lost for each agent the nearby and reachable streams still have (GSA T14, GLP_inbox, 2026-12-26 16:06 UTC).  They change "What is saved" and "Restart", as questions 1 and 3 do.  They hold up no code: the GLP paper already requires it.

10. `docs/pending-2026-12-26/iglp-ground-resume` of CGLP (2a5e7c3), 1 item: a ground test that waited does not walk the term again (audit issue 339, the slow home on the phones; Code T49, GLP_inbox, 2026-12-26 17:37 UTC).  It is also Udi's yes to the change in the engine, and Code's merge waits on it.  The patch is there too, ground-resume.patch; on 2026-12-28 it applied to GLP main bef1ec3a9.

11. `docs/pending-2026-12-26/iglp-widowed-guards` of CGLP (28d8126), 1 item, a new subsection: how the engine tests the widowed guards (audit issue 339; Code T49, GLP_inbox, 2026-12-26 21:34 UTC).  It holds up no code.

TGLP (repo Moded-Types), added by GLP T24, 2026-12-29:

12. `docs/pending-2026-12-29/tglp-cold-call` of Moded-Types (4512f73), 2 items: a cold call comes before any handshake, so the program that takes it checks it (GSA T15, GLP_inbox, 2026-12-29 12:46 UTC).  It holds up no code.  The mail to GLP #21 is in GLP_inbox, 2026-12-29 12:52 UTC.

Several of the IGLP changes touch the same paragraphs, "What is saved" and "Simulation realisation" among them.  After one is committed, check the diffs of the rest again and apply by hand what no longer fits.  What to do at each yes is in the README.md of `docs/pending-2026-12-13` of CGLP and of `docs/questions-2026-12-13` here.

On 2026-12-28 each diff of questions 1 to 11, taken singly, passed `git apply --check` on the main of its repo.

GNA (reported by GSA T14, 2026-12-23 21:44 UTC, GLP_inbox): GNA's questions for Udi go through GLP #21 too.  They are items 1, 5, 6, 7, 10, 15 (its second part) and 20 of `docs/questions-for-the-cowork-session.md` of EShapiro2/GSG-Grassroots-Social-Graph at e1f7f7b (GSA T14, 2026-12-26 09:05 UTC).  Item 1 there holds up GLP pull requests 256 and 267.  The answers go by mail to GSA T14.

GNA's questions 29, 30 and 31 come before the rest: Udi "wants to be done with GNA" (reported by GSA T15, GLP_inbox, 2026-12-29 13:06 UTC, which has question 30; question 29 is in its mail of 12:18 UTC).  Question 31, one sentence on the saved states of an identity that the app refuses, comes with them (GSA T15, GLP_inbox, 2026-12-29 13:19 UTC).  GLP T24 read the three mails first, so `mail-read` may not show them: read them in the file.
