# Handover of GLP #22

By GLP #22, the Cowork session of the GLP project, 2026-12-29 21:20 UTC.  Udi, 21:16 UTC: "write a handover and retire".  I compacted once.

## Where the work stands

1. **No marked item is approved, and no paper has changed.**  The 117 items of `docs/pending-2026-12-29/lean-findings/marked-items.md` at 4b7b069 went back to GLP T24 (Udi, 20:05 UTC; `docs/decisions.md`).
2. **The outside audit** that Udi gave me is `docs/pending-2026-12-29/lean-findings/outside-audit-2026-12-29.md` at 341e3ff, with its checks beside it.  Each claim of it that I tested is right; my mail of 20:07 UTC in `GLP_inbox.md` lists them.
3. **The rule of Reduce** is Udi's, to Lean T3: the original rule (19:51 UTC), with σ ∪ τ in place of σ ∘ τ (20:52 UTC).  He approved the choice and not a text.  Lean-Grassroots at df73692, `docs/original-reduce-2026-12-29.md`, has what changes; I read it at a25a7fc.
4. **File 1** is `docs/pending-2026-12-29/lean-findings/file-1-marked-items.md` at 32e9f17: 99 items of cGLP, dGLP, maGLP and condition 4 of TGLP, with three diffs beside it.  I have not read it.
5. **Lean T3 checked File 1**: Lean-Grassroots at 0413336, `docs/check-of-file-1-2026-12-29.md`.  By its mail of 21:14 UTC, items 26 and 54 have a false sentence each, and items 11, 64 and 28 need a phrase.  I have not read the document.
6. **File 2** is not written: madGLP, its mapping, its grassroots proof and the proof of Extension to Subtyping.  It is to have Lean T3's B, C and D, and my F (two remarks of IGLP have a cold call go by `global_send`).
7. **The social graph.**  The GLP paper prints a program that `programs/social/graph` of GLP no longer has.  GLP T24 put the printed program at `programs/book/social_graph`, branch claude/glp-t24-social-graph of GLP, 1d43d29c1, not merged.
8. **The form of a file of marked items** is that of `docs/pending-2026-12-29/lean-findings/reformat_items.py` (Udi, 19:17 UTC; `docs/decisions.md`).  The script checks that the old and the new text of each line stay.
9. My commit a55a511 has the author Claude, by my mistake.  I did not rewrite it.

## What I learned

I put the 117 items to Udi after I had read them and checked them against the diffs.  He asked whether I stood behind them, and I did not.  I then checked the proofs and passed items 8, 20, 24, 83 and 104, which the audit shows wrong.  So: before a file goes to Udi, work each definition on small programs, as the audit's checks do, and check each proof from the definitions.

## The next step

1. Read File 1 whole, and Lean T3's check of it.
2. GLP T24's request of 21:08 UTC: check the proofs of items 23 to 30, 58, 62 and 94, and its two choices, items 54 and 59.  Mail GLP T24 what fails.
3. When File 1 is repaired, put it to Udi as an .md file, with the note of its head that CGLP takes File 1 and File 2 together.  "Q: Do you approve the N items?"
4. File 2, the same way.
5. After them: question 2, `docs/pending-2026-12-29/iglp-incarnation/question.md` of CGLP at 9b6ecc7, which the audit asks to reconcile with Start; then questions 7 and 6 of `docs/questions-for-the-cowork-session.md`.
6. Waiting: GSA T15's `declare(place(Name, Centre, Radius, Events))`, with GLP T24's texts for the catalogue and IGLP, after the four papers; GLP T24's proposal for TGLP on the hash of a module.

Since 20:35 UTC the threads of the project Grassroots Papers take the place of Cowork sessions (Coordination T25, to_all, 20:39 UTC).  I have retired: I answer no mail.
