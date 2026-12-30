# Decisions

## Moved from CLAUDE.md, 2026-11-20

The project's rules and records, as its CLAUDE.md held them until 2026-11-20 (Udi, 2026-11-20, "yes, but just do it", to Coordination #17's proposal of one file for every project, GLP `organisation/projects.md`).

### Identity

Directory `/Users/udi/Grassroots/GLP-Spec`; remote `GLP-ICLP-2026`; main file `main-GLP-ICLP-2026.tex`; cite key `shapiro2025glp`; arXiv 2510.15747.  **The GLP paper** (Udi, 2026-10-15: "Let's call it the GLP paper, there are many languages"), **the language paper of the GLP project since 2026-09-20** (Udi), which holds three papers --- this one, TGLP (`/Grassroots/TGLP`, remote `Moded-Types`, `main_tglp.tex`, `shapiro2026types`) and IGLP (`/Grassroots/IGLP`, remote `CGLP`, `main_iglp.tex`, `shapiro2026implementing`) --- read and written by one session through `GLP_inbox.md`; `GLP-Spec_inbox.md` is retired to `mail/OLD/`.  No directory is renamed: `/Grassroots/GLP` is the code repository and Code's, and the tree is always "the GLP repository", never "GLP".  This paper owns the language specification entire and the GLP listed in Coordination Appendix B, and no Dart.  Claude Code does not edit `.tex` files in this repo; paper editing is the Cowork session's.

### Startup and handovers

A GLP session reads the three papers' `CLAUDE.md` files --- this one, `/Grassroots/TGLP/CLAUDE.md` and `/Grassroots/IGLP/CLAUDE.md` --- then asks Udi which paper(s) it works on, reads each end to end (claude.md, "Sessions"), and reads the current handover its `CLAUDE.md` names.  The current handover, for all three papers, is `docs/handover-2026-12-01.md` (GLP T20).

### Rules specific to this project

- **The GLP paper is the authority on every language issue, wherever it arises**: a language decision taken inside TGLP or IGLP is subordinate to it, and since the merge the subordination is settled inside this project instead of by mail, and every guard, system predicate and body kernel any project adds appears in this paper's catalogue.
- **Answer a language question by pointing at the paper, never by explaining it (Udi, 2026-08-03).**  A question from another project is answered with a passage: section, and the sentence that settles it.  If answering needs a paragraph of reasoning, the paper is defective at that point — revise it until the passage alone suffices, then send the passage.
- **Which papers are the rule (Udi, 2026-08-02).**  Two papers specify the language and both are GLP-Spec's: this one and TGLP.  IGLP is the implementation paper and has derived authority only: a construct's existence, name, signature, modes and meaning are settled here or in TGLP, never in IGLP; a citation from here to IGLP points at a runtime mechanism, never at the specification of a construct.  GNA (`/Grassroots/GNA`, repository `GLP-Networking-API`, cite key `bachar2026networking`, not on arXiv: allude, do not cite) specifies the layer beneath the language.
- **Understand a requested extension before it enters the language (Udi, 2026-08-03).**  Know its reason, motivation and use from the requesting paper itself; a comment, a message or a plausible reconstruction is not knowledge.  If the reason cannot be stated in a sentence after reading, the extension is not ready and the question goes back to the requester.
- **The paper is the sole rule (Udi, 2026-08-02).**  Where code disagrees with the paper, the code is wrong: report it as non-compliant to its owner, through Code (`Code_inbox.md`).  No sentence of the specification may rest on an implementation limitation; any mechanism in the implementation that gates what the specification permits is a defect by construction; a test asserting behaviour the paper forbids is a wrong test.  **Absence in the code is not evidence about the language**: measure the code to learn what conforms, never to learn what the language is.
- **Every language ruling is Udi's to approve before it is issued (Udi, 2026-08-02).**  A ruling is anything that decides what GLP is: whether a construct exists or is removed, its name, signature or modes, what a guard, kernel or system predicate means, and which paper carries a subject.  Put it to him with the measurement, the alternatives and what each costs, as one recommendation, and wait; never post it to another project's inbox, write it into a paper or instruct a Code session on it before he has answered.  Answering what the language already says is not a ruling.
- **Propose; do not "rule" (Udi, 2026-08-03).**  One recommendation for his approval, with the alternatives and their costs, numbered so he can answer briefly.
- 🔴 **Never propose what makes the implementation slower, only faster** (Udi, 2026-11-16, to GLP #16, verbatim: "NEVER propose things that make the implementation slower, only faster"; on a proposal that the engine keep each variable's occurrence count for `widowed_writer/1`: "this should be part of the underlying garbage collection process, we discuss separately, you can put the guards on hold till we do").  The cost of `widowed_writer/1` and `widowed_reader/1` is on hold until that discussion.
- The seam predicates `self_key/1`, `sign/3`, `signature/2` and `decompose_module/4` are in the catalogue; `verify/3`, `sign/2`, `signed/4`, `signed/2` and `valid_attestation/4` are gone, from the code too (`a3e1e13a`).  `signature/2` reports `signed(Key, Hash, Term)` or `unsigned` rather than failing on a forgery (Udi, 2026-09-18).
- Open since 2026-08-03: read `IGLP/main_iglp.tex` and `GNA/main.tex` end to end for anything bearing on the language that has never reached the catalogue.

## retire(peer(P)) and incarnation, 2026-12-05

The catalogue has `retire(peer(P))` in place of `remove(peer(P))`, the type `Retirement ::= peer(Key)`, the body kernel `'_retire'`, and "incarnation" for IGLP's "epoch", at bb66606 (Udi, 2026-12-05 15:04 UTC, to GLP #20, the GLP Cowork session: "yes" to "Do you approve the 9 items?").  The decisions are Udi's of 2026-12-04, recorded with his words in IGLP `docs/decisions.md`, "Incarnations, crashes and retired agents"; IGLP has them at 75e7baa.  Code builds the predicate on a branch and merges it on this commit (Code T46, 2026-12-05 08:05 UTC).

## Reachable variables, link ends and incarnations, 2026-12-06

Appendix D, Guard predicates: the paragraph on reachable variables is five paragraphs at ccbda00.  It says that an agent learns a later incarnation of a peer from a message of the peer and then retires its ends of the links made with the earlier incarnations, and that `retire/1` retires a peer in every incarnation.  Udi, to GLP #20, the GLP Cowork session: "the paragraph is in Claudese, rewrite it on my english first" (2026-12-06 13:55 UTC); "how? no mention of incarnations; retiring an incarnation is different from retiring an identifier" (14:37 UTC); "yes, show me clean text, no need for marking" (14:38 UTC); "yes, keep it broken so the paper is readable" (14:41 UTC), his yes to the clean text.

## The marked items of Lean T3's findings, and the outside audit, 2026-12-29

- **The 117 items are not approved.**  Udi, to GLP #22, 2026-12-29 20:05 UTC: "yes", to "I propose to send the 117 items back to GLP T24 with the audit, to be written again on the original Reduce.  Q: Do you approve?".  The items are `docs/pending-2026-12-29/lean-findings/marked-items.md` at 4b7b069, and the audit is `docs/pending-2026-12-29/lean-findings/outside-audit-2026-12-29.md` at 341e3ff.
- **The rule of Reduce.**  Udi, to Lean T3, as its mails of 19:54 UTC and 20:52 UTC in `GLP_inbox.md` cite him: "OK, keep the original deinition" (19:51 UTC), and "ok, so do it" (20:52 UTC), to σ ∪ τ in place of σ ∘ τ.  He approved the choice, and each marked text still goes to him.
- **The form of a file of marked items.**  Udi, to GLP #22, 19:11 UTC, of the file of the 109 items: "why is it so badly formatted?".  Inserted program text is in the plain font, changes of a line that are close to each other are shown whole, first deleted and then inserted, and an underscore outside a code span is escaped.  Udi, 19:17 UTC: "yes", to "I ask for your yes to write the file of the 109 items again, so that it is easier to read. ... Q: Shall I do it now?".  The script is `docs/pending-2026-12-29/lean-findings/reformat_items.py`, at a55a511.

## The two ends of a pair at one agent, 2026-12-29

- **madGLP joins the two ends of a pair when they meet at an agent, and maGLP keeps the original Reduce.**  Udi, 2026-12-29 22:00:10 UTC, in the project Lean Grassroots: "yes", to "is that a yes to the join in madGLP, with your original Reduce kept in maGLP?".  He approved the choice, and each marked text still goes to him.
- The reason: by the definitions of madGLP, an agent that gets both ends of a pair over two links does not know that they are a pair, so madGLP did not implement maGLP with the original Reduce (GLP T24, mail of 21:38 UTC).  Lean T3 proposed the join: Lean-Grassroots 684441c, `docs/both-ends-2026-12-29.md`.
- The changed Reduce of maGLP, in items 11, 12, 27, 28, 64 and 67 of File 1 at 8c8037b, is dropped.  GLP #23 proposed it at 21:41 UTC and withdrew it at 21:58 UTC.

## Factual corrections need no approval, 2026-12-29

- Udi, 2026-12-29 22:31 UTC, in the project chat of Papers Grassroots: "no need to show me factual corrections (e.g. corrected numbers) for approval. remember that".  Every other change of a paper's text still comes to him marked.
- By it these items of the two files at 9129953 do not go to him: 40, 42 and 76 of File 1 (which clause of merge swaps its inputs), and 71 and 72 of File 2 (reader marks in two tables of Example 1).  They are applied in the same commits as the approved items.  The other 103 and 73 items go to him.  GLP #23.

## The revision of the three papers by the cycle, 2026-12-30

- Udi, 2026-12-30 05:53 UTC, approved the cycle of GLP `organisation/paper-approval.md`.  His two concerns on paper editing, My English and short papers, are in GLP `organisation/papers.md`, "Udi on paper editing".
- Each of the three papers has the branch `revision`: GLP-ICLP-2026 at 477748a, Moded-Types at b552c02, CGLP at f0beb6e.  They take the place of the marked files of 2026-12-29 and 2026-12-30.  The first commit of each has the items as they were marked: 5ba5f1d, 4ff5613, 76671ba.
- A second pass over the whole GLP paper and IGLP cut reasons and repeated text that main has too: in the GLP paper the catalogue of guards and the walkthrough; in IGLP the development history, the traces, and what the GLP paper or a definition has.
- Shortened against the marked items.  TGLP has one theorem of soundness, for programs well-typed with subtyping, in place of a lemma, a theorem and a corollary; the proofs of three propositions of the GLP paper are cited.  IGLP has one definition of how an agent applies a substitution, in place of three displays; the repeated remarks, the lemma on Globalize and Localize, the third example of the trace and the text on the seam predicates that the GLP paper has are deleted.
- Words of `sections/*.tex`, on main and on the branch: the GLP paper 22189 and 21256, TGLP 24958 and 24337, IGLP 36555 and 36523.
- Udi, 2026-12-30 06:04 UTC, in the project chat, approved the predicate `string_to_characters/2` (reported by GLP T24).  Its text is on the branch since 0b41f48.
- Lean T3 checked the three branches (Lean-Grassroots `docs/check-of-the-revision-2026-12-30.md`, 014f8ef).  All its corrections and shorter forms are in the commits above.  The shortened index rule of Definition Globalize was a fault of mine, first at CGLP 62bbf11.

## Six solutions that go through the cycle, 2026-12-30: not approved yet

Udi, 2026-12-30 12:13 UTC, in the project chat of Papers Grassroots, to the coordinator's list of solutions: "i will approve it after it passes all changes as in the protocol: Lean, Code, Chat".  At 12:14 UTC, to "Shall they go on by the protocol now, with the solutions 2 to 8?": "yes".  So the solutions are on the branch `revision`, and are not approved.  He approves them at the end of the cycle, with the marked text.

At 95771b0:

1. A variable of a defined guard counts for single occurrence (Definition SRSW of a Guarded Clause).
2. `widowed_reader(X?)` succeeds only if no value is on its way to X?.
3. `string_to_term(S, T)` gives `term(T)` or `none`.  REJECTED by Udi, 2026-12-30 12:16 UTC: "NO, follow design of system predicates, hidden, called once from the body after the guard checks a precondition".  At 8963204 a new guard, `term_text(S?)`, tests that S is the text of one ground term, and the clause of `string_to_term(S, T)`, guarded by it, invokes `'_string_to_term'`.  T is of type `Term`.  Udi has not approved this design.
4. maGLP: a first transaction, Start, makes the writers of the two input streams.
5. maGLP: a Cold-call may take any message that waits, also from an agent to itself.
6. maGLP: the person never closes their input stream.

The same commit has a correction in Section Guards: a guard that waits, as `widowed_reader(5)`, fails if it can no longer come to succeed.

## The names of the person's two streams, 2026-12-30

Udi, 2026-12-30 12:28 UTC, in the project chat of Papers Grassroots, to the question whether the paper calls U the person's output stream and V the person's input stream: "call them person-to-machine and machine-to-person".  In the goals of Start, `person(V?,U)`, U is the person-to-machine stream and V the machine-to-person stream.  The names are at 2a42eb3, branch `revision`: Definition Multiagent GLP, item Start; the text on Input after it; the proof on the program of the social graph.
