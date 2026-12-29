# File 2: madGLP and Extension to Subtyping | 75 items, marked

By GLP T24, 2026-12-29.

These items and those of File 1 take the place of the 117 items.
Items 1 to 74 are of IGLP, and item 75 is of TGLP.  The numbers are of this file.
Items 71 and 72 are factual corrections, and by Udi's word of 2026-12-29 22:31 UTC they need no approval.
They are in the diffs, and the other items keep their numbers.

- Item 71, IGLP, Example 1, the first table: the assignment to Xs is [add|Xs1?], and not [add|Xs1].
- Item 72, IGLP, Example 1, the second table: the same, and the assignment to Xs1 is [value(V)|Xs2?], and not [value(V?)|Xs2].

The marks are against CGLP at e48554c and Moded-Types at 95fb7ab.
An inserted text is underlined, and a deleted one is struck out.
A paragraph that is rewritten is shown whole, first deleted and then inserted.
The items rest on File 1, so CGLP takes the two files together.
Item 67 takes the place of item 71 of File 1.

**Lean has nothing of madGLP.**  Its definitions and proofs, items 1 to 74, were checked by hand and by random runs.  Lean has the result of item 75.

**What changes**

1. madGLP *joins* the two ends of a pair that meet at an agent: items 1 to 5, 8, 9, 17, 20, 26, 33 to 36, 73 and 74.
   - Udi's yes to the choice, 2026-12-29 22:00 UTC, is in `docs/decisions.md` of the GLP paper.  He has not seen this text.
   - Localize makes one pair of a writer and its reader when both come to one agent, as in maGLP.
   - The names of the two ends have one index, so an agent sees that they are a pair.
   - The agent that joins them tells the anchor by two messages `gone`, which the protocol has already.
   - The join costs two messages, and no value is sent then.
   - So maGLP keeps the original Reduce, and madGLP implements it.
2. madGLP reduces as the runtime does: items 7, 13, 23 and 27.
   - The Reduce that calls a body kernel executes it.  So a message is always in the stream or in the outgoing messages.
   - The goals that are reactivated come before the body in the queue.
3. The local state has all that the transactions use: items 19, 21, 28 and 29.
   - It has the link records H, the incarnation e and the counters n.
   - An agent starts by a Start, as in maGLP.
4. The report of a held link can be read by the program.  So madGLP implements *maGLP with reports*: items 39 to 41.
5. The mapping π is a function of a run and a finite prefix of it: items 42 to 45, with items 37 and 72 of File 1.
   - If the value of a reader X? is a reader Z? of another agent, madGLP waits with it until Z? has a value.
   - maGLP waits too, and has X? in its place.
   - If X? stays in its goal for ever, maGLP may not wait for ever.  The rest of the run shows this, so π depends on it: item 43, step 4.
6. The proof that π is correct is new: items 54 to 61.
   - Images: each transition of madGLP maps to enabled transactions of maGLP.
   - Delivery: a value that a reader has in maGLP comes to it in madGLP.
   - It takes the place of the four propositions, items 46 to 53.
7. The theorem is of programs without waiting guards, and of authorised acyclic runs: items 18, 62 to 66.
8. madGLP is grassroots: items 67 to 69.
9. Extension to Subtyping has a new proof, by the proof of Lean T3: item 75.

**Three faults of the link protocol, in the paper and in the runtime**

In each a reader never gets its value.  The proof of Delivery found the first two.  Lean T3 and GLP #23 found the third.

1. An agent q forwards a reader, then drops its value as stale, and then gets the reader back.
   - Its second request is dropped, since the anchor has recorded q before.
   - Repair, items 10, 14, 26 and 27: the anchor sends the value again to a recorded holder that asks for it.
2. The anchor gets its reader back, and exports it again under the same name.
   - The new holder makes no request, since it has the name from the anchor, and the anchor has not recorded it.
   - Repair, items 1, 7 and 10: the anchor records it at the export, and addresses a waiting value to it.
3. An agent that had the reader before gets it again from the anchor, and the value comes before the name.
   - The agent drops the value as stale, and makes no request, since the name comes from the anchor.
   - Repair, items 1, 2, 10, 16 and 26: an agent that has forwarded the name before makes a request in this case too.

I read the first in the runtime: `handleRequest` in `glp_runtime/lib/multiagent/mad_context.dart` drops the request.
I have not run any of the three in the runtime.
At the yes to this file I bring the runtime to the paper: the join and the three repairs, with a test for each.

**The Reduce of maGLP**

It is the original one, as in cGLP: File 1, items 11 and 64.
Without the join madGLP did not implement it.  `madglp-both-ends-2026-12-29.py`, in the folder of this file, has the example of the head of File 1, and with the join it has one answer.

**What the audit asks, by its sections**

Section 4, safety.

1. A message between two goals: repaired, items 7, 13 and 23.
   - One route for a cold call: items 12, 13 and 32.
   - The order of the cold calls is by their serials, and those that are not delivered stay after the stream has ended: item 43.
2. Authorisation is visible: repaired, items 15, 39 to 41 and 43.
   - The reports are transactions of the specification.
   - A held assignment is applied in the Reduce that authorises it, and π has its Communicate there.
3. Input of a reader at another agent: repaired, item 43, steps 3 and 4.
   - A reader that is assigned to a reader is communicated when the place gets another term, or when its reader stays there for ever.
4. Complete effects: repaired, items 19 to 26.
   - What Localize adds, and where in the queue: item 26.
   - The common state before the Start: item 21.
   - A Send of an agent to itself: item 26.
   - An early value, a repeat, a value that comes to a past holder: items 26 and 27.

Section 4, liveness.

1. A Reduce is in the class of the goal at the head of the queue, also when it suspends or fails: item 21.
2. The value comes to the reader, also after it was forwarded and returned: items 57 and 58.
3. The conditions are the same in the text, the theorem, the corollary and the short version: items 63, 64 and 66.
   - No agent crashes in a run: item 18.
   - A graceful exit keeps the state, so a run goes on after it.
4. "One of the outcomes" is of finite runs: item 63.

Section 5.

1. "Uses cold calls" is of the runs of the protocol, so for madGLP it is of madGLP runs: items 67 and 68.
   - By this the theorem is of a program that uses cold calls in madGLP.
   - IGLP names no program that does, and this file claims none.
2. Containment has every part of the state in which an agent occurs, and a Reduce that sends: item 69.
3. A receiver that drops a message: the closures of the transactions are still disjoint, item 69.

Section 6, item 104 of the 117: item 75.

1. The definition of Simple Prefix: File 1, items 88 to 90.
2. Paths and pairs are apart: (i) of the invariant is of pairs, and (ii) to (iv) are of paths.
3. Transfer is of a term with no pending variable whose functors are all at consumed positions.  The two kinds of assigned terms are both brought to this case.
4. The induction keeps the goals, the terms that are not yet communicated, and all the assigned terms with the initial goal.
   - The writer and its reader are handled apart in the last part, Outcome.

**After Lean T3's check of 22:37 UTC**

1. Lean T3 found no error in a claim or a proof.
2. Item 10 says when a link is closed.  Without it, an anchor that exports its reader again might drop a request that the new holder needs.
3. Items 4a and 6a are new.  They bring two texts to items 16 and 2.

**The verdicts of Lean T3 and of GLP #22 on the 117 items**

1. B of Lean T3, a Communicate that was missing: item 43, steps 3 and 4, has it.
2. C, an assignment that stays for ever: item 43, steps 3 and 4, communicates it.
3. D, a cold call to an agent outside P: an authorised run has none, item 18.
4. F of GLP #22: two remarks had a cold call go by `global_send`.  Repaired, items 12 and 32.

**What was checked, and how**

1. Item 75: Lean has the result, `original_soundness_subtyping`.
   - The proof here is by hand.  It follows Lean's, and it makes the replacements of the original Reduce one by one.
   - No program may write the wildcard `_` in its types (TGLP, Section Typed GLP), and the proof uses this.
   - With the wildcard the claim is false, by hand.  `f(Integer?)` is a subtype of `_`, so a term f(Z) can go to a procedure of `_?` with the clause head `q(f(foo))`, and Z of type Integer gets `foo`.
   - The type checker does not refuse the wildcard in a program yet.  I correct the checker next.
2. Items 1, 2, 19 to 26 and 42 to 61: `madglp-check-2026-12-29.py`, in the folder of this file, runs the definitions, with the join.
   - It made 27,000 random runs, of two, three and four agents.  In 735 of them the values became cyclic, so the theorem is not of them.
   - In each of the others, each transition mapped to enabled transactions of maGLP, the goals had the right images, and at the end maGLP had nothing left to do.
   - In each, two ends of a pair at one agent were one pair: item 55, claim 3.
   - It does step 4 of the mapping at the end of a run.
   - It has no crash, no retired agent, no refusal and no waiting guard.
3. The proofs of items 36, 56, 58, 61 and 69 are by hand.  Lean has none of madGLP.

**What is not here**

1. Four paragraphs of the Implementation Notes.  They are in `file-2-cglp.diff`.
   - Two say that an index is of one pair.
   - "Early messages" and "Persistence" have also the names that an agent has forwarded, the recorded holders and the held requests.
2. LaTeX labels.  IGLP and TGLP compile with the changes, and each reference has its label.
3. The incarnation at a first start, finding 24, goes with its own question.

**The diffs**

`file-2-cglp.diff` and `file-2-moded-types.diff` apply after those of File 1.


# IGLP

## 1. IGLP, Implementing Multiagent GLP with Deterministic Agents, Definition (Globalize)  (the join; the link protocol)

**Definition (Globalize).**  
Given agent p, remote agent q, and term T, the *globalization by p*, written Tₚ↑, may update the global writers table W'ₚ and the imported-writer records U'ₚ, and spawn or remove goals in p's resolvent, as follows. For each variable Y occurring in T:  
1. If Y is a writer: ~~allocate the next index i,~~ create entry (Y, q) at index i in W'ₚ, and replace Y in Tₚ↑ with _w(p, i). I̲f̲ ̲p̲ ̲h̲a̲s̲ ̲a̲ ̲`g̲l̲o̲b̲a̲l̲_̲s̲e̲n̲d̲` ̲g̲o̲a̲l̲ ̲t̲h̲a̲t̲ ̲G̲l̲o̲b̲a̲l̲i̲z̲e̲ ̲s̲p̲a̲w̲n̲e̲d̲ ̲f̲o̲r̲ ̲Y̲?̲ ̲a̲n̲d̲ ̲a̲ ̲n̲a̲m̲e̲ ̲_̲r̲(̲p̲,̲ ̲j̲)̲,̲ ̲t̲h̲e̲n̲ ̲i̲ ̲=̲ ̲j̲.̲ ̲O̲t̲h̲e̲r̲w̲i̲s̲e̲ ̲i̲ ̲i̲s̲ ̲t̲h̲e̲ ̲n̲e̲x̲t̲ ̲i̲n̲d̲e̲x̲.̲  
2. If Y? is a reader: ~~allocate the next index i,~~ replace Y? in Tₚ↑ with _r(p, i), and spawn goal global_send(Y?, _r(p,i), q) into p's resolvent. I̲f̲ ̲p̲ ̲h̲a̲s̲ ̲a̲n̲ ̲e̲n̲t̲r̲y̲ ̲(̲Y̲,̲ ̲q̲'̲)̲ ̲a̲t̲ ̲a̲n̲ ̲i̲n̲d̲e̲x̲ ̲j̲ ̲>̲ ̲0̲,̲ ̲t̲h̲e̲n̲ ̲i̲ ̲=̲ ̲j̲.̲ ̲O̲t̲h̲e̲r̲w̲i̲s̲e̲ ̲i̲ ̲i̲s̲ ̲t̲h̲e̲ ̲n̲e̲x̲t̲ ̲i̲n̲d̲e̲x̲.̲  
3. If Y? is the reader of an imported pair—its paired writer carries a global writers table entry (Y, o, k) with anchor o—then instead replace Y? with the original name _r(o, k) and remove the entry: the name is *forwarded*, and no goal is spawned. I̲f̲ ̲o̲ ̲=̲ ̲p̲,̲ ̲t̲h̲e̲n̲ ̲p̲ ̲r̲e̲c̲o̲r̲d̲s̲ ̲q̲ ̲a̲m̲o̲n̲g̲ ̲t̲h̲e̲ ̲h̲o̲l̲d̲e̲r̲s̲ ̲o̲f̲ ̲t̲h̲e̲ ̲l̲i̲n̲k̲.̲ ̲I̲f̲ ̲t̲h̲e̲ ̲v̲a̲l̲u̲e̲ ̲o̲f̲ ̲t̲h̲e̲ ̲l̲i̲n̲k̲ ̲i̲s̲ ̲p̲e̲n̲d̲i̲n̲g̲ ̲i̲n̲ ̲M̲ₚ̲,̲ ̲t̲h̲e̲n̲ ̲p̲ ̲a̲d̲d̲s̲ ̲t̲o̲ ̲M̲ₚ̲ ̲a̲ ̲c̲o̲p̲y̲ ̲o̲f̲ ̲i̲t̲ ̲a̲d̲d̲r̲e̲s̲s̲e̲d̲ ̲t̲o̲ ̲q̲ ̲(̲A̲p̲p̲e̲n̲d̲i̲x̲ ̲(̲R̲e̲q̲u̲e̲s̲t̲s̲ ̲a̲n̲d̲ ̲A̲c̲k̲n̲o̲w̲l̲e̲d̲g̲e̲m̲e̲n̲t̲s̲)̲)̲.̲ ̲A̲g̲e̲n̲t̲ ̲q̲ ̲h̲a̲s̲ ̲t̲h̲e̲ ̲n̲a̲m̲e̲ ̲f̲r̲o̲m̲ ̲i̲t̲s̲ ̲a̲n̲c̲h̲o̲r̲,̲ ̲a̲n̲d̲ ̲s̲e̲n̲d̲s̲ ̲n̲o̲ ̲r̲e̲q̲u̲e̲s̲t̲ ̲u̲n̲l̲e̲s̲s̲ ̲i̲t̲ ̲h̲a̲s̲ ̲f̲o̲r̲w̲a̲r̲d̲e̲d̲ ̲t̲h̲e̲ ̲n̲a̲m̲e̲ ̲b̲e̲f̲o̲r̲e̲ ̲(̲D̲e̲f̲i̲n̲i̲t̲i̲o̲n̲ ̲(̲L̲o̲c̲a̲l̲i̲z̲e̲)̲)̲.̲  
4. If Y is the writer of an imported pair—Uₚ has the record (Y, o, k, s) with anchor o—then instead replace Y in Tₚ↑ with the original name _w(o, k), remove the record and the `global_send` goal watching Y?, and create no entry: the name is *forwarded*, and p leaves the link. Single occurrence puts this case out of reach once the value has been sent: an assigned writer has no further occurrence to export.  
S̲o̲ ̲t̲h̲e̲ ̲n̲a̲m̲e̲s̲ ̲o̲f̲ ̲t̲h̲e̲ ̲t̲w̲o̲ ̲e̲n̲d̲s̲ ̲o̲f̲ ̲a̲ ̲p̲a̲i̲r̲ ̲t̲h̲a̲t̲ ̲p̲ ̲h̲a̲s̲ ̲e̲x̲p̲o̲r̲t̲e̲d̲ ̲h̲a̲v̲e̲ ̲o̲n̲e̲ ̲i̲n̲d̲e̲x̲.̲  

## 2. IGLP, Implementing Multiagent GLP with Deterministic Agents, Definition (Localize)  (the join; the link protocol)

**Definition (Localize).**  
Given agent q, remote agent p, and globalized term Tₚ↑, the *localization by q*, written T_q↓, may update the global writers table W'_q and the imported-writer records U'_q, and spawn goals into q's resolvent, as follows. For each global name in Tₚ↑:  
1. If _w(p, i): create fresh local pair (Y_q, Y_q?), replace _w(p, i) with Y_q (the writer) in T_q↓, add the record (Y_q, p, i, s) to U'_q with s the sending agent, and spawn goal global_send(Y_q?, _w(p,i), p) into q's resolvent.[full version: If the sending agent is not p, the name was forwarded, and the value that goal produces is held (Section (Held Links)).]  
2. If _r(p, i): create fresh local pair (Z_q, Z_q?), allocate the next index k in W'_q, add entry (Z_q, p, i), and replace _r(p, i) with Z_q? (the reader) in T_q↓. If the sending agent is not p, the name was forwarded, and q adds the request (req(_r(p,i)), p) to its outgoing messages—the request is how the anchor p learns the reader's current holder.[full version: The request is held (Section (Held Links)).] I̲f̲ ̲t̲h̲e̲ ̲s̲e̲n̲d̲i̲n̲g̲ ̲a̲g̲e̲n̲t̲ ̲i̲s̲ ̲p̲,̲ ̲a̲n̲d̲ ̲q̲ ̲h̲a̲s̲ ̲f̲o̲r̲w̲a̲r̲d̲e̲d̲ ̲t̲h̲e̲ ̲n̲a̲m̲e̲ ̲b̲e̲f̲o̲r̲e̲,̲ ̲t̲h̲e̲n̲ ̲q̲ ̲a̲d̲d̲s̲ ̲t̲h̲e̲ ̲s̲a̲m̲e̲ ̲r̲e̲q̲u̲e̲s̲t̲,̲ ̲s̲i̲n̲c̲e̲ ̲t̲h̲e̲ ̲v̲a̲l̲u̲e̲ ̲m̲a̲y̲ ̲h̲a̲v̲e̲ ̲c̲o̲m̲e̲ ̲t̲o̲ ̲q̲ ̲b̲e̲f̲o̲r̲e̲ ̲t̲h̲e̲ ̲n̲a̲m̲e̲,̲ ̲a̲n̲d̲ ̲q̲ ̲h̲a̲s̲ ̲d̲r̲o̲p̲p̲e̲d̲ ̲i̲t̲ ̲t̲h̲e̲n̲.̲[̲f̲u̲l̲l̲ ̲v̲e̲r̲s̲i̲o̲n̲:̲ ̲T̲h̲i̲s̲ ̲r̲e̲q̲u̲e̲s̲t̲ ̲i̲s̲ ̲n̲o̲t̲ ̲h̲e̲l̲d̲.̲]̲  
I̲f̲ ̲t̲h̲e̲ ̲o̲t̲h̲e̲r̲ ̲e̲n̲d̲ ̲o̲f̲ ̲t̲h̲e̲ ̲l̲i̲n̲k̲'̲s̲ ̲p̲a̲i̲r̲ ̲i̲s̲ ̲a̲t̲ ̲q̲,̲ ̲t̲h̲e̲n̲ ̲i̲n̲ ̲p̲l̲a̲c̲e̲ ̲o̲f̲ ̲t̲h̲e̲s̲e̲ ̲t̲w̲o̲ ̲c̲a̲s̲e̲s̲ ̲q̲ ̲*j̲o̲i̲n̲s̲* ̲t̲h̲e̲ ̲t̲w̲o̲ ̲e̲n̲d̲s̲,̲ ̲a̲n̲d̲ ̲c̲r̲e̲a̲t̲e̲s̲ ̲n̲o̲ ̲p̲a̲i̲r̲:̲  
(̲i̲)̲ ̲I̲f̲ ̲_̲w̲(̲p̲,̲ ̲i̲)̲,̲ ̲a̲n̲d̲ ̲q̲ ̲h̲a̲s̲ ̲t̲h̲e̲ ̲e̲n̲t̲r̲y̲ ̲(̲Z̲,̲ ̲p̲,̲ ̲i̲)̲,̲ ̲o̲r̲ ̲q̲ ̲=̲ ̲p̲ ̲a̲n̲d̲ ̲p̲ ̲h̲a̲s̲ ̲a̲n̲ ̲e̲n̲t̲r̲y̲ ̲(̲Z̲,̲ ̲s̲)̲ ̲a̲t̲ ̲i̲n̲d̲e̲x̲ ̲i̲:̲ ̲r̲e̲p̲l̲a̲c̲e̲ ̲_̲w̲(̲p̲,̲ ̲i̲)̲ ̲w̲i̲t̲h̲ ̲Z̲ ̲i̲n̲ ̲T̲_̲q̲↓̲,̲ ̲a̲n̲d̲ ̲r̲e̲m̲o̲v̲e̲ ̲t̲h̲e̲ ̲e̲n̲t̲r̲y̲.̲  
(̲i̲i̲)̲ ̲I̲f̲ ̲_̲r̲(̲p̲,̲ ̲i̲)̲,̲ ̲a̲n̲d̲ ̲q̲ ̲h̲a̲s̲ ̲t̲h̲e̲ ̲g̲o̲a̲l̲ ̲g̲l̲o̲b̲a̲l̲_̲s̲e̲n̲d̲(̲V̲?̲,̲ ̲_̲w̲(̲p̲,̲i̲)̲,̲ ̲p̲)̲,̲ ̲o̲r̲ ̲q̲ ̲=̲ ̲p̲ ̲a̲n̲d̲ ̲p̲ ̲h̲a̲s̲ ̲a̲ ̲g̲o̲a̲l̲ ̲g̲l̲o̲b̲a̲l̲_̲s̲e̲n̲d̲(̲V̲?̲,̲ ̲_̲r̲(̲p̲,̲i̲)̲,̲ ̲s̲)̲,̲ ̲f̲o̲r̲ ̲a̲ ̲r̲e̲a̲d̲e̲r̲ ̲V̲?̲:̲ ̲r̲e̲p̲l̲a̲c̲e̲ ̲_̲r̲(̲p̲,̲ ̲i̲)̲ ̲w̲i̲t̲h̲ ̲V̲?̲ ̲i̲n̲ ̲T̲_̲q̲↓̲,̲ ̲a̲n̲d̲ ̲r̲e̲m̲o̲v̲e̲ ̲t̲h̲e̲ ̲g̲o̲a̲l̲ ̲a̲n̲d̲ ̲t̲h̲e̲ ̲r̲e̲c̲o̲r̲d̲ ̲o̲f̲ ̲t̲h̲e̲ ̲l̲i̲n̲k̲,̲ ̲i̲f̲ ̲t̲h̲e̲r̲e̲ ̲i̲s̲ ̲o̲n̲e̲.̲  
I̲f̲ ̲q̲ ̲≠̲ ̲p̲,̲ ̲t̲h̲e̲ ̲l̲i̲n̲k̲ ̲i̲s̲ ̲t̲h̲e̲n̲ ̲c̲l̲o̲s̲e̲d̲ ̲a̲t̲ ̲q̲.̲ ̲A̲g̲e̲n̲t̲ ̲q̲ ̲r̲e̲m̲o̲v̲e̲s̲ ̲f̲r̲o̲m̲ ̲i̲t̲s̲ ̲o̲u̲t̲g̲o̲i̲n̲g̲ ̲m̲e̲s̲s̲a̲g̲e̲s̲ ̲t̲h̲e̲ ̲r̲e̲q̲u̲e̲s̲t̲ ̲f̲o̲r̲ ̲_̲r̲(̲p̲,̲i̲)̲,̲ ̲i̲f̲ ̲i̲t̲ ̲i̲s̲ ̲t̲h̲e̲r̲e̲,̲ ̲a̲n̲d̲ ̲a̲d̲d̲s̲ ̲(̲g̲o̲n̲e̲(̲_̲w̲(̲p̲,̲i̲)̲)̲,̲ ̲p̲)̲ ̲a̲n̲d̲ ̲(̲g̲o̲n̲e̲(̲_̲r̲(̲p̲,̲i̲)̲)̲,̲ ̲p̲)̲,̲ ̲a̲t̲ ̲w̲h̲i̲c̲h̲ ̲p̲ ̲r̲e̲m̲o̲v̲e̲s̲ ̲i̲t̲s̲ ̲e̲n̲t̲r̲y̲ ̲a̲n̲d̲ ̲i̲t̲s̲ ̲g̲o̲a̲l̲[̲f̲u̲l̲l̲ ̲v̲e̲r̲s̲i̲o̲n̲:̲ ̲(̲S̲e̲c̲t̲i̲o̲n̲ ̲(̲R̲e̲q̲u̲e̲s̲t̲s̲ ̲a̲n̲d̲ ̲A̲c̲k̲n̲o̲w̲l̲e̲d̲g̲e̲m̲e̲n̲t̲s̲)̲)̲]̲.̲  

## 3. IGLP, Implementing Multiagent GLP with Deterministic Agents, paragraph  (the join)

This design keeps all variables in the resolvent, enabling correct behaviour even when both ends of a variable pair are exported to ~~the same or different agents.~~ d̲i̲f̲f̲e̲r̲e̲n̲t̲ ̲a̲g̲e̲n̲t̲s̲.̲ ̲W̲h̲e̲n̲ ̲b̲o̲t̲h̲ ̲c̲o̲m̲e̲ ̲t̲o̲ ̲o̲n̲e̲ ̲a̲g̲e̲n̲t̲,̲ ̲t̲h̲e̲ ̲j̲o̲i̲n̲ ̲g̲i̲v̲e̲s̲ ̲i̲t̲ ̲a̲ ̲p̲a̲i̲r̲,̲ ̲a̲s̲ ̲i̲n̲ ̲m̲a̲G̲L̲P̲,̲ ̲s̲o̲ ̲a̲ ̲g̲o̲a̲l̲ ̲t̲h̲a̲t̲ ̲h̲a̲s̲ ̲a̲ ̲w̲r̲i̲t̲e̲r̲ ̲a̲n̲d̲ ̲i̲t̲s̲ ̲r̲e̲a̲d̲e̲r̲ ̲u̲s̲e̲s̲ ̲t̲h̲e̲ ̲v̲a̲l̲u̲e̲ ̲a̲t̲ ̲o̲n̲c̲e̲.̲ A re-exported reader or writer travels under its original name, so a link keeps one anchor however far its end moves.  

## 4. IGLP, Implementing Multiagent GLP with Deterministic Agents, paragraph  (the join)

A delivered value addressed by a reader name is retained by its sender as *pending* until acknowledged: the receiver, upon assigning the entry's writer, sends an acknowledgement, which releases the pending value and closes the link, and records the acknowledging holder as the holder of every link whose reader name the value carried; a request for a pending value redirects it to the requester. Writer-name and serializer values are not acknowledged—their entries are fixed. Traffic matching no entry or pending value is stale ~~(indices are never reused)~~ (̲a̲n̲ ̲i̲n̲d̲e̲x̲ ̲i̲s̲ ̲o̲f̲ ̲o̲n̲e̲ ̲p̲a̲i̲r̲)̲ and is dropped, unless it reaches an end its receiver lost in a crash or retired, which the receiver answers (Appendix (Requests and Acknowledgements)).  

## 4a. IGLP, Implementing Multiagent GLP with Deterministic Agents, paragraph (Held links)  (Lean T3, 22:37 UTC)

A link end whose other end is at an agent this runtime did not exchange the name with is *held*: nothing is sent on it, no assignment arriving on it is applied, and the runtime reports the link on the agent's network input stream. Four cases arise. At the holder of a forwarded reader, the request it creates is held, and at the holder of a forwarded writer, the value its `global_send` goal produces is held. At the anchor, an arriving request is held, u̲n̲l̲e̲s̲s̲ ̲i̲t̲s̲ ̲r̲e̲q̲u̲e̲s̲t̲e̲r̲ ̲i̲s̲ ̲a̲ ̲r̲e̲c̲o̲r̲d̲e̲d̲ ̲h̲o̲l̲d̲e̲r̲ ̲o̲f̲ ̲t̲h̲e̲ ̲l̲i̲n̲k̲,̲ and so is an assignment arriving from an agent the anchor did not export the name to. The system predicate `authorise_link/2` answers: authorise, and the runtime releases what it held; refuse, and it drops the link. How the holder's agent comes to know the anchor is decided above madGLP. A forwarded link is held at both ends, so two people are asked: the holder before anything is sent on the link, and the anchor when the forwarded traffic reaches it. Section (Held Links) gives the definitions.  

## 5. IGLP, Implementing Multiagent GLP with Deterministic Agents, Remark (Global-Link Design and Cost)  (the join)

**Remark (Global-Link Design and Cost).**  
The alternative we developed first and eliminated is variable migration—moving one end of a shared pair to the other end's agent—whose defects are recorded in Section (Development History). A global link costs one `global_send` goal at one end and one global writers table entry at the other; the goal and entry are released when the value is acknowledged. Message traffic per reader-name assignment is the value and its acknowledgement, plus one request after a re-export; a writer-name assignment is one message, however far the writer has been forwarded. A̲ ̲j̲o̲i̲n̲ ̲i̲s̲ ̲t̲w̲o̲ ̲m̲e̲s̲s̲a̲g̲e̲s̲,̲ ̲a̲n̲d̲ ̲n̲o̲ ̲v̲a̲l̲u̲e̲ ̲i̲s̲ ̲s̲e̲n̲t̲ ̲t̲h̲e̲n̲.̲  

## 6. IGLP, Implementing Multiagent GLP with Deterministic Agents, paragraph  (audit 4)

madGLP defines ~~three transactions.~~ f̲o̲u̲r̲ ̲t̲r̲a̲n̲s̲a̲c̲t̲i̲o̲n̲s̲.̲ ̲*S̲t̲a̲r̲t̲*,̲ ̲u̲n̲a̲r̲y̲,̲ ̲i̲s̲ ̲a̲n̲ ̲a̲g̲e̲n̲t̲'̲s̲ ̲f̲i̲r̲s̲t̲:̲ ̲i̲t̲ ̲g̲i̲v̲e̲s̲ ̲t̲h̲e̲ ̲a̲g̲e̲n̲t̲ ̲i̲t̲s̲ ̲c̲h̲a̲n̲n̲e̲l̲s̲ ̲t̲o̲ ̲t̲h̲e̲ ̲p̲e̲r̲s̲o̲n̲ ̲a̲n̲d̲ ̲t̲o̲ ̲t̲h̲e̲ ̲n̲e̲t̲w̲o̲r̲k̲.̲ *Reduce*, unary, performs a local reduction step at one agent. *Send p to q*, binary, takes a message from p's outgoing messages and applies it at q—a *value* is assigned to the local writer recorded for it in q's global writers table, reactivating any goals suspended on the corresponding reader, and is acknowledged; a *request* directs a pending value to its sender; an *acknowledgement* releases the pending value. *Input*, unary, writes the person's response at their agent, and belongs to no class. Cold-calls—messages between agents with no prior shared variables—are realised uniformly through a reserved index-0 serializer that lets multiple senders append to an agent's network input stream, so that a cold call is a Send like any other. Message delivery is the liveness of Send: a correct run takes every Send class that stays enabled. Two madGLP transitions are ∼-equivalent when they ~~perform the same Reduce (same agent, goal by identity, clause)~~ a̲r̲e̲ ̲S̲t̲a̲r̲t̲s̲ ̲o̲f̲ ̲t̲h̲e̲ ̲s̲a̲m̲e̲ ̲a̲g̲e̲n̲t̲,̲ ̲R̲e̲d̲u̲c̲e̲s̲ ̲o̲f̲ ̲t̲h̲e̲ ̲s̲a̲m̲e̲ ̲g̲o̲a̲l̲ ̲(̲b̲y̲ ̲i̲d̲e̲n̲t̲i̲t̲y̲)̲ ̲o̲f̲ ̲t̲h̲e̲ ̲s̲a̲m̲e̲ ̲a̲g̲e̲n̲t̲,̲ or the same Send (same sender, receiver and message). The formal S̲t̲a̲r̲t̲,̲ Reduce, Send and Input transactions and this equivalence are defined in Definition (madGLP Transition System).  

## 6a. IGLP, Global Writers Table, Definition (Imported-Writer Records)  (Lean T3, 22:37 UTC)

**Definition (Imported-Writer Records).**  
The *imported-writer records* Uₚ of agent p is a set of quadruples (Y, o, k, s), where Y ∈ 𝒱 is a local writer created by Localize from the global name _w(o, k), o ∈ Π is the link's anchor, k ∈ ℕ its index at o, and s ∈ Π the agent the name came from. The record marks Y as the sending end of that link. It is removed when the value is sent, ~~and~~ when Y is re-exported and the name forwarded (Definition ~~(Globalize)).~~ (̲G̲l̲o̲b̲a̲l̲i̲z̲e̲)̲)̲,̲ ̲a̲n̲d̲ ̲w̲h̲e̲n̲ ̲t̲h̲e̲ ̲a̲g̲e̲n̲t̲ ̲j̲o̲i̲n̲s̲ ̲t̲h̲e̲ ̲t̲w̲o̲ ̲e̲n̲d̲s̲ ̲o̲f̲ ̲t̲h̲e̲ ̲l̲i̲n̲k̲'̲s̲ ̲p̲a̲i̲r̲ ̲(̲D̲e̲f̲i̲n̲i̲t̲i̲o̲n̲ ̲(̲L̲o̲c̲a̲l̲i̲z̲e̲)̲)̲.̲  

## 7. IGLP, The global_send Predicate, paragraph  (the link protocol)

The guard `known(T?)` succeeds when T is assigned a non-variable term; the builtin `'_send'(T?, G?, Q?)` globalizes T and adds message (G := T↑, Q) to the agent's outgoing message ~~set.~~ s̲e̲t̲,̲ ̲a̲n̲d̲ ̲a̲ ̲c̲o̲p̲y̲ ̲o̲f̲ ̲i̲t̲ ̲f̲o̲r̲ ̲e̲a̲c̲h̲ ̲o̲t̲h̲e̲r̲ ̲h̲o̲l̲d̲e̲r̲ ̲t̲h̲a̲t̲ ̲t̲h̲e̲ ̲a̲g̲e̲n̲t̲ ̲h̲a̲s̲ ̲r̲e̲c̲o̲r̲d̲e̲d̲ ̲f̲o̲r̲ ̲t̲h̲e̲ ̲l̲i̲n̲k̲ ̲o̲f̲ ̲a̲ ̲r̲e̲a̲d̲e̲r̲ ̲n̲a̲m̲e̲ ̲(̲§̲(̲R̲e̲q̲u̲e̲s̲t̲s̲ ̲a̲n̲d̲ ̲A̲c̲k̲n̲o̲w̲l̲e̲d̲g̲e̲m̲e̲n̲t̲s̲)̲)̲.̲ ̲I̲t̲ ̲i̲s̲ ̲a̲ ̲b̲o̲d̲y̲ ̲k̲e̲r̲n̲e̲l̲,̲ ̲s̲o̲ ̲t̲h̲e̲ ̲R̲e̲d̲u̲c̲e̲ ̲w̲h̲o̲s̲e̲ ̲c̲l̲a̲u̲s̲e̲ ̲c̲a̲l̲l̲s̲ ̲i̲t̲ ̲e̲x̲e̲c̲u̲t̲e̲s̲ ̲i̲t̲,̲ ̲a̲n̲d̲ ̲i̲t̲ ̲i̲s̲ ̲i̲n̲ ̲n̲o̲ ̲q̲u̲e̲u̲e̲ ̲(̲D̲e̲f̲i̲n̲i̲t̲i̲o̲n̲ ̲(̲m̲a̲d̲G̲L̲P̲ ̲R̲e̲d̲u̲c̲e̲ ̲T̲r̲a̲n̲s̲a̲c̲t̲i̲o̲n̲)̲)̲.̲ A sent reader-name value remains with its sender, *pending*, until acknowledged (§(Requests and Acknowledgements)), so a later request can redirect it to the reader's current holder. The full guard and body-kernel tables, including the row for `'_send'`, are catalogued in the companion GLP paper [GLP].  

## 8. IGLP, The global_send Predicate, Remark (Forwarding via global_send)  (the join)

**Remark (Forwarding via global_send).**  
When an agent exports both ends of a variable pair ~~(e.g., sending [X, X?] to another agent, or~~ t̲o̲ ̲t̲w̲o̲ ̲a̲g̲e̲n̲t̲s̲,̲ X to one ~~agent~~ and X? to ~~another),~~ a̲n̲o̲t̲h̲e̲r̲,̲ the Globalize operation spawns a `global_send` goal for the exported reader. If a value arrives on one global link and is assigned to a local writer X, then X? becomes known, triggering any `global_send` goal watching X?. This automatically forwards the value without requiring special forwarding logic in the Send transaction.  

## 9. IGLP, Requests and Acknowledgements, paragraph  (the join)

Four message kinds cross agent boundaries: a *value* G := T↑, a *request* req(G) and an *acknowledgement* ack(G), these two carrying reader names only, and gone(G), which answers traffic for an end its receiver lost or retired ~~(below).~~ (̲b̲e̲l̲o̲w̲)̲,̲ ̲a̲n̲d̲ ̲t̲e̲l̲l̲s̲ ̲t̲h̲e̲ ̲a̲n̲c̲h̲o̲r̲ ̲o̲f̲ ̲a̲ ̲j̲o̲i̲n̲ ̲(̲D̲e̲f̲i̲n̲i̲t̲i̲o̲n̲ ̲(̲L̲o̲c̲a̲l̲i̲z̲e̲)̲)̲.̲  

## 10. IGLP, Requests and Acknowledgements, list  (the link protocol; Lean T3, 22:37 UTC)

- A request is sent by an agent that localizes a forwarded reader name (Definition (Localize)): the anchor did not itself export the name to that agent, and the request is how the anchor learns the reader's current holder. A̲n̲ ̲a̲g̲e̲n̲t̲ ̲t̲h̲a̲t̲ ̲h̲a̲s̲ ̲t̲h̲e̲ ̲n̲a̲m̲e̲ ̲f̲r̲o̲m̲ ̲i̲t̲s̲ ̲a̲n̲c̲h̲o̲r̲,̲ ̲a̲n̲d̲ ̲h̲a̲s̲ ̲f̲o̲r̲w̲a̲r̲d̲e̲d̲ ̲i̲t̲ ̲b̲e̲f̲o̲r̲e̲,̲ ̲s̲e̲n̲d̲s̲ ̲a̲ ̲r̲e̲q̲u̲e̲s̲t̲ ̲t̲o̲o̲:̲ ̲t̲h̲e̲ ̲v̲a̲l̲u̲e̲ ̲m̲a̲y̲ ̲h̲a̲v̲e̲ ̲c̲o̲m̲e̲ ̲t̲o̲ ̲i̲t̲ ̲b̲e̲f̲o̲r̲e̲ ̲t̲h̲e̲ ̲n̲a̲m̲e̲,̲ ̲a̲n̲d̲ ̲i̲t̲ ̲h̲a̲s̲ ̲d̲r̲o̲p̲p̲e̲d̲ ̲t̲h̲e̲ ̲v̲a̲l̲u̲e̲ ̲t̲h̲e̲n̲.̲  
- On receiving req(_r(p, i)) from requester s, the anchor p records s among the link's holders; if the value is pending, p addresses it to s as ~~well.~~ w̲e̲l̲l̲,̲ ̲a̲n̲d̲ ̲i̲f̲ ̲i̲t̲ ̲i̲s̲ ̲n̲o̲t̲ ̲y̲e̲t̲ ̲p̲r̲o̲d̲u̲c̲e̲d̲,̲ ̲p̲ ̲s̲e̲n̲d̲s̲ ̲i̲t̲ ̲t̲o̲ ̲e̲a̲c̲h̲ ̲r̲e̲c̲o̲r̲d̲e̲d̲ ̲h̲o̲l̲d̲e̲r̲ ̲o̲n̲c̲e̲ ̲i̲t̲ ̲i̲s̲.̲ Delivery is unordered, so when a reader is forwarded twice the two holders' requests reach p in either order and p cannot tell the current holder from the past one: it sends the value to each, a past holder discards it (below), and the current holder acknowledges. A request ~~repeating a (link, requester) pair already recorded — the link held, authorised or closed —~~ o̲f̲ ̲a̲ ̲r̲e̲q̲u̲e̲s̲t̲e̲r̲ ̲a̲l̲r̲e̲a̲d̲y̲ ̲r̲e̲c̲o̲r̲d̲e̲d̲ ̲f̲o̲r̲ ̲t̲h̲e̲ ̲l̲i̲n̲k̲ ̲i̲s̲ ̲n̲o̲t̲ ̲r̲e̲p̲o̲r̲t̲e̲d̲ ̲a̲g̲a̲i̲n̲.̲ ̲I̲f̲ ̲t̲h̲e̲ ̲r̲e̲q̲u̲e̲s̲t̲e̲r̲ ̲i̲s̲ ̲a̲ ̲r̲e̲c̲o̲r̲d̲e̲d̲ ̲h̲o̲l̲d̲e̲r̲ ̲a̲n̲d̲ ̲t̲h̲e̲ ̲v̲a̲l̲u̲e̲ ̲i̲s̲ ̲p̲e̲n̲d̲i̲n̲g̲,̲ ̲p̲ ̲s̲e̲n̲d̲s̲ ̲i̲t̲ ̲t̲h̲e̲ ̲v̲a̲l̲u̲e̲ ̲a̲g̲a̲i̲n̲:̲ ̲t̲h̲e̲ ̲r̲e̲q̲u̲e̲s̲t̲e̲r̲ ̲m̲a̲y̲ ̲h̲a̲v̲e̲ ̲f̲o̲r̲w̲a̲r̲d̲e̲d̲ ̲t̲h̲e̲ ̲r̲e̲a̲d̲e̲r̲,̲ ̲d̲r̲o̲p̲p̲e̲d̲ ̲t̲h̲e̲ ̲v̲a̲l̲u̲e̲,̲ ̲a̲n̲d̲ ̲t̲h̲e̲n̲ ̲r̲e̲c̲e̲i̲v̲e̲d̲ ̲t̲h̲e̲ ̲r̲e̲a̲d̲e̲r̲ ̲b̲a̲c̲k̲.̲ ̲T̲h̲e̲ ̲l̲i̲n̲k̲ ̲_̲r̲(̲p̲,̲ ̲i̲)̲ ̲i̲s̲ ̲c̲l̲o̲s̲e̲d̲ ̲w̲h̲i̲l̲e̲ ̲p̲ ̲h̲a̲s̲ ̲n̲o̲ ̲`g̲l̲o̲b̲a̲l̲_̲s̲e̲n̲d̲` ̲g̲o̲a̲l̲ ̲a̲n̲d̲ ̲n̲o̲ ̲p̲e̲n̲d̲i̲n̲g̲ ̲v̲a̲l̲u̲e̲ ̲f̲o̲r̲ ̲i̲t̲.̲ ̲A̲ ̲r̲e̲q̲u̲e̲s̲t̲ ̲f̲o̲r̲ ̲a̲ ̲c̲l̲o̲s̲e̲d̲ ̲l̲i̲n̲k̲ is dropped.  
- On receiving a value _r(p, i) := T↑, the holder assigns the entry's writer, removes the entry, and acknowledges to the sender. Writer-name values are not acknowledged—a writer-name value always finds its fixed anchor entry—and neither are serializer values, the index-0 entry being permanent. A forwarded writer needs no request either: _w(o,k) names its destination, so the value reaches the anchor's entry from whichever agent holds the name.  
- On receiving ack(_r(p, i)) from s, the anchor records s as the holder of every link whose own reader name occurs in the acknowledged value—s localized them—and re-addresses their pending values to ~~s;~~ s̲,̲ ̲u̲n̲d̲e̲l̲i̲v̲e̲r̲e̲d̲;̲ it then removes the acknowledged value: the link is closed.  
- A value, request, or acknowledgement matching no entry and no pending value is stale, and is dropped, if it names a reader the agent has applied or a link the agent has closed: a value reaching a holder that forwarded the reader on, a request or acknowledgement for a closed link. It reaches an end the agent lost (§(Graceful Exit, Crash and Restart)) if it names an earlier incarnation of the agent or is addressed to one. It reaches an end the agent retired (Definition (Retire)) if it names one. The agent answers gone(G) to the sender of traffic for a lost or retired end, and the sender retires its own end of the link. Any other value is early, and is held until its entry is created (Early messages, §(Networking Seam)).  

## 11. IGLP, Index-0 Serializer for Cold-Calls, Definition (Index-0 Serializer)  (audit 4)

**Definition (Index-0 Serializer).**  
Index 0 in each agent's global writers table is reserved for the *network input serializer*:  
- At ~~boot time,~~ i̲t̲s̲ ̲S̲t̲a̲r̲t̲,̲ agent p creates a permanent entry (Nₚ, Dₚ) at index 0, where Nₚ is the local writer for p's network input stream and Dₚ, empty at ~~boot,~~ t̲h̲e̲ ̲S̲t̲a̲r̲t̲,̲ is the set of (sender, incarnation, serial) triples of the cold calls appended so far: a cold call carries a serial its sender allocates in its incarnation, and one delivered twice is appended once  
- The global name _r(p, 0, 0), written _r(p, 0), is the serializer reader, of incarnation 0 and of every incarnation of p; any agent can send to _w(p, 0), and the entry survives every restart of p  
- Index allocation for regular global links starts at 1  

## 12. IGLP, Index-0 Serializer for Cold-Calls, Remark (Cold-Call via Serializer)  (GLP #22, F; audit 4)

**Remark (Cold-Call via Serializer).**  
To send a cold-call message T to agent q, ~~agent p spawns the goal global_send(T, _w(q,0), q). When T becomes known, the~~ t̲h̲e̲ ̲g̲o̲a̲l̲ ̲`s̲e̲n̲d̲_̲t̲o̲_̲n̲e̲t̲` ̲o̲f̲ ̲a̲g̲e̲n̲t̲ ̲p̲ ̲c̲a̲l̲l̲s̲ ̲'̲_̲s̲e̲n̲d̲'̲(̲T̲,̲ ̲_̲w̲(̲q̲,̲0̲,̲0̲)̲,̲ ̲q̲)̲ ̲(̲R̲e̲m̲a̲r̲k̲ ̲(̲N̲e̲t̲w̲o̲r̲k̲ ̲O̲u̲t̲p̲u̲t̲ ̲P̲r̲o̲c̲e̲s̲s̲i̲n̲g̲)̲)̲.̲ ̲T̲h̲e̲ `'_send'` builtin detects that t̲h̲e̲ index is 0 and uses serializer semantics:  
1. The message sent is _w(q,0) := [T↑ | _w(q,0)], wrapping T in a list cell with the serializer writer as tail, under a serial i that p allocates from its global-name counter in its incarnation e (§(Networking Seam)), so that (p, e, i) is unique for the whole run as every global name is  
2. When q receives this message from p and (p, e, i) ∉ D_q, it assigns N_q := [T_q↓ | ~~N'_q]~~ N̲'̲_̲q̲?̲]̲ where N'_q is a fresh local writer; when (p, e, i) ∈ D_q the message is a repeat and is dropped  
3. The entry at index 0 is updated to (N'_q, D_q ∪ {(p, e, i)}), not removed  
This allows multiple agents to send cold-calls to q concurrently; messages are serialized onto q's network input stream in an arbitrary order determined by message arrival, and a message the network delivers twice is appended once.  

## 13. IGLP, Index-0 Serializer for Cold-Calls, Remark (Network Output Processing)  (audit 4)

**Remark (Network Output Processing).**  
~~Each~~ T̲h̲e̲ ̲S̲t̲a̲r̲t̲ ̲o̲f̲ ̲a̲n̲ agent spawns a `send_to_net` goal to process its network output stream:  
    `send_to_net([msg(Q, T) | In]) :- ground(Q?) |`  
    `    '_send'(msg(Q?, T?), '_w'(Q?, 0, 0), Q?), send_to_net(In?).`  
    `send_to_net([]).`  
When the agent writes `msg(q, T)` to its network output stream, the `send_to_net` goal observes this and calls '_send'(msg(q,T), _w(q,0,0), q), sending the whole message to q's index-0 serializer under a fresh serial; the groundness-implying guard `ground(Q?)` licenses the multiple occurrences of `Q` [GLP]. The serializer thus appends `msg`(q,T), localized, to q's network input stream, matching the maGLP Cold-call (Definition (Multiagent GLP)).  

## 14. IGLP, Held Links, paragraph  (the link protocol)

An agent *exchanges* a global name with the agent it sends that name to, or receives it from. A link end at agent p is *held* when the agent at its other end is not the one p exchanged the name with. While a link is held, p delivers nothing on it and applies no assignment delivered on it. A held outgoing message remains in Mₚ, marked *held*, and a held incoming assignment is retained keyed by its global name. I̲f̲ ̲p̲ ̲f̲o̲r̲w̲a̲r̲d̲s̲ ̲a̲ ̲r̲e̲a̲d̲e̲r̲ ̲w̲h̲i̲l̲e̲ ̲i̲t̲ ̲r̲e̲t̲a̲i̲n̲s̲ ̲a̲n̲ ̲a̲s̲s̲i̲g̲n̲m̲e̲n̲t̲ ̲f̲o̲r̲ ̲i̲t̲,̲ ̲p̲ ̲d̲i̲s̲c̲a̲r̲d̲s̲ ̲t̲h̲e̲ ̲a̲s̲s̲i̲g̲n̲m̲e̲n̲t̲,̲ ̲s̲i̲n̲c̲e̲ ̲t̲h̲e̲ ̲a̲n̲c̲h̲o̲r̲ ̲s̲e̲n̲d̲s̲ ̲t̲h̲e̲ ̲v̲a̲l̲u̲e̲ ̲t̲o̲ ̲t̲h̲e̲ ̲n̲e̲w̲ ̲h̲o̲l̲d̲e̲r̲.̲ A request from a requester already recorded for the ~~link,~~ l̲i̲n̲k̲ ̲i̲s̲ ̲n̲o̲t̲ ̲r̲e̲p̲o̲r̲t̲e̲d̲ ̲a̲g̲a̲i̲n̲ ̲(̲§̲(̲R̲e̲q̲u̲e̲s̲t̲s̲ ̲a̲n̲d̲ ̲A̲c̲k̲n̲o̲w̲l̲e̲d̲g̲e̲m̲e̲n̲t̲s̲)̲)̲,̲ and an assignment for a link already holding ~~one, are~~ o̲n̲e̲ ̲i̲s̲ dropped, so each party is reported once; a request from a further requester — the reader forwarded again — is held and reported once the program has answered the report before it, so that `authorise_link` answers one report at a time, the anchor's program asked once for each party that comes to hold the end; a request whose link closes before its turn is dropped unreported.  

## 15. IGLP, Held Links, paragraph  (audit 4)

A held link is *reported* to the program, and the runtime acts on it only once the program answers. The report is pending_link(G, S), with G the link's global name in its ground presentation (§(Global Variable Names)) and S the agent the name or the traffic came from; it is appended to p's network input stream through the index-0 serializer entry (Definition (Index-0 Serializer)), within the transaction that would otherwise have acted. T̲h̲a̲t̲ ̲t̲r̲a̲n̲s̲a̲c̲t̲i̲o̲n̲ ̲a̲s̲s̲i̲g̲n̲s̲ ̲N̲ₚ̲ ̲:̲=̲ ̲[̲p̲e̲n̲d̲i̲n̲g̲_̲l̲i̲n̲k̲(̲G̲,̲ ̲S̲)̲ ̲|̲ ̲N̲'̲ₚ̲?̲]̲,̲ ̲w̲i̲t̲h̲ ̲N̲'̲ₚ̲ ̲a̲ ̲n̲e̲w̲ ̲w̲r̲i̲t̲e̲r̲ ̲o̲f̲ ̲p̲ ̲t̲h̲a̲t̲ ̲t̲a̲k̲e̲s̲ ̲t̲h̲e̲ ̲p̲l̲a̲c̲e̲ ̲o̲f̲ ̲N̲ₚ̲ ̲i̲n̲ ̲t̲h̲e̲ ̲e̲n̲t̲r̲y̲,̲ ̲a̲n̲d̲ ̲a̲p̲p̲l̲i̲e̲s̲ ̲t̲h̲e̲ ̲a̲s̲s̲i̲g̲n̲m̲e̲n̲t̲ ̲t̲o̲ ̲t̲h̲e̲ ̲g̲o̲a̲l̲s̲ ̲o̲f̲ ̲p̲ ̲a̲s̲ ̲a̲ ̲S̲e̲n̲d̲ ̲d̲o̲e̲s̲ ̲(̲D̲e̲f̲i̲n̲i̲t̲i̲o̲n̲ ̲(̲m̲a̲d̲G̲L̲P̲ ̲S̲e̲n̲d̲ ̲T̲r̲a̲n̲s̲a̲c̲t̲i̲o̲n̲)̲)̲.̲ G names the anchor and S the agent p exchanged the end with, so the program has both and the runtime retains nothing further. The report is appended last in that transaction, after anything the transaction itself appends, so a link is reported only once the term carrying it can be read. The report records the module of the goal it reaches, and the record is released with the held link.  

## 16. IGLP, Held Links, list  (the link protocol)

1. At the holder of a forwarded reader, the request of Definition (Localize) is held. ~~A request is created exactly when the name was forwarded, so every request a holder creates is~~ T̲h̲e̲ ̲r̲e̲q̲u̲e̲s̲t̲ ̲o̲f̲ ̲a̲ ̲h̲o̲l̲d̲e̲r̲ ̲t̲h̲a̲t̲ ̲h̲a̲s̲ ̲t̲h̲e̲ ̲n̲a̲m̲e̲ ̲f̲r̲o̲m̲ ̲i̲t̲s̲ ̲a̲n̲c̲h̲o̲r̲ ̲i̲s̲ ̲n̲o̲t̲ held.  
2. At the holder of a forwarded writer, the value its `global_send` goal produces is held.  
3. At the anchor, an arriving request is ~~held. The agent the anchor exported the name to sends no request, so every request the anchor receives is held.~~ h̲e̲l̲d̲,̲ ̲u̲n̲l̲e̲s̲s̲ ̲i̲t̲s̲ ̲r̲e̲q̲u̲e̲s̲t̲e̲r̲ ̲i̲s̲ ̲a̲ ̲r̲e̲c̲o̲r̲d̲e̲d̲ ̲h̲o̲l̲d̲e̲r̲ ̲o̲f̲ ̲t̲h̲e̲ ̲l̲i̲n̲k̲ ̲(̲§̲(̲R̲e̲q̲u̲e̲s̲t̲s̲ ̲a̲n̲d̲ ̲A̲c̲k̲n̲o̲w̲l̲e̲d̲g̲e̲m̲e̲n̲t̲s̲)̲)̲.̲  
4. At the anchor, an assignment arriving from an agent it did not export the name to is held.  

## 17. IGLP, Held Links, paragraph  (the join)

On `authorise`, the builtin `'_authorise_link'` releases what was held: an outgoing message becomes undelivered, and a retained assignment is ~~applied.~~ a̲p̲p̲l̲i̲e̲d̲,̲ ̲a̲n̲d̲ ̲a̲c̲k̲n̲o̲w̲l̲e̲d̲g̲e̲d̲,̲ ̲a̲s̲ ̲i̲n̲ ̲i̲t̲s̲ ̲S̲e̲n̲d̲ ̲(̲D̲e̲f̲i̲n̲i̲t̲i̲o̲n̲ ̲(̲m̲a̲d̲G̲L̲P̲ ̲S̲e̲n̲d̲ ̲T̲r̲a̲n̲s̲a̲c̲t̲i̲o̲n̲)̲)̲.̲ On `refuse` it drops the link: the held message is removed from Mₚ, a retained assignment is discarded, and the link's entry, record, and `global_send` goal at p are released. A refusal is accepted in every case, the program refusing for reasons the runtime does not see. I̲f̲ ̲t̲h̲e̲ ̲e̲n̲d̲ ̲w̲a̲s̲ ̲j̲o̲i̲n̲e̲d̲ ̲a̲f̲t̲e̲r̲ ̲i̲t̲s̲ ̲r̲e̲p̲o̲r̲t̲,̲ ̲t̲h̲e̲r̲e̲ ̲i̲s̲ ̲n̲o̲t̲h̲i̲n̲g̲ ̲t̲o̲ ̲r̲e̲l̲e̲a̲s̲e̲ ̲o̲r̲ ̲d̲r̲o̲p̲,̲ ̲a̲n̲d̲ ̲t̲h̲e̲ ̲a̲n̲s̲w̲e̲r̲ ̲h̲a̲s̲ ̲n̲o̲ ̲e̲f̲f̲e̲c̲t̲.̲  

## 18. IGLP, Held Links, Remark (Authorised Runs)  (audit 4)

**Remark (Authorised Runs).**  
A refusal drops a link, and the retirement of an agent (Definition (Retire an Agent)) drops its links, so the value such a link would have carried never arrives and the maGLP Communicate it implements is never taken. A̲ ̲c̲o̲l̲d̲ ̲c̲a̲l̲l̲ ̲t̲o̲ ̲a̲n̲ ̲a̲g̲e̲n̲t̲ ̲o̲u̲t̲s̲i̲d̲e̲ ̲P̲ ̲i̲s̲ ̲n̲e̲v̲e̲r̲ ̲d̲e̲l̲i̲v̲e̲r̲e̲d̲,̲ ̲s̲o̲ ̲n̲e̲i̲t̲h̲e̲r̲ ̲i̲s̲ ̲t̲h̲e̲ ̲v̲a̲l̲u̲e̲ ̲o̲f̲ ̲a̲ ̲r̲e̲a̲d̲e̲r̲ ̲i̲n̲ ̲i̲t̲.̲ ̲A̲ ̲m̲a̲d̲G̲L̲P̲ ̲r̲u̲n̲ ̲o̲v̲e̲r̲ ̲P̲ ̲i̲s̲ ̲*a̲u̲t̲h̲o̲r̲i̲s̲e̲d̲* ̲i̲f̲ ̲e̲a̲c̲h̲ ̲l̲i̲n̲k̲ ̲t̲h̲a̲t̲ ̲i̲t̲ ̲r̲e̲p̲o̲r̲t̲s̲ ̲i̲s̲ ̲a̲u̲t̲h̲o̲r̲i̲s̲e̲d̲ ̲i̲n̲ ̲i̲t̲,̲ ̲n̲o̲ ̲a̲g̲e̲n̲t̲ ̲i̲s̲ ̲r̲e̲t̲i̲r̲e̲d̲ ̲i̲n̲ ̲i̲t̲,̲ ̲a̲n̲d̲ ̲e̲a̲c̲h̲ ̲c̲o̲l̲d̲ ̲c̲a̲l̲l̲ ̲i̲n̲ ̲i̲t̲ ̲i̲s̲ ̲t̲o̲ ̲a̲n̲ ̲a̲g̲e̲n̲t̲ ̲o̲f̲ ̲P̲.̲ The correctness results below concern ~~*authorised runs*—runs in which every reported link is authorised and no agent is retired. They concern acyclic runs:~~ a̲u̲t̲h̲o̲r̲i̲s̲e̲d̲ ̲r̲u̲n̲s̲.̲ ̲A̲ ̲c̲r̲a̲s̲h̲ ̲i̲s̲ ̲n̲o̲t̲ ̲a̲ ̲t̲r̲a̲n̲s̲i̲t̲i̲o̲n̲ ̲o̲f̲ ̲m̲a̲d̲G̲L̲P̲,̲ ̲s̲o̲ ̲n̲o̲ ̲a̲g̲e̲n̲t̲ ̲c̲r̲a̲s̲h̲e̲s̲ ̲i̲n̲ ̲a̲ ̲r̲u̲n̲.̲ ̲T̲h̲e̲ ̲r̲e̲s̲u̲l̲t̲s̲ ̲c̲o̲n̲c̲e̲r̲n̲ ̲a̲c̲y̲c̲l̲i̲c̲ ̲r̲u̲n̲s̲ ̲(̲D̲e̲f̲i̲n̲i̲t̲i̲o̲n̲ ̲(̲m̲a̲G̲L̲P̲ ̲P̲a̲i̲r̲,̲ ̲I̲m̲a̲g̲e̲,̲ ̲A̲c̲y̲c̲l̲i̲c̲)̲)̲:̲ madGLP, as dGLP, makes no occurs check (Remark (No Occurs ~~Check)), and a madGLP run is *acyclic* if the writer mgu of each of its Reduce transactions is acyclic and the reconstructed readers substitution of each agent (Definition (Reconstructed Readers Substitution)) stays acyclic.~~ C̲h̲e̲c̲k̲)̲)̲.̲ ̲T̲h̲e̲y̲ ̲a̲r̲e̲ ̲o̲f̲ ̲p̲r̲o̲g̲r̲a̲m̲s̲ ̲w̲i̲t̲h̲o̲u̲t̲ ̲w̲a̲i̲t̲i̲n̲g̲ ̲g̲u̲a̲r̲d̲s̲,̲ ̲a̲s̲ ̲t̲h̲o̲s̲e̲ ̲o̲n̲ ̲d̲G̲L̲P̲ ̲a̲r̲e̲ ̲(̲R̲e̲m̲a̲r̲k̲ ̲(̲W̲a̲i̲t̲i̲n̲g̲ ̲G̲u̲a̲r̲d̲s̲)̲)̲.̲  

## 19. IGLP, madGLP Local States and Transitions, Definition (madGLP Local State)  (finding 23; audit 4)

**Definition (madGLP Local State).**  
The local state of agent p ∈ Π is a tuple sₚ = (Rₚ, Wₚ, Uₚ, ~~Mₚ)~~ M̲ₚ̲,̲ ̲H̲ₚ̲,̲ ̲e̲ₚ̲,̲ ̲E̲ₚ̲,̲ ̲B̲ₚ̲,̲ ̲n̲ₚ̲)̲ where:  
1. Rₚ = (Aₚ, Sₚ, Fₚ) is a *deterministic resolvent*: Aₚ is a queue of active goals, Sₚ contains suspended goals paired with blocking readers, and Fₚ contains failed goals  
2. Wₚ is a *global writers table*  
3. Uₚ is a set of *imported-writer records* (Definition (Imported-Writer Records))  
4. Mₚ is a set of *outgoing messages*; a delivered reader-name value remains in Mₚ, marked *pending*, until acknowledged, and a held message remains marked *held* until authorised (§(Held Links))  
5. H̲ₚ̲ ̲h̲a̲s̲ ̲t̲h̲e̲ ̲*l̲i̲n̲k̲ ̲r̲e̲c̲o̲r̲d̲s̲* ̲o̲f̲ ̲p̲:̲ ̲t̲h̲e̲ ̲r̲e̲c̲o̲r̲d̲e̲d̲ ̲h̲o̲l̲d̲e̲r̲s̲ ̲o̲f̲ ̲e̲a̲c̲h̲ ̲l̲i̲n̲k̲ ̲w̲h̲o̲s̲e̲ ̲r̲e̲a̲d̲e̲r̲ ̲n̲a̲m̲e̲ ̲i̲s̲ ̲a̲n̲c̲h̲o̲r̲e̲d̲ ̲a̲t̲ ̲p̲;̲ ̲t̲h̲e̲ ̲h̲e̲l̲d̲ ̲r̲e̲q̲u̲e̲s̲t̲s̲ ̲a̲n̲d̲ ̲t̲h̲e̲ ̲h̲e̲l̲d̲ ̲a̲s̲s̲i̲g̲n̲m̲e̲n̲t̲s̲,̲ ̲w̲i̲t̲h̲ ̲t̲h̲o̲s̲e̲ ̲t̲h̲a̲t̲ ̲p̲ ̲h̲a̲s̲ ̲r̲e̲p̲o̲r̲t̲e̲d̲;̲ ̲a̲n̲d̲ ̲t̲h̲e̲ ̲r̲e̲a̲d̲e̲r̲ ̲n̲a̲m̲e̲s̲ ̲w̲h̲o̲s̲e̲ ̲e̲n̲t̲r̲y̲ ̲p̲ ̲h̲a̲s̲ ̲r̲e̲m̲o̲v̲e̲d̲  
6̲.̲ eₚ is the incarnation of p (Definition (Incarnation)), and Eₚ is the *known incarnations* of p: a partial function from agents to incarnations, and Bₚ is the set of *retired agents* of p, empty at the start  
7̲.̲ ̲n̲ₚ̲ ̲h̲a̲s̲ ̲t̲h̲e̲ ̲*c̲o̲u̲n̲t̲e̲r̲s̲* ̲o̲f̲ ̲p̲,̲ ̲o̲f̲ ̲i̲t̲s̲ ̲v̲a̲r̲i̲a̲b̲l̲e̲s̲,̲ ̲i̲t̲s̲ ̲g̲o̲a̲l̲ ̲i̲d̲e̲n̲t̲i̲f̲i̲e̲r̲s̲ ̲a̲n̲d̲ ̲i̲t̲s̲ ̲g̲l̲o̲b̲a̲l̲ ̲n̲a̲m̲e̲s̲:̲ ̲a̲ ̲*n̲e̲w̲* ̲v̲a̲r̲i̲a̲b̲l̲e̲ ̲o̲f̲ ̲p̲,̲ ̲i̲d̲e̲n̲t̲i̲f̲i̲e̲r̲ ̲o̲r̲ ̲n̲a̲m̲e̲ ̲t̲a̲k̲e̲s̲ ̲t̲h̲e̲ ̲n̲e̲x̲t̲ ̲n̲u̲m̲b̲e̲r̲,̲ ̲a̲n̲d̲ ̲t̲h̲e̲ ̲v̲a̲r̲i̲a̲b̲l̲e̲s̲ ̲o̲f̲ ̲p̲ ̲a̲r̲e̲ ̲i̲n̲ ̲𝒱̲̲̂ₚ̲ ̲(̲D̲e̲f̲i̲n̲i̲t̲i̲o̲n̲ ̲(̲V̲a̲r̲i̲a̲b̲l̲e̲s̲ ̲o̲f̲ ̲a̲n̲ ̲A̲g̲e̲n̲t̲)̲)̲  

## 20. IGLP, madGLP Local States and Transitions, paragraph  (the join)

An agent is in one incarnation at a time. A global name carries the incarnation its anchor was in when it allocated the name, so the name's incarnation is fixed. A message carries the incarnation its sender is in when it sends it, and is addressed to the incarnation of its receiver that its sender knows (below). Agent q drops a message from p that carries an incarnation below E_q(p), a message of an earlier incarnation of p (Definition (madGLP Send Transaction)). When q applies a message from p, E_q(p) becomes the incarnation the message carries, which is thus never below the incarnation E_q(p) held before. Each link end at q records an incarnation of the agent at the other end of the link. An end whose other end is at the anchor records the incarnation in the name. An end at the anchor records the incarnation of the holder that the anchor's message exporting the name was addressed to, if it was addressed to one. Otherwise it records the incarnation carried by the first request, acknowledgement or value from the holder, and no incarnation until one arrives. A message on a link is addressed to the incarnation of its receiver that its sender's end of the link records. A gone is addressed to the incarnation carried by the message it replies to, o̲r̲,̲ ̲a̲f̲t̲e̲r̲ ̲a̲ ̲j̲o̲i̲n̲,̲ ̲t̲o̲ ̲t̲h̲e̲ ̲o̲n̲e̲ ̲i̲n̲ ̲t̲h̲e̲ ̲n̲a̲m̲e̲,̲ and a cold call from p to q is addressed to Eₚ(q). A message whose sender knows no incarnation of its receiver is addressed to no incarnation.  

## 21. IGLP, madGLP Local States and Transitions, Definition (madGLP Transition System)  (findings 18, 23; audit 4)

**Definition (madGLP Transition System).**  
The *madGLP transition system* over agents P ⊂ Π and a GLP program M̲ is the multiagent transition system madGLP = (C, c₀, T, ∼) ~~where~~ w̲h̲e̲r̲e̲:̲  
1̲.̲ C is the set of madGLP ~~configurations, c₀ is the initial configuration with empty resolvents except for the initial `agent` goal and index-0 serializer entry,~~ c̲o̲n̲f̲i̲g̲u̲r̲a̲t̲i̲o̲n̲s̲ ̲o̲v̲e̲r̲ ̲t̲h̲e̲ ̲c̲l̲a̲u̲s̲e̲s̲ ̲o̲f̲ ̲M̲ ̲a̲n̲d̲ ̲o̲f̲ ̲t̲h̲e̲ ̲s̲y̲s̲t̲e̲m̲ ̲p̲r̲e̲d̲i̲c̲a̲t̲e̲s̲.̲ ̲M̲ ̲h̲a̲s̲ ̲n̲o̲ ̲g̲o̲a̲l̲ ̲o̲f̲ ̲`p̲e̲r̲s̲o̲n̲`,̲ ̲`s̲e̲n̲d̲_̲t̲o̲_̲n̲e̲t̲` ̲o̲r̲ ̲`g̲l̲o̲b̲a̲l̲_̲s̲e̲n̲d̲`,̲ ̲a̲n̲d̲ ̲`p̲e̲r̲s̲o̲n̲` ̲h̲a̲s̲ ̲n̲o̲ ̲c̲l̲a̲u̲s̲e̲  
2̲.̲ ̲c̲₀̲ ̲=̲ ̲{̲s̲₀̲}̲^̲P̲,̲ ̲w̲h̲e̲r̲e̲ ̲t̲h̲e̲ ̲r̲e̲s̲o̲l̲v̲e̲n̲t̲ ̲o̲f̲ ̲s̲₀̲ ̲h̲a̲s̲ ̲t̲h̲e̲ ̲o̲n̲e̲ ̲g̲o̲a̲l̲ ̲`a̲g̲e̲n̲t̲(̲c̲h̲(̲_̲?̲,̲_̲)̲,̲c̲h̲(̲_̲?̲,̲_̲)̲)̲`,̲ ̲a̲c̲t̲i̲v̲e̲,̲ ̲a̲n̲d̲ ̲t̲h̲e̲ ̲o̲t̲h̲e̲r̲ ̲c̲o̲m̲p̲o̲n̲e̲n̲t̲s̲ ̲a̲r̲e̲ ̲e̲m̲p̲t̲y̲  
3̲.̲ T is the set of ~~Reduce, Send and Input transactions defined below, and~~ t̲h̲e̲ ̲R̲e̲d̲u̲c̲e̲,̲ ̲I̲n̲p̲u̲t̲ ̲a̲n̲d̲ ̲S̲e̲n̲d̲ ̲t̲r̲a̲n̲s̲a̲c̲t̲i̲o̲n̲s̲ ̲d̲e̲f̲i̲n̲e̲d̲ ̲b̲e̲l̲o̲w̲ ̲a̲n̲d̲ ̲o̲f̲ ̲t̲h̲e̲ ̲**S̲t̲a̲r̲t̲** ̲t̲r̲a̲n̲s̲a̲c̲t̲i̲o̲n̲s̲.̲ ̲T̲h̲e̲ ̲u̲n̲a̲r̲y̲ ̲S̲t̲a̲r̲t̲ ̲t̲r̲a̲n̲s̲a̲c̲t̲i̲o̲n̲ ̲f̲o̲r̲ ̲a̲g̲e̲n̲t̲ ̲p̲ ̲w̲h̲e̲r̲e̲ ̲s̲ₚ̲ ̲=̲ ̲s̲₀̲ ̲r̲e̲p̲l̲a̲c̲e̲s̲ ̲t̲h̲e̲ ̲g̲o̲a̲l̲ ̲o̲f̲ ̲s̲₀̲ ̲b̲y̲ ̲t̲h̲e̲ ̲a̲c̲t̲i̲v̲e̲ ̲g̲o̲a̲l̲s̲ ̲`a̲g̲e̲n̲t̲(̲c̲h̲(̲U̲?̲,̲V̲)̲,̲c̲h̲(̲N̲?̲,̲O̲)̲)̲`,̲ ̲`p̲e̲r̲s̲o̲n̲(̲V̲?̲,̲U̲)̲` ̲a̲n̲d̲ ̲`s̲e̲n̲d̲_̲t̲o̲_̲n̲e̲t̲(̲O̲?̲)̲`,̲ ̲w̲i̲t̲h̲ ̲`U̲`,̲ ̲`V̲`,̲ ̲`N̲` ̲a̲n̲d̲ ̲`O̲` ̲d̲i̲s̲t̲i̲n̲c̲t̲ ̲n̲e̲w̲ ̲w̲r̲i̲t̲e̲r̲s̲ ̲o̲f̲ ̲p̲.̲ ̲I̲t̲ ̲p̲u̲t̲s̲ ̲t̲h̲e̲ ̲s̲e̲r̲i̲a̲l̲i̲z̲e̲r̲ ̲e̲n̲t̲r̲y̲ ̲(̲N̲,̲ ̲∅̲)̲ ̲a̲t̲ ̲i̲n̲d̲e̲x̲ ̲0̲ ̲o̲f̲ ̲W̲ₚ̲,̲ ̲a̲n̲d̲ ̲t̲h̲e̲ ̲i̲n̲c̲a̲r̲n̲a̲t̲i̲o̲n̲ ̲o̲f̲ ̲p̲ ̲i̲n̲ ̲e̲ₚ̲  
4̲.̲ two transitions are ∼-equivalent when they ~~perform the same Reduce (same agent, goal by identity, clause)~~ a̲r̲e̲ ̲S̲t̲a̲r̲t̲s̲ ̲o̲f̲ ̲t̲h̲e̲ ̲s̲a̲m̲e̲ ̲a̲g̲e̲n̲t̲,̲ ̲R̲e̲d̲u̲c̲e̲s̲ ̲o̲f̲ ̲t̲h̲e̲ ̲s̲a̲m̲e̲ ̲a̲g̲e̲n̲t̲ ̲w̲h̲o̲s̲e̲ ̲g̲o̲a̲l̲ ̲a̲t̲ ̲t̲h̲e̲ ̲h̲e̲a̲d̲ ̲o̲f̲ ̲t̲h̲e̲ ̲q̲u̲e̲u̲e̲ ̲i̲s̲ ̲t̲h̲e̲ ̲s̲a̲m̲e̲ ̲(̲b̲y̲ ̲i̲d̲e̲n̲t̲i̲t̲y̲)̲,̲ or the same Send (same sender, receiver and message); an Input transition is in no ~~class.~~ c̲l̲a̲s̲s̲  

## 22. IGLP, madGLP Local States and Transitions, paragraph  (audit 4)

Entries in the global writers table Wₚ route incoming assignments to local writers: (X, q) at index i binds X to assignments arriving via _w(p,i) from q, and (X_q, p, i) binds X_q to assignments arriving via _r(p,i) from p. Index 0 holds the serializer entry (Nₚ, ~~∗),~~ D̲ₚ̲)̲,̲ which is updated (not removed) on each cold-call so that multiple senders can append to the network input stream.  

## 23. IGLP, madGLP Local States and Transitions, Definition (madGLP Reduce Transaction)  (finding 5; audit 4)

**Definition (madGLP Reduce Transaction).**  
The unary Reduce transaction for agent p where s̲ₚ̲ ̲≠̲ ̲s̲₀̲ ̲a̲n̲d̲ Aₚ = A · Aᵣ transitions sₚ → s'ₚ with exactly one of the following holding:  
1. **Reduce:** The GLP reduction of A with the first applicable clause ~~C~~ C̲,̲ ̲i̲t̲s̲ ̲v̲a̲r̲i̲a̲b̲l̲e̲s̲ ̲a̲n̲d̲ ̲t̲h̲o̲s̲e̲ ̲o̲f̲ ̲t̲h̲e̲ ̲u̲n̲i̲t̲ ̲c̲l̲a̲u̲s̲e̲s̲ ̲o̲f̲ ̲i̲t̲s̲ ̲d̲e̲f̲i̲n̲e̲d̲ ̲g̲u̲a̲r̲d̲s̲ ̲r̲e̲n̲a̲m̲e̲d̲ ̲t̲o̲ ̲n̲e̲w̲ ̲v̲a̲r̲i̲a̲b̲l̲e̲s̲ ̲o̲f̲ ̲p̲,̲ succeeds with (B, σ̂). Let R ~~= reactivate(Sₚ, σ̂?).~~ b̲e̲ ̲t̲h̲e̲ ̲s̲e̲q̲u̲e̲n̲c̲e̲ ̲o̲f̲ ̲t̲h̲e̲ ̲g̲o̲a̲l̲s̲ ̲o̲f̲ ̲r̲e̲a̲c̲t̲i̲v̲a̲t̲e̲(̲S̲ₚ̲,̲ ̲σ̲̲̂?̲)̲,̲ ̲a̲n̲d̲ ̲B̲'̲ ̲t̲h̲e̲ ̲g̲o̲a̲l̲s̲ ̲o̲f̲ ̲B̲ ̲t̲h̲a̲t̲ ̲a̲r̲e̲ ̲n̲o̲t̲ ̲o̲f̲ ̲b̲o̲d̲y̲ ̲k̲e̲r̲n̲e̲l̲s̲,̲ ̲w̲i̲t̲h̲ ̲n̲e̲w̲ ̲i̲d̲e̲n̲t̲i̲f̲i̲e̲r̲s̲.̲ Then:  
  A'ₚ = (Aᵣ · ~~B · R)σ̂σ̂?,~~ R̲ ̲·̲ ̲B̲'̲)̲μ̲,̲ S'ₚ = (Sₚ ∖ {(G, W) : G ∈ ~~R})σ̂?, F'ₚ = Fₚσ̂?~~ R̲}̲)̲μ̲,̲ ̲F̲'̲ₚ̲ ̲=̲ ̲F̲ₚ̲μ̲  
  w̲h̲e̲r̲e̲,̲ ̲h̲e̲r̲e̲ ̲a̲n̲d̲ ̲b̲e̲l̲o̲w̲,̲ ̲μ̲ ̲r̲e̲p̲l̲a̲c̲e̲s̲ ̲i̲n̲ ̲a̲ ̲g̲o̲a̲l̲ ̲e̲a̲c̲h̲ ̲v̲a̲r̲i̲a̲b̲l̲e̲ ̲t̲h̲a̲t̲ ̲σ̲̲̂ ̲∪̲ ̲σ̲̲̂?̲ ̲a̲s̲s̲i̲g̲n̲s̲ ̲b̲y̲ ̲i̲t̲s̲ ̲t̲e̲r̲m̲,̲ ̲u̲n̲t̲i̲l̲ ̲n̲o̲ ̲s̲u̲c̲h̲ ̲v̲a̲r̲i̲a̲b̲l̲e̲ ̲o̲c̲c̲u̲r̲s̲ ̲i̲n̲ ̲t̲h̲e̲ ̲g̲o̲a̲l̲ ̲(̲D̲e̲f̲i̲n̲i̲t̲i̲o̲n̲ ̲(̲d̲G̲L̲P̲ ̲T̲r̲a̲n̲s̲i̲t̲i̲o̲n̲ ̲S̲y̲s̲t̲e̲m̲)̲)̲.̲ ̲T̲h̲e̲ ̲t̲r̲a̲n̲s̲a̲c̲t̲i̲o̲n̲ ̲t̲h̲e̲n̲ ̲e̲x̲e̲c̲u̲t̲e̲s̲ ̲t̲h̲e̲ ̲b̲o̲d̲y̲ ̲k̲e̲r̲n̲e̲l̲s̲ ̲o̲f̲ ̲B̲μ̲ ̲i̲n̲ ̲t̲h̲e̲i̲r̲ ̲o̲r̲d̲e̲r̲.̲ ̲`'̲_̲s̲e̲n̲d̲'̲` ̲g̲l̲o̲b̲a̲l̲i̲z̲e̲s̲ ̲i̲t̲s̲ ̲t̲e̲r̲m̲ ̲a̲n̲d̲ ̲a̲d̲d̲s̲ ̲i̲t̲s̲ ̲m̲e̲s̲s̲a̲g̲e̲s̲ ̲t̲o̲ ̲M̲'̲ₚ̲ ̲(̲D̲e̲f̲i̲n̲i̲t̲i̲o̲n̲ ̲(̲g̲l̲o̲b̲a̲l̲_̲s̲e̲n̲d̲ ̲P̲r̲e̲d̲i̲c̲a̲t̲e̲)̲)̲;̲ ̲g̲l̲o̲b̲a̲l̲i̲z̲a̲t̲i̲o̲n̲ ̲c̲h̲a̲n̲g̲e̲s̲ ̲W̲'̲ₚ̲,̲ ̲U̲'̲ₚ̲ ̲a̲n̲d̲ ̲H̲'̲ₚ̲,̲ ̲p̲u̲t̲s̲ ̲t̲h̲e̲ ̲g̲o̲a̲l̲s̲ ̲t̲h̲a̲t̲ ̲i̲t̲ ̲s̲p̲a̲w̲n̲s̲ ̲a̲t̲ ̲t̲h̲e̲ ̲b̲a̲c̲k̲ ̲o̲f̲ ̲A̲'̲ₚ̲,̲ ̲a̲n̲d̲ ̲r̲e̲m̲o̲v̲e̲s̲ ̲f̲r̲o̲m̲ ̲t̲h̲e̲ ̲r̲e̲s̲o̲l̲v̲e̲n̲t̲ ̲t̲h̲e̲ ̲g̲o̲a̲l̲s̲ ̲t̲h̲a̲t̲ ̲i̲t̲ ̲r̲e̲m̲o̲v̲e̲s̲ ̲(̲D̲e̲f̲i̲n̲i̲t̲i̲o̲n̲ ̲(̲G̲l̲o̲b̲a̲l̲i̲z̲e̲)̲)̲.̲  
2. **Suspend:** No clause succeeds, but the GLP reduction of A with at least one clause suspends. Let W = ⋃_C W_C where W_C is the suspension set for clause C. Then:  
  A'ₚ = Aᵣ, S'ₚ = Sₚ ∪ {(A, W)}, F'ₚ = Fₚ  
3. **Fail:** No clause succeeds and no clause suspends. Then:  
  A'ₚ = Aᵣ, S'ₚ = Sₚ, F'ₚ = Fₚ ∪ {A}  

## 24. IGLP, madGLP Local States and Transitions, Definition (madGLP Input Transaction)  (findings 7, 8, 18; audit 4)

**Definition (madGLP Input Transaction).**  
The unary Input transaction for agent p assigns a writer X ~~the program handed to the person—the writer of~~ t̲h̲a̲t̲ ̲o̲c̲c̲u̲r̲s̲ ̲i̲n̲ ̲t̲h̲e̲ ̲g̲o̲a̲l̲ ̲`p̲e̲r̲s̲o̲n̲` ̲o̲f̲ ̲p̲,̲ the tail of the person's input ~~stream,~~ s̲t̲r̲e̲a̲m̲ or a writer in a message on the person's output ~~stream—a term T~~ s̲t̲r̲e̲a̲m̲,̲ ̲a̲ ̲t̲e̲r̲m̲ ̲T̲ ̲∉̲ ̲𝒱̲ ̲t̲h̲a̲t̲ ̲s̲a̲t̲i̲s̲f̲i̲e̲s̲ ̲S̲O̲,̲ whose variables are ~~fresh.~~ n̲e̲w̲ ̲v̲a̲r̲i̲a̲b̲l̲e̲s̲ ̲o̲f̲ ̲p̲,̲ ̲n̲o̲ ̲t̲w̲o̲ ̲o̲f̲ ̲t̲h̲e̲m̲ ̲a̲ ̲v̲a̲r̲i̲a̲b̲l̲e̲ ̲p̲a̲i̲r̲.̲ ̲I̲f̲ ̲X̲ ̲i̲s̲ ̲t̲h̲e̲ ̲t̲a̲i̲l̲ ̲o̲f̲ ̲t̲h̲e̲ ̲p̲e̲r̲s̲o̲n̲'̲s̲ ̲i̲n̲p̲u̲t̲ ̲s̲t̲r̲e̲a̲m̲,̲ ̲t̲h̲e̲n̲ ̲T̲ ̲i̲s̲ ̲a̲ ̲l̲i̲s̲t̲ ̲c̲e̲l̲l̲ ̲[̲M̲|̲Y̲?̲]̲.̲ ̲T̲h̲e̲ ̲t̲r̲a̲n̲s̲a̲c̲t̲i̲o̲n̲ ̲r̲e̲p̲l̲a̲c̲e̲s̲ ̲X̲ ̲i̲n̲ ̲t̲h̲e̲ ̲g̲o̲a̲l̲ ̲`p̲e̲r̲s̲o̲n̲` ̲b̲y̲ ̲t̲h̲e̲ ̲t̲e̲r̲m̲ ̲T̲ ̲w̲i̲t̲h̲ ̲e̲a̲c̲h̲ ̲o̲f̲ ̲i̲t̲s̲ ̲v̲a̲r̲i̲a̲b̲l̲e̲s̲ ̲r̲e̲p̲l̲a̲c̲e̲d̲ ̲b̲y̲ ̲i̲t̲s̲ ̲p̲a̲i̲r̲e̲d̲ ̲v̲a̲r̲i̲a̲b̲l̲e̲.̲ Let σ̂ = {X := T} and R ~~= reactivate(Sₚ, σ̂?). Then:~~ b̲e̲ ̲t̲h̲e̲ ̲s̲e̲q̲u̲e̲n̲c̲e̲ ̲o̲f̲ ̲t̲h̲e̲ ̲g̲o̲a̲l̲s̲ ̲o̲f̲ ̲r̲e̲a̲c̲t̲i̲v̲a̲t̲e̲(̲S̲ₚ̲,̲ ̲σ̲̲̂?̲)̲.̲ ̲T̲h̲e̲n̲,̲ ̲w̲i̲t̲h̲ ̲A̲ₚ̲,̲ ̲S̲ₚ̲ ̲a̲n̲d̲ ̲F̲ₚ̲ ̲a̲f̲t̲e̲r̲ ̲t̲h̲i̲s̲ ̲r̲e̲p̲l̲a̲c̲e̲m̲e̲n̲t̲:̲  
A'ₚ = (Aₚ · ~~R)σ̂σ̂?, S'ₚ = Sₚ~~ R̲)̲μ̲,̲ ̲S̲'̲ₚ̲ ̲=̲ ̲(̲S̲ₚ̲ ∖ {(G, W) : G ∈ ~~R}, F'ₚ = Fₚ~~ R̲}̲)̲μ̲,̲ ̲F̲'̲ₚ̲ ̲=̲ ̲F̲ₚ̲μ̲  

## 25. IGLP, madGLP Local States and Transitions, paragraph  (finding 18)

Input is the person's act at their own agent, and belongs to no class: the person is under no obligation to act, as a volition change is in [Lewis and Shapiro 2026]. What the person writes may name any agent. T̲h̲e̲ ̲g̲o̲a̲l̲ ̲`p̲e̲r̲s̲o̲n̲` ̲h̲a̲s̲ ̲n̲o̲ ̲c̲l̲a̲u̲s̲e̲,̲ ̲s̲o̲ ̲i̲t̲s̲ ̲R̲e̲d̲u̲c̲e̲ ̲m̲o̲v̲e̲s̲ ̲i̲t̲ ̲t̲o̲ ̲F̲ₚ̲,̲ ̲w̲h̲e̲r̲e̲ ̲I̲n̲p̲u̲t̲ ̲c̲h̲a̲n̲g̲e̲s̲ ̲i̲t̲.̲  

## 26. IGLP, madGLP Local States and Transitions, Definition (madGLP Send Transaction)  (the join; the link protocol; finding 7; audit 4)

**Definition (madGLP Send Transaction).**  
The binary Send transaction from agent p to agent q is enabled when (m, q) ∈ Mₚ is undelivered and not held (§(Held ~~Links)). It~~ L̲i̲n̲k̲s̲)̲)̲,̲ ̲s̲_̲q̲ ̲≠̲ ̲s̲₀̲,̲ ̲a̲n̲d̲ ̲m̲ ̲i̲s̲ ̲n̲o̲t̲ ̲*e̲a̲r̲l̲y̲*.̲ ̲A̲ ̲v̲a̲l̲u̲e̲ ̲f̲o̲r̲ ̲a̲ ̲r̲e̲a̲d̲e̲r̲ ̲n̲a̲m̲e̲ ̲i̲s̲ ̲e̲a̲r̲l̲y̲ ̲w̲h̲i̲l̲e̲ ̲q̲ ̲h̲a̲s̲ ̲h̲a̲d̲ ̲n̲o̲ ̲e̲n̲t̲r̲y̲ ̲f̲o̲r̲ ̲t̲h̲e̲ ̲n̲a̲m̲e̲.̲ ̲T̲h̲e̲ ̲n̲e̲t̲w̲o̲r̲k̲ ̲m̲a̲y̲ ̲b̲r̲i̲n̲g̲ ̲i̲t̲ ̲b̲e̲f̲o̲r̲e̲,̲ ̲a̲n̲d̲ ̲t̲h̲e̲ ̲r̲u̲n̲t̲i̲m̲e̲ ̲o̲f̲ ̲q̲ ̲t̲h̲e̲n̲ ̲h̲o̲l̲d̲s̲ ̲i̲t̲ ̲u̲n̲t̲i̲l̲ ̲t̲h̲e̲ ̲e̲n̲t̲r̲y̲ ̲i̲s̲ ̲c̲r̲e̲a̲t̲e̲d̲ ̲(̲E̲a̲r̲l̲y̲ ̲m̲e̲s̲s̲a̲g̲e̲s̲,̲ ̲§̲(̲N̲e̲t̲w̲o̲r̲k̲i̲n̲g̲ ̲S̲e̲a̲m̲)̲)̲.̲ ̲T̲h̲e̲ ̲t̲r̲a̲n̲s̲a̲c̲t̲i̲o̲n̲ removes (m, q) from Mₚ—a reader-name value instead remains in Mₚ, marked *pending*, until acknowledged (§(Requests and Acknowledgements))—and, unless q drops m (below), applies m at ~~q, with exactly~~ q̲.̲ ̲I̲f̲ ̲p̲ ̲=̲ ̲q̲ ̲t̲h̲e̲ ̲t̲r̲a̲n̲s̲a̲c̲t̲i̲o̲n̲ ̲i̲s̲ ̲u̲n̲a̲r̲y̲,̲ ̲a̲n̲d̲ ̲b̲o̲t̲h̲ ̲c̲h̲a̲n̲g̲e̲s̲ ̲a̲r̲e̲ ̲m̲a̲d̲e̲ ̲t̲o̲ ̲o̲n̲e̲ ̲s̲t̲a̲t̲e̲,̲ ̲t̲h̲a̲t̲ ̲o̲f̲ ̲t̲h̲e̲ ̲s̲e̲n̲d̲e̲r̲ ̲f̲i̲r̲s̲t̲.̲ ̲L̲o̲c̲a̲l̲i̲z̲a̲t̲i̲o̲n̲ ̲p̲u̲t̲s̲ ̲t̲h̲e̲ ̲g̲o̲a̲l̲s̲ ̲t̲h̲a̲t̲ ̲i̲t̲ ̲s̲p̲a̲w̲n̲s̲ ̲a̲t̲ ̲t̲h̲e̲ ̲b̲a̲c̲k̲ ̲o̲f̲ ̲A̲'̲_̲q̲,̲ ̲a̲n̲d̲ ̲c̲h̲a̲n̲g̲e̲s̲ ̲W̲'̲_̲q̲,̲ ̲U̲'̲_̲q̲ ̲a̲n̲d̲ ̲M̲'̲_̲q̲ ̲(̲D̲e̲f̲i̲n̲i̲t̲i̲o̲n̲ ̲(̲L̲o̲c̲a̲l̲i̲z̲e̲)̲)̲.̲ ̲A̲ ̲j̲o̲i̲n̲ ̲a̲l̲s̲o̲ ̲r̲e̲m̲o̲v̲e̲s̲ ̲a̲ ̲`g̲l̲o̲b̲a̲l̲_̲s̲e̲n̲d̲` ̲g̲o̲a̲l̲ ̲f̲r̲o̲m̲ ̲t̲h̲e̲ ̲g̲o̲a̲l̲s̲ ̲o̲f̲ ̲q̲.̲ ̲E̲x̲a̲c̲t̲l̲y̲ one of the following ~~holding:~~ h̲o̲l̲d̲s̲:̲  
1. **Serializer (m = (_w(q, 0) := [T↑ | _w(q,0)]) under serial i of p's incarnation e):** q holds the entry (N_q, D_q) at index 0 in W_q. If (p, e, i) ∈ D_q, m is a repeat: nothing changes at q. Otherwise let N'_q be a ~~fresh local writer,~~ n̲e̲w̲ ̲w̲r̲i̲t̲e̲r̲ ̲o̲f̲ ̲q̲,̲ σ̂ = {N_q := [T_q↓ | N'_q?]}, and R ~~=~~ t̲h̲e̲ ̲s̲e̲q̲u̲e̲n̲c̲e̲ ̲o̲f̲ ̲t̲h̲e̲ ̲g̲o̲a̲l̲s̲ ̲o̲f̲ reactivate(S_q, σ̂?). Then:  
  A'_q = (A_q · ~~R)σ̂σ̂?, S'_q = S_q~~ R̲)̲μ̲,̲ ̲S̲'̲_̲q̲ ̲=̲ ̲(̲S̲_̲q̲ ∖ {(G, W) : G ∈ ~~R}, F'_q = F_q~~ R̲}̲)̲μ̲,̲ ̲F̲'̲_̲q̲ ̲=̲ ̲F̲_̲q̲μ̲  
  The entry at index 0 in W'_q becomes (N'_q, D_q ∪ {(p, e, i)}).  
2. **Writer (m = (_w(q, i) := T↑), i > 0):** q holds the entry (X, o) at index i in W_q; p need not be o, the name having been forwarded (Definition (Globalize)), and when p ≠ o the assignment is held at q and applied on authorisation (§(Held Links)). Let σ̂ = {X := T_q↓} and R ~~=~~ b̲e̲ ̲t̲h̲e̲ ̲s̲e̲q̲u̲e̲n̲c̲e̲ ̲o̲f̲ ̲t̲h̲e̲ ̲g̲o̲a̲l̲s̲ ̲o̲f̲ reactivate(S_q, σ̂?). Then:  
  A'_q = (A_q · ~~R)σ̂σ̂?, S'_q = S_q~~ R̲)̲μ̲,̲ ̲S̲'̲_̲q̲ ̲=̲ ̲(̲S̲_̲q̲ ∖ {(G, W) : G ∈ ~~R}, F'_q = F_q~~ R̲}̲)̲μ̲,̲ ̲F̲'̲_̲q̲ ̲=̲ ̲F̲_̲q̲μ̲  
  The entry at index i is removed from W'_q.  
3. **Reader (m = (_r(o, i) := T↑)):** q is the agent that localized _r(o,i), holding the entry (X_q, o, i) in ~~W_q.~~ W̲_̲q̲;̲ ̲w̲h̲e̲n̲ ̲t̲h̲i̲s̲ ̲e̲n̲d̲ ̲o̲f̲ ̲t̲h̲e̲ ̲l̲i̲n̲k̲ ̲i̲s̲ ̲h̲e̲l̲d̲ ̲a̲t̲ ̲q̲,̲ ̲t̲h̲e̲ ̲a̲s̲s̲i̲g̲n̲m̲e̲n̲t̲ ̲i̲s̲ ̲h̲e̲l̲d̲ ̲t̲o̲o̲ ̲a̲n̲d̲ ̲a̲p̲p̲l̲i̲e̲d̲ ̲o̲n̲ ̲a̲u̲t̲h̲o̲r̲i̲s̲a̲t̲i̲o̲n̲ ̲(̲§̲(̲H̲e̲l̲d̲ ̲L̲i̲n̲k̲s̲)̲)̲.̲ Let σ̂ = {X_q := T_q↓} and R ~~=~~ b̲e̲ ̲t̲h̲e̲ ̲s̲e̲q̲u̲e̲n̲c̲e̲ ̲o̲f̲ ̲t̲h̲e̲ ̲g̲o̲a̲l̲s̲ ̲o̲f̲ reactivate(S_q, σ̂?). Then:  
  A'_q = (A_q · ~~R)σ̂σ̂?, S'_q = S_q~~ R̲)̲μ̲,̲ ̲S̲'̲_̲q̲ ̲=̲ ̲(̲S̲_̲q̲ ∖ {(G, W) : G ∈ ~~R}, F'_q = F_q~~ R̲}̲)̲μ̲,̲ ̲F̲'̲_̲q̲ ̲=̲ ̲F̲_̲q̲μ̲  
  The entry matching (o, i) is removed from W'_q, and (ack(_r(o,i)), p) is added to M'_q.  
4. **Request (m = req(_r(q, i))):** q is the anchor. ~~A request repeating a (link, requester) pair already recorded is dropped, the link held, authorised or closed.~~ I̲f̲ ̲p̲ ̲i̲s̲ ̲a̲ ̲r̲e̲c̲o̲r̲d̲e̲d̲ ̲h̲o̲l̲d̲e̲r̲ ̲o̲f̲ ̲t̲h̲e̲ ̲l̲i̲n̲k̲ ̲_̲r̲(̲q̲,̲i̲)̲,̲ ̲t̲h̲e̲ ̲c̲o̲p̲y̲ ̲a̲d̲d̲r̲e̲s̲s̲e̲d̲ ̲t̲o̲ ̲p̲ ̲o̲f̲ ̲a̲ ̲p̲e̲n̲d̲i̲n̲g̲ ̲v̲a̲l̲u̲e̲ ̲a̲d̲d̲r̲e̲s̲s̲e̲d̲ ̲b̲y̲ ̲_̲r̲(̲q̲,̲i̲)̲ ̲b̲e̲c̲o̲m̲e̲s̲ ̲u̲n̲d̲e̲l̲i̲v̲e̲r̲e̲d̲,̲ ̲i̲f̲ ̲t̲h̲e̲r̲e̲ ̲i̲s̲ ̲o̲n̲e̲.̲ ̲I̲f̲ ̲a̲ ̲r̲e̲q̲u̲e̲s̲t̲ ̲o̲f̲ ̲p̲ ̲f̲o̲r̲ ̲t̲h̲e̲ ̲l̲i̲n̲k̲ ̲i̲s̲ ̲h̲e̲l̲d̲ ̲a̲l̲r̲e̲a̲d̲y̲,̲ ̲m̲ ̲i̲s̲ ̲d̲r̲o̲p̲p̲e̲d̲.̲ Otherwise the request is held (§(Held Links)); on authorisation q records p among the holders of the ~~link _r(q,i),~~ l̲i̲n̲k̲,̲ and if a pending value addressed by _r(q,i) is in M_q, a copy addressed to p is added, undelivered (§(Requests and Acknowledgements)). A request for a closed link is dropped.  
5. **Acknowledgement (m = ack(_r(o, i))):** q is the sender of the acknowledged value; let V be the pending value addressed by _r(o,i) in M_q. q records p as the holder of every link whose reader name anchored at q occurs in V, re-addressing any pending value of such a link to ~~p;~~ p̲,̲ ̲u̲n̲d̲e̲l̲i̲v̲e̲r̲e̲d̲;̲ it then removes V from M_q. An acknowledgement for a closed link is dropped.  
6. **Gone (m = gone(G)):** q retires its end of the link G, where it has one (Definition (Retire)): the entry, or the record and the `global_send` goal, and the messages of the link in M_q. Nothing else changes at q.  
In every case E'_q(p) is the incarnation m carries, and q retires (Definition (Retire)) every link end whose other end is at p and whose recorded incarnation of p is below it. Agent q drops m, and nothing changes at q, in ~~two~~ t̲h̲r̲e̲e̲ cases. One is p ∈ B_q, q having retired p (Definition (Retire an Agent)). ~~The other~~ O̲n̲e̲ ̲i̲s̲ ̲t̲h̲a̲t̲ ̲m̲ ̲i̲s̲ ̲a̲ ̲v̲a̲l̲u̲e̲ ̲f̲o̲r̲ ̲a̲ ̲r̲e̲a̲d̲e̲r̲ ̲n̲a̲m̲e̲ ̲f̲o̲r̲ ̲w̲h̲i̲c̲h̲ ̲q̲ ̲h̲a̲d̲ ̲a̲n̲ ̲e̲n̲t̲r̲y̲ ̲b̲e̲f̲o̲r̲e̲ ̲a̲n̲d̲ ̲h̲a̲s̲ ̲n̲o̲n̲e̲ ̲n̲o̲w̲,̲ ̲h̲a̲v̲i̲n̲g̲ ̲a̲p̲p̲l̲i̲e̲d̲ ̲t̲h̲e̲ ̲v̲a̲l̲u̲e̲ ̲o̲r̲ ̲f̲o̲r̲w̲a̲r̲d̲e̲d̲ ̲t̲h̲e̲ ̲r̲e̲a̲d̲e̲r̲ ̲(̲§̲(̲R̲e̲q̲u̲e̲s̲t̲s̲ ̲a̲n̲d̲ ̲A̲c̲k̲n̲o̲w̲l̲e̲d̲g̲e̲m̲e̲n̲t̲s̲)̲)̲.̲ ̲T̲h̲e̲ ̲t̲h̲i̲r̲d̲ is that m carries an incarnation below E_q(p), m being a message of an earlier incarnation of p. Agent q applies no value, request or acknowledgement addressed to an earlier incarnation of q: it adds (gone(G), p) to M'_q for the name G of the message, and nothing else changes at q.  

## 27. IGLP, madGLP Local States and Transitions, Remark (Message Delivery)  (findings 17, 18; the link protocol)

**Remark (Message Delivery).**  
Send p to q is the delivery of m: a Send class that stays enabled is taken in a correct run, as every class is, so ~~every message is delivered. The binary~~ a̲ ̲m̲e̲s̲s̲a̲g̲e̲ ̲w̲h̲o̲s̲e̲ ̲S̲e̲n̲d̲ ̲s̲t̲a̲y̲s̲ ̲e̲n̲a̲b̲l̲e̲d̲ ̲i̲s̲ ̲d̲e̲l̲i̲v̲e̲r̲e̲d̲.̲ Send is to madGLP what Communicate and Cold-call are to maGLP; the index-0 serializer lets several senders append to one agent's network input stream. The network below may carry a message more than once, the layer retransmitting after a lost acknowledgement. A repeat is harmless everywhere but at the serializer: a value finds its entry removed, a request or acknowledgement for a closed link is dropped (§(Requests and Acknowledgements)), a request ~~repeating a recorded requester~~ o̲f̲ ̲a̲ ̲r̲e̲c̲o̲r̲d̲e̲d̲ ̲h̲o̲l̲d̲e̲r̲ ̲h̲a̲s̲ ̲t̲h̲e̲ ̲v̲a̲l̲u̲e̲ ̲s̲e̲n̲t̲ ̲t̲o̲ ̲i̲t̲ ̲a̲g̲a̲i̲n̲,̲ ̲w̲h̲i̲c̲h̲ ̲i̲t̲ ̲d̲r̲o̲p̲s̲ ̲i̲f̲ ̲i̲t̲ ̲h̲a̲s̲ ̲a̲p̲p̲l̲i̲e̲d̲ ̲i̲t̲,̲ ̲a̲n̲d̲ ̲a̲ ̲r̲e̲q̲u̲e̲s̲t̲ ̲a̲l̲r̲e̲a̲d̲y̲ ̲h̲e̲l̲d̲ or an assignment for a link already holding one is dropped (§(Held Links)); the serializer appends a cold call once, by its serial (Definition (Index-0 Serializer)).  

## 28. IGLP, Graceful Exit, Crash and Restart, paragraph  (audit 4)

A crash erases the local state. The agent ~~restarts in its initial local state,~~ s̲t̲a̲r̲t̲s̲ ̲a̲g̲a̲i̲n̲,̲ under the same key pair and in a new incarnation.  

## 29. IGLP, Graceful Exit, Crash and Restart, Definition (Restart after a Crash)  (audit 4)

**Definition (Restart after a Crash).**  
The local state of agent p at a restart after a crash is ~~its initial local state,~~ t̲h̲a̲t̲ ̲a̲f̲t̲e̲r̲ ̲a̲ ̲S̲t̲a̲r̲t̲ ̲p̲,̲ with eₚ one above the incarnation p crashed in.  

## 30. IGLP, madGLP Remarks, Remark (Transaction Degrees)  (finding 18)

**Remark (Transaction Degrees).**  
S̲t̲a̲r̲t̲,̲ Reduce and Input are unary: S̲t̲a̲r̲t̲ ̲p̲u̲t̲s̲ ̲t̲h̲e̲ ̲c̲h̲a̲n̲n̲e̲l̲s̲ ̲o̲f̲ ̲a̲n̲ ̲a̲g̲e̲n̲t̲ ̲i̲n̲ ̲i̲t̲s̲ ̲s̲t̲a̲t̲e̲,̲ Reduce operates on a single agent's resolvent, and Input writes the person's term at their agent. Send is ~~binary:~~ b̲i̲n̲a̲r̲y̲,̲ ̲a̲n̲d̲ ̲u̲n̲a̲r̲y̲ ̲w̲h̲e̲n̲ ̲a̲n̲ ̲a̲g̲e̲n̲t̲ ̲s̲e̲n̲d̲s̲ ̲t̲o̲ ̲i̲t̲s̲e̲l̲f̲:̲ it takes a message from the sender's outgoing messages and applies it at the receiver, as maGLP's Communicate and Cold-call move an assignment or a message between their two participants. A cold call is a Send to the receiver's index-0 serializer.  

## 31. IGLP, madGLP Remarks, Remark (Determinism)  (finding 18)

**Remark (Determinism).**  
madGLP is deterministic at the agent level: given a local ~~state, exactly~~ s̲t̲a̲t̲e̲ ̲a̲f̲t̲e̲r̲ ̲i̲t̲s̲ ̲S̲t̲a̲r̲t̲,̲ one Reduce transition is enabled i̲f̲ ̲t̲h̲e̲ ̲a̲c̲t̲i̲v̲e̲ ̲q̲u̲e̲u̲e̲ ̲i̲s̲ ̲n̲o̲t̲ ̲e̲m̲p̲t̲y̲,̲ ̲a̲n̲d̲ ̲n̲o̲n̲e̲ ̲o̲t̲h̲e̲r̲w̲i̲s̲e̲ (FIFO goal selection, first-clause matching). However, madGLP is nondeterministic at the system level due to communication asynchrony: the order in which messages arrive at an agent depends on network timing, and different arrival orders may lead to different computations.  

## 32. IGLP, madGLP Remarks, Remark (Correspondence to maGLP)  (GLP #22, F; audit 4)

**Remark (Correspondence to maGLP).**  
The maGLP transactions are implemented in madGLP as follows:  
- **Communicate:** The maGLP binary Communicate transaction, which atomically transfers an assignment from one agent's writer to another agent's reader, is implemented by the sequence: Reduce (assigns writer, triggering `global_send`) → Send p to q (applies the assignment at q).  
- **Cold-call:** The maGLP binary Cold-call transaction is implemented using the index-0 serializer: ~~the sender spawns global_send(T, _w(q,0), q), which fires when T is known, followed by~~ R̲e̲d̲u̲c̲e̲ ̲(̲o̲f̲ ̲t̲h̲e̲ ̲s̲e̲n̲d̲e̲r̲'̲s̲ ̲`s̲e̲n̲d̲_̲t̲o̲_̲n̲e̲t̲`,̲ ̲w̲h̲i̲c̲h̲ ̲a̲d̲d̲s̲ ̲t̲h̲e̲ ̲m̲e̲s̲s̲a̲g̲e̲ ̲t̲o̲ ̲M̲ₚ̲)̲ ̲→̲ Send p to q (the serializer appends t̲h̲e̲ ̲m̲e̲s̲s̲a̲g̲e̲ to q's network input stream).  
- **Input:** The maGLP Input transaction is implemented by madGLP's Input, which applies the assignment at once, as Reduce applies σ̂?.  
-̲ ̲**R̲e̲p̲o̲r̲t̲:̲** ̲T̲h̲e̲ ̲r̲e̲p̲o̲r̲t̲ ̲o̲f̲ ̲a̲ ̲h̲e̲l̲d̲ ̲l̲i̲n̲k̲ ̲i̲s̲ ̲a̲ ̲m̲e̲s̲s̲a̲g̲e̲ ̲o̲f̲ ̲t̲h̲e̲ ̲r̲u̲n̲t̲i̲m̲e̲ ̲t̲o̲ ̲t̲h̲e̲ ̲p̲r̲o̲g̲r̲a̲m̲.̲ ̲m̲a̲G̲L̲P̲ ̲h̲a̲s̲ ̲n̲o̲ ̲l̲i̲n̲k̲s̲,̲ ̲s̲o̲ ̲w̲e̲ ̲a̲d̲d̲ ̲t̲h̲i̲s̲ ̲m̲e̲s̲s̲a̲g̲e̲ ̲t̲o̲ ̲i̲t̲ ̲(̲D̲e̲f̲i̲n̲i̲t̲i̲o̲n̲ ̲(̲m̲a̲G̲L̲P̲ ̲w̲i̲t̲h̲ ̲R̲e̲p̲o̲r̲t̲s̲)̲)̲.̲  
The correctness of this implementation is proved below.  

## 33. IGLP, madGLP Remarks, Remark (Global Writers Table Lifecycle)  (the join)

**Remark (Global Writers Table Lifecycle).**  
An entry is added to the global writers table when a global link is established with the agent as the receiver: either when globalizing a writer (expecting an incoming assignment from the remote agent that received the writer) or when localizing a reader global name (expecting an incoming assignment from the globalizer). The entry is removed when the assignment arrives and the writer is assigned. The table tracks only those writers awaiting incoming assignments from remote agents. An imported-writer record has the mirror lifecycle: added when a writer global name is localized, removed when the value is sent, or when the writer is re-exported and its name forwarded. A̲ ̲j̲o̲i̲n̲ ̲(̲D̲e̲f̲i̲n̲i̲t̲i̲o̲n̲ ̲(̲L̲o̲c̲a̲l̲i̲z̲e̲)̲)̲ ̲r̲e̲m̲o̲v̲e̲s̲ ̲t̲h̲e̲ ̲e̲n̲t̲r̲y̲ ̲o̲r̲ ̲t̲h̲e̲ ̲r̲e̲c̲o̲r̲d̲ ̲a̲t̲ ̲t̲h̲e̲ ̲a̲g̲e̲n̲t̲ ̲t̲h̲a̲t̲ ̲j̲o̲i̲n̲s̲ ̲t̲h̲e̲ ̲t̲w̲o̲ ̲e̲n̲d̲s̲,̲ ̲a̲n̲d̲ ̲t̲h̲e̲n̲ ̲t̲h̲e̲ ̲e̲n̲t̲r̲y̲ ̲a̲t̲ ̲t̲h̲e̲ ̲a̲n̲c̲h̲o̲r̲.̲  

## 34. IGLP, Correctness Proofs, Lemma (Globalize-Localize Correspondence)  (the join)

**Lemma (Globalize-Localize Correspondence).**  
Let T be a term with variables at agent p, let Tₚ↑ be its globalization by p for remote agent q, and let T_q↓ be the localization by q. ~~Then:~~ I̲f̲ ̲q̲ ̲h̲a̲s̲ ̲n̲o̲ ̲e̲n̲d̲ ̲o̲f̲ ̲t̲h̲e̲ ̲p̲a̲i̲r̲s̲ ̲o̲f̲ ̲T̲ ̲b̲e̲f̲o̲r̲e̲,̲ ̲a̲n̲d̲ ̲T̲ ̲h̲a̲s̲ ̲o̲n̲e̲ ̲e̲n̲d̲ ̲o̲f̲ ̲e̲a̲c̲h̲,̲ ̲t̲h̲e̲n̲:̲  
1. For each writer Y in T: globalization creates entry (Y, q) at index i in p's global writers table; localization creates fresh pair (Y_q, Y_q?) at q and spawns global_send(Y_q?, _w(p,i), p). These form a global link implementing shared pair (Y, Y?).  
2. For each reader Y? in T: globalization spawns global_send(Y?, _r(p,i), q) at p; localization creates fresh pair (Z_q, Z_q?) at q with entry (Z_q, p, i). These form a global link implementing shared pair (Y, Y?).  
3. The structure of T is preserved: T_q↓ has the same functor/arity structure as T, with each variable replaced by its corresponding local variable at q.  
4. For each unbound imported reader Y? in T with entry (Y, o, k) at p: globalization by p emits the original name _r(o, k) and removes p's entry; localization at q creates a fresh pair with an entry recording (o, k) and sends req(_r(o,k)) to o. The link's anchor is unchanged and its holder is now q.  
5. For each imported writer Y in T with record (Y, o, k, s) at p: globalization by p emits the original name _w(o, k) and removes p's record and the `global_send` goal watching Y?; localization at q creates a fresh pair with the record (Y_q, o, k, p) and spawns global_send(Y_q?, _w(o,k), o). The link's anchor is unchanged and its sending end is now q.  

## 35. IGLP, Correctness Proofs, Lemma (Both Ends Exported)  (the join)

~~**Lemma (Both Ends Exported).**~~  
~~When agent p globalizes term T containing both X and X? for agent q, the resulting madGLP configuration correctly implements the maGLP semantics where both ends of the pair are available to q.~~  

**L̲e̲m̲m̲a̲ ̲(̲B̲o̲t̲h̲ ̲E̲n̲d̲s̲ ̲E̲x̲p̲o̲r̲t̲e̲d̲)̲.̲**  
L̲e̲t̲ ̲a̲g̲e̲n̲t̲ ̲p̲ ̲e̲x̲p̲o̲r̲t̲ ̲b̲o̲t̲h̲ ̲e̲n̲d̲s̲ ̲o̲f̲ ̲a̲ ̲p̲a̲i̲r̲ ̲(̲X̲,̲ ̲X̲?̲)̲ ̲o̲f̲ ̲i̲t̲s̲ ̲o̲w̲n̲,̲ ̲a̲n̲d̲ ̲l̲e̲t̲ ̲b̲o̲t̲h̲ ̲n̲a̲m̲e̲s̲ ̲c̲o̲m̲e̲ ̲t̲o̲ ̲o̲n̲e̲ ̲a̲g̲e̲n̲t̲ ̲q̲ ̲b̲e̲f̲o̲r̲e̲ ̲X̲ ̲i̲s̲ ̲a̲s̲s̲i̲g̲n̲e̲d̲.̲ ̲T̲h̲e̲n̲ ̲q̲ ̲h̲a̲s̲ ̲o̲n̲e̲ ̲l̲o̲c̲a̲l̲ ̲p̲a̲i̲r̲ ̲i̲n̲ ̲t̲h̲e̲ ̲p̲l̲a̲c̲e̲s̲ ̲o̲f̲ ̲t̲h̲e̲ ̲t̲w̲o̲ ̲n̲a̲m̲e̲s̲,̲ ̲a̲n̲d̲ ̲a̲f̲t̲e̲r̲ ̲t̲h̲e̲ ̲m̲e̲s̲s̲a̲g̲e̲s̲ ̲o̲f̲ ̲q̲ ̲n̲e̲i̲t̲h̲e̲r̲ ̲p̲ ̲n̲o̲r̲ ̲q̲ ̲h̲a̲s̲ ̲a̲n̲ ̲e̲n̲t̲r̲y̲,̲ ̲a̲ ̲r̲e̲c̲o̲r̲d̲ ̲o̲r̲ ̲a̲ ̲`g̲l̲o̲b̲a̲l̲_̲s̲e̲n̲d̲` ̲g̲o̲a̲l̲ ̲f̲o̲r̲ ̲t̲h̲e̲m̲.̲  

## 36. IGLP, Correctness Proofs, Proof of Both Ends Exported  (the join)

~~**Proof.**~~  
~~Globalization of T = […, X, …, X?, …] at p for q proceeds as follows:~~  
~~- For writer X: entry (X, q) at index 1, no spawn, term gets _w(p,1)~~  
~~- For reader X?: spawns global_send(X?, _r(p,2), q), no entry, term gets _r(p,2)~~  
~~Localization at q creates:~~  
~~- For _w(p,1): pair (Y_q, Y_q?), record (Y_q, p, 1, p), spawns global_send(Y_q?, _w(p,1), p), term gets Y_q (writer)~~  
~~- For _r(p,2): pair (Z_q, Z_q?), entry (Z_q, p, 2), term gets Z_q? (reader)~~  
~~The term at q is […, Y_q, …, Z_q?, …] with two independent pairs. Agent q does not know they are connected—that connection exists only through p's local pair (X, X?).~~  
~~When q assigns Y_q := T:~~  
~~1. Y_q? becomes known~~  
~~2. global_send(Y_q?, _w(p,1), p) fires, sends _w(p,1) := T↑ to p~~  
~~3. Send q to p finds entry (X, q) at index 1 at p and assigns X := T↓~~  
~~4. X? becomes known at p~~  
~~5. global_send(X?, _r(p,2), q) fires, sends _r(p,2) := T↑ to q~~  
~~6. Send p to q finds entry (Z_q, p, 2) at q and assigns Z_q := T↓~~  
~~7. Z_q? becomes known at q~~  
~~The assignment to Y_q flows through p's local pair to Z_q?. The same analysis applies when X and X? are sent to different agents.~~  

**P̲r̲o̲o̲f̲.̲**  
B̲y̲ ̲D̲e̲f̲i̲n̲i̲t̲i̲o̲n̲ ̲(̲G̲l̲o̲b̲a̲l̲i̲z̲e̲)̲ ̲t̲h̲e̲ ̲n̲a̲m̲e̲s̲ ̲a̲r̲e̲ ̲_̲w̲(̲p̲,̲i̲)̲ ̲a̲n̲d̲ ̲_̲r̲(̲p̲,̲i̲)̲,̲ ̲w̲i̲t̲h̲ ̲o̲n̲e̲ ̲i̲n̲d̲e̲x̲ ̲i̲,̲ ̲i̲n̲ ̲w̲h̲i̲c̲h̲e̲v̲e̲r̲ ̲o̲r̲d̲e̲r̲ ̲p̲ ̲e̲x̲p̲o̲r̲t̲s̲ ̲t̲h̲e̲ ̲t̲w̲o̲ ̲e̲n̲d̲s̲.̲ ̲p̲ ̲h̲a̲s̲ ̲a̲n̲ ̲e̲n̲t̲r̲y̲ ̲f̲o̲r̲ ̲X̲ ̲a̲t̲ ̲i̲n̲d̲e̲x̲ ̲i̲,̲ ̲a̲n̲d̲ ̲t̲h̲e̲ ̲g̲o̲a̲l̲ ̲`g̲l̲o̲b̲a̲l̲_̲s̲e̲n̲d̲` ̲o̲f̲ ̲X̲?̲ ̲f̲o̲r̲ ̲_̲r̲(̲p̲,̲i̲)̲.̲ ̲A̲ ̲f̲o̲r̲w̲a̲r̲d̲e̲d̲ ̲n̲a̲m̲e̲ ̲s̲t̲a̲y̲s̲ ̲a̲s̲ ̲i̲t̲ ̲i̲s̲.̲ ̲L̲e̲t̲ ̲q̲ ̲≠̲ ̲p̲.̲  
-̲ ̲*_̲w̲(̲p̲,̲i̲)̲ ̲c̲o̲m̲e̲s̲ ̲f̲i̲r̲s̲t̲.̲* ̲q̲ ̲c̲r̲e̲a̲t̲e̲s̲ ̲t̲h̲e̲ ̲p̲a̲i̲r̲ ̲(̲Y̲_̲q̲,̲ ̲Y̲_̲q̲?̲)̲,̲ ̲a̲ ̲r̲e̲c̲o̲r̲d̲,̲ ̲a̲n̲d̲ ̲t̲h̲e̲ ̲g̲o̲a̲l̲ ̲g̲l̲o̲b̲a̲l̲_̲s̲e̲n̲d̲(̲Y̲_̲q̲?̲,̲ ̲_̲w̲(̲p̲,̲i̲)̲,̲ ̲p̲)̲.̲ ̲X̲ ̲i̲s̲ ̲n̲o̲t̲ ̲a̲s̲s̲i̲g̲n̲e̲d̲,̲ ̲s̲o̲ ̲n̲e̲i̲t̲h̲e̲r̲ ̲i̲s̲ ̲Y̲_̲q̲,̲ ̲a̲n̲d̲ ̲t̲h̲e̲ ̲g̲o̲a̲l̲ ̲h̲a̲s̲ ̲t̲h̲e̲ ̲r̲e̲a̲d̲e̲r̲ ̲Y̲_̲q̲?̲ ̲w̲h̲e̲n̲ ̲_̲r̲(̲p̲,̲i̲)̲ ̲c̲o̲m̲e̲s̲.̲ ̲B̲y̲ ̲c̲a̲s̲e̲ ̲(̲i̲i̲)̲ ̲o̲f̲ ̲D̲e̲f̲i̲n̲i̲t̲i̲o̲n̲ ̲(̲L̲o̲c̲a̲l̲i̲z̲e̲)̲,̲ ̲q̲ ̲p̲u̲t̲s̲ ̲Y̲_̲q̲?̲ ̲i̲n̲ ̲t̲h̲e̲ ̲p̲l̲a̲c̲e̲ ̲o̲f̲ ̲_̲r̲(̲p̲,̲i̲)̲,̲ ̲a̲n̲d̲ ̲r̲e̲m̲o̲v̲e̲s̲ ̲t̲h̲e̲ ̲g̲o̲a̲l̲ ̲a̲n̲d̲ ̲t̲h̲e̲ ̲r̲e̲c̲o̲r̲d̲.̲  
-̲ ̲*_̲r̲(̲p̲,̲i̲)̲ ̲c̲o̲m̲e̲s̲ ̲f̲i̲r̲s̲t̲.̲* ̲q̲ ̲c̲r̲e̲a̲t̲e̲s̲ ̲t̲h̲e̲ ̲p̲a̲i̲r̲ ̲(̲Z̲_̲q̲,̲ ̲Z̲_̲q̲?̲)̲ ̲a̲n̲d̲ ̲t̲h̲e̲ ̲e̲n̲t̲r̲y̲ ̲(̲Z̲_̲q̲,̲ ̲p̲,̲ ̲i̲)̲.̲ ̲N̲o̲ ̲v̲a̲l̲u̲e̲ ̲c̲o̲m̲e̲s̲ ̲t̲o̲ ̲i̲t̲,̲ ̲s̲i̲n̲c̲e̲ ̲X̲ ̲i̲s̲ ̲n̲o̲t̲ ̲a̲s̲s̲i̲g̲n̲e̲d̲.̲ ̲B̲y̲ ̲c̲a̲s̲e̲ ̲(̲i̲)̲,̲ ̲q̲ ̲p̲u̲t̲s̲ ̲Z̲_̲q̲ ̲i̲n̲ ̲t̲h̲e̲ ̲p̲l̲a̲c̲e̲ ̲o̲f̲ ̲_̲w̲(̲p̲,̲i̲)̲,̲ ̲a̲n̲d̲ ̲r̲e̲m̲o̲v̲e̲s̲ ̲t̲h̲e̲ ̲e̲n̲t̲r̲y̲.̲  
A̲t̲ ̲t̲h̲e̲ ̲t̲w̲o̲ ̲m̲e̲s̲s̲a̲g̲e̲s̲ ̲g̲o̲n̲e̲ ̲o̲f̲ ̲q̲,̲ ̲p̲ ̲r̲e̲m̲o̲v̲e̲s̲ ̲i̲t̲s̲ ̲e̲n̲t̲r̲y̲ ̲a̲n̲d̲ ̲i̲t̲s̲ ̲g̲o̲a̲l̲.̲ ̲I̲f̲ ̲q̲ ̲=̲ ̲p̲,̲ ̲t̲h̲e̲ ̲f̲i̲r̲s̲t̲ ̲n̲a̲m̲e̲ ̲t̲o̲ ̲c̲o̲m̲e̲ ̲t̲o̲ ̲p̲ ̲i̲s̲ ̲r̲e̲p̲l̲a̲c̲e̲d̲ ̲b̲y̲ ̲X̲ ̲o̲r̲ ̲b̲y̲ ̲X̲?̲,̲ ̲b̲y̲ ̲i̲t̲s̲ ̲e̲n̲t̲r̲y̲ ̲o̲r̲ ̲i̲t̲s̲ ̲g̲o̲a̲l̲,̲ ̲a̲n̲d̲ ̲s̲o̲ ̲i̲s̲ ̲t̲h̲e̲ ̲s̲e̲c̲o̲n̲d̲,̲ ̲a̲n̲d̲ ̲n̲o̲t̲h̲i̲n̲g̲ ̲i̲s̲ ̲l̲e̲f̲t̲.̲  
I̲f̲ ̲X̲ ̲g̲o̲e̲s̲ ̲t̲o̲ ̲o̲n̲e̲ ̲a̲g̲e̲n̲t̲ ̲a̲n̲d̲ ̲X̲?̲ ̲t̲o̲ ̲a̲n̲o̲t̲h̲e̲r̲,̲ ̲t̲h̲e̲ ̲v̲a̲l̲u̲e̲ ̲o̲f̲ ̲X̲ ̲g̲o̲e̲s̲ ̲t̲h̲r̲o̲u̲g̲h̲ ̲t̲h̲e̲ ̲p̲a̲i̲r̲ ̲o̲f̲ ̲p̲.̲ ̲I̲t̲ ̲c̲o̲m̲e̲s̲ ̲t̲o̲ ̲t̲h̲e̲ ̲e̲n̲t̲r̲y̲ ̲o̲f̲ ̲p̲,̲ ̲s̲o̲ ̲X̲?̲ ̲b̲e̲c̲o̲m̲e̲s̲ ̲k̲n̲o̲w̲n̲ ̲a̲t̲ ̲p̲.̲ ̲T̲h̲e̲n̲ ̲t̲h̲e̲ ̲g̲o̲a̲l̲ ̲`g̲l̲o̲b̲a̲l̲_̲s̲e̲n̲d̲` ̲o̲f̲ ̲p̲ ̲s̲e̲n̲d̲s̲ ̲t̲h̲e̲ ̲v̲a̲l̲u̲e̲ ̲o̲n̲.̲  

## 37. IGLP, Correctness Proofs, Definition (Reconstructed Resolvent), deleted  (findings 15, 21; audit 4)

~~**Definition (Reconstructed Resolvent).**~~  
~~Given a madGLP local state (Rₚ, Wₚ, Uₚ, Mₚ) where Rₚ = (Aₚ, Sₚ, Fₚ), the *reconstructed resolvent* at agent p is:~~  
~~Gₚ = Aₚ ∪ {A : (A, W) ∈ Sₚ} ∪ Fₚ~~  

## 38. IGLP, Correctness Proofs, Definition (Reconstructed Readers Substitution), deleted  (findings 15, 21; audit 4)

~~**Definition (Reconstructed Readers Substitution).**~~  
~~Given a madGLP configuration c', the *reconstructed readers substitution* σₚ for agent p is derived from undelivered values: for each value produced at p whose link is still open—undelivered, or pending with its addressed entry not yet consumed—include the corresponding reader assignment in σₚ according to the variable correspondence.~~  

## 39. IGLP, Correctness Proofs, paragraph, new  (findings 15, 21; audit 4)

T̲h̲e̲ ̲p̲r̲o̲g̲r̲a̲m̲ ̲c̲a̲n̲ ̲r̲e̲a̲d̲ ̲t̲h̲e̲ ̲r̲e̲p̲o̲r̲t̲ ̲o̲f̲ ̲a̲ ̲h̲e̲l̲d̲ ̲l̲i̲n̲k̲ ̲i̲n̲ ̲i̲t̲s̲ ̲n̲e̲t̲w̲o̲r̲k̲ ̲i̲n̲p̲u̲t̲ ̲s̲t̲r̲e̲a̲m̲ ̲(̲§̲(̲H̲e̲l̲d̲ ̲L̲i̲n̲k̲s̲)̲)̲.̲ ̲S̲o̲ ̲t̲h̲e̲ ̲s̲p̲e̲c̲i̲f̲i̲c̲a̲t̲i̲o̲n̲ ̲t̲h̲a̲t̲ ̲m̲a̲d̲G̲L̲P̲ ̲i̲m̲p̲l̲e̲m̲e̲n̲t̲s̲ ̲h̲a̲s̲ ̲r̲e̲p̲o̲r̲t̲s̲.̲  

## 40. IGLP, Correctness Proofs, Definition (maGLP with Reports), new  (findings 15, 21; audit 4)

**D̲e̲f̲i̲n̲i̲t̲i̲o̲n̲ ̲(̲m̲a̲G̲L̲P̲ ̲w̲i̲t̲h̲ ̲R̲e̲p̲o̲r̲t̲s̲)̲.̲**  
*m̲a̲G̲L̲P̲ ̲w̲i̲t̲h̲ ̲r̲e̲p̲o̲r̲t̲s̲* ̲i̲s̲ ̲t̲h̲e̲ ̲m̲a̲G̲L̲P̲ ̲t̲r̲a̲n̲s̲i̲t̲i̲o̲n̲ ̲s̲y̲s̲t̲e̲m̲ ̲(̲D̲e̲f̲i̲n̲i̲t̲i̲o̲n̲ ̲(̲M̲u̲l̲t̲i̲a̲g̲e̲n̲t̲ ̲G̲L̲P̲)̲)̲ ̲w̲i̲t̲h̲ ̲o̲n̲e̲ ̲m̲o̲r̲e̲ ̲t̲r̲a̲n̲s̲a̲c̲t̲i̲o̲n̲,̲ ̲i̲n̲ ̲n̲o̲ ̲c̲l̲a̲s̲s̲:̲  
**R̲e̲p̲o̲r̲t̲ ̲p̲:̲** ̲A̲ ̲u̲n̲a̲r̲y̲ ̲t̲r̲a̲n̲s̲a̲c̲t̲i̲o̲n̲ ̲w̲i̲t̲h̲ ̲p̲a̲r̲t̲i̲c̲i̲p̲a̲n̲t̲ ̲p̲ ̲w̲h̲e̲r̲e̲ ̲`n̲e̲t̲w̲o̲r̲k̲`(̲S̲,̲N̲)̲ ̲∈̲ ̲G̲ₚ̲,̲ ̲a̲n̲d̲ ̲c̲'̲ₚ̲ ̲i̲s̲ ̲c̲ₚ̲ ̲w̲i̲t̲h̲ ̲N̲ ̲r̲e̲p̲l̲a̲c̲e̲d̲ ̲i̲n̲ ̲t̲h̲i̲s̲ ̲g̲o̲a̲l̲ ̲b̲y̲ ̲a̲ ̲f̲r̲e̲s̲h̲ ̲w̲r̲i̲t̲e̲r̲ ̲N̲'̲ ̲o̲f̲ ̲𝒱̲ₚ̲,̲ ̲a̲n̲d̲ ̲w̲i̲t̲h̲ ̲{̲N̲?̲ ̲:̲=̲ ̲[̲p̲e̲n̲d̲i̲n̲g̲_̲l̲i̲n̲k̲(̲L̲,̲Q̲)̲|̲N̲'̲?̲]̲}̲ ̲a̲d̲d̲e̲d̲ ̲t̲o̲ ̲σ̲ₚ̲,̲ ̲f̲o̲r̲ ̲a̲ ̲g̲l̲o̲b̲a̲l̲ ̲n̲a̲m̲e̲ ̲L̲ ̲i̲n̲ ̲i̲t̲s̲ ̲g̲r̲o̲u̲n̲d̲ ̲p̲r̲e̲s̲e̲n̲t̲a̲t̲i̲o̲n̲ ̲a̲n̲d̲ ̲a̲n̲ ̲a̲g̲e̲n̲t̲ ̲Q̲.̲  

## 41. IGLP, Correctness Proofs, paragraph, new  (findings 15, 21; audit 4)

A̲ ̲r̲u̲n̲ ̲w̲i̲t̲h̲ ̲n̲o̲ ̲R̲e̲p̲o̲r̲t̲ ̲i̲s̲ ̲a̲ ̲r̲u̲n̲ ̲o̲f̲ ̲m̲a̲G̲L̲P̲.̲ ̲T̲h̲e̲ ̲t̲e̲r̲m̲ ̲o̲f̲ ̲a̲ ̲R̲e̲p̲o̲r̲t̲ ̲h̲a̲s̲ ̲o̲n̲e̲ ̲v̲a̲r̲i̲a̲b̲l̲e̲,̲ ̲w̲h̲i̲c̲h̲ ̲i̲s̲ ̲f̲r̲e̲s̲h̲,̲ ̲s̲o̲ ̲P̲r̲o̲p̲o̲s̲i̲t̲i̲o̲n̲ ̲(̲m̲a̲G̲L̲P̲ ̲S̲O̲ ̲P̲r̲e̲s̲e̲r̲v̲a̲t̲i̲o̲n̲)̲ ̲h̲o̲l̲d̲s̲ ̲o̲f̲ ̲m̲a̲G̲L̲P̲ ̲w̲i̲t̲h̲ ̲r̲e̲p̲o̲r̲t̲s̲,̲ ̲b̲y̲ ̲t̲h̲e̲ ̲s̲a̲m̲e̲ ̲p̲r̲o̲o̲f̲.̲  

## 42. IGLP, Correctness Proofs, Definition (maGLP Pair, Image, Acyclic), new  (findings 15, 21; audit 4)

**D̲e̲f̲i̲n̲i̲t̲i̲o̲n̲ ̲(̲m̲a̲G̲L̲P̲ ̲P̲a̲i̲r̲,̲ ̲I̲m̲a̲g̲e̲,̲ ̲A̲c̲y̲c̲l̲i̲c̲)̲.̲**  
L̲e̲t̲ ̲r̲'̲ ̲b̲e̲ ̲a̲ ̲m̲a̲d̲G̲L̲P̲ ̲r̲u̲n̲.̲ ̲E̲v̲e̲r̲y̲ ̲v̲a̲r̲i̲a̲b̲l̲e̲ ̲p̲a̲i̲r̲ ̲o̲f̲ ̲r̲'̲ ̲h̲a̲s̲ ̲a̲ ̲*m̲a̲G̲L̲P̲ ̲p̲a̲i̲r̲*.̲ ̲T̲h̲e̲ ̲p̲a̲i̲r̲ ̲t̲h̲a̲t̲ ̲L̲o̲c̲a̲l̲i̲z̲e̲ ̲c̲r̲e̲a̲t̲e̲s̲ ̲f̲o̲r̲ ̲a̲ ̲g̲l̲o̲b̲a̲l̲ ̲n̲a̲m̲e̲ ̲h̲a̲s̲ ̲t̲h̲e̲ ̲m̲a̲G̲L̲P̲ ̲p̲a̲i̲r̲ ̲o̲f̲ ̲t̲h̲e̲ ̲v̲a̲r̲i̲a̲b̲l̲e̲ ̲t̲h̲a̲t̲ ̲t̲h̲e̲ ̲n̲a̲m̲e̲ ̲r̲e̲p̲l̲a̲c̲e̲d̲ ̲w̲h̲e̲n̲ ̲i̲t̲ ̲w̲a̲s̲ ̲a̲l̲l̲o̲c̲a̲t̲e̲d̲.̲ ̲E̲v̲e̲r̲y̲ ̲o̲t̲h̲e̲r̲ ̲p̲a̲i̲r̲ ̲i̲s̲ ̲i̲t̲s̲ ̲o̲w̲n̲ ̲m̲a̲G̲L̲P̲ ̲p̲a̲i̲r̲.̲  
T̲h̲e̲ ̲*i̲m̲a̲g̲e̲* ̲o̲f̲ ̲a̲ ̲w̲r̲i̲t̲e̲r̲ ̲i̲s̲ ̲t̲h̲e̲ ̲w̲r̲i̲t̲e̲r̲ ̲o̲f̲ ̲i̲t̲s̲ ̲m̲a̲G̲L̲P̲ ̲p̲a̲i̲r̲,̲ ̲a̲n̲d̲ ̲t̲h̲e̲ ̲i̲m̲a̲g̲e̲ ̲o̲f̲ ̲a̲ ̲r̲e̲a̲d̲e̲r̲ ̲i̲s̲ ̲t̲h̲e̲ ̲r̲e̲a̲d̲e̲r̲ ̲o̲f̲ ̲i̲t̲s̲ ̲m̲a̲G̲L̲P̲ ̲p̲a̲i̲r̲.̲ ̲T̲h̲e̲ ̲i̲m̲a̲g̲e̲ ̲o̲f̲ ̲a̲ ̲g̲l̲o̲b̲a̲l̲ ̲n̲a̲m̲e̲ ̲i̲s̲ ̲t̲h̲e̲ ̲i̲m̲a̲g̲e̲ ̲o̲f̲ ̲t̲h̲e̲ ̲v̲a̲r̲i̲a̲b̲l̲e̲ ̲t̲h̲a̲t̲ ̲i̲t̲ ̲r̲e̲p̲l̲a̲c̲e̲d̲ ̲w̲h̲e̲n̲ ̲i̲t̲ ̲w̲a̲s̲ ̲a̲l̲l̲o̲c̲a̲t̲e̲d̲.̲ ̲T̲h̲e̲ ̲i̲m̲a̲g̲e̲ ̲o̲f̲ ̲a̲ ̲t̲e̲r̲m̲ ̲o̲r̲ ̲a̲ ̲g̲o̲a̲l̲ ̲h̲a̲s̲ ̲t̲h̲e̲ ̲i̲m̲a̲g̲e̲ ̲o̲f̲ ̲e̲a̲c̲h̲ ̲v̲a̲r̲i̲a̲b̲l̲e̲ ̲a̲n̲d̲ ̲g̲l̲o̲b̲a̲l̲ ̲n̲a̲m̲e̲ ̲i̲n̲ ̲i̲t̲s̲ ̲p̲l̲a̲c̲e̲.̲  
T̲h̲e̲ ̲*a̲s̲s̲i̲g̲n̲m̲e̲n̲t̲s̲* ̲o̲f̲ ̲r̲'̲ ̲a̲r̲e̲ ̲t̲h̲e̲ ̲a̲s̲s̲i̲g̲n̲m̲e̲n̲t̲s̲ ̲{̲X̲?̲ ̲:̲=̲ ̲T̲}̲ ̲t̲h̲a̲t̲ ̲t̲h̲e̲ ̲t̲r̲a̲n̲s̲a̲c̲t̲i̲o̲n̲s̲ ̲o̲f̲ ̲r̲'̲ ̲m̲a̲k̲e̲ ̲i̲n̲ ̲t̲h̲r̲e̲e̲ ̲c̲a̲s̲e̲s̲:̲ ̲a̲ ̲R̲e̲d̲u̲c̲e̲ ̲a̲s̲s̲i̲g̲n̲s̲ ̲a̲ ̲w̲r̲i̲t̲e̲r̲ ̲o̲f̲ ̲t̲h̲e̲ ̲g̲o̲a̲l̲ ̲t̲h̲a̲t̲ ̲i̲t̲ ̲r̲e̲d̲u̲c̲e̲s̲;̲ ̲a̲n̲ ̲I̲n̲p̲u̲t̲ ̲a̲s̲s̲i̲g̲n̲s̲ ̲a̲ ̲w̲r̲i̲t̲e̲r̲ ̲o̲f̲ ̲t̲h̲e̲ ̲p̲e̲r̲s̲o̲n̲;̲ ̲a̲ ̲c̲o̲l̲d̲ ̲c̲a̲l̲l̲ ̲o̲r̲ ̲a̲ ̲r̲e̲p̲o̲r̲t̲ ̲a̲s̲s̲i̲g̲n̲s̲ ̲t̲h̲e̲ ̲w̲r̲i̲t̲e̲r̲ ̲o̲f̲ ̲t̲h̲e̲ ̲e̲n̲t̲r̲y̲ ̲a̲t̲ ̲i̲n̲d̲e̲x̲ ̲0̲.̲ ̲X̲ ̲i̲s̲ ̲t̲h̲e̲ ̲w̲r̲i̲t̲e̲r̲ ̲o̲f̲ ̲t̲h̲e̲ ̲m̲a̲G̲L̲P̲ ̲p̲a̲i̲r̲ ̲o̲f̲ ̲t̲h̲e̲ ̲a̲s̲s̲i̲g̲n̲e̲d̲ ̲w̲r̲i̲t̲e̲r̲.̲ ̲T̲ ̲i̲s̲ ̲t̲h̲e̲ ̲i̲m̲a̲g̲e̲ ̲o̲f̲ ̲i̲t̲s̲ ̲v̲a̲l̲u̲e̲ ̲a̲f̲t̲e̲r̲ ̲μ̲,̲ ̲w̲h̲e̲r̲e̲ ̲a̲ ̲c̲o̲l̲d̲ ̲c̲a̲l̲l̲ ̲i̲n̲ ̲t̲h̲e̲ ̲v̲a̲l̲u̲e̲ ̲i̲s̲ ̲t̲a̲k̲e̲n̲ ̲a̲s̲ ̲i̲t̲ ̲w̲a̲s̲ ̲s̲e̲n̲t̲,̲ ̲w̲i̲t̲h̲ ̲i̲t̲s̲ ̲g̲l̲o̲b̲a̲l̲ ̲n̲a̲m̲e̲s̲.̲  
A̲ ̲m̲a̲d̲G̲L̲P̲ ̲r̲u̲n̲ ̲i̲s̲ ̲*a̲c̲y̲c̲l̲i̲c̲* ̲i̲f̲ ̲i̲t̲s̲ ̲a̲s̲s̲i̲g̲n̲m̲e̲n̲t̲s̲ ̲a̲r̲e̲,̲ ̲a̲n̲d̲ ̲s̲o̲ ̲i̲s̲ ̲t̲h̲e̲ ̲i̲m̲a̲g̲e̲ ̲o̲f̲ ̲t̲h̲e̲ ̲w̲r̲i̲t̲e̲r̲ ̲m̲g̲u̲ ̲o̲f̲ ̲e̲a̲c̲h̲ ̲o̲f̲ ̲i̲t̲s̲ ̲R̲e̲d̲u̲c̲e̲ ̲t̲r̲a̲n̲s̲a̲c̲t̲i̲o̲n̲s̲.̲  
S̲o̲ ̲t̲h̲e̲ ̲t̲w̲o̲ ̲l̲o̲c̲a̲l̲ ̲p̲a̲i̲r̲s̲ ̲o̲f̲ ̲a̲ ̲g̲l̲o̲b̲a̲l̲ ̲l̲i̲n̲k̲ ̲(̲D̲e̲f̲i̲n̲i̲t̲i̲o̲n̲ ̲(̲G̲l̲o̲b̲a̲l̲ ̲L̲i̲n̲k̲)̲)̲ ̲h̲a̲v̲e̲ ̲o̲n̲e̲ ̲m̲a̲G̲L̲P̲ ̲p̲a̲i̲r̲.̲ ̲I̲t̲ ̲i̲s̲ ̲a̲ ̲p̲a̲i̲r̲ ̲o̲f̲ ̲t̲h̲e̲ ̲a̲n̲c̲h̲o̲r̲'̲s̲ ̲(̲D̲e̲f̲i̲n̲i̲t̲i̲o̲n̲ ̲(̲V̲a̲r̲i̲a̲b̲l̲e̲s̲ ̲o̲f̲ ̲a̲n̲ ̲A̲g̲e̲n̲t̲)̲)̲,̲ ̲o̲r̲,̲ ̲w̲h̲e̲n̲ ̲t̲h̲e̲ ̲a̲n̲c̲h̲o̲r̲ ̲r̲e̲l̲a̲y̲s̲ ̲b̲e̲t̲w̲e̲e̲n̲ ̲t̲w̲o̲ ̲l̲i̲n̲k̲s̲,̲ ̲o̲f̲ ̲t̲h̲e̲ ̲a̲g̲e̲n̲t̲ ̲t̲h̲a̲t̲ ̲m̲a̲d̲e̲ ̲i̲t̲.̲  

## 43. IGLP, Correctness Proofs, Definition (Implementation Mapping π)  (findings 15, 21; audit 4)

~~**Definition (Implementation Mapping π).**~~  
~~The implementation mapping π from madGLP configurations to maGLP configurations is defined as follows. For each agent p:~~  
~~πₚ(Rₚ, Wₚ, Uₚ, Mₚ) = (Gₚ, σₚ)~~  
~~where Gₚ is the reconstructed resolvent (Definition (Reconstructed Resolvent)) with `global_send` goals removed and each local variable replaced by its corresponding maGLP variable according to the variable correspondence (Definition (Global Link))—the two local pairs of a global link map to one maGLP variable, a variable of the link's anchor (Definition (Variables of an Agent)), as its global name is keyed by that agent—and σₚ is the reconstructed readers substitution (Definition (Reconstructed Readers Substitution)).~~  
~~The global mapping π: C' → C applies this construction to each agent's local state.~~  

**D̲e̲f̲i̲n̲i̲t̲i̲o̲n̲ ̲(̲I̲m̲p̲l̲e̲m̲e̲n̲t̲a̲t̲i̲o̲n̲ ̲M̲a̲p̲p̲i̲n̲g̲ ̲π̲)̲.̲**  
L̲e̲t̲ ̲r̲'̲ᵢ̲ ̲b̲e̲ ̲a̲ ̲f̲i̲n̲i̲t̲e̲ ̲p̲r̲e̲f̲i̲x̲ ̲o̲f̲ ̲a̲ ̲m̲a̲d̲G̲L̲P̲ ̲r̲u̲n̲ ̲r̲'̲ ̲t̲h̲a̲t̲ ̲i̲s̲ ̲a̲c̲y̲c̲l̲i̲c̲.̲ ̲T̲h̲e̲ ̲*g̲o̲a̲l̲s̲ ̲o̲f̲ ̲p̲ ̲i̲n̲ ̲r̲'̲ᵢ̲* ̲a̲r̲e̲ ̲t̲h̲e̲ ̲a̲c̲t̲i̲v̲e̲,̲ ̲t̲h̲e̲ ̲s̲u̲s̲p̲e̲n̲d̲e̲d̲ ̲a̲n̲d̲ ̲t̲h̲e̲ ̲f̲a̲i̲l̲e̲d̲ ̲g̲o̲a̲l̲s̲ ̲o̲f̲ ̲p̲ ̲i̲n̲ ̲t̲h̲e̲ ̲l̲a̲s̲t̲ ̲c̲o̲n̲f̲i̲g̲u̲r̲a̲t̲i̲o̲n̲ ̲o̲f̲ ̲r̲'̲ᵢ̲,̲ ̲w̲i̲t̲h̲o̲u̲t̲ ̲t̲h̲e̲ ̲`g̲l̲o̲b̲a̲l̲_̲s̲e̲n̲d̲` ̲g̲o̲a̲l̲s̲,̲ ̲a̲n̲d̲ ̲w̲i̲t̲h̲ ̲`n̲e̲t̲w̲o̲r̲k̲`(̲S̲,̲ ̲N̲ₚ̲)̲ ̲i̲n̲ ̲p̲l̲a̲c̲e̲ ̲o̲f̲ ̲t̲h̲e̲ ̲g̲o̲a̲l̲ ̲`s̲e̲n̲d̲_̲t̲o̲_̲n̲e̲t̲`.̲ ̲N̲ₚ̲ ̲i̲s̲ ̲t̲h̲e̲ ̲w̲r̲i̲t̲e̲r̲ ̲o̲f̲ ̲t̲h̲e̲ ̲e̲n̲t̲r̲y̲ ̲a̲t̲ ̲i̲n̲d̲e̲x̲ ̲0̲.̲ ̲S̲ ̲i̲s̲ ̲t̲h̲e̲ ̲l̲i̲s̲t̲ ̲o̲f̲ ̲t̲h̲e̲ ̲c̲o̲l̲d̲ ̲c̲a̲l̲l̲s̲ ̲i̲n̲ ̲M̲ₚ̲,̲ ̲e̲a̲c̲h̲ ̲t̲h̲e̲ ̲t̲e̲r̲m̲ ̲`m̲s̲g̲`(̲q̲,̲T̲)̲ ̲w̲i̲t̲h̲ ̲i̲t̲s̲ ̲g̲l̲o̲b̲a̲l̲ ̲n̲a̲m̲e̲s̲,̲ ̲i̲n̲ ̲t̲h̲e̲ ̲o̲r̲d̲e̲r̲ ̲o̲f̲ ̲t̲h̲e̲i̲r̲ ̲s̲e̲r̲i̲a̲l̲s̲;̲ ̲i̲t̲s̲ ̲t̲a̲i̲l̲ ̲i̲s̲ ̲t̲h̲e̲ ̲a̲r̲g̲u̲m̲e̲n̲t̲ ̲o̲f̲ ̲`s̲e̲n̲d̲_̲t̲o̲_̲n̲e̲t̲`,̲ ̲o̲r̲ ̲`[̲]̲` ̲o̲n̲c̲e̲ ̲t̲h̲a̲t̲ ̲g̲o̲a̲l̲ ̲h̲a̲s̲ ̲e̲n̲d̲e̲d̲.̲  
L̲e̲t̲ ̲a̲ ̲g̲o̲a̲l̲ ̲o̲f̲ ̲p̲ ̲i̲n̲ ̲r̲'̲ᵢ̲ ̲h̲a̲v̲e̲ ̲a̲ ̲r̲e̲a̲d̲e̲r̲ ̲o̲r̲ ̲a̲ ̲r̲e̲a̲d̲e̲r̲ ̲n̲a̲m̲e̲ ̲i̲n̲ ̲a̲ ̲p̲l̲a̲c̲e̲.̲ ̲I̲t̲ ̲*s̲t̲a̲y̲s̲* ̲i̲f̲ ̲t̲h̲e̲ ̲g̲o̲a̲l̲ ̲w̲i̲t̲h̲ ̲t̲h̲i̲s̲ ̲i̲d̲e̲n̲t̲i̲f̲i̲e̲r̲ ̲h̲a̲s̲ ̲i̲t̲ ̲i̲n̲ ̲t̲h̲i̲s̲ ̲p̲l̲a̲c̲e̲ ̲i̲n̲ ̲e̲v̲e̲r̲y̲ ̲l̲o̲n̲g̲e̲r̲ ̲p̲r̲e̲f̲i̲x̲ ̲o̲f̲ ̲r̲'̲ ̲t̲o̲o̲.̲  
T̲h̲e̲ ̲i̲m̲p̲l̲e̲m̲e̲n̲t̲a̲t̲i̲o̲n̲ ̲m̲a̲p̲p̲i̲n̲g̲ ̲π̲ ̲m̲a̲p̲s̲ ̲r̲'̲ ̲a̲n̲d̲ ̲r̲'̲ᵢ̲ ̲t̲o̲ ̲a̲ ̲c̲o̲n̲f̲i̲g̲u̲r̲a̲t̲i̲o̲n̲ ̲π̲(̲r̲'̲ᵢ̲)̲ ̲o̲f̲ ̲m̲a̲G̲L̲P̲ ̲w̲i̲t̲h̲ ̲r̲e̲p̲o̲r̲t̲s̲,̲ ̲b̲y̲ ̲i̲n̲d̲u̲c̲t̲i̲o̲n̲ ̲o̲n̲ ̲i̲.̲ ̲T̲h̲e̲ ̲p̲r̲e̲f̲i̲x̲ ̲w̲i̲t̲h̲ ̲n̲o̲ ̲t̲r̲a̲n̲s̲i̲t̲i̲o̲n̲ ̲i̲s̲ ̲m̲a̲p̲p̲e̲d̲ ̲t̲o̲ ̲c̲₀̲.̲ ̲L̲e̲t̲ ̲r̲'̲ᵢ̲₊̲₁̲ ̲b̲e̲ ̲r̲'̲ᵢ̲ ̲f̲o̲l̲l̲o̲w̲e̲d̲ ̲b̲y̲ ̲t̲h̲e̲ ̲t̲r̲a̲n̲s̲i̲t̲i̲o̲n̲ ̲t̲.̲ ̲T̲h̲e̲n̲ ̲π̲(̲r̲'̲ᵢ̲₊̲₁̲)̲ ̲i̲s̲ ̲t̲h̲e̲ ̲l̲a̲s̲t̲ ̲c̲o̲n̲f̲i̲g̲u̲r̲a̲t̲i̲o̲n̲ ̲o̲f̲ ̲t̲h̲e̲ ̲f̲o̲l̲l̲o̲w̲i̲n̲g̲ ̲c̲o̲m̲p̲u̲t̲a̲t̲i̲o̲n̲ ̲f̲r̲o̲m̲ ̲π̲(̲r̲'̲ᵢ̲)̲:̲  
1̲.̲ ̲I̲f̲ ̲t̲ ̲i̲s̲ ̲a̲ ̲S̲t̲a̲r̲t̲ ̲p̲:̲ ̲t̲h̲e̲ ̲S̲t̲a̲r̲t̲ ̲p̲ ̲w̲i̲t̲h̲ ̲t̲h̲e̲ ̲s̲a̲m̲e̲ ̲v̲a̲r̲i̲a̲b̲l̲e̲s̲.̲ ̲I̲f̲ ̲t̲ ̲i̲s̲ ̲a̲ ̲R̲e̲d̲u̲c̲e̲ ̲o̲f̲ ̲a̲ ̲g̲o̲a̲l̲ ̲A̲ ̲o̲f̲ ̲p̲ ̲w̲i̲t̲h̲ ̲a̲ ̲c̲l̲a̲u̲s̲e̲ ̲C̲,̲ ̲a̲n̲d̲ ̲A̲ ̲i̲s̲ ̲n̲o̲ ̲`g̲l̲o̲b̲a̲l̲_̲s̲e̲n̲d̲` ̲o̲r̲ ̲`s̲e̲n̲d̲_̲t̲o̲_̲n̲e̲t̲` ̲g̲o̲a̲l̲:̲ ̲t̲h̲e̲ ̲R̲e̲d̲u̲c̲e̲ ̲p̲ ̲o̲f̲ ̲t̲h̲e̲ ̲g̲o̲a̲l̲ ̲w̲i̲t̲h̲ ̲t̲h̲e̲ ̲i̲d̲e̲n̲t̲i̲f̲i̲e̲r̲ ̲o̲f̲ ̲A̲,̲ ̲w̲i̲t̲h̲ ̲t̲h̲e̲ ̲s̲a̲m̲e̲ ̲r̲e̲n̲a̲m̲e̲d̲ ̲c̲l̲a̲u̲s̲e̲.̲ ̲I̲f̲ ̲t̲ ̲i̲s̲ ̲a̲n̲ ̲I̲n̲p̲u̲t̲ ̲p̲ ̲t̲h̲a̲t̲ ̲a̲s̲s̲i̲g̲n̲s̲ ̲X̲ ̲:̲=̲ ̲T̲:̲ ̲t̲h̲e̲ ̲I̲n̲p̲u̲t̲ ̲p̲ ̲t̲h̲a̲t̲ ̲a̲s̲s̲i̲g̲n̲s̲ ̲T̲ ̲t̲o̲ ̲t̲h̲e̲ ̲i̲m̲a̲g̲e̲ ̲o̲f̲ ̲X̲.̲ ̲I̲f̲ ̲t̲ ̲i̲s̲ ̲t̲h̲e̲ ̲S̲e̲n̲d̲ ̲o̲f̲ ̲a̲ ̲c̲o̲l̲d̲ ̲c̲a̲l̲l̲ ̲f̲r̲o̲m̲ ̲p̲ ̲t̲o̲ ̲q̲ ̲t̲h̲a̲t̲ ̲q̲ ̲d̲o̲e̲s̲ ̲n̲o̲t̲ ̲d̲r̲o̲p̲:̲ ̲t̲h̲e̲ ̲C̲o̲l̲d̲-̲c̲a̲l̲l̲ ̲p̲ ̲t̲o̲ ̲q̲ ̲o̲f̲ ̲i̲t̲s̲ ̲i̲m̲a̲g̲e̲,̲ ̲w̲i̲t̲h̲ ̲t̲h̲e̲ ̲s̲a̲m̲e̲ ̲f̲r̲e̲s̲h̲ ̲w̲r̲i̲t̲e̲r̲.̲  
2̲.̲ ̲F̲o̲r̲ ̲e̲a̲c̲h̲ ̲r̲e̲p̲o̲r̲t̲ ̲t̲h̲a̲t̲ ̲t̲ ̲m̲a̲k̲e̲s̲ ̲a̲t̲ ̲a̲n̲ ̲a̲g̲e̲n̲t̲ ̲p̲:̲ ̲t̲h̲e̲ ̲R̲e̲p̲o̲r̲t̲ ̲p̲ ̲o̲f̲ ̲t̲h̲e̲ ̲s̲a̲m̲e̲ ̲L̲ ̲a̲n̲d̲ ̲Q̲,̲ ̲w̲i̲t̲h̲ ̲t̲h̲e̲ ̲s̲a̲m̲e̲ ̲f̲r̲e̲s̲h̲ ̲w̲r̲i̲t̲e̲r̲.̲  
3̲.̲ ̲A̲s̲ ̲l̲o̲n̲g̲ ̲a̲s̲ ̲t̲h̲e̲r̲e̲ ̲a̲r̲e̲ ̲s̲u̲c̲h̲:̲ ̲t̲h̲e̲ ̲C̲o̲m̲m̲u̲n̲i̲c̲a̲t̲e̲ ̲t̲o̲ ̲a̲ ̲g̲o̲a̲l̲ ̲o̲f̲ ̲a̲n̲ ̲a̲g̲e̲n̲t̲ ̲q̲ ̲o̲f̲ ̲t̲h̲e̲ ̲a̲s̲s̲i̲g̲n̲m̲e̲n̲t̲ ̲t̲o̲ ̲a̲ ̲r̲e̲a̲d̲e̲r̲ ̲X̲?̲ ̲i̲n̲ ̲t̲h̲e̲ ̲g̲o̲a̲l̲,̲ ̲w̲h̲e̲r̲e̲ ̲t̲h̲e̲ ̲g̲o̲a̲l̲ ̲o̲f̲ ̲q̲ ̲i̲n̲ ̲r̲'̲ᵢ̲₊̲₁̲ ̲w̲i̲t̲h̲ ̲t̲h̲e̲ ̲s̲a̲m̲e̲ ̲i̲d̲e̲n̲t̲i̲f̲i̲e̲r̲ ̲h̲a̲s̲ ̲i̲n̲ ̲t̲h̲e̲ ̲p̲l̲a̲c̲e̲ ̲o̲f̲ ̲X̲?̲ ̲a̲ ̲t̲e̲r̲m̲ ̲t̲h̲a̲t̲ ̲d̲o̲e̲s̲ ̲n̲o̲t̲ ̲s̲t̲a̲y̲ ̲a̲n̲d̲ ̲w̲h̲o̲s̲e̲ ̲i̲m̲a̲g̲e̲ ̲i̲s̲ ̲n̲o̲t̲ ̲X̲?̲.̲  
4̲.̲ ̲A̲s̲ ̲l̲o̲n̲g̲ ̲a̲s̲ ̲t̲h̲e̲r̲e̲ ̲a̲r̲e̲ ̲s̲u̲c̲h̲:̲ ̲t̲h̲e̲ ̲C̲o̲m̲m̲u̲n̲i̲c̲a̲t̲e̲ ̲t̲o̲ ̲a̲ ̲g̲o̲a̲l̲ ̲o̲f̲ ̲a̲n̲ ̲a̲g̲e̲n̲t̲ ̲q̲ ̲o̲f̲ ̲a̲n̲ ̲a̲s̲s̲i̲g̲n̲m̲e̲n̲t̲ ̲{̲X̲?̲ ̲:̲=̲ ̲T̲}̲ ̲w̲h̲e̲r̲e̲ ̲T̲ ̲i̲s̲ ̲a̲ ̲r̲e̲a̲d̲e̲r̲,̲ ̲X̲?̲ ̲i̲s̲ ̲i̲n̲ ̲t̲h̲e̲ ̲g̲o̲a̲l̲,̲ ̲a̲n̲d̲ ̲t̲h̲e̲ ̲g̲o̲a̲l̲ ̲o̲f̲ ̲q̲ ̲i̲n̲ ̲r̲'̲ᵢ̲₊̲₁̲ ̲w̲i̲t̲h̲ ̲t̲h̲e̲ ̲s̲a̲m̲e̲ ̲i̲d̲e̲n̲t̲i̲f̲i̲e̲r̲ ̲h̲a̲s̲ ̲i̲n̲ ̲t̲h̲e̲ ̲p̲l̲a̲c̲e̲ ̲o̲f̲ ̲X̲?̲ ̲a̲ ̲r̲e̲a̲d̲e̲r̲ ̲o̲r̲ ̲r̲e̲a̲d̲e̲r̲ ̲n̲a̲m̲e̲ ̲t̲h̲a̲t̲ ̲s̲t̲a̲y̲s̲.̲  

## 44. IGLP, Correctness Proofs, paragraph, new  (findings 15, 21; audit 4)

S̲t̲e̲p̲ ̲3̲ ̲m̲a̲k̲e̲s̲ ̲a̲ ̲C̲o̲m̲m̲u̲n̲i̲c̲a̲t̲e̲ ̲w̲h̲e̲n̲ ̲m̲a̲d̲G̲L̲P̲ ̲p̲u̲t̲s̲ ̲a̲n̲o̲t̲h̲e̲r̲ ̲t̲e̲r̲m̲ ̲i̲n̲ ̲t̲h̲e̲ ̲p̲l̲a̲c̲e̲ ̲o̲f̲ ̲a̲ ̲r̲e̲a̲d̲e̲r̲:̲ ̲i̲n̲ ̲a̲ ̲R̲e̲d̲u̲c̲e̲,̲ ̲i̲n̲ ̲a̲n̲ ̲I̲n̲p̲u̲t̲,̲ ̲i̲n̲ ̲a̲ ̲S̲e̲n̲d̲,̲ ̲o̲r̲,̲ ̲f̲o̲r̲ ̲a̲ ̲h̲e̲l̲d̲ ̲a̲s̲s̲i̲g̲n̲m̲e̲n̲t̲,̲ ̲i̲n̲ ̲t̲h̲e̲ ̲R̲e̲d̲u̲c̲e̲ ̲t̲h̲a̲t̲ ̲a̲u̲t̲h̲o̲r̲i̲s̲e̲s̲ ̲i̲t̲.̲ ̲I̲f̲ ̲t̲h̲e̲ ̲v̲a̲l̲u̲e̲ ̲o̲f̲ ̲a̲ ̲r̲e̲a̲d̲e̲r̲ ̲X̲?̲ ̲o̲f̲ ̲q̲ ̲i̲s̲ ̲a̲ ̲r̲e̲a̲d̲e̲r̲ ̲Z̲?̲ ̲o̲f̲ ̲a̲n̲o̲t̲h̲e̲r̲ ̲a̲g̲e̲n̲t̲,̲ ̲m̲a̲d̲G̲L̲P̲ ̲p̲u̲t̲s̲ ̲n̲o̲t̲h̲i̲n̲g̲ ̲i̲n̲ ̲t̲h̲e̲ ̲p̲l̲a̲c̲e̲ ̲o̲f̲ ̲X̲?̲ ̲u̲n̲t̲i̲l̲ ̲Z̲?̲ ̲h̲a̲s̲ ̲a̲ ̲v̲a̲l̲u̲e̲,̲ ̲s̲i̲n̲c̲e̲ ̲`g̲l̲o̲b̲a̲l̲_̲s̲e̲n̲d̲` ̲w̲a̲i̲t̲s̲ ̲u̲n̲t̲i̲l̲ ̲t̲h̲e̲ ̲v̲a̲l̲u̲e̲ ̲i̲s̲ ̲k̲n̲o̲w̲n̲.̲ ̲S̲o̲ ̲t̲h̲e̲ ̲C̲o̲m̲m̲u̲n̲i̲c̲a̲t̲e̲ ̲o̲f̲ ̲{̲X̲?̲ ̲:̲=̲ ̲Z̲?̲}̲ ̲w̲a̲i̲t̲s̲ ̲t̲o̲o̲.̲ ̲I̲f̲ ̲i̲t̲ ̲d̲i̲d̲ ̲n̲o̲t̲,̲ ̲a̲ ̲g̲o̲a̲l̲ ̲o̲f̲ ̲q̲ ̲w̲i̲t̲h̲ ̲t̲h̲e̲ ̲w̲r̲i̲t̲e̲r̲ ̲Z̲ ̲c̲o̲u̲l̲d̲ ̲h̲a̲v̲e̲ ̲Z̲?̲ ̲i̲n̲ ̲m̲a̲G̲L̲P̲ ̲i̲n̲ ̲t̲h̲e̲ ̲p̲l̲a̲c̲e̲ ̲o̲f̲ ̲X̲?̲,̲ ̲a̲n̲d̲ ̲a̲ ̲R̲e̲d̲u̲c̲e̲ ̲o̲f̲ ̲t̲h̲e̲ ̲g̲o̲a̲l̲ ̲w̲o̲u̲l̲d̲ ̲u̲s̲e̲ ̲t̲h̲e̲ ̲v̲a̲l̲u̲e̲ ̲o̲f̲ ̲Z̲ ̲i̲n̲ ̲m̲a̲G̲L̲P̲ ̲a̲n̲d̲ ̲n̲o̲t̲ ̲i̲n̲ ̲m̲a̲d̲G̲L̲P̲.̲  
I̲f̲ ̲Z̲?̲ ̲n̲e̲v̲e̲r̲ ̲h̲a̲s̲ ̲a̲ ̲v̲a̲l̲u̲e̲,̲ ̲t̲h̲e̲ ̲C̲o̲m̲m̲u̲n̲i̲c̲a̲t̲e̲ ̲o̲f̲ ̲{̲X̲?̲ ̲:̲=̲ ̲Z̲?̲}̲ ̲i̲s̲ ̲n̲o̲t̲ ̲t̲o̲ ̲w̲a̲i̲t̲ ̲f̲o̲r̲ ̲e̲v̲e̲r̲,̲ ̲s̲i̲n̲c̲e̲ ̲i̲t̲s̲ ̲c̲l̲a̲s̲s̲ ̲s̲t̲a̲y̲s̲ ̲e̲n̲a̲b̲l̲e̲d̲ ̲a̲s̲ ̲l̲o̲n̲g̲ ̲a̲s̲ ̲X̲?̲ ̲s̲t̲a̲y̲s̲ ̲i̲n̲ ̲t̲h̲e̲ ̲g̲o̲a̲l̲.̲ ̲S̲t̲e̲p̲ ̲4̲ ̲m̲a̲k̲e̲s̲ ̲i̲t̲,̲ ̲a̲s̲ ̲s̲o̲o̲n̲ ̲a̲s̲ ̲t̲h̲e̲ ̲r̲e̲a̲d̲e̲r̲ ̲i̲s̲ ̲i̲n̲ ̲a̲ ̲g̲o̲a̲l̲ ̲t̲h̲a̲t̲ ̲i̲t̲ ̲d̲o̲e̲s̲ ̲n̲o̲t̲ ̲l̲e̲a̲v̲e̲.̲ ̲T̲h̲e̲ ̲p̲r̲e̲f̲i̲x̲ ̲o̲f̲ ̲t̲h̲e̲ ̲r̲u̲n̲ ̲d̲o̲e̲s̲ ̲n̲o̲t̲ ̲s̲h̲o̲w̲ ̲t̲h̲i̲s̲,̲ ̲s̲o̲ ̲π̲ ̲d̲e̲p̲e̲n̲d̲s̲ ̲o̲n̲ ̲t̲h̲e̲ ̲r̲e̲s̲t̲ ̲o̲f̲ ̲t̲h̲e̲ ̲r̲u̲n̲ ̲t̲o̲o̲.̲  

## 45. IGLP, Correctness Proofs, list  (findings 15, 21; audit 4)

- The partition of goals into active, suspended, and failed  
- The suspension sets W for suspended goals  
- The global writers tables ~~Wₚ and~~ W̲ₚ̲,̲ the imported-writer records Uₚ a̲n̲d̲ ̲t̲h̲e̲ ̲l̲i̲n̲k̲ ̲r̲e̲c̲o̲r̲d̲s̲ ̲H̲ₚ̲ (routing information)  
- The message queues ~~Mₚ (except as they contribute to σ)~~ M̲ₚ̲,̲ ̲b̲u̲t̲ ̲f̲o̲r̲ ̲t̲h̲e̲i̲r̲ ̲c̲o̲l̲d̲ ̲c̲a̲l̲l̲s̲,̲ ̲a̲n̲d̲ ̲t̲h̲e̲ ̲i̲n̲c̲a̲r̲n̲a̲t̲i̲o̲n̲s̲,̲ ̲t̲h̲e̲ ̲r̲e̲t̲i̲r̲e̲d̲ ̲a̲g̲e̲n̲t̲s̲ ̲a̲n̲d̲ ̲t̲h̲e̲ ̲c̲o̲u̲n̲t̲e̲r̲s̲  
- The `global_send` goals (implementation mechanism)  
- The ~~pairing of~~ local variables—corresponding variables at different agents map to the same maGLP variable  

## 46. IGLP, Correctness Proofs, Proposition (Reduce Implementation), deleted  (findings 15, 21; audit 4)

~~**Proposition (Reduce Implementation).**~~  
~~The madGLP Reduce transaction for agent p projects via π to a maGLP Reduce transaction for p followed by the Communicate p to p transactions of the values it applies to the goals holding their readers.~~  

## 47. IGLP, Correctness Proofs, Proof of Reduce Implementation, deleted  (findings 15, 21; audit 4)

~~**Proof.**~~  
~~madGLP Reduce selects the head of the active queue and attempts reduction with the first applicable clause. If reduction succeeds with (B, σ̂), the body takes the head writers' values and the goal writers' values are applied to the local goals holding their readers, which maGLP's Reduce and its Communicate p to p do; a goal writer whose reader is at another agent has its value sent by a `global_send` goal (Proposition (Communicate Implementation)). π maps the result to the result. If Suspend or Fail, the goal is reclassified but remains in Gₚ = π(Rₚ).~~  

## 48. IGLP, Correctness Proofs, Proposition (Input Implementation), deleted  (findings 15, 21; audit 4)

~~**Proposition (Input Implementation).**~~  
~~The madGLP Input transaction for agent p projects via π to a maGLP Input transaction for p followed by the Communicate p to p of its assignment.~~  

## 49. IGLP, Correctness Proofs, Proof of Input Implementation, deleted  (findings 15, 21; audit 4)

~~**Proof.**~~  
~~madGLP Input assigns the person's writer X := T and applies σ̂? to p's goals, reactivating those suspended on X?; maGLP Input adds {X? := T} to σₚ and Communicate p to p applies it to Gₚ. π maps the result to the result.~~  

## 50. IGLP, Correctness Proofs, Proposition (Communicate Implementation), deleted  (findings 15, 21; audit 4)

~~**Proposition (Communicate Implementation).**~~  
~~maGLP's binary Communicate transaction from p to q is correctly implemented by madGLP's mechanism: a `global_send` goal fires (via Reduce) at the writer-owner, then Send p to q applies the assignment at the reader-owner.~~  

## 51. IGLP, Correctness Proofs, Proof of Communicate Implementation, deleted  (findings 15, 21; audit 4)

~~**Proof.**~~  
~~maGLP Communicate(p,q) transfers assignment {X? := T} from σₚ to G_q. In madGLP: (1) the writer-owner's Reduce assigns the local writer; (2) a subsequent Reduce fires the `global_send` goal watching the paired reader, adding message (G := T↑) to the outbox; (3) Send p to q takes the message from Mₚ, and at the reader's current holder finds the entry in its global writers table, localizes, applies the assignment, and acknowledges, closing the link. If the reader was forwarded, the holder's request precedes or redirects the send (§(Requests and Acknowledgements)); a value reaching a past holder is dropped and the pending value is redirected to the current one. By Lemma (Globalize-Localize Correspondence), π maps the result to the maGLP Communicate result.~~  

## 52. IGLP, Correctness Proofs, Proposition (Cold-call Implementation), deleted  (findings 15, 21; audit 4)

~~**Proposition (Cold-call Implementation).**~~  
~~maGLP's binary Cold-call transaction from p to q is correctly implemented by madGLP's Send transaction via the index-0 serializer.~~  

## 53. IGLP, Correctness Proofs, Proof of Cold-call Implementation, deleted  (findings 15, 21; audit 4)

~~**Proof.**~~  
~~maGLP Cold-call(p,q) transfers `msg`(q,X) from p's network output stream to q's network input stream, establishing shared variable pairs. In madGLP: p globalizes `msg`(q,X) (Remark (Network Output Processing)); Send p to q delivers the serializer message, which q localizes and appends to its network input stream; global links for the variables of X are established. By Lemma (Globalize-Localize Correspondence), π maps the result to the maGLP Cold-call result.~~  

## 54. IGLP, Correctness Proofs, paragraph, new  (findings 15, 21; audit 4)

A̲ ̲t̲e̲r̲m̲ ̲u̲ ̲*u̲n̲f̲o̲l̲d̲s̲* ̲t̲o̲ ̲a̲ ̲t̲e̲r̲m̲ ̲v̲ ̲i̲n̲ ̲r̲'̲ ̲i̲f̲ ̲v̲ ̲r̲e̲s̲u̲l̲t̲s̲ ̲f̲r̲o̲m̲ ̲u̲ ̲b̲y̲ ̲r̲e̲p̲l̲a̲c̲i̲n̲g̲,̲ ̲z̲e̲r̲o̲ ̲o̲r̲ ̲m̲o̲r̲e̲ ̲t̲i̲m̲e̲s̲,̲ ̲a̲n̲ ̲o̲c̲c̲u̲r̲r̲e̲n̲c̲e̲ ̲o̲f̲ ̲a̲ ̲r̲e̲a̲d̲e̲r̲ ̲b̲y̲ ̲t̲h̲e̲ ̲t̲e̲r̲m̲ ̲t̲h̲a̲t̲ ̲a̲n̲ ̲a̲s̲s̲i̲g̲n̲m̲e̲n̲t̲ ̲o̲f̲ ̲r̲'̲ ̲a̲s̲s̲i̲g̲n̲s̲ ̲t̲o̲ ̲i̲t̲.̲ ̲T̲h̲e̲ ̲v̲a̲l̲u̲e̲ ̲o̲f̲ ̲a̲ ̲g̲l̲o̲b̲a̲l̲ ̲n̲a̲m̲e̲ ̲i̲s̲ ̲t̲h̲e̲ ̲t̲e̲r̲m̲ ̲t̲h̲a̲t̲ ̲i̲t̲s̲ ̲`g̲l̲o̲b̲a̲l̲_̲s̲e̲n̲d̲` ̲g̲o̲a̲l̲ ̲h̲a̲s̲ ̲a̲s̲ ̲i̲t̲s̲ ̲f̲i̲r̲s̲t̲ ̲a̲r̲g̲u̲m̲e̲n̲t̲,̲ ̲a̲n̲d̲ ̲t̲h̲e̲n̲ ̲t̲h̲e̲ ̲t̲e̲r̲m̲ ̲t̲h̲a̲t̲ ̲a̲ ̲m̲e̲s̲s̲a̲g̲e̲ ̲o̲r̲ ̲a̲ ̲h̲e̲l̲d̲ ̲a̲s̲s̲i̲g̲n̲m̲e̲n̲t̲ ̲h̲a̲s̲ ̲f̲o̲r̲ ̲t̲h̲e̲ ̲n̲a̲m̲e̲.̲  

## 55. IGLP, Correctness Proofs, Lemma (Images), new  (findings 15, 21; audit 4)

**L̲e̲m̲m̲a̲ ̲(̲I̲m̲a̲g̲e̲s̲)̲.̲**  
L̲e̲t̲ ̲r̲'̲ ̲b̲e̲ ̲a̲n̲ ̲a̲c̲y̲c̲l̲i̲c̲ ̲m̲a̲d̲G̲L̲P̲ ̲r̲u̲n̲,̲ ̲a̲n̲d̲ ̲r̲'̲ᵢ̲ ̲a̲ ̲f̲i̲n̲i̲t̲e̲ ̲p̲r̲e̲f̲i̲x̲ ̲o̲f̲ ̲i̲t̲.̲ ̲T̲h̲e̲n̲ ̲e̲v̲e̲r̲y̲ ̲t̲r̲a̲n̲s̲a̲c̲t̲i̲o̲n̲ ̲t̲h̲a̲t̲ ̲D̲e̲f̲i̲n̲i̲t̲i̲o̲n̲ ̲(̲I̲m̲p̲l̲e̲m̲e̲n̲t̲a̲t̲i̲o̲n̲ ̲M̲a̲p̲p̲i̲n̲g̲ ̲π̲)̲ ̲n̲a̲m̲e̲s̲ ̲i̲s̲ ̲e̲n̲a̲b̲l̲e̲d̲ ̲w̲h̲e̲r̲e̲ ̲i̲t̲ ̲i̲s̲ ̲t̲a̲k̲e̲n̲,̲ ̲s̲o̲ ̲π̲(̲r̲'̲ᵢ̲)̲ ̲i̲s̲ ̲d̲e̲f̲i̲n̲e̲d̲,̲ ̲a̲n̲d̲,̲ ̲w̲h̲e̲r̲e̲ ̲t̲e̲r̲m̲s̲ ̲u̲n̲f̲o̲l̲d̲ ̲i̲n̲ ̲r̲'̲ᵢ̲:̲  
1̲.̲ ̲T̲h̲e̲ ̲g̲o̲a̲l̲s̲ ̲o̲f̲ ̲e̲a̲c̲h̲ ̲a̲g̲e̲n̲t̲ ̲p̲ ̲i̲n̲ ̲π̲(̲r̲'̲ᵢ̲)̲ ̲a̲r̲e̲ ̲t̲h̲e̲ ̲i̲m̲a̲g̲e̲s̲ ̲o̲f̲ ̲t̲h̲e̲ ̲g̲o̲a̲l̲s̲ ̲o̲f̲ ̲p̲ ̲i̲n̲ ̲r̲'̲ᵢ̲,̲ ̲w̲i̲t̲h̲ ̲t̲h̲e̲ ̲s̲a̲m̲e̲ ̲i̲d̲e̲n̲t̲i̲f̲i̲e̲r̲s̲,̲ ̲b̲u̲t̲ ̲f̲o̲r̲ ̲t̲h̲e̲ ̲r̲e̲a̲d̲e̲r̲s̲ ̲t̲h̲a̲t̲ ̲s̲t̲a̲y̲:̲ ̲i̲n̲ ̲t̲h̲e̲ ̲p̲l̲a̲c̲e̲ ̲o̲f̲ ̲a̲ ̲r̲e̲a̲d̲e̲r̲ ̲o̲r̲ ̲r̲e̲a̲d̲e̲r̲ ̲n̲a̲m̲e̲ ̲t̲h̲a̲t̲ ̲s̲t̲a̲y̲s̲,̲ ̲t̲h̲e̲ ̲g̲o̲a̲l̲ ̲h̲a̲s̲ ̲a̲ ̲r̲e̲a̲d̲e̲r̲ ̲t̲o̲ ̲w̲h̲i̲c̲h̲ ̲i̲t̲s̲ ̲i̲m̲a̲g̲e̲ ̲u̲n̲f̲o̲l̲d̲s̲.̲  
2̲.̲ ̲I̲f̲ ̲r̲'̲ᵢ̲ ̲a̲s̲s̲i̲g̲n̲s̲ ̲a̲ ̲l̲o̲c̲a̲l̲ ̲w̲r̲i̲t̲e̲r̲ ̲V̲ ̲a̲ ̲v̲a̲l̲u̲e̲ ̲t̲,̲ ̲a̲n̲d̲ ̲V̲ ̲i̲s̲ ̲n̲o̲t̲ ̲a̲ ̲v̲a̲r̲i̲a̲b̲l̲e̲ ̲o̲f̲ ̲t̲h̲e̲ ̲c̲l̲a̲u̲s̲e̲ ̲o̲f̲ ̲t̲h̲a̲t̲ ̲R̲e̲d̲u̲c̲e̲,̲ ̲t̲h̲e̲n̲ ̲t̲h̲e̲ ̲i̲m̲a̲g̲e̲ ̲o̲f̲ ̲V̲?̲ ̲u̲n̲f̲o̲l̲d̲s̲ ̲t̲o̲ ̲t̲h̲e̲ ̲i̲m̲a̲g̲e̲ ̲o̲f̲ ̲t̲.̲ ̲I̲f̲ ̲t̲ ̲i̲s̲ ̲t̲h̲e̲ ̲v̲a̲l̲u̲e̲ ̲o̲f̲ ̲a̲ ̲g̲l̲o̲b̲a̲l̲ ̲n̲a̲m̲e̲,̲ ̲t̲h̲e̲n̲ ̲t̲h̲e̲ ̲r̲e̲a̲d̲e̲r̲ ̲o̲f̲ ̲t̲h̲e̲ ̲m̲a̲G̲L̲P̲ ̲p̲a̲i̲r̲ ̲o̲f̲ ̲t̲h̲e̲ ̲n̲a̲m̲e̲ ̲u̲n̲f̲o̲l̲d̲s̲ ̲t̲o̲ ̲t̲h̲e̲ ̲i̲m̲a̲g̲e̲ ̲o̲f̲ ̲t̲.̲  
3̲.̲ ̲I̲f̲ ̲t̲h̲e̲ ̲g̲o̲a̲l̲s̲ ̲o̲f̲ ̲p̲ ̲i̲n̲ ̲r̲'̲ᵢ̲ ̲h̲a̲v̲e̲ ̲a̲ ̲w̲r̲i̲t̲e̲r̲ ̲V̲ ̲a̲n̲d̲ ̲a̲ ̲r̲e̲a̲d̲e̲r̲ ̲V̲'̲?̲ ̲w̲i̲t̲h̲ ̲o̲n̲e̲ ̲m̲a̲G̲L̲P̲ ̲p̲a̲i̲r̲,̲ ̲a̲n̲d̲ ̲V̲ ̲i̲s̲ ̲n̲o̲t̲ ̲a̲s̲s̲i̲g̲n̲e̲d̲,̲ ̲t̲h̲e̲n̲ ̲V̲'̲ ̲=̲ ̲V̲.̲  

## 56. IGLP, Correctness Proofs, Proof of Images, new  (findings 15, 21; audit 4)

**P̲r̲o̲o̲f̲.̲**  
B̲y̲ ̲i̲n̲d̲u̲c̲t̲i̲o̲n̲ ̲o̲n̲ ̲i̲.̲ ̲T̲h̲e̲ ̲p̲r̲e̲f̲i̲x̲ ̲w̲i̲t̲h̲ ̲n̲o̲ ̲t̲r̲a̲n̲s̲i̲t̲i̲o̲n̲ ̲h̲a̲s̲ ̲t̲h̲e̲ ̲g̲o̲a̲l̲ ̲o̲f̲ ̲s̲₀̲ ̲f̲o̲r̲ ̲e̲v̲e̲r̲y̲ ̲a̲g̲e̲n̲t̲,̲ ̲a̲n̲d̲ ̲s̲o̲ ̲h̲a̲s̲ ̲c̲₀̲.̲ ̲L̲e̲t̲ ̲r̲'̲ᵢ̲₊̲₁̲ ̲b̲e̲ ̲r̲'̲ᵢ̲ ̲f̲o̲l̲l̲o̲w̲e̲d̲ ̲b̲y̲ ̲t̲,̲ ̲a̲n̲d̲ ̲l̲e̲t̲ ̲t̲h̲e̲ ̲l̲e̲m̲m̲a̲ ̲h̲o̲l̲d̲ ̲o̲f̲ ̲r̲'̲ᵢ̲.̲ ̲A̲ ̲v̲a̲r̲i̲a̲b̲l̲e̲ ̲a̲n̲d̲ ̲a̲ ̲g̲l̲o̲b̲a̲l̲ ̲n̲a̲m̲e̲ ̲h̲a̲v̲e̲ ̲t̲h̲e̲ ̲s̲a̲m̲e̲ ̲i̲m̲a̲g̲e̲ ̲i̲n̲ ̲e̲v̲e̲r̲y̲ ̲p̲r̲e̲f̲i̲x̲.̲  
*C̲l̲a̲i̲m̲ ̲2̲.̲* ̲W̲h̲a̲t̲ ̲u̲n̲f̲o̲l̲d̲s̲ ̲i̲n̲ ̲r̲'̲ᵢ̲ ̲t̲o̲ ̲a̲ ̲t̲e̲r̲m̲ ̲u̲n̲f̲o̲l̲d̲s̲ ̲i̲n̲ ̲r̲'̲ᵢ̲₊̲₁̲ ̲t̲o̲ ̲i̲t̲.̲ ̲S̲o̲ ̲w̲e̲ ̲s̲h̲o̲w̲ ̲t̲h̲e̲ ̲c̲l̲a̲i̲m̲ ̲f̲o̲r̲ ̲w̲h̲a̲t̲ ̲t̲ ̲a̲d̲d̲s̲.̲  
-̲ ̲*A̲ ̲R̲e̲d̲u̲c̲e̲ ̲o̲f̲ ̲a̲ ̲g̲o̲a̲l̲ ̲A̲ ̲a̲s̲s̲i̲g̲n̲s̲ ̲a̲ ̲w̲r̲i̲t̲e̲r̲ ̲o̲f̲ ̲A̲,̲ ̲a̲n̲ ̲I̲n̲p̲u̲t̲ ̲a̲s̲s̲i̲g̲n̲s̲ ̲a̲ ̲w̲r̲i̲t̲e̲r̲ ̲o̲f̲ ̲t̲h̲e̲ ̲p̲e̲r̲s̲o̲n̲,̲ ̲o̲r̲ ̲a̲ ̲r̲e̲p̲o̲r̲t̲ ̲a̲s̲s̲i̲g̲n̲s̲ ̲t̲h̲e̲ ̲w̲r̲i̲t̲e̲r̲ ̲a̲t̲ ̲i̲n̲d̲e̲x̲ ̲0̲.̲* ̲T̲h̲e̲ ̲a̲s̲s̲i̲g̲n̲m̲e̲n̲t̲ ̲i̲s̲ ̲o̲n̲e̲ ̲o̲f̲ ̲r̲'̲,̲ ̲a̲n̲d̲ ̲i̲t̲s̲ ̲t̲e̲r̲m̲ ̲i̲s̲ ̲t̲h̲e̲ ̲i̲m̲a̲g̲e̲ ̲o̲f̲ ̲t̲h̲e̲ ̲v̲a̲l̲u̲e̲.̲ ̲S̲o̲ ̲t̲h̲e̲ ̲c̲l̲a̲i̲m̲ ̲h̲o̲l̲d̲s̲ ̲b̲y̲ ̲o̲n̲e̲ ̲r̲e̲p̲l̲a̲c̲e̲m̲e̲n̲t̲.̲  
-̲ ̲*A̲ ̲c̲o̲l̲d̲ ̲c̲a̲l̲l̲ ̲a̲s̲s̲i̲g̲n̲s̲ ̲t̲h̲e̲ ̲w̲r̲i̲t̲e̲r̲ ̲a̲t̲ ̲i̲n̲d̲e̲x̲ ̲0̲.̲* ̲T̲h̲e̲ ̲a̲s̲s̲i̲g̲n̲m̲e̲n̲t̲ ̲h̲a̲s̲ ̲t̲h̲e̲ ̲i̲m̲a̲g̲e̲ ̲o̲f̲ ̲t̲h̲e̲ ̲m̲e̲s̲s̲a̲g̲e̲ ̲a̲s̲ ̲i̲t̲ ̲w̲a̲s̲ ̲s̲e̲n̲t̲,̲ ̲a̲n̲d̲ ̲L̲o̲c̲a̲l̲i̲z̲e̲ ̲r̲e̲p̲l̲a̲c̲e̲s̲ ̲i̲t̲s̲ ̲n̲a̲m̲e̲s̲.̲ ̲A̲ ̲n̲a̲m̲e̲ ̲a̲n̲d̲ ̲w̲h̲a̲t̲ ̲r̲e̲p̲l̲a̲c̲e̲s̲ ̲i̲t̲ ̲h̲a̲v̲e̲ ̲o̲n̲e̲ ̲i̲m̲a̲g̲e̲,̲ ̲o̲r̲,̲ ̲b̲y̲ ̲a̲ ̲j̲o̲i̲n̲,̲ ̲t̲h̲e̲ ̲r̲e̲a̲d̲e̲r̲ ̲o̲f̲ ̲t̲h̲e̲ ̲n̲a̲m̲e̲ ̲i̲s̲ ̲r̲e̲p̲l̲a̲c̲e̲d̲ ̲b̲y̲ ̲V̲?̲,̲ ̲w̲h̲i̲c̲h̲ ̲i̲s̲ ̲t̲h̲e̲ ̲f̲i̲r̲s̲t̲ ̲a̲r̲g̲u̲m̲e̲n̲t̲ ̲o̲f̲ ̲a̲ ̲`g̲l̲o̲b̲a̲l̲_̲s̲e̲n̲d̲` ̲g̲o̲a̲l̲ ̲f̲o̲r̲ ̲t̲h̲e̲ ̲o̲t̲h̲e̲r̲ ̲e̲n̲d̲.̲ ̲T̲h̲e̲ ̲r̲e̲a̲d̲e̲r̲ ̲o̲f̲ ̲t̲h̲e̲ ̲n̲a̲m̲e̲ ̲i̲s̲ ̲t̲h̲e̲ ̲r̲e̲a̲d̲e̲r̲ ̲o̲f̲ ̲t̲h̲e̲ ̲m̲a̲G̲L̲P̲ ̲p̲a̲i̲r̲ ̲o̲f̲ ̲t̲h̲i̲s̲ ̲g̲o̲a̲l̲,̲ ̲s̲o̲ ̲b̲y̲ ̲t̲h̲e̲ ̲c̲l̲a̲i̲m̲ ̲i̲t̲ ̲u̲n̲f̲o̲l̲d̲s̲ ̲t̲o̲ ̲t̲h̲e̲ ̲i̲m̲a̲g̲e̲ ̲o̲f̲ ̲V̲?̲.̲  
-̲ ̲*A̲ ̲`̲g̲l̲o̲b̲a̲l̲_̲s̲e̲n̲d̲`̲ ̲g̲o̲a̲l̲ ̲i̲s̲ ̲n̲e̲w̲.̲* ̲G̲l̲o̲b̲a̲l̲i̲z̲e̲ ̲s̲p̲a̲w̲n̲s̲ ̲i̲t̲ ̲f̲o̲r̲ ̲a̲ ̲r̲e̲a̲d̲e̲r̲ ̲Y̲?̲ ̲a̲n̲d̲ ̲t̲h̲e̲ ̲n̲a̲m̲e̲ ̲t̲h̲a̲t̲ ̲r̲e̲p̲l̲a̲c̲e̲s̲ ̲Y̲?̲,̲ ̲a̲n̲d̲ ̲L̲o̲c̲a̲l̲i̲z̲e̲ ̲f̲o̲r̲ ̲t̲h̲e̲ ̲r̲e̲a̲d̲e̲r̲ ̲o̲f̲ ̲t̲h̲e̲ ̲p̲a̲i̲r̲ ̲t̲h̲a̲t̲ ̲i̲t̲ ̲c̲r̲e̲a̲t̲e̲s̲ ̲f̲o̲r̲ ̲a̲ ̲w̲r̲i̲t̲e̲r̲ ̲n̲a̲m̲e̲.̲ ̲I̲n̲ ̲b̲o̲t̲h̲ ̲t̲h̲e̲ ̲r̲e̲a̲d̲e̲r̲ ̲a̲n̲d̲ ̲t̲h̲e̲ ̲n̲a̲m̲e̲ ̲h̲a̲v̲e̲ ̲o̲n̲e̲ ̲m̲a̲G̲L̲P̲ ̲p̲a̲i̲r̲.̲  
-̲ ̲*μ̲ ̲c̲h̲a̲n̲g̲e̲s̲ ̲t̲h̲e̲ ̲f̲i̲r̲s̲t̲ ̲a̲r̲g̲u̲m̲e̲n̲t̲ ̲o̲f̲ ̲a̲ ̲`̲g̲l̲o̲b̲a̲l̲_̲s̲e̲n̲d̲`̲ ̲g̲o̲a̲l̲.̲* ̲I̲t̲ ̲r̲e̲p̲l̲a̲c̲e̲s̲ ̲r̲e̲a̲d̲e̲r̲s̲ ̲V̲?̲ ̲b̲y̲ ̲v̲a̲l̲u̲e̲s̲ ̲t̲h̲a̲t̲ ̲r̲'̲ ̲a̲s̲s̲i̲g̲n̲s̲ ̲t̲o̲ ̲V̲.̲ ̲B̲y̲ ̲t̲h̲e̲ ̲c̲l̲a̲i̲m̲ ̲f̲o̲r̲ ̲V̲,̲ ̲t̲h̲e̲ ̲i̲m̲a̲g̲e̲ ̲o̲f̲ ̲V̲?̲ ̲u̲n̲f̲o̲l̲d̲s̲ ̲t̲o̲ ̲t̲h̲e̲ ̲i̲m̲a̲g̲e̲ ̲o̲f̲ ̲t̲h̲e̲ ̲v̲a̲l̲u̲e̲.̲ ̲T̲h̲e̲ ̲r̲e̲a̲d̲e̲r̲ ̲o̲f̲ ̲t̲h̲e̲ ̲m̲a̲G̲L̲P̲ ̲p̲a̲i̲r̲ ̲o̲f̲ ̲t̲h̲e̲ ̲n̲a̲m̲e̲ ̲u̲n̲f̲o̲l̲d̲s̲ ̲t̲o̲ ̲t̲h̲e̲ ̲i̲m̲a̲g̲e̲ ̲o̲f̲ ̲t̲h̲e̲ ̲a̲r̲g̲u̲m̲e̲n̲t̲ ̲b̲e̲f̲o̲r̲e̲ ̲t̲,̲ ̲a̲n̲d̲ ̲s̲o̲ ̲t̲o̲ ̲i̲t̲s̲ ̲i̲m̲a̲g̲e̲ ̲a̲f̲t̲e̲r̲ ̲t̲.̲  
-̲ ̲*A̲ ̲S̲e̲n̲d̲,̲ ̲o̲r̲ ̲a̲ ̲R̲e̲d̲u̲c̲e̲ ̲t̲h̲a̲t̲ ̲a̲u̲t̲h̲o̲r̲i̲s̲e̲s̲ ̲a̲ ̲l̲i̲n̲k̲,̲ ̲a̲s̲s̲i̲g̲n̲s̲ ̲t̲h̲e̲ ̲w̲r̲i̲t̲e̲r̲ ̲V̲ ̲o̲f̲ ̲a̲n̲ ̲e̲n̲t̲r̲y̲ ̲a̲ ̲v̲a̲l̲u̲e̲ ̲t̲ ̲o̲f̲ ̲a̲ ̲n̲a̲m̲e̲ ̲G̲.̲* ̲G̲l̲o̲b̲a̲l̲i̲z̲e̲ ̲c̲r̲e̲a̲t̲e̲d̲ ̲t̲h̲e̲ ̲e̲n̲t̲r̲y̲ ̲w̲h̲e̲n̲ ̲G̲ ̲r̲e̲p̲l̲a̲c̲e̲d̲ ̲V̲,̲ ̲o̲r̲ ̲L̲o̲c̲a̲l̲i̲z̲e̲ ̲c̲r̲e̲a̲t̲e̲d̲ ̲V̲ ̲f̲o̲r̲ ̲G̲;̲ ̲s̲o̲ ̲V̲ ̲a̲n̲d̲ ̲G̲ ̲h̲a̲v̲e̲ ̲o̲n̲e̲ ̲m̲a̲G̲L̲P̲ ̲p̲a̲i̲r̲.̲ ̲T̲h̲e̲ ̲v̲a̲l̲u̲e̲ ̲w̲a̲s̲ ̲f̲i̲r̲s̲t̲ ̲g̲l̲o̲b̲a̲l̲i̲z̲e̲d̲ ̲a̲n̲d̲ ̲t̲h̲e̲n̲ ̲l̲o̲c̲a̲l̲i̲z̲e̲d̲.̲ ̲G̲l̲o̲b̲a̲l̲i̲z̲e̲ ̲r̲e̲p̲l̲a̲c̲e̲s̲ ̲a̲ ̲v̲a̲r̲i̲a̲b̲l̲e̲ ̲b̲y̲ ̲a̲ ̲n̲a̲m̲e̲ ̲w̲i̲t̲h̲ ̲t̲h̲e̲ ̲i̲m̲a̲g̲e̲ ̲o̲f̲ ̲t̲h̲e̲ ̲v̲a̲r̲i̲a̲b̲l̲e̲:̲ ̲a̲ ̲n̲e̲w̲ ̲n̲a̲m̲e̲,̲ ̲o̲r̲ ̲t̲h̲e̲ ̲n̲a̲m̲e̲ ̲f̲o̲r̲ ̲w̲h̲i̲c̲h̲ ̲L̲o̲c̲a̲l̲i̲z̲e̲ ̲c̲r̲e̲a̲t̲e̲d̲ ̲t̲h̲e̲ ̲p̲a̲i̲r̲ ̲o̲f̲ ̲t̲h̲e̲ ̲v̲a̲r̲i̲a̲b̲l̲e̲.̲ ̲L̲o̲c̲a̲l̲i̲z̲e̲ ̲r̲e̲p̲l̲a̲c̲e̲s̲ ̲a̲ ̲n̲a̲m̲e̲ ̲b̲y̲ ̲a̲ ̲v̲a̲r̲i̲a̲b̲l̲e̲ ̲o̲f̲ ̲a̲ ̲p̲a̲i̲r̲ ̲w̲i̲t̲h̲ ̲t̲h̲e̲ ̲m̲a̲G̲L̲P̲ ̲p̲a̲i̲r̲ ̲o̲f̲ ̲t̲h̲e̲ ̲n̲a̲m̲e̲,̲ ̲o̲r̲ ̲b̲y̲ ̲a̲ ̲j̲o̲i̲n̲ ̲a̲s̲ ̲f̲o̲r̲ ̲a̲ ̲c̲o̲l̲d̲ ̲c̲a̲l̲l̲.̲ ̲S̲o̲ ̲t̲h̲e̲ ̲i̲m̲a̲g̲e̲ ̲o̲f̲ ̲t̲h̲e̲ ̲v̲a̲l̲u̲e̲ ̲t̲h̲a̲t̲ ̲t̲h̲e̲ ̲s̲e̲n̲d̲e̲r̲ ̲h̲a̲d̲ ̲u̲n̲f̲o̲l̲d̲s̲ ̲t̲o̲ ̲t̲h̲e̲ ̲i̲m̲a̲g̲e̲ ̲o̲f̲ ̲t̲,̲ ̲a̲n̲d̲ ̲t̲h̲e̲ ̲c̲l̲a̲i̲m̲ ̲f̲o̲r̲ ̲G̲ ̲g̲i̲v̲e̲s̲ ̲t̲h̲e̲ ̲c̲l̲a̲i̲m̲ ̲f̲o̲r̲ ̲V̲.̲  
*C̲l̲a̲i̲m̲ ̲3̲.̲* ̲L̲e̲t̲ ̲(̲X̲,̲ ̲X̲?̲)̲ ̲b̲e̲ ̲a̲ ̲m̲a̲G̲L̲P̲ ̲p̲a̲i̲r̲ ̲a̲n̲d̲ ̲l̲e̲t̲ ̲r̲'̲ᵢ̲ ̲h̲a̲v̲e̲ ̲n̲o̲ ̲a̲s̲s̲i̲g̲n̲m̲e̲n̲t̲ ̲t̲o̲ ̲X̲?̲.̲ ̲T̲h̲e̲ ̲*e̲n̲d̲* ̲X̲ ̲o̲f̲ ̲t̲h̲e̲ ̲p̲a̲i̲r̲ ̲i̲s̲ ̲t̲h̲e̲ ̲o̲n̲e̲ ̲o̲c̲c̲u̲r̲r̲e̲n̲c̲e̲ ̲o̲f̲ ̲a̲ ̲w̲r̲i̲t̲e̲r̲ ̲o̲r̲ ̲a̲ ̲w̲r̲i̲t̲e̲r̲ ̲n̲a̲m̲e̲ ̲w̲i̲t̲h̲ ̲t̲h̲e̲ ̲i̲m̲a̲g̲e̲ ̲X̲,̲ ̲i̲n̲ ̲t̲h̲e̲ ̲g̲o̲a̲l̲s̲,̲ ̲t̲h̲e̲ ̲m̲e̲s̲s̲a̲g̲e̲s̲ ̲a̲n̲d̲ ̲t̲h̲e̲ ̲h̲e̲l̲d̲ ̲a̲s̲s̲i̲g̲n̲m̲e̲n̲t̲s̲ ̲o̲f̲ ̲t̲h̲e̲ ̲a̲g̲e̲n̲t̲s̲.̲ ̲T̲h̲e̲ ̲e̲n̲d̲ ̲X̲?̲ ̲i̲s̲ ̲t̲h̲e̲ ̲o̲n̲e̲ ̲o̲c̲c̲u̲r̲r̲e̲n̲c̲e̲ ̲o̲f̲ ̲a̲ ̲r̲e̲a̲d̲e̲r̲ ̲o̲r̲ ̲a̲ ̲r̲e̲a̲d̲e̲r̲ ̲n̲a̲m̲e̲ ̲w̲i̲t̲h̲ ̲t̲h̲e̲ ̲i̲m̲a̲g̲e̲ ̲X̲?̲ ̲t̲h̲e̲r̲e̲,̲ ̲w̲h̲e̲r̲e̲ ̲t̲h̲e̲ ̲f̲i̲r̲s̲t̲ ̲a̲r̲g̲u̲m̲e̲n̲t̲ ̲o̲f̲ ̲a̲ ̲`g̲l̲o̲b̲a̲l̲_̲s̲e̲n̲d̲` ̲g̲o̲a̲l̲ ̲i̲s̲ ̲n̲o̲t̲ ̲c̲o̲u̲n̲t̲e̲d̲ ̲i̲f̲ ̲G̲l̲o̲b̲a̲l̲i̲z̲e̲ ̲o̲r̲ ̲L̲o̲c̲a̲l̲i̲z̲e̲ ̲s̲p̲a̲w̲n̲e̲d̲ ̲t̲h̲e̲ ̲g̲o̲a̲l̲ ̲f̲o̲r̲ ̲t̲h̲i̲s̲ ̲r̲e̲a̲d̲e̲r̲.̲ ̲T̲h̲e̲ ̲c̲o̲p̲i̲e̲s̲ ̲o̲f̲ ̲a̲ ̲v̲a̲l̲u̲e̲ ̲f̲o̲r̲ ̲a̲ ̲r̲e̲a̲d̲e̲r̲ ̲n̲a̲m̲e̲ ̲c̲o̲u̲n̲t̲ ̲a̲s̲ ̲o̲n̲e̲ ̲m̲e̲s̲s̲a̲g̲e̲ ̲u̲n̲t̲i̲l̲ ̲o̲n̲e̲ ̲o̲f̲ ̲t̲h̲e̲m̲ ̲i̲s̲ ̲a̲p̲p̲l̲i̲e̲d̲,̲ ̲a̲n̲d̲ ̲a̲s̲ ̲n̲o̲n̲e̲ ̲a̲f̲t̲e̲r̲ ̲t̲h̲a̲t̲,̲ ̲s̲i̲n̲c̲e̲ ̲o̲n̲e̲ ̲a̲g̲e̲n̲t̲ ̲h̲a̲s̲ ̲t̲h̲e̲ ̲e̲n̲t̲r̲y̲ ̲f̲o̲r̲ ̲t̲h̲e̲ ̲n̲a̲m̲e̲.̲ ̲W̲e̲ ̲s̲h̲o̲w̲ ̲t̲h̲a̲t̲ ̲a̲t̲ ̲e̲a̲c̲h̲ ̲t̲i̲m̲e̲ ̲t̲h̲e̲r̲e̲ ̲i̲s̲ ̲o̲n̲e̲ ̲l̲o̲c̲a̲l̲ ̲p̲a̲i̲r̲ ̲(̲H̲,̲ ̲H̲?̲)̲ ̲o̲f̲ ̲o̲n̲e̲ ̲a̲g̲e̲n̲t̲ ̲a̲,̲ ̲t̲h̲e̲ ̲*h̲o̲m̲e̲* ̲o̲f̲ ̲t̲h̲e̲ ̲p̲a̲i̲r̲,̲ ̲s̲u̲c̲h̲ ̲t̲h̲a̲t̲:̲  
-̲ ̲T̲h̲e̲ ̲e̲n̲d̲ ̲X̲ ̲i̲s̲ ̲H̲,̲ ̲o̲r̲ ̲i̲t̲ ̲i̲s̲ ̲*a̲w̲a̲y̲*:̲ ̲i̲t̲ ̲i̲s̲ ̲a̲ ̲n̲a̲m̲e̲ ̲_̲w̲(̲a̲,̲j̲)̲,̲ ̲o̲r̲ ̲a̲ ̲l̲o̲c̲a̲l̲ ̲w̲r̲i̲t̲e̲r̲ ̲w̲i̲t̲h̲ ̲t̲h̲e̲ ̲r̲e̲c̲o̲r̲d̲ ̲f̲o̲r̲ ̲t̲h̲i̲s̲ ̲n̲a̲m̲e̲,̲ ̲a̲t̲ ̲a̲n̲ ̲a̲g̲e̲n̲t̲ ̲t̲h̲a̲t̲ ̲i̲s̲ ̲n̲o̲t̲ ̲a̲.̲ ̲I̲f̲ ̲i̲t̲ ̲i̲s̲ ̲a̲w̲a̲y̲,̲ ̲a̲ ̲h̲a̲s̲ ̲t̲h̲e̲ ̲e̲n̲t̲r̲y̲ ̲o̲f̲ ̲H̲ ̲a̲t̲ ̲i̲n̲d̲e̲x̲ ̲j̲.̲  
-̲ ̲T̲h̲e̲ ̲e̲n̲d̲ ̲X̲?̲ ̲i̲s̲ ̲H̲?̲,̲ ̲o̲r̲ ̲i̲t̲ ̲i̲s̲ ̲a̲w̲a̲y̲:̲ ̲i̲t̲ ̲i̲s̲ ̲a̲ ̲n̲a̲m̲e̲ ̲_̲r̲(̲a̲,̲j̲)̲,̲ ̲o̲r̲ ̲a̲ ̲l̲o̲c̲a̲l̲ ̲r̲e̲a̲d̲e̲r̲ ̲w̲h̲o̲s̲e̲ ̲w̲r̲i̲t̲e̲r̲ ̲h̲a̲s̲ ̲t̲h̲e̲ ̲e̲n̲t̲r̲y̲ ̲f̲o̲r̲ ̲t̲h̲i̲s̲ ̲n̲a̲m̲e̲,̲ ̲a̲t̲ ̲a̲n̲ ̲a̲g̲e̲n̲t̲ ̲t̲h̲a̲t̲ ̲i̲s̲ ̲n̲o̲t̲ ̲a̲.̲ ̲I̲f̲ ̲i̲t̲ ̲i̲s̲ ̲a̲w̲a̲y̲,̲ ̲a̲ ̲h̲a̲s̲ ̲t̲h̲e̲ ̲g̲o̲a̲l̲ ̲`g̲l̲o̲b̲a̲l̲_̲s̲e̲n̲d̲` ̲o̲f̲ ̲H̲?̲ ̲f̲o̲r̲ ̲_̲r̲(̲a̲,̲j̲)̲.̲  
-̲ ̲I̲f̲ ̲b̲o̲t̲h̲ ̲e̲n̲d̲s̲ ̲a̲r̲e̲ ̲a̲w̲a̲y̲,̲ ̲t̲h̲e̲y̲ ̲h̲a̲v̲e̲ ̲o̲n̲e̲ ̲i̲n̲d̲e̲x̲ ̲j̲,̲ ̲a̲n̲d̲ ̲t̲h̲e̲y̲ ̲a̲r̲e̲ ̲n̲o̲t̲ ̲l̲o̲c̲a̲l̲ ̲v̲a̲r̲i̲a̲b̲l̲e̲s̲ ̲o̲f̲ ̲o̲n̲e̲ ̲a̲g̲e̲n̲t̲.̲  
A̲ ̲n̲e̲w̲ ̲p̲a̲i̲r̲ ̲i̲s̲ ̲i̲t̲s̲ ̲o̲w̲n̲ ̲h̲o̲m̲e̲.̲ ̲μ̲ ̲m̲o̲v̲e̲s̲ ̲a̲n̲ ̲e̲n̲d̲ ̲f̲r̲o̲m̲ ̲p̲l̲a̲c̲e̲ ̲t̲o̲ ̲p̲l̲a̲c̲e̲ ̲w̲i̲t̲h̲i̲n̲ ̲a̲n̲ ̲a̲g̲e̲n̲t̲.̲ ̲G̲l̲o̲b̲a̲l̲i̲z̲e̲ ̲g̲i̲v̲e̲s̲ ̲a̲n̲ ̲e̲n̲d̲ ̲t̲h̲a̲t̲ ̲i̲s̲ ̲a̲t̲ ̲h̲o̲m̲e̲ ̲a̲ ̲n̲a̲m̲e̲ ̲o̲f̲ ̲t̲h̲e̲ ̲h̲o̲m̲e̲,̲ ̲w̲i̲t̲h̲ ̲t̲h̲e̲ ̲i̲n̲d̲e̲x̲ ̲o̲f̲ ̲t̲h̲e̲ ̲o̲t̲h̲e̲r̲ ̲e̲n̲d̲ ̲i̲f̲ ̲t̲h̲i̲s̲ ̲i̲s̲ ̲a̲w̲a̲y̲,̲ ̲a̲n̲d̲ ̲o̲t̲h̲e̲r̲w̲i̲s̲e̲ ̲w̲i̲t̲h̲ ̲a̲ ̲n̲e̲w̲ ̲i̲n̲d̲e̲x̲.̲ ̲S̲o̲ ̲t̲h̲e̲ ̲n̲a̲m̲e̲s̲ ̲_̲w̲(̲a̲,̲j̲)̲ ̲a̲n̲d̲ ̲_̲r̲(̲a̲,̲j̲)̲ ̲a̲r̲e̲ ̲o̲f̲ ̲o̲n̲e̲ ̲p̲a̲i̲r̲.̲ ̲I̲t̲ ̲g̲i̲v̲e̲s̲ ̲a̲n̲ ̲e̲n̲d̲ ̲t̲h̲a̲t̲ ̲i̲s̲ ̲a̲w̲a̲y̲ ̲t̲h̲e̲ ̲n̲a̲m̲e̲ ̲t̲h̲a̲t̲ ̲i̲t̲ ̲h̲a̲d̲.̲ ̲L̲o̲c̲a̲l̲i̲z̲e̲ ̲m̲a̲k̲e̲s̲ ̲a̲n̲ ̲e̲n̲d̲ ̲t̲h̲a̲t̲ ̲c̲o̲m̲e̲s̲ ̲t̲o̲ ̲a̲n̲o̲t̲h̲e̲r̲ ̲a̲g̲e̲n̲t̲ ̲t̲h̲a̲n̲ ̲a̲ ̲a̲ ̲l̲o̲c̲a̲l̲ ̲v̲a̲r̲i̲a̲b̲l̲e̲ ̲w̲i̲t̲h̲ ̲a̲ ̲r̲e̲c̲o̲r̲d̲ ̲o̲r̲ ̲a̲n̲ ̲e̲n̲t̲r̲y̲ ̲f̲o̲r̲ ̲i̲t̲s̲ ̲n̲a̲m̲e̲.̲ ̲I̲f̲ ̲t̲h̲e̲ ̲o̲t̲h̲e̲r̲ ̲e̲n̲d̲ ̲i̲s̲ ̲a̲ ̲l̲o̲c̲a̲l̲ ̲v̲a̲r̲i̲a̲b̲l̲e̲ ̲o̲f̲ ̲t̲h̲e̲ ̲s̲a̲m̲e̲ ̲a̲g̲e̲n̲t̲ ̲b̲,̲ ̲t̲h̲e̲n̲ ̲b̲ ̲h̲a̲s̲ ̲t̲h̲e̲ ̲e̲n̲t̲r̲y̲ ̲o̲r̲ ̲t̲h̲e̲ ̲g̲o̲a̲l̲ ̲f̲o̲r̲ ̲t̲h̲e̲ ̲n̲a̲m̲e̲ ̲w̲i̲t̲h̲ ̲t̲h̲e̲ ̲s̲a̲m̲e̲ ̲i̲n̲d̲e̲x̲.̲ ̲T̲h̲e̲ ̲a̲r̲g̲u̲m̲e̲n̲t̲ ̲o̲f̲ ̲t̲h̲e̲ ̲g̲o̲a̲l̲ ̲i̲s̲ ̲i̲t̲s̲ ̲f̲i̲r̲s̲t̲ ̲r̲e̲a̲d̲e̲r̲,̲ ̲s̲i̲n̲c̲e̲ ̲X̲ ̲i̲s̲ ̲n̲o̲t̲ ̲a̲s̲s̲i̲g̲n̲e̲d̲.̲ ̲S̲o̲ ̲b̲ ̲j̲o̲i̲n̲s̲ ̲t̲h̲e̲ ̲t̲w̲o̲ ̲e̲n̲d̲s̲ ̲i̲n̲ ̲o̲n̲e̲ ̲l̲o̲c̲a̲l̲ ̲p̲a̲i̲r̲,̲ ̲a̲n̲d̲ ̲t̲h̲i̲s̲ ̲p̲a̲i̲r̲ ̲i̲s̲ ̲t̲h̲e̲ ̲h̲o̲m̲e̲ ̲f̲r̲o̲m̲ ̲t̲h̲e̲n̲ ̲o̲n̲.̲ ̲I̲f̲ ̲a̲n̲ ̲e̲n̲d̲ ̲c̲o̲m̲e̲s̲ ̲t̲o̲ ̲a̲,̲ ̲t̲h̲e̲n̲ ̲a̲ ̲h̲a̲s̲ ̲t̲h̲e̲ ̲e̲n̲t̲r̲y̲ ̲o̲r̲ ̲t̲h̲e̲ ̲g̲o̲a̲l̲ ̲f̲o̲r̲ ̲i̲t̲,̲ ̲a̲n̲d̲ ̲t̲h̲e̲ ̲j̲o̲i̲n̲ ̲p̲u̲t̲s̲ ̲H̲ ̲o̲r̲ ̲H̲?̲ ̲i̲n̲ ̲t̲h̲e̲ ̲p̲l̲a̲c̲e̲ ̲o̲f̲ ̲i̲t̲s̲ ̲n̲a̲m̲e̲.̲ ̲A̲ ̲j̲o̲i̲n̲ ̲m̲a̲y̲ ̲a̲l̲s̲o̲ ̲p̲u̲t̲ ̲t̲h̲e̲ ̲a̲r̲g̲u̲m̲e̲n̲t̲ ̲V̲?̲ ̲o̲f̲ ̲a̲ ̲g̲o̲a̲l̲ ̲i̲n̲ ̲t̲h̲e̲ ̲p̲l̲a̲c̲e̲ ̲o̲f̲ ̲a̲ ̲n̲a̲m̲e̲ ̲o̲f̲ ̲a̲n̲o̲t̲h̲e̲r̲ ̲p̲a̲i̲r̲,̲ ̲w̲h̲o̲s̲e̲ ̲w̲r̲i̲t̲e̲r̲ ̲w̲a̲s̲ ̲a̲s̲s̲i̲g̲n̲e̲d̲ ̲V̲?̲.̲ ̲T̲h̲i̲s̲ ̲m̲o̲v̲e̲s̲ ̲t̲h̲e̲ ̲e̲n̲d̲ ̲V̲?̲ ̲w̲i̲t̲h̲i̲n̲ ̲a̲n̲ ̲a̲g̲e̲n̲t̲.̲ ̲T̲h̲e̲ ̲m̲e̲s̲s̲a̲g̲e̲s̲ ̲g̲o̲n̲e̲ ̲o̲f̲ ̲a̲ ̲j̲o̲i̲n̲ ̲r̲e̲m̲o̲v̲e̲ ̲a̲t̲ ̲t̲h̲e̲ ̲o̲l̲d̲ ̲h̲o̲m̲e̲ ̲t̲h̲e̲ ̲e̲n̲t̲r̲y̲ ̲a̲n̲d̲ ̲t̲h̲e̲ ̲g̲o̲a̲l̲ ̲o̲f̲ ̲a̲ ̲p̲a̲i̲r̲ ̲t̲h̲a̲t̲ ̲h̲a̲s̲ ̲n̲o̲ ̲e̲n̲d̲ ̲t̲h̲e̲r̲e̲.̲ ̲N̲o̲ ̲o̲t̲h̲e̲r̲ ̲t̲r̲a̲n̲s̲i̲t̲i̲o̲n̲ ̲c̲h̲a̲n̲g̲e̲s̲ ̲a̲n̲ ̲e̲n̲d̲.̲  
L̲e̲t̲ ̲t̲h̲e̲ ̲g̲o̲a̲l̲s̲ ̲o̲f̲ ̲p̲ ̲h̲a̲v̲e̲ ̲V̲ ̲a̲n̲d̲ ̲V̲'̲?̲ ̲a̲s̲ ̲i̲n̲ ̲t̲h̲e̲ ̲c̲l̲a̲i̲m̲,̲ ̲a̲n̲d̲ ̲l̲e̲t̲ ̲X̲ ̲b̲e̲ ̲t̲h̲e̲ ̲i̲m̲a̲g̲e̲ ̲o̲f̲ ̲V̲.̲ ̲X̲?̲ ̲h̲a̲s̲ ̲n̲o̲ ̲a̲s̲s̲i̲g̲n̲m̲e̲n̲t̲,̲ ̲s̲i̲n̲c̲e̲ ̲V̲ ̲i̲s̲ ̲n̲o̲t̲ ̲a̲s̲s̲i̲g̲n̲e̲d̲ ̲a̲n̲d̲ ̲X̲ ̲h̲a̲s̲ ̲o̲n̲e̲ ̲o̲c̲c̲u̲r̲r̲e̲n̲c̲e̲.̲ ̲V̲ ̲a̲n̲d̲ ̲V̲'̲?̲ ̲a̲r̲e̲ ̲t̲h̲e̲ ̲t̲w̲o̲ ̲e̲n̲d̲s̲.̲ ̲B̲o̲t̲h̲ ̲a̲r̲e̲ ̲l̲o̲c̲a̲l̲ ̲v̲a̲r̲i̲a̲b̲l̲e̲s̲ ̲o̲f̲ ̲p̲,̲ ̲s̲o̲ ̲t̲h̲e̲y̲ ̲a̲r̲e̲ ̲n̲o̲t̲ ̲b̲o̲t̲h̲ ̲a̲w̲a̲y̲.̲ ̲I̲f̲ ̲o̲n̲e̲ ̲o̲f̲ ̲t̲h̲e̲m̲ ̲w̲e̲r̲e̲ ̲a̲w̲a̲y̲ ̲a̲n̲d̲ ̲t̲h̲e̲ ̲o̲t̲h̲e̲r̲ ̲n̲o̲t̲,̲ ̲t̲h̲e̲n̲ ̲p̲ ̲w̲o̲u̲l̲d̲ ̲n̲o̲t̲ ̲b̲e̲ ̲a̲,̲ ̲b̲y̲ ̲t̲h̲e̲ ̲f̲i̲r̲s̲t̲,̲ ̲a̲n̲d̲ ̲w̲o̲u̲l̲d̲ ̲b̲e̲ ̲a̲,̲ ̲b̲y̲ ̲t̲h̲e̲ ̲s̲e̲c̲o̲n̲d̲.̲ ̲S̲o̲ ̲V̲ ̲=̲ ̲H̲ ̲a̲n̲d̲ ̲V̲'̲?̲ ̲=̲ ̲H̲?̲.̲  
*T̲h̲e̲ ̲f̲i̲r̲s̲t̲ ̲t̲w̲o̲ ̲s̲t̲e̲p̲s̲ ̲o̲f̲ ̲π̲.̲* ̲W̲e̲ ̲s̲h̲o̲w̲ ̲t̲h̲a̲t̲ ̲t̲h̲e̲ ̲t̲r̲a̲n̲s̲a̲c̲t̲i̲o̲n̲s̲ ̲o̲f̲ ̲s̲t̲e̲p̲s̲ ̲1̲ ̲a̲n̲d̲ ̲2̲ ̲a̲r̲e̲ ̲e̲n̲a̲b̲l̲e̲d̲.̲ ̲W̲e̲ ̲s̲h̲o̲w̲ ̲t̲h̲a̲t̲ ̲a̲f̲t̲e̲r̲ ̲t̲h̲e̲m̲ ̲t̲h̲e̲ ̲g̲o̲a̲l̲s̲ ̲i̲n̲ ̲m̲a̲G̲L̲P̲ ̲a̲r̲e̲ ̲a̲s̲ ̲i̲n̲ ̲c̲l̲a̲i̲m̲ ̲1̲,̲ ̲b̲u̲t̲ ̲t̲h̲a̲t̲ ̲r̲e̲a̲d̲e̲r̲s̲ ̲a̲n̲d̲ ̲r̲e̲a̲d̲e̲r̲ ̲n̲a̲m̲e̲s̲ ̲t̲h̲a̲t̲ ̲t̲ ̲r̲e̲p̲l̲a̲c̲e̲d̲ ̲a̲r̲e̲ ̲s̲t̲i̲l̲l̲ ̲i̲n̲ ̲t̲h̲e̲i̲r̲ ̲p̲l̲a̲c̲e̲s̲.̲  
-̲ ̲*S̲t̲a̲r̲t̲.̲* ̲T̲h̲e̲ ̲t̲w̲o̲ ̲p̲u̲t̲ ̲t̲h̲e̲ ̲s̲a̲m̲e̲ ̲g̲o̲a̲l̲s̲,̲ ̲w̲i̲t̲h̲ ̲N̲ₚ̲ ̲o̲f̲ ̲t̲h̲e̲ ̲e̲n̲t̲r̲y̲ ̲a̲t̲ ̲i̲n̲d̲e̲x̲ ̲0̲ ̲i̲n̲ ̲t̲h̲e̲ ̲g̲o̲a̲l̲ ̲`n̲e̲t̲w̲o̲r̲k̲`.̲  
-̲ ̲*R̲e̲d̲u̲c̲e̲ ̲o̲f̲ ̲A̲ ̲w̲i̲t̲h̲ ̲C̲,̲ ̲A̲ ̲n̲o̲ ̲`̲g̲l̲o̲b̲a̲l̲_̲s̲e̲n̲d̲`̲ ̲o̲r̲ ̲`̲s̲e̲n̲d̲_̲t̲o̲_̲n̲e̲t̲`̲ ̲g̲o̲a̲l̲.̲* ̲A̲ ̲i̲s̲ ̲i̲n̲ ̲n̲o̲ ̲l̲a̲t̲e̲r̲ ̲c̲o̲n̲f̲i̲g̲u̲r̲a̲t̲i̲o̲n̲,̲ ̲s̲o̲ ̲n̲o̲ ̲r̲e̲a̲d̲e̲r̲ ̲o̲f̲ ̲i̲t̲ ̲s̲t̲a̲y̲s̲.̲ ̲B̲y̲ ̲c̲l̲a̲i̲m̲ ̲1̲ ̲t̲h̲e̲ ̲i̲m̲a̲g̲e̲ ̲o̲f̲ ̲A̲ ̲i̲s̲ ̲a̲ ̲g̲o̲a̲l̲ ̲o̲f̲ ̲π̲(̲r̲'̲ᵢ̲)̲.̲ ̲I̲t̲ ̲h̲a̲s̲ ̲a̲ ̲w̲r̲i̲t̲e̲r̲ ̲i̲n̲ ̲t̲h̲e̲ ̲p̲l̲a̲c̲e̲ ̲o̲f̲ ̲e̲a̲c̲h̲ ̲w̲r̲i̲t̲e̲r̲ ̲o̲f̲ ̲A̲ ̲a̲n̲d̲ ̲a̲ ̲r̲e̲a̲d̲e̲r̲ ̲i̲n̲ ̲t̲h̲e̲ ̲p̲l̲a̲c̲e̲ ̲o̲f̲ ̲e̲a̲c̲h̲ ̲r̲e̲a̲d̲e̲r̲.̲ ̲B̲y̲ ̲S̲O̲ ̲n̲o̲ ̲v̲a̲r̲i̲a̲b̲l̲e̲ ̲o̲c̲c̲u̲r̲s̲ ̲t̲w̲i̲c̲e̲ ̲i̲n̲ ̲A̲,̲ ̲o̲r̲ ̲t̲w̲i̲c̲e̲ ̲i̲n̲ ̲i̲t̲s̲ ̲i̲m̲a̲g̲e̲ ̲(̲P̲r̲o̲p̲o̲s̲i̲t̲i̲o̲n̲ ̲(̲m̲a̲G̲L̲P̲ ̲S̲O̲ ̲P̲r̲e̲s̲e̲r̲v̲a̲t̲i̲o̲n̲)̲)̲.̲ ̲S̲o̲ ̲w̲i̲t̲h̲ ̲e̲a̲c̲h̲ ̲c̲l̲a̲u̲s̲e̲ ̲t̲h̲e̲ ̲r̲e̲d̲u̲c̲t̲i̲o̲n̲s̲ ̲o̲f̲ ̲t̲h̲e̲ ̲t̲w̲o̲ ̲b̲o̲t̲h̲ ̲s̲u̲c̲c̲e̲e̲d̲,̲ ̲b̲o̲t̲h̲ ̲s̲u̲s̲p̲e̲n̲d̲ ̲o̲r̲ ̲b̲o̲t̲h̲ ̲f̲a̲i̲l̲,̲ ̲a̲n̲d̲ ̲C̲ ̲i̲s̲ ̲t̲h̲e̲ ̲f̲i̲r̲s̲t̲ ̲c̲l̲a̲u̲s̲e̲ ̲w̲i̲t̲h̲ ̲w̲h̲i̲c̲h̲ ̲t̲h̲e̲ ̲r̲e̲d̲u̲c̲t̲i̲o̲n̲ ̲o̲f̲ ̲t̲h̲e̲ ̲i̲m̲a̲g̲e̲ ̲s̲u̲c̲c̲e̲e̲d̲s̲.̲ ̲T̲h̲e̲ ̲w̲r̲i̲t̲e̲r̲ ̲m̲g̲u̲ ̲i̲s̲ ̲a̲c̲y̲c̲l̲i̲c̲,̲ ̲a̲n̲d̲ ̲s̲o̲ ̲a̲r̲e̲ ̲t̲h̲e̲ ̲a̲s̲s̲i̲g̲n̲m̲e̲n̲t̲s̲,̲ ̲s̲i̲n̲c̲e̲ ̲r̲'̲ ̲i̲s̲ ̲a̲c̲y̲c̲l̲i̲c̲.̲ ̲T̲h̲e̲ ̲v̲a̲r̲i̲a̲b̲l̲e̲s̲ ̲o̲f̲ ̲t̲h̲e̲ ̲r̲e̲n̲a̲m̲e̲d̲ ̲c̲l̲a̲u̲s̲e̲ ̲a̲r̲e̲ ̲n̲e̲w̲ ̲i̲n̲ ̲r̲'̲,̲ ̲s̲o̲ ̲t̲h̲e̲y̲ ̲a̲r̲e̲ ̲f̲r̲e̲s̲h̲ ̲i̲n̲ ̲m̲a̲G̲L̲P̲.̲ ̲S̲o̲ ̲m̲a̲G̲L̲P̲ ̲h̲a̲s̲ ̲t̲h̲e̲ ̲R̲e̲d̲u̲c̲e̲.̲ ̲T̲h̲e̲ ̲n̲e̲w̲ ̲g̲o̲a̲l̲s̲ ̲i̲n̲ ̲m̲a̲G̲L̲P̲ ̲h̲a̲v̲e̲ ̲t̲h̲e̲ ̲v̲a̲l̲u̲e̲s̲ ̲o̲f̲ ̲t̲h̲e̲ ̲h̲e̲a̲d̲ ̲w̲r̲i̲t̲e̲r̲s̲ ̲a̲p̲p̲l̲i̲e̲d̲,̲ ̲a̲s̲ ̲μ̲ ̲a̲p̲p̲l̲i̲e̲s̲ ̲t̲h̲e̲m̲.̲ ̲L̲e̲t̲ ̲t̲ ̲a̲s̲s̲i̲g̲n̲ ̲a̲ ̲w̲r̲i̲t̲e̲r̲ ̲V̲ ̲o̲f̲ ̲A̲ ̲w̲i̲t̲h̲ ̲t̲h̲e̲ ̲i̲m̲a̲g̲e̲ ̲X̲.̲ ̲I̲f̲ ̲A̲ ̲h̲a̲s̲ ̲a̲ ̲r̲e̲a̲d̲e̲r̲ ̲w̲i̲t̲h̲ ̲t̲h̲e̲ ̲i̲m̲a̲g̲e̲ ̲X̲?̲,̲ ̲i̲t̲ ̲i̲s̲ ̲V̲?̲,̲ ̲b̲y̲ ̲c̲l̲a̲i̲m̲ ̲3̲.̲ ̲μ̲ ̲r̲e̲p̲l̲a̲c̲e̲s̲ ̲V̲?̲,̲ ̲a̲n̲d̲ ̲t̲h̲e̲ ̲R̲e̲d̲u̲c̲e̲ ̲i̲n̲ ̲m̲a̲G̲L̲P̲ ̲r̲e̲p̲l̲a̲c̲e̲s̲ ̲X̲?̲.̲ ̲T̲h̲e̲ ̲a̲s̲s̲i̲g̲n̲m̲e̲n̲t̲s̲ ̲t̲h̲a̲t̲ ̲i̲t̲ ̲a̲d̲d̲s̲ ̲t̲o̲ ̲σ̲ₚ̲ ̲a̲r̲e̲ ̲t̲h̲o̲s̲e̲ ̲t̲h̲a̲t̲ ̲t̲ ̲a̲d̲d̲s̲ ̲t̲o̲ ̲t̲h̲e̲ ̲a̲s̲s̲i̲g̲n̲m̲e̲n̲t̲s̲ ̲o̲f̲ ̲r̲'̲.̲ ̲T̲h̲e̲ ̲g̲o̲a̲l̲s̲ ̲o̲f̲ ̲b̲o̲d̲y̲ ̲k̲e̲r̲n̲e̲l̲s̲ ̲a̲r̲e̲ ̲i̲n̲ ̲t̲h̲e̲ ̲r̲e̲s̲o̲l̲v̲e̲n̲t̲ ̲o̲f̲ ̲n̲e̲i̲t̲h̲e̲r̲.̲  
-̲ ̲*S̲u̲s̲p̲e̲n̲d̲ ̲a̲n̲d̲ ̲F̲a̲i̲l̲* ̲m̲o̲v̲e̲ ̲a̲ ̲g̲o̲a̲l̲ ̲o̲f̲ ̲p̲ ̲f̲r̲o̲m̲ ̲t̲h̲e̲ ̲q̲u̲e̲u̲e̲ ̲t̲o̲ ̲S̲ₚ̲ ̲o̲r̲ ̲t̲o̲ ̲F̲ₚ̲,̲ ̲a̲n̲d̲ ̲i̲t̲ ̲s̲t̲a̲y̲s̲ ̲a̲ ̲g̲o̲a̲l̲ ̲o̲f̲ ̲p̲.̲  
-̲ ̲*R̲e̲d̲u̲c̲e̲ ̲o̲f̲ ̲a̲ ̲`̲g̲l̲o̲b̲a̲l̲_̲s̲e̲n̲d̲`̲ ̲g̲o̲a̲l̲.̲* ̲T̲h̲e̲ ̲g̲o̲a̲l̲s̲ ̲o̲f̲ ̲p̲ ̲s̲t̲a̲y̲ ̲a̲s̲ ̲t̲h̲e̲y̲ ̲a̲r̲e̲.̲  
-̲ ̲*R̲e̲d̲u̲c̲e̲ ̲o̲f̲ ̲`̲s̲e̲n̲d̲_̲t̲o̲_̲n̲e̲t̲`̲.̲* ̲I̲t̲ ̲m̲o̲v̲e̲s̲ ̲t̲h̲e̲ ̲f̲i̲r̲s̲t̲ ̲m̲e̲s̲s̲a̲g̲e̲ ̲o̲f̲ ̲i̲t̲s̲ ̲a̲r̲g̲u̲m̲e̲n̲t̲ ̲t̲o̲ ̲M̲ₚ̲,̲ ̲u̲n̲d̲e̲r̲ ̲a̲ ̲s̲e̲r̲i̲a̲l̲ ̲l̲a̲r̲g̲e̲r̲ ̲t̲h̲a̲n̲ ̲t̲h̲o̲s̲e̲ ̲o̲f̲ ̲t̲h̲e̲ ̲c̲o̲l̲d̲ ̲c̲a̲l̲l̲s̲ ̲i̲n̲ ̲M̲ₚ̲,̲ ̲a̲n̲d̲ ̲r̲e̲p̲l̲a̲c̲e̲s̲ ̲t̲h̲e̲ ̲v̲a̲r̲i̲a̲b̲l̲e̲s̲ ̲o̲f̲ ̲t̲h̲e̲ ̲m̲e̲s̲s̲a̲g̲e̲ ̲b̲y̲ ̲n̲a̲m̲e̲s̲ ̲w̲i̲t̲h̲ ̲t̲h̲e̲ ̲s̲a̲m̲e̲ ̲i̲m̲a̲g̲e̲s̲.̲ ̲S̲o̲ ̲t̲h̲e̲ ̲i̲m̲a̲g̲e̲ ̲o̲f̲ ̲`n̲e̲t̲w̲o̲r̲k̲`(̲S̲,̲N̲ₚ̲)̲ ̲s̲t̲a̲y̲s̲ ̲a̲s̲ ̲i̲t̲ ̲i̲s̲.̲  
-̲ ̲*I̲n̲p̲u̲t̲.̲* ̲X̲ ̲o̲c̲c̲u̲r̲s̲ ̲i̲n̲ ̲t̲h̲e̲ ̲g̲o̲a̲l̲ ̲`p̲e̲r̲s̲o̲n̲` ̲o̲f̲ ̲p̲ ̲i̲n̲ ̲r̲'̲ᵢ̲,̲ ̲a̲n̲d̲ ̲s̲o̲ ̲i̲t̲s̲ ̲i̲m̲a̲g̲e̲ ̲o̲c̲c̲u̲r̲s̲ ̲i̲n̲ ̲t̲h̲i̲s̲ ̲g̲o̲a̲l̲ ̲i̲n̲ ̲π̲(̲r̲'̲ᵢ̲)̲.̲ ̲T̲h̲e̲ ̲t̲w̲o̲ ̲t̲r̲a̲n̲s̲a̲c̲t̲i̲o̲n̲s̲ ̲r̲e̲p̲l̲a̲c̲e̲ ̲i̲t̲ ̲b̲y̲ ̲t̲h̲e̲ ̲s̲a̲m̲e̲ ̲t̲e̲r̲m̲,̲ ̲a̲n̲d̲ ̲a̲d̲d̲ ̲t̲h̲e̲ ̲s̲a̲m̲e̲ ̲a̲s̲s̲i̲g̲n̲m̲e̲n̲t̲.̲  
-̲ ̲*S̲e̲n̲d̲ ̲o̲f̲ ̲a̲ ̲c̲o̲l̲d̲ ̲c̲a̲l̲l̲ ̲m̲ ̲f̲r̲o̲m̲ ̲p̲ ̲t̲o̲ ̲q̲.̲* ̲T̲h̲e̲ ̲n̲a̲m̲e̲s̲ ̲i̲n̲ ̲m̲ ̲l̲e̲a̲v̲e̲ ̲t̲h̲e̲ ̲g̲o̲a̲l̲ ̲`n̲e̲t̲w̲o̲r̲k̲` ̲o̲f̲ ̲p̲,̲ ̲s̲o̲ ̲n̲o̲n̲e̲ ̲o̲f̲ ̲t̲h̲e̲m̲ ̲s̲t̲a̲y̲s̲.̲ ̲S̲o̲ ̲t̲h̲e̲ ̲i̲m̲a̲g̲e̲ ̲o̲f̲ ̲m̲ ̲i̲s̲ ̲i̲n̲ ̲t̲h̲e̲ ̲l̲i̲s̲t̲ ̲S̲ ̲o̲f̲ ̲t̲h̲i̲s̲ ̲g̲o̲a̲l̲ ̲i̲n̲ ̲π̲(̲r̲'̲ᵢ̲)̲.̲ ̲T̲h̲e̲ ̲m̲e̲s̲s̲a̲g̲e̲s̲ ̲b̲e̲f̲o̲r̲e̲ ̲i̲t̲ ̲a̲r̲e̲ ̲i̲n̲ ̲M̲ₚ̲,̲ ̲s̲o̲ ̲`s̲e̲n̲d̲_̲t̲o̲_̲n̲e̲t̲` ̲p̲a̲s̲s̲e̲d̲ ̲t̲h̲e̲m̲,̲ ̲a̲n̲d̲ ̲b̲y̲ ̲i̲t̲s̲ ̲g̲u̲a̲r̲d̲ ̲t̲h̲e̲i̲r̲ ̲f̲i̲r̲s̲t̲ ̲a̲r̲g̲u̲m̲e̲n̲t̲s̲ ̲a̲r̲e̲ ̲g̲r̲o̲u̲n̲d̲.̲ ̲s̲_̲q̲ ̲≠̲ ̲s̲₀̲,̲ ̲s̲o̲ ̲q̲ ̲h̲a̲s̲ ̲a̲ ̲g̲o̲a̲l̲ ̲`n̲e̲t̲w̲o̲r̲k̲`.̲ ̲S̲o̲ ̲m̲a̲G̲L̲P̲ ̲h̲a̲s̲ ̲t̲h̲e̲ ̲C̲o̲l̲d̲-̲c̲a̲l̲l̲.̲ ̲T̲h̲e̲ ̲t̲w̲o̲ ̲t̲r̲a̲n̲s̲a̲c̲t̲i̲o̲n̲s̲ ̲r̲e̲m̲o̲v̲e̲ ̲m̲ ̲f̲r̲o̲m̲ ̲t̲h̲e̲ ̲g̲o̲a̲l̲ ̲o̲f̲ ̲p̲,̲ ̲a̲n̲d̲ ̲r̲e̲p̲l̲a̲c̲e̲ ̲N̲_̲q̲ ̲b̲y̲ ̲t̲h̲e̲ ̲s̲a̲m̲e̲ ̲f̲r̲e̲s̲h̲ ̲w̲r̲i̲t̲e̲r̲ ̲i̲n̲ ̲t̲h̲e̲ ̲g̲o̲a̲l̲ ̲o̲f̲ ̲q̲.̲  
-̲ ̲*A̲ ̲r̲e̲p̲o̲r̲t̲* ̲r̲e̲p̲l̲a̲c̲e̲s̲ ̲N̲ₚ̲ ̲b̲y̲ ̲t̲h̲e̲ ̲s̲a̲m̲e̲ ̲f̲r̲e̲s̲h̲ ̲w̲r̲i̲t̲e̲r̲ ̲i̲n̲ ̲b̲o̲t̲h̲.̲  
-̲ ̲*E̲v̲e̲r̲y̲ ̲o̲t̲h̲e̲r̲ ̲S̲e̲n̲d̲* ̲l̲e̲a̲v̲e̲s̲ ̲t̲h̲e̲ ̲g̲o̲a̲l̲s̲ ̲o̲f̲ ̲t̲h̲e̲ ̲s̲e̲n̲d̲e̲r̲ ̲a̲s̲ ̲t̲h̲e̲y̲ ̲a̲r̲e̲,̲ ̲a̲n̲d̲ ̲c̲h̲a̲n̲g̲e̲s̲ ̲t̲h̲o̲s̲e̲ ̲o̲f̲ ̲t̲h̲e̲ ̲r̲e̲c̲e̲i̲v̲e̲r̲ ̲b̲y̲ ̲μ̲ ̲a̲n̲d̲ ̲b̲y̲ ̲i̲t̲s̲ ̲r̲e̲p̲o̲r̲t̲s̲.̲  
*S̲t̲e̲p̲ ̲3̲.̲* ̲A̲f̲t̲e̲r̲ ̲s̲t̲e̲p̲s̲ ̲1̲ ̲a̲n̲d̲ ̲2̲ ̲c̲o̲n̲s̲i̲d̲e̲r̲ ̲a̲ ̲p̲l̲a̲c̲e̲ ̲o̲f̲ ̲a̲ ̲g̲o̲a̲l̲ ̲o̲f̲ ̲q̲ ̲i̲n̲ ̲r̲'̲ᵢ̲₊̲₁̲ ̲t̲h̲a̲t̲ ̲h̲a̲s̲ ̲a̲ ̲t̲e̲r̲m̲ ̲u̲.̲ ̲I̲f̲ ̲t̲ ̲l̲e̲f̲t̲ ̲u̲ ̲i̲n̲ ̲t̲h̲e̲ ̲g̲o̲a̲l̲,̲ ̲c̲l̲a̲i̲m̲ ̲1̲ ̲h̲o̲l̲d̲s̲ ̲o̲f̲ ̲t̲h̲i̲s̲ ̲p̲l̲a̲c̲e̲:̲ ̲i̲f̲ ̲u̲ ̲s̲t̲a̲y̲e̲d̲ ̲b̲e̲f̲o̲r̲e̲,̲ ̲i̲t̲ ̲s̲t̲a̲y̲s̲ ̲n̲o̲w̲.̲ ̲O̲t̲h̲e̲r̲w̲i̲s̲e̲ ̲t̲ ̲p̲u̲t̲ ̲u̲ ̲i̲n̲ ̲t̲h̲e̲ ̲p̲l̲a̲c̲e̲ ̲o̲f̲ ̲a̲ ̲r̲e̲a̲d̲e̲r̲ ̲o̲r̲ ̲a̲ ̲r̲e̲a̲d̲e̲r̲ ̲n̲a̲m̲e̲ ̲t̲h̲a̲t̲ ̲d̲i̲d̲ ̲n̲o̲t̲ ̲s̲t̲a̲y̲,̲ ̲o̲r̲ ̲i̲n̲ ̲t̲h̲e̲ ̲p̲l̲a̲c̲e̲ ̲o̲f̲ ̲a̲ ̲p̲a̲r̲t̲ ̲o̲f̲ ̲i̲t̲s̲ ̲v̲a̲l̲u̲e̲.̲ ̲m̲a̲G̲L̲P̲ ̲h̲a̲s̲ ̲i̲n̲ ̲t̲h̲e̲ ̲p̲l̲a̲c̲e̲ ̲o̲f̲ ̲t̲h̲i̲s̲ ̲r̲e̲a̲d̲e̲r̲ ̲i̲t̲s̲ ̲i̲m̲a̲g̲e̲,̲ ̲a̲n̲d̲ ̲t̲h̲i̲s̲ ̲u̲n̲f̲o̲l̲d̲s̲ ̲t̲o̲ ̲t̲h̲e̲ ̲i̲m̲a̲g̲e̲ ̲o̲f̲ ̲w̲h̲a̲t̲ ̲t̲ ̲p̲u̲t̲ ̲t̲h̲e̲r̲e̲,̲ ̲b̲y̲ ̲c̲l̲a̲i̲m̲ ̲2̲.̲ ̲A̲ ̲C̲o̲m̲m̲u̲n̲i̲c̲a̲t̲e̲ ̲o̲f̲ ̲s̲t̲e̲p̲ ̲3̲ ̲k̲e̲e̲p̲s̲ ̲t̲h̲i̲s̲ ̲s̲o̲.̲  
L̲e̲t̲ ̲t̲h̲e̲ ̲p̲l̲a̲c̲e̲ ̲h̲a̲v̲e̲ ̲i̲n̲ ̲m̲a̲G̲L̲P̲ ̲a̲ ̲r̲e̲a̲d̲e̲r̲ ̲X̲?̲ ̲t̲h̲a̲t̲ ̲u̲n̲f̲o̲l̲d̲s̲ ̲t̲o̲ ̲t̲h̲e̲ ̲i̲m̲a̲g̲e̲ ̲o̲f̲ ̲u̲ ̲a̲n̲d̲ ̲i̲s̲ ̲n̲o̲t̲ ̲t̲h̲i̲s̲ ̲i̲m̲a̲g̲e̲.̲ ̲T̲h̲e̲n̲ ̲r̲'̲ ̲h̲a̲s̲ ̲a̲n̲ ̲a̲s̲s̲i̲g̲n̲m̲e̲n̲t̲ ̲{̲X̲?̲ ̲:̲=̲ ̲T̲}̲,̲ ̲a̲n̲d̲ ̲T̲ ̲u̲n̲f̲o̲l̲d̲s̲ ̲t̲o̲ ̲t̲h̲e̲ ̲i̲m̲a̲g̲e̲ ̲o̲f̲ ̲u̲.̲ ̲T̲h̲i̲s̲ ̲a̲s̲s̲i̲g̲n̲m̲e̲n̲t̲ ̲i̲s̲ ̲i̲n̲ ̲s̲o̲m̲e̲ ̲σ̲ₛ̲.̲ ̲T̲h̲e̲ ̲t̲r̲a̲n̲s̲a̲c̲t̲i̲o̲n̲ ̲t̲h̲a̲t̲ ̲m̲a̲d̲e̲ ̲i̲t̲ ̲a̲d̲d̲e̲d̲ ̲i̲t̲ ̲t̲o̲ ̲σ̲ₛ̲ ̲o̲f̲ ̲i̲t̲s̲ ̲a̲g̲e̲n̲t̲ ̲s̲.̲ ̲A̲ ̲C̲o̲m̲m̲u̲n̲i̲c̲a̲t̲e̲ ̲t̲a̲k̲e̲s̲ ̲i̲t̲ ̲o̲u̲t̲ ̲w̲h̲e̲n̲ ̲i̲t̲ ̲r̲e̲p̲l̲a̲c̲e̲s̲ ̲X̲?̲ ̲i̲n̲ ̲a̲ ̲g̲o̲a̲l̲.̲ ̲B̲y̲ ̲P̲r̲o̲p̲o̲s̲i̲t̲i̲o̲n̲ ̲(̲m̲a̲G̲L̲P̲ ̲S̲O̲ ̲P̲r̲e̲s̲e̲r̲v̲a̲t̲i̲o̲n̲)̲ ̲t̲h̲i̲s̲ ̲i̲s̲ ̲t̲h̲e̲ ̲o̲n̲e̲ ̲o̲c̲c̲u̲r̲r̲e̲n̲c̲e̲ ̲o̲f̲ ̲X̲?̲ ̲i̲n̲ ̲t̲h̲e̲ ̲g̲o̲a̲l̲s̲ ̲a̲n̲d̲ ̲i̲n̲ ̲t̲h̲e̲ ̲t̲e̲r̲m̲s̲ ̲o̲f̲ ̲t̲h̲e̲ ̲p̲e̲n̲d̲i̲n̲g̲ ̲a̲s̲s̲i̲g̲n̲m̲e̲n̲t̲s̲,̲ ̲a̲n̲d̲ ̲a̲f̲t̲e̲r̲ ̲i̲t̲ ̲X̲?̲ ̲o̲c̲c̲u̲r̲s̲ ̲i̲n̲ ̲n̲o̲n̲e̲.̲ ̲A̲s̲ ̲X̲?̲ ̲o̲c̲c̲u̲r̲s̲ ̲i̲n̲ ̲a̲ ̲g̲o̲a̲l̲,̲ ̲t̲h̲e̲ ̲a̲s̲s̲i̲g̲n̲m̲e̲n̲t̲ ̲i̲s̲ ̲s̲t̲i̲l̲l̲ ̲i̲n̲ ̲σ̲ₛ̲.̲ ̲S̲o̲ ̲C̲o̲m̲m̲u̲n̲i̲c̲a̲t̲e̲ ̲s̲ ̲t̲o̲ ̲q̲ ̲o̲f̲ ̲{̲X̲?̲ ̲:̲=̲ ̲T̲}̲ ̲i̲s̲ ̲e̲n̲a̲b̲l̲e̲d̲.̲ ̲I̲t̲ ̲p̲u̲t̲s̲ ̲T̲ ̲i̲n̲ ̲t̲h̲e̲ ̲p̲l̲a̲c̲e̲ ̲o̲f̲ ̲X̲?̲,̲ ̲a̲n̲d̲ ̲T̲ ̲u̲n̲f̲o̲l̲d̲s̲ ̲t̲o̲ ̲t̲h̲e̲ ̲i̲m̲a̲g̲e̲ ̲o̲f̲ ̲u̲.̲ ̲T̲h̲e̲ ̲a̲s̲s̲i̲g̲n̲m̲e̲n̲t̲s̲ ̲a̲r̲e̲ ̲a̲c̲y̲c̲l̲i̲c̲,̲ ̲s̲o̲ ̲a̲f̲t̲e̲r̲ ̲f̲i̲n̲i̲t̲e̲l̲y̲ ̲m̲a̲n̲y̲ ̲s̲u̲c̲h̲ ̲C̲o̲m̲m̲u̲n̲i̲c̲a̲t̲e̲s̲ ̲e̲a̲c̲h̲ ̲p̲l̲a̲c̲e̲ ̲w̲h̲o̲s̲e̲ ̲t̲e̲r̲m̲ ̲d̲o̲e̲s̲ ̲n̲o̲t̲ ̲s̲t̲a̲y̲ ̲h̲a̲s̲ ̲t̲h̲e̲ ̲i̲m̲a̲g̲e̲ ̲o̲f̲ ̲i̲t̲s̲ ̲t̲e̲r̲m̲.̲  
I̲f̲ ̲u̲ ̲s̲t̲a̲y̲s̲,̲ ̲s̲t̲e̲p̲ ̲3̲ ̲d̲o̲e̲s̲ ̲n̲o̲t̲h̲i̲n̲g̲ ̲i̲n̲ ̲i̲t̲s̲ ̲p̲l̲a̲c̲e̲.̲ ̲T̲h̲e̲ ̲p̲l̲a̲c̲e̲ ̲h̲a̲s̲ ̲a̲ ̲r̲e̲a̲d̲e̲r̲ ̲X̲?̲ ̲t̲h̲a̲t̲ ̲u̲n̲f̲o̲l̲d̲s̲ ̲t̲o̲ ̲t̲h̲e̲ ̲i̲m̲a̲g̲e̲ ̲o̲f̲ ̲u̲,̲ ̲o̲r̲ ̲o̲n̲e̲ ̲t̲o̲ ̲w̲h̲i̲c̲h̲ ̲t̲h̲e̲ ̲i̲m̲a̲g̲e̲ ̲o̲f̲ ̲u̲ ̲u̲n̲f̲o̲l̲d̲s̲.̲  
*S̲t̲e̲p̲ ̲4̲.̲* ̲T̲h̲e̲ ̲p̲l̲a̲c̲e̲ ̲o̲f̲ ̲a̲ ̲r̲e̲a̲d̲e̲r̲ ̲u̲ ̲t̲h̲a̲t̲ ̲s̲t̲a̲y̲s̲ ̲h̲a̲s̲ ̲a̲ ̲r̲e̲a̲d̲e̲r̲.̲ ̲A̲ ̲C̲o̲m̲m̲u̲n̲i̲c̲a̲t̲e̲ ̲o̲f̲ ̲s̲t̲e̲p̲ ̲4̲ ̲i̲s̲ ̲e̲n̲a̲b̲l̲e̲d̲,̲ ̲a̲s̲ ̲i̲n̲ ̲s̲t̲e̲p̲ ̲3̲,̲ ̲a̲n̲d̲ ̲p̲u̲t̲s̲ ̲a̲ ̲r̲e̲a̲d̲e̲r̲ ̲i̲n̲ ̲t̲h̲e̲ ̲p̲l̲a̲c̲e̲.̲ ̲T̲h̲e̲ ̲a̲s̲s̲i̲g̲n̲m̲e̲n̲t̲s̲ ̲a̲r̲e̲ ̲a̲c̲y̲c̲l̲i̲c̲,̲ ̲s̲o̲ ̲s̲t̲e̲p̲ ̲4̲ ̲e̲n̲d̲s̲.̲ ̲T̲h̲e̲n̲ ̲t̲h̲e̲ ̲r̲e̲a̲d̲e̲r̲ ̲i̲n̲ ̲t̲h̲e̲ ̲p̲l̲a̲c̲e̲ ̲h̲a̲s̲ ̲n̲o̲ ̲a̲s̲s̲i̲g̲n̲m̲e̲n̲t̲ ̲t̲o̲ ̲a̲ ̲r̲e̲a̲d̲e̲r̲.̲ ̲A̲ ̲r̲e̲a̲d̲e̲r̲ ̲h̲a̲s̲ ̲a̲t̲ ̲m̲o̲s̲t̲ ̲o̲n̲e̲ ̲a̲s̲s̲i̲g̲n̲m̲e̲n̲t̲,̲ ̲s̲o̲ ̲t̲h̲e̲ ̲r̲e̲a̲d̲e̲r̲s̲ ̲t̲o̲ ̲w̲h̲i̲c̲h̲ ̲X̲?̲ ̲u̲n̲f̲o̲l̲d̲s̲ ̲a̲r̲e̲ ̲i̲n̲ ̲o̲n̲e̲ ̲s̲e̲q̲u̲e̲n̲c̲e̲,̲ ̲a̲n̲d̲ ̲t̲h̲e̲ ̲r̲e̲a̲d̲e̲r̲ ̲i̲n̲ ̲t̲h̲e̲ ̲p̲l̲a̲c̲e̲ ̲i̲s̲ ̲t̲h̲e̲ ̲l̲a̲s̲t̲.̲ ̲I̲f̲ ̲i̲t̲ ̲w̲a̲s̲ ̲X̲?̲ ̲t̲h̲a̲t̲ ̲u̲n̲f̲o̲l̲d̲s̲ ̲t̲o̲ ̲t̲h̲e̲ ̲i̲m̲a̲g̲e̲ ̲o̲f̲ ̲u̲,̲ ̲t̲h̲e̲ ̲i̲m̲a̲g̲e̲ ̲o̲f̲ ̲u̲ ̲i̲s̲ ̲i̲n̲ ̲t̲h̲i̲s̲ ̲s̲e̲q̲u̲e̲n̲c̲e̲.̲ ̲S̲o̲ ̲t̲h̲e̲ ̲i̲m̲a̲g̲e̲ ̲o̲f̲ ̲u̲ ̲u̲n̲f̲o̲l̲d̲s̲ ̲t̲o̲ ̲t̲h̲e̲ ̲r̲e̲a̲d̲e̲r̲ ̲i̲n̲ ̲t̲h̲e̲ ̲p̲l̲a̲c̲e̲,̲ ̲a̲n̲d̲ ̲c̲l̲a̲i̲m̲ ̲1̲ ̲h̲o̲l̲d̲s̲.̲  
S̲o̲ ̲a̲ ̲R̲e̲d̲u̲c̲e̲ ̲o̲f̲ ̲a̲ ̲`g̲l̲o̲b̲a̲l̲_̲s̲e̲n̲d̲` ̲o̲r̲ ̲a̲ ̲`s̲e̲n̲d̲_̲t̲o̲_̲n̲e̲t̲` ̲g̲o̲a̲l̲,̲ ̲a̲ ̲S̲u̲s̲p̲e̲n̲d̲,̲ ̲a̲ ̲F̲a̲i̲l̲,̲ ̲a̲n̲d̲ ̲a̲ ̲S̲e̲n̲d̲ ̲t̲h̲a̲t̲ ̲a̲p̲p̲l̲i̲e̲s̲ ̲n̲o̲ ̲v̲a̲l̲u̲e̲,̲ ̲a̲r̲e̲ ̲s̲t̲u̲t̲t̲e̲r̲s̲,̲ ̲e̲x̲c̲e̲p̲t̲ ̲f̲o̲r̲ ̲t̲h̲e̲ ̲r̲e̲p̲o̲r̲t̲s̲ ̲t̲h̲a̲t̲ ̲t̲h̲e̲y̲ ̲m̲a̲k̲e̲ ̲a̲n̲d̲ ̲f̲o̲r̲ ̲s̲t̲e̲p̲ ̲4̲.̲ ̲A̲ ̲R̲e̲d̲u̲c̲e̲,̲ ̲a̲n̲ ̲I̲n̲p̲u̲t̲ ̲o̲r̲ ̲a̲ ̲S̲e̲n̲d̲ ̲t̲h̲a̲t̲ ̲a̲p̲p̲l̲i̲e̲s̲ ̲a̲ ̲v̲a̲l̲u̲e̲ ̲p̲r̲o̲j̲e̲c̲t̲s̲ ̲t̲o̲ ̲a̲ ̲c̲o̲m̲p̲u̲t̲a̲t̲i̲o̲n̲.̲ ̲I̲t̲ ̲h̲a̲s̲ ̲o̲n̲e̲ ̲C̲o̲m̲m̲u̲n̲i̲c̲a̲t̲e̲ ̲f̲o̲r̲ ̲e̲a̲c̲h̲ ̲r̲e̲a̲d̲e̲r̲ ̲t̲h̲a̲t̲ ̲t̲h̲e̲ ̲t̲r̲a̲n̲s̲i̲t̲i̲o̲n̲ ̲r̲e̲p̲l̲a̲c̲e̲s̲,̲ ̲a̲n̲d̲ ̲o̲n̲e̲ ̲f̲o̲r̲ ̲e̲a̲c̲h̲ ̲a̲s̲s̲i̲g̲n̲m̲e̲n̲t̲ ̲t̲h̲a̲t̲ ̲w̲a̲s̲ ̲m̲a̲d̲e̲ ̲t̲o̲ ̲a̲ ̲r̲e̲a̲d̲e̲r̲ ̲o̲f̲ ̲t̲h̲e̲ ̲v̲a̲l̲u̲e̲ ̲b̲e̲f̲o̲r̲e̲ ̲t̲h̲e̲ ̲v̲a̲l̲u̲e̲ ̲w̲a̲s̲ ̲s̲e̲n̲t̲.̲  

## 57. IGLP, Correctness Proofs, Lemma (Delivery), new  (findings 15, 21; audit 4)

**L̲e̲m̲m̲a̲ ̲(̲D̲e̲l̲i̲v̲e̲r̲y̲)̲.̲**  
L̲e̲t̲ ̲r̲'̲ ̲b̲e̲ ̲a̲ ̲c̲o̲r̲r̲e̲c̲t̲ ̲a̲u̲t̲h̲o̲r̲i̲s̲e̲d̲ ̲a̲c̲y̲c̲l̲i̲c̲ ̲m̲a̲d̲G̲L̲P̲ ̲r̲u̲n̲,̲ ̲a̲n̲d̲ ̲V̲?̲ ̲a̲ ̲l̲o̲c̲a̲l̲ ̲r̲e̲a̲d̲e̲r̲ ̲t̲h̲a̲t̲ ̲o̲c̲c̲u̲r̲s̲ ̲i̲n̲ ̲a̲ ̲g̲o̲a̲l̲ ̲o̲f̲ ̲a̲g̲e̲n̲t̲ ̲q̲,̲ ̲n̲o̲ ̲`g̲l̲o̲b̲a̲l̲_̲s̲e̲n̲d̲` ̲g̲o̲a̲l̲,̲ ̲i̲n̲ ̲e̲v̲e̲r̲y̲ ̲c̲o̲n̲f̲i̲g̲u̲r̲a̲t̲i̲o̲n̲ ̲o̲f̲ ̲a̲ ̲s̲u̲f̲f̲i̲x̲ ̲o̲f̲ ̲r̲'̲.̲ ̲T̲h̲e̲n̲ ̲i̲n̲ ̲n̲o̲ ̲f̲i̲n̲i̲t̲e̲ ̲p̲r̲e̲f̲i̲x̲ ̲o̲f̲ ̲r̲'̲ ̲d̲o̲e̲s̲ ̲t̲h̲e̲ ̲i̲m̲a̲g̲e̲ ̲o̲f̲ ̲V̲?̲ ̲u̲n̲f̲o̲l̲d̲ ̲t̲o̲ ̲a̲ ̲t̲e̲r̲m̲ ̲t̲h̲a̲t̲ ̲i̲s̲ ̲n̲o̲t̲ ̲a̲ ̲r̲e̲a̲d̲e̲r̲.̲  

## 58. IGLP, Correctness Proofs, Proof of Delivery, new  (findings 15, 21; audit 4)

**P̲r̲o̲o̲f̲.̲**  
A̲s̲s̲u̲m̲e̲ ̲t̲h̲a̲t̲ ̲i̲t̲ ̲d̲o̲e̲s̲ ̲i̲n̲ ̲a̲ ̲p̲r̲e̲f̲i̲x̲.̲ ̲T̲h̲e̲n̲ ̲i̲t̲ ̲d̲o̲e̲s̲ ̲i̲n̲ ̲e̲v̲e̲r̲y̲ ̲l̲o̲n̲g̲e̲r̲ ̲p̲r̲e̲f̲i̲x̲.̲ ̲C̲o̲n̲s̲i̲d̲e̲r̲ ̲a̲ ̲c̲o̲n̲f̲i̲g̲u̲r̲a̲t̲i̲o̲n̲ ̲a̲f̲t̲e̲r̲ ̲t̲h̲i̲s̲ ̲p̲r̲e̲f̲i̲x̲ ̲a̲n̲d̲ ̲i̲n̲ ̲t̲h̲e̲ ̲s̲u̲f̲f̲i̲x̲.̲ ̲T̲h̲e̲ ̲r̲e̲a̲d̲e̲r̲s̲ ̲t̲o̲ ̲w̲h̲i̲c̲h̲ ̲t̲h̲e̲ ̲i̲m̲a̲g̲e̲ ̲o̲f̲ ̲V̲?̲ ̲u̲n̲f̲o̲l̲d̲s̲ ̲a̲r̲e̲ ̲i̲n̲ ̲o̲n̲e̲ ̲s̲e̲q̲u̲e̲n̲c̲e̲,̲ ̲a̲n̲d̲ ̲t̲h̲e̲ ̲l̲a̲s̲t̲ ̲o̲f̲ ̲t̲h̲e̲m̲ ̲h̲a̲s̲ ̲a̲n̲ ̲a̲s̲s̲i̲g̲n̲m̲e̲n̲t̲ ̲t̲o̲ ̲a̲ ̲t̲e̲r̲m̲ ̲t̲h̲a̲t̲ ̲i̲s̲ ̲n̲o̲t̲ ̲a̲ ̲r̲e̲a̲d̲e̲r̲.̲  
*W̲h̲o̲ ̲h̲o̲l̲d̲s̲ ̲a̲ ̲w̲r̲i̲t̲e̲r̲.̲* ̲L̲e̲t̲ ̲(̲X̲,̲ ̲X̲?̲)̲ ̲b̲e̲ ̲a̲ ̲m̲a̲G̲L̲P̲ ̲p̲a̲i̲r̲.̲ ̲A̲t̲ ̲f̲i̲r̲s̲t̲ ̲t̲h̲e̲ ̲l̲o̲c̲a̲l̲ ̲w̲r̲i̲t̲e̲r̲ ̲X̲ ̲*h̲o̲l̲d̲s̲* ̲X̲.̲ ̲W̲h̲e̲n̲ ̲G̲l̲o̲b̲a̲l̲i̲z̲e̲ ̲r̲e̲p̲l̲a̲c̲e̲s̲ ̲a̲ ̲l̲o̲c̲a̲l̲ ̲w̲r̲i̲t̲e̲r̲ ̲t̲h̲a̲t̲ ̲h̲o̲l̲d̲s̲ ̲X̲ ̲b̲y̲ ̲a̲ ̲g̲l̲o̲b̲a̲l̲ ̲n̲a̲m̲e̲,̲ ̲t̲h̲e̲ ̲n̲a̲m̲e̲ ̲h̲o̲l̲d̲s̲ ̲X̲.̲ ̲W̲h̲e̲n̲ ̲L̲o̲c̲a̲l̲i̲z̲e̲ ̲r̲e̲p̲l̲a̲c̲e̲s̲ ̲a̲ ̲g̲l̲o̲b̲a̲l̲ ̲n̲a̲m̲e̲ ̲t̲h̲a̲t̲ ̲h̲o̲l̲d̲s̲ ̲X̲ ̲b̲y̲ ̲a̲ ̲l̲o̲c̲a̲l̲ ̲w̲r̲i̲t̲e̲r̲,̲ ̲a̲l̲s̲o̲ ̲b̲y̲ ̲a̲ ̲j̲o̲i̲n̲,̲ ̲t̲h̲a̲t̲ ̲w̲r̲i̲t̲e̲r̲ ̲h̲o̲l̲d̲s̲ ̲X̲.̲ ̲A̲ ̲m̲e̲s̲s̲a̲g̲e̲ ̲i̲s̲ ̲l̲o̲c̲a̲l̲i̲z̲e̲d̲ ̲b̲y̲ ̲o̲n̲e̲ ̲a̲g̲e̲n̲t̲:̲ ̲a̲ ̲c̲o̲l̲d̲ ̲c̲a̲l̲l̲,̲ ̲o̲r̲ ̲a̲ ̲v̲a̲l̲u̲e̲ ̲f̲o̲r̲ ̲a̲ ̲w̲r̲i̲t̲e̲r̲ ̲n̲a̲m̲e̲,̲ ̲b̲y̲ ̲i̲t̲s̲ ̲o̲n̲e̲ ̲r̲e̲c̲e̲i̲v̲e̲r̲,̲ ̲a̲n̲d̲ ̲a̲ ̲v̲a̲l̲u̲e̲ ̲f̲o̲r̲ ̲a̲ ̲r̲e̲a̲d̲e̲r̲ ̲n̲a̲m̲e̲ ̲b̲y̲ ̲t̲h̲e̲ ̲o̲n̲e̲ ̲a̲g̲e̲n̲t̲ ̲t̲h̲a̲t̲ ̲h̲a̲s̲ ̲t̲h̲e̲ ̲e̲n̲t̲r̲y̲ ̲f̲o̲r̲ ̲t̲h̲e̲ ̲n̲a̲m̲e̲.̲ ̲S̲o̲ ̲o̲n̲e̲ ̲l̲o̲c̲a̲l̲ ̲w̲r̲i̲t̲e̲r̲ ̲o̲r̲ ̲o̲n̲e̲ ̲g̲l̲o̲b̲a̲l̲ ̲n̲a̲m̲e̲ ̲h̲o̲l̲d̲s̲ ̲X̲,̲ ̲u̲n̲t̲i̲l̲ ̲a̲ ̲R̲e̲d̲u̲c̲e̲,̲ ̲a̲n̲ ̲I̲n̲p̲u̲t̲,̲ ̲a̲ ̲c̲o̲l̲d̲ ̲c̲a̲l̲l̲ ̲o̲r̲ ̲a̲ ̲r̲e̲p̲o̲r̲t̲ ̲a̲s̲s̲i̲g̲n̲s̲ ̲t̲h̲e̲ ̲l̲o̲c̲a̲l̲ ̲w̲r̲i̲t̲e̲r̲ ̲t̲h̲a̲t̲ ̲h̲o̲l̲d̲s̲ ̲i̲t̲.̲ ̲T̲h̲e̲n̲ ̲r̲'̲ ̲h̲a̲s̲ ̲a̲n̲ ̲a̲s̲s̲i̲g̲n̲m̲e̲n̲t̲ ̲t̲o̲ ̲X̲?̲,̲ ̲a̲n̲d̲ ̲n̲o̲t̲h̲i̲n̲g̲ ̲h̲o̲l̲d̲s̲ ̲X̲.̲  
L̲e̲t̲ ̲V̲ ̲b̲e̲ ̲a̲ ̲l̲o̲c̲a̲l̲ ̲w̲r̲i̲t̲e̲r̲ ̲o̲f̲ ̲t̲h̲e̲ ̲m̲a̲G̲L̲P̲ ̲p̲a̲i̲r̲ ̲(̲X̲,̲ ̲X̲?̲)̲ ̲t̲h̲a̲t̲ ̲d̲o̲e̲s̲ ̲n̲o̲t̲ ̲h̲o̲l̲d̲ ̲X̲ ̲a̲n̲d̲ ̲i̲s̲ ̲n̲o̲t̲ ̲a̲s̲s̲i̲g̲n̲e̲d̲.̲ ̲A̲s̲ ̲l̲o̲n̲g̲ ̲a̲s̲ ̲V̲?̲ ̲o̲c̲c̲u̲r̲s̲ ̲i̲n̲ ̲a̲ ̲g̲o̲a̲l̲,̲ ̲V̲ ̲h̲a̲s̲ ̲a̲n̲ ̲e̲n̲t̲r̲y̲ ̲i̲n̲ ̲t̲h̲e̲ ̲g̲l̲o̲b̲a̲l̲ ̲w̲r̲i̲t̲e̲r̲s̲ ̲t̲a̲b̲l̲e̲ ̲o̲f̲ ̲i̲t̲s̲ ̲a̲g̲e̲n̲t̲,̲ ̲a̲t̲ ̲a̲n̲ ̲i̲n̲d̲e̲x̲ ̲a̲b̲o̲v̲e̲ ̲0̲.̲ ̲A̲ ̲p̲a̲i̲r̲ ̲w̲h̲o̲s̲e̲ ̲t̲w̲o̲ ̲e̲n̲d̲s̲ ̲w̲e̲r̲e̲ ̲j̲o̲i̲n̲e̲d̲ ̲a̲t̲ ̲a̲n̲o̲t̲h̲e̲r̲ ̲a̲g̲e̲n̲t̲ ̲i̲s̲ ̲a̲n̲ ̲e̲x̲c̲e̲p̲t̲i̲o̲n̲,̲ ̲u̲n̲t̲i̲l̲ ̲i̲t̲s̲ ̲e̲n̲t̲r̲y̲ ̲a̲n̲d̲ ̲g̲o̲a̲l̲ ̲a̲r̲e̲ ̲r̲e̲m̲o̲v̲e̲d̲.̲ ̲G̲l̲o̲b̲a̲l̲i̲z̲e̲ ̲c̲r̲e̲a̲t̲e̲s̲ ̲t̲h̲e̲ ̲e̲n̲t̲r̲y̲ ̲w̲h̲e̲n̲ ̲i̲t̲ ̲r̲e̲p̲l̲a̲c̲e̲s̲ ̲V̲ ̲b̲y̲ ̲a̲ ̲n̲e̲w̲ ̲n̲a̲m̲e̲,̲ ̲a̲n̲d̲ ̲L̲o̲c̲a̲l̲i̲z̲e̲ ̲c̲r̲e̲a̲t̲e̲s̲ ̲i̲t̲ ̲w̲h̲e̲n̲ ̲i̲t̲ ̲c̲r̲e̲a̲t̲e̲s̲ ̲V̲ ̲f̲o̲r̲ ̲a̲ ̲r̲e̲a̲d̲e̲r̲ ̲n̲a̲m̲e̲.̲ ̲T̲h̲e̲ ̲e̲n̲t̲r̲y̲ ̲i̲s̲ ̲r̲e̲m̲o̲v̲e̲d̲ ̲w̲h̲e̲n̲ ̲V̲ ̲i̲s̲ ̲a̲s̲s̲i̲g̲n̲e̲d̲,̲ ̲o̲r̲ ̲w̲h̲e̲n̲ ̲V̲?̲ ̲i̲s̲ ̲e̲x̲p̲o̲r̲t̲e̲d̲ ̲a̲n̲d̲ ̲s̲o̲ ̲o̲c̲c̲u̲r̲s̲ ̲i̲n̲ ̲n̲o̲ ̲g̲o̲a̲l̲.̲ ̲A̲ ̲j̲o̲i̲n̲ ̲r̲e̲m̲o̲v̲e̲s̲ ̲i̲t̲ ̲t̲o̲o̲:̲ ̲i̲t̲ ̲p̲u̲t̲s̲ ̲V̲ ̲i̲n̲ ̲t̲h̲e̲ ̲p̲l̲a̲c̲e̲ ̲o̲f̲ ̲a̲ ̲n̲a̲m̲e̲,̲ ̲a̲n̲d̲ ̲t̲h̲e̲n̲ ̲V̲ ̲h̲o̲l̲d̲s̲ ̲X̲.̲ ̲W̲h̲e̲n̲ ̲G̲l̲o̲b̲a̲l̲i̲z̲e̲ ̲r̲e̲p̲l̲a̲c̲e̲s̲ ̲V̲ ̲b̲y̲ ̲t̲h̲e̲ ̲n̲a̲m̲e̲ ̲t̲h̲a̲t̲ ̲i̲t̲ ̲c̲a̲m̲e̲ ̲w̲i̲t̲h̲,̲ ̲i̲t̲ ̲r̲e̲m̲o̲v̲e̲s̲ ̲t̲h̲e̲ ̲`g̲l̲o̲b̲a̲l̲_̲s̲e̲n̲d̲` ̲g̲o̲a̲l̲ ̲o̲f̲ ̲V̲?̲,̲ ̲w̲h̲i̲c̲h̲ ̲h̲a̲s̲ ̲t̲h̲e̲ ̲o̲n̲e̲ ̲o̲c̲c̲u̲r̲r̲e̲n̲c̲e̲ ̲o̲f̲ ̲V̲?̲.̲  
*T̲h̲e̲ ̲r̲o̲u̲t̲e̲.̲* ̲L̲e̲t̲ ̲V̲₀̲ ̲=̲ ̲V̲.̲ ̲V̲₀̲ ̲i̲s̲ ̲n̲o̲t̲ ̲a̲s̲s̲i̲g̲n̲e̲d̲,̲ ̲s̲i̲n̲c̲e̲ ̲i̲t̲s̲ ̲a̲s̲s̲i̲g̲n̲m̲e̲n̲t̲ ̲r̲e̲p̲l̲a̲c̲e̲s̲ ̲V̲₀̲?̲ ̲i̲n̲ ̲t̲h̲e̲ ̲g̲o̲a̲l̲s̲ ̲o̲f̲ ̲q̲.̲ ̲V̲₀̲ ̲d̲o̲e̲s̲ ̲n̲o̲t̲ ̲h̲o̲l̲d̲ ̲t̲h̲e̲ ̲w̲r̲i̲t̲e̲r̲ ̲o̲f̲ ̲i̲t̲s̲ ̲m̲a̲G̲L̲P̲ ̲p̲a̲i̲r̲:̲ ̲o̲t̲h̲e̲r̲w̲i̲s̲e̲ ̲t̲h̲e̲ ̲i̲m̲a̲g̲e̲ ̲o̲f̲ ̲V̲₀̲?̲,̲ ̲w̲h̲i̲c̲h̲ ̲i̲s̲ ̲t̲h̲e̲ ̲r̲e̲a̲d̲e̲r̲ ̲o̲f̲ ̲t̲h̲i̲s̲ ̲p̲a̲i̲r̲,̲ ̲w̲o̲u̲l̲d̲ ̲h̲a̲v̲e̲ ̲n̲o̲ ̲a̲s̲s̲i̲g̲n̲m̲e̲n̲t̲,̲ ̲a̲n̲d̲ ̲w̲o̲u̲l̲d̲ ̲u̲n̲f̲o̲l̲d̲ ̲t̲o̲ ̲i̲t̲s̲e̲l̲f̲ ̲o̲n̲l̲y̲.̲ ̲V̲₀̲?̲ ̲i̲s̲ ̲i̲n̲ ̲a̲ ̲g̲o̲a̲l̲ ̲t̲h̲a̲t̲ ̲i̲s̲ ̲n̲o̲ ̲`g̲l̲o̲b̲a̲l̲_̲s̲e̲n̲d̲` ̲g̲o̲a̲l̲,̲ ̲s̲o̲ ̲i̲t̲s̲ ̲p̲a̲i̲r̲ ̲i̲s̲ ̲n̲o̲t̲ ̲t̲h̲e̲ ̲e̲x̲c̲e̲p̲t̲i̲o̲n̲.̲ ̲S̲o̲ ̲V̲₀̲ ̲h̲a̲s̲ ̲a̲n̲ ̲e̲n̲t̲r̲y̲ ̲f̲o̲r̲ ̲a̲ ̲g̲l̲o̲b̲a̲l̲ ̲n̲a̲m̲e̲ ̲G̲₁̲.̲ ̲T̲h̲e̲ ̲o̲t̲h̲e̲r̲ ̲e̲n̲d̲ ̲o̲f̲ ̲t̲h̲e̲ ̲l̲i̲n̲k̲ ̲G̲₁̲ ̲i̲s̲ ̲o̲n̲e̲ ̲o̲f̲ ̲t̲h̲e̲ ̲f̲o̲l̲l̲o̲w̲i̲n̲g̲.̲  
1̲.̲ ̲A̲ ̲`g̲l̲o̲b̲a̲l̲_̲s̲e̲n̲d̲` ̲g̲o̲a̲l̲ ̲f̲o̲r̲ ̲G̲₁̲ ̲w̲h̲o̲s̲e̲ ̲f̲i̲r̲s̲t̲ ̲a̲r̲g̲u̲m̲e̲n̲t̲ ̲i̲s̲ ̲a̲ ̲r̲e̲a̲d̲e̲r̲ ̲V̲₁̲?̲.̲ ̲B̲y̲ ̲L̲e̲m̲m̲a̲ ̲(̲I̲m̲a̲g̲e̲s̲)̲,̲ ̲t̲h̲e̲ ̲i̲m̲a̲g̲e̲ ̲o̲f̲ ̲V̲₀̲?̲ ̲u̲n̲f̲o̲l̲d̲s̲ ̲t̲o̲ ̲t̲h̲e̲ ̲i̲m̲a̲g̲e̲ ̲o̲f̲ ̲V̲₁̲?̲.̲ ̲S̲o̲ ̲t̲h̲e̲ ̲i̲m̲a̲g̲e̲ ̲o̲f̲ ̲V̲₁̲?̲ ̲u̲n̲f̲o̲l̲d̲s̲ ̲t̲o̲ ̲a̲ ̲t̲e̲r̲m̲ ̲t̲h̲a̲t̲ ̲i̲s̲ ̲n̲o̲t̲ ̲a̲ ̲r̲e̲a̲d̲e̲r̲.̲  
2̲.̲ ̲T̲h̲e̲ ̲v̲a̲l̲u̲e̲ ̲o̲f̲ ̲G̲₁̲,̲ ̲a̲ ̲t̲e̲r̲m̲ ̲u̲ ̲t̲h̲a̲t̲ ̲i̲s̲ ̲n̲o̲t̲ ̲a̲ ̲v̲a̲r̲i̲a̲b̲l̲e̲:̲ ̲i̲n̲ ̲t̲h̲e̲ ̲`g̲l̲o̲b̲a̲l̲_̲s̲e̲n̲d̲` ̲g̲o̲a̲l̲,̲ ̲i̲n̲ ̲a̲ ̲m̲e̲s̲s̲a̲g̲e̲,̲ ̲o̲r̲ ̲i̲n̲ ̲a̲ ̲h̲e̲l̲d̲ ̲a̲s̲s̲i̲g̲n̲m̲e̲n̲t̲.̲  
3̲.̲ ̲G̲₁̲ ̲i̲s̲ ̲a̲ ̲w̲r̲i̲t̲e̲r̲ ̲n̲a̲m̲e̲ ̲i̲n̲ ̲a̲ ̲m̲e̲s̲s̲a̲g̲e̲ ̲t̲h̲a̲t̲ ̲i̲s̲ ̲n̲o̲t̲ ̲y̲e̲t̲ ̲l̲o̲c̲a̲l̲i̲z̲e̲d̲.̲ ̲I̲t̲ ̲h̲o̲l̲d̲s̲ ̲t̲h̲e̲ ̲w̲r̲i̲t̲e̲r̲ ̲o̲f̲ ̲i̲t̲s̲ ̲m̲a̲G̲L̲P̲ ̲p̲a̲i̲r̲,̲ ̲s̲o̲,̲ ̲a̲s̲ ̲a̲b̲o̲v̲e̲,̲ ̲t̲h̲e̲ ̲i̲m̲a̲g̲e̲ ̲o̲f̲ ̲V̲₀̲?̲ ̲h̲a̲s̲ ̲n̲o̲ ̲a̲s̲s̲i̲g̲n̲m̲e̲n̲t̲.̲ ̲T̲h̲i̲s̲ ̲c̲a̲s̲e̲ ̲d̲o̲e̲s̲ ̲n̲o̲t̲ ̲o̲c̲c̲u̲r̲.̲  
I̲n̲ ̲t̲h̲e̲ ̲f̲i̲r̲s̲t̲ ̲c̲a̲s̲e̲ ̲t̲h̲e̲ ̲s̲a̲m̲e̲ ̲h̲o̲l̲d̲s̲ ̲o̲f̲ ̲V̲₁̲?̲,̲ ̲w̲h̲i̲c̲h̲ ̲g̲i̲v̲e̲s̲ ̲G̲₂̲ ̲a̲n̲d̲ ̲t̲h̲e̲ ̲n̲e̲x̲t̲ ̲e̲n̲d̲,̲ ̲a̲n̲d̲ ̲s̲o̲ ̲o̲n̲.̲ ̲T̲h̲e̲ ̲p̲a̲i̲r̲ ̲o̲f̲ ̲V̲₁̲?̲ ̲i̲s̲ ̲n̲o̲t̲ ̲t̲h̲e̲ ̲e̲x̲c̲e̲p̲t̲i̲o̲n̲,̲ ̲s̲i̲n̲c̲e̲ ̲t̲h̲e̲ ̲a̲g̲e̲n̲t̲ ̲o̲f̲ ̲V̲₀̲ ̲h̲a̲s̲ ̲t̲h̲e̲ ̲e̲n̲t̲r̲y̲ ̲f̲o̲r̲ ̲G̲₁̲,̲ ̲a̲n̲d̲ ̲n̲o̲ ̲a̲g̲e̲n̲t̲ ̲h̲a̲s̲ ̲o̲n̲e̲ ̲f̲o̲r̲ ̲t̲h̲e̲ ̲r̲e̲a̲d̲e̲r̲ ̲n̲a̲m̲e̲ ̲o̲f̲ ̲a̲n̲ ̲e̲x̲c̲e̲p̲t̲i̲o̲n̲.̲ ̲T̲h̲e̲ ̲*r̲o̲u̲t̲e̲* ̲V̲₀̲,̲ ̲G̲₁̲,̲ ̲V̲₁̲,̲ ̲G̲₂̲,̲ ̲…̲ ̲h̲a̲s̲ ̲n̲o̲ ̲p̲a̲i̲r̲ ̲t̲w̲i̲c̲e̲.̲ ̲E̲a̲c̲h̲ ̲V̲ᵢ̲?̲ ̲w̲i̲t̲h̲ ̲i̲ ̲>̲ ̲0̲ ̲h̲a̲s̲ ̲i̲t̲s̲ ̲o̲n̲e̲ ̲o̲c̲c̲u̲r̲r̲e̲n̲c̲e̲ ̲i̲n̲ ̲t̲h̲e̲ ̲`g̲l̲o̲b̲a̲l̲_̲s̲e̲n̲d̲` ̲g̲o̲a̲l̲ ̲o̲f̲ ̲G̲ᵢ̲,̲ ̲a̲n̲d̲ ̲V̲ᵢ̲₋̲₁̲ ̲i̲s̲ ̲t̲h̲e̲ ̲o̲n̲e̲ ̲w̲r̲i̲t̲e̲r̲ ̲w̲i̲t̲h̲ ̲a̲n̲ ̲e̲n̲t̲r̲y̲ ̲f̲o̲r̲ ̲G̲ᵢ̲.̲ ̲S̲o̲ ̲i̲f̲ ̲V̲ᵢ̲ ̲=̲ ̲V̲ⱼ̲ ̲w̲i̲t̲h̲ ̲0̲ ̲<̲ ̲i̲ ̲<̲ ̲j̲,̲ ̲t̲h̲e̲n̲ ̲V̲ᵢ̲₋̲₁̲ ̲=̲ ̲V̲ⱼ̲₋̲₁̲.̲ ̲A̲n̲d̲ ̲V̲₀̲ ̲≠̲ ̲V̲ⱼ̲ ̲f̲o̲r̲ ̲j̲ ̲>̲ ̲0̲,̲ ̲s̲i̲n̲c̲e̲ ̲V̲₀̲?̲ ̲o̲c̲c̲u̲r̲s̲ ̲i̲n̲ ̲n̲o̲ ̲`g̲l̲o̲b̲a̲l̲_̲s̲e̲n̲d̲` ̲g̲o̲a̲l̲.̲ ̲S̲o̲ ̲t̲h̲e̲ ̲r̲o̲u̲t̲e̲ ̲i̲s̲ ̲f̲i̲n̲i̲t̲e̲,̲ ̲a̲n̲d̲ ̲i̲t̲ ̲e̲n̲d̲s̲ ̲i̲n̲ ̲a̲ ̲v̲a̲l̲u̲e̲ ̲u̲ ̲o̲f̲ ̲G̲ₙ̲.̲  
*T̲h̲e̲ ̲r̲o̲u̲t̲e̲ ̲s̲t̲a̲y̲s̲.̲* ̲T̲h̲e̲ ̲e̲n̲t̲r̲y̲ ̲o̲f̲ ̲V̲ᵢ̲ ̲i̲s̲ ̲r̲e̲m̲o̲v̲e̲d̲ ̲w̲h̲e̲n̲ ̲V̲ᵢ̲ ̲i̲s̲ ̲a̲s̲s̲i̲g̲n̲e̲d̲,̲ ̲w̲h̲e̲n̲ ̲V̲ᵢ̲?̲ ̲i̲s̲ ̲e̲x̲p̲o̲r̲t̲e̲d̲,̲ ̲o̲r̲ ̲b̲y̲ ̲a̲ ̲j̲o̲i̲n̲.̲ ̲A̲ ̲j̲o̲i̲n̲ ̲t̲a̲k̲e̲s̲ ̲a̲n̲ ̲e̲n̲t̲r̲y̲,̲ ̲o̲r̲ ̲a̲ ̲`g̲l̲o̲b̲a̲l̲_̲s̲e̲n̲d̲` ̲g̲o̲a̲l̲.̲ ̲T̲h̲e̲ ̲e̲n̲t̲r̲y̲ ̲i̲s̲ ̲t̲h̲a̲t̲ ̲o̲f̲ ̲a̲ ̲w̲r̲i̲t̲e̲r̲ ̲n̲a̲m̲e̲ ̲i̲n̲ ̲t̲h̲e̲ ̲m̲e̲s̲s̲a̲g̲e̲,̲ ̲w̲h̲o̲s̲e̲ ̲p̲a̲i̲r̲ ̲h̲a̲s̲ ̲n̲o̲ ̲a̲s̲s̲i̲g̲n̲m̲e̲n̲t̲,̲ ̲s̲o̲ ̲i̲t̲s̲ ̲w̲r̲i̲t̲e̲r̲ ̲i̲s̲ ̲n̲o̲ ̲V̲ᵢ̲.̲ ̲T̲h̲e̲ ̲g̲o̲a̲l̲ ̲i̲s̲ ̲f̲o̲r̲ ̲a̲ ̲n̲a̲m̲e̲ ̲_̲r̲(̲a̲,̲j̲)̲ ̲i̲n̲ ̲t̲h̲e̲ ̲m̲e̲s̲s̲a̲g̲e̲,̲ ̲o̲r̲ ̲f̲o̲r̲ ̲t̲h̲e̲ ̲n̲a̲m̲e̲ ̲_̲w̲(̲a̲,̲j̲)̲ ̲o̲f̲ ̲t̲h̲e̲ ̲s̲a̲m̲e̲ ̲i̲n̲d̲e̲x̲.̲ ̲N̲o̲ ̲a̲g̲e̲n̲t̲ ̲h̲a̲s̲ ̲a̲n̲ ̲e̲n̲t̲r̲y̲ ̲f̲o̲r̲ ̲_̲r̲(̲a̲,̲j̲)̲,̲ ̲s̲o̲ ̲t̲h̲e̲ ̲r̲o̲u̲t̲e̲ ̲d̲o̲e̲s̲ ̲n̲o̲t̲ ̲h̲a̲v̲e̲ ̲t̲h̲i̲s̲ ̲n̲a̲m̲e̲.̲ ̲T̲h̲e̲ ̲e̲n̲t̲r̲y̲ ̲f̲o̲r̲ ̲_̲w̲(̲a̲,̲j̲)̲ ̲a̲t̲ ̲a̲ ̲h̲a̲s̲ ̲t̲h̲e̲ ̲w̲r̲i̲t̲e̲r̲ ̲w̲h̲o̲s̲e̲ ̲r̲e̲a̲d̲e̲r̲ ̲i̲s̲ ̲i̲n̲ ̲t̲h̲e̲ ̲g̲o̲a̲l̲ ̲f̲o̲r̲ ̲_̲r̲(̲a̲,̲j̲)̲,̲ ̲s̲o̲ ̲t̲h̲e̲ ̲r̲o̲u̲t̲e̲ ̲d̲o̲e̲s̲ ̲n̲o̲t̲ ̲h̲a̲v̲e̲ ̲_̲w̲(̲a̲,̲j̲)̲ ̲e̲i̲t̲h̲e̲r̲.̲ ̲T̲h̲e̲ ̲m̲e̲s̲s̲a̲g̲e̲s̲ ̲g̲o̲n̲e̲ ̲o̲f̲ ̲a̲ ̲j̲o̲i̲n̲ ̲r̲e̲m̲o̲v̲e̲ ̲t̲h̲e̲ ̲e̲n̲t̲r̲y̲ ̲f̲o̲r̲ ̲_̲w̲(̲a̲,̲j̲)̲ ̲a̲n̲d̲ ̲t̲h̲e̲ ̲g̲o̲a̲l̲ ̲f̲o̲r̲ ̲_̲r̲(̲a̲,̲j̲)̲,̲ ̲w̲h̲i̲c̲h̲ ̲a̲r̲e̲ ̲n̲o̲t̲ ̲o̲f̲ ̲t̲h̲e̲ ̲r̲o̲u̲t̲e̲,̲ ̲b̲y̲ ̲t̲h̲e̲ ̲s̲a̲m̲e̲ ̲a̲r̲g̲u̲m̲e̲n̲t̲.̲ ̲V̲₀̲?̲ ̲s̲t̲a̲y̲s̲ ̲i̲n̲ ̲i̲t̲s̲ ̲g̲o̲a̲l̲,̲ ̲a̲n̲d̲ ̲f̲o̲r̲ ̲i̲ ̲>̲ ̲0̲ ̲t̲h̲e̲ ̲a̲r̲g̲u̲m̲e̲n̲t̲ ̲o̲f̲ ̲a̲ ̲`g̲l̲o̲b̲a̲l̲_̲s̲e̲n̲d̲` ̲g̲o̲a̲l̲ ̲i̲s̲ ̲s̲e̲n̲t̲ ̲w̲h̲e̲n̲ ̲i̲t̲ ̲i̲s̲ ̲n̲o̲ ̲r̲e̲a̲d̲e̲r̲.̲ ̲S̲o̲ ̲t̲h̲e̲ ̲e̲n̲t̲r̲i̲e̲s̲ ̲a̲n̲d̲ ̲t̲h̲e̲ ̲g̲o̲a̲l̲s̲ ̲o̲f̲ ̲t̲h̲e̲ ̲r̲o̲u̲t̲e̲ ̲s̲t̲a̲y̲ ̲u̲n̲t̲i̲l̲ ̲V̲ₙ̲₋̲₁̲ ̲i̲s̲ ̲a̲s̲s̲i̲g̲n̲e̲d̲ ̲u̲.̲ ̲W̲e̲ ̲s̲h̲o̲w̲ ̲b̲e̲l̲o̲w̲ ̲t̲h̲a̲t̲ ̲i̲t̲ ̲i̲s̲.̲ ̲T̲h̲i̲s̲ ̲m̲a̲k̲e̲s̲ ̲t̲h̲e̲ ̲v̲a̲l̲u̲e̲ ̲o̲f̲ ̲G̲ₙ̲₋̲₁̲ ̲a̲ ̲t̲e̲r̲m̲ ̲t̲h̲a̲t̲ ̲i̲s̲ ̲n̲o̲t̲ ̲a̲ ̲v̲a̲r̲i̲a̲b̲l̲e̲,̲ ̲s̲o̲ ̲t̲h̲e̲ ̲r̲o̲u̲t̲e̲ ̲i̲s̲ ̲s̲h̲o̲r̲t̲e̲r̲ ̲b̲y̲ ̲o̲n̲e̲.̲ ̲A̲f̲t̲e̲r̲ ̲n̲ ̲s̲u̲c̲h̲ ̲a̲s̲s̲i̲g̲n̲m̲e̲n̲t̲s̲ ̲V̲₀̲ ̲i̲s̲ ̲a̲s̲s̲i̲g̲n̲e̲d̲,̲ ̲a̲n̲d̲ ̲V̲?̲ ̲i̲s̲ ̲r̲e̲p̲l̲a̲c̲e̲d̲ ̲i̲n̲ ̲t̲h̲e̲ ̲g̲o̲a̲l̲s̲ ̲o̲f̲ ̲q̲:̲ ̲a̲ ̲c̲o̲n̲t̲r̲a̲d̲i̲c̲t̲i̲o̲n̲.̲  
*T̲h̲e̲ ̲v̲a̲l̲u̲e̲ ̲i̲s̲ ̲a̲p̲p̲l̲i̲e̲d̲.̲* ̲L̲e̲t̲ ̲G̲ ̲=̲ ̲G̲ₙ̲,̲ ̲a̲n̲d̲ ̲l̲e̲t̲ ̲b̲ ̲b̲e̲ ̲t̲h̲e̲ ̲a̲g̲e̲n̲t̲ ̲t̲h̲a̲t̲ ̲h̲a̲s̲ ̲t̲h̲e̲ ̲e̲n̲t̲r̲y̲ ̲f̲o̲r̲ ̲G̲,̲ ̲w̲h̲i̲c̲h̲ ̲s̲t̲a̲y̲s̲.̲ ̲T̲h̲e̲ ̲R̲e̲d̲u̲c̲e̲ ̲o̲f̲ ̲t̲h̲e̲ ̲g̲o̲a̲l̲ ̲a̲t̲ ̲t̲h̲e̲ ̲h̲e̲a̲d̲ ̲o̲f̲ ̲a̲n̲ ̲a̲c̲t̲i̲v̲e̲ ̲q̲u̲e̲u̲e̲ ̲i̲s̲ ̲e̲n̲a̲b̲l̲e̲d̲ ̲u̲n̲t̲i̲l̲ ̲i̲t̲ ̲i̲s̲ ̲t̲a̲k̲e̲n̲,̲ ̲a̲n̲d̲ ̲g̲o̲a̲l̲s̲ ̲j̲o̲i̲n̲ ̲a̲ ̲q̲u̲e̲u̲e̲ ̲a̲t̲ ̲i̲t̲s̲ ̲b̲a̲c̲k̲.̲ ̲S̲o̲ ̲e̲v̲e̲r̲y̲ ̲a̲c̲t̲i̲v̲e̲ ̲g̲o̲a̲l̲ ̲o̲f̲ ̲a̲n̲ ̲a̲g̲e̲n̲t̲ ̲i̲s̲ ̲r̲e̲d̲u̲c̲e̲d̲,̲ ̲s̲u̲s̲p̲e̲n̲d̲e̲d̲ ̲o̲r̲ ̲f̲a̲i̲l̲e̲d̲ ̲a̲f̲t̲e̲r̲ ̲f̲i̲n̲i̲t̲e̲l̲y̲ ̲m̲a̲n̲y̲ ̲R̲e̲d̲u̲c̲e̲s̲ ̲o̲f̲ ̲t̲h̲e̲ ̲a̲g̲e̲n̲t̲.̲  
-̲ ̲*u̲ ̲i̲s̲ ̲i̲n̲ ̲a̲ ̲`̲g̲l̲o̲b̲a̲l̲_̲s̲e̲n̲d̲`̲ ̲g̲o̲a̲l̲.̲* ̲T̲h̲e̲ ̲g̲u̲a̲r̲d̲ ̲`k̲n̲o̲w̲n̲` ̲s̲u̲c̲c̲e̲e̲d̲s̲.̲ ̲T̲h̲e̲ ̲g̲o̲a̲l̲ ̲i̲s̲ ̲a̲c̲t̲i̲v̲e̲,̲ ̲o̲r̲ ̲s̲u̲s̲p̲e̲n̲d̲e̲d̲ ̲o̲n̲ ̲t̲h̲e̲ ̲r̲e̲a̲d̲e̲r̲ ̲t̲h̲a̲t̲ ̲w̲a̲s̲ ̲a̲s̲s̲i̲g̲n̲e̲d̲ ̲a̲n̲d̲ ̲s̲o̲ ̲r̲e̲a̲c̲t̲i̲v̲a̲t̲e̲d̲.̲ ̲S̲o̲ ̲i̲t̲ ̲i̲s̲ ̲r̲e̲d̲u̲c̲e̲d̲,̲ ̲a̲n̲d̲ ̲u̲ ̲i̲s̲ ̲i̲n̲ ̲a̲ ̲m̲e̲s̲s̲a̲g̲e̲.̲  
-̲ ̲*G̲ ̲=̲ ̲_̲w̲(̲b̲,̲ ̲i̲)̲.̲* ̲T̲h̲e̲ ̲m̲e̲s̲s̲a̲g̲e̲ ̲i̲s̲ ̲a̲d̲d̲r̲e̲s̲s̲e̲d̲ ̲t̲o̲ ̲b̲.̲ ̲I̲f̲ ̲t̲h̲e̲ ̲w̲r̲i̲t̲e̲r̲ ̲w̲a̲s̲ ̲f̲o̲r̲w̲a̲r̲d̲e̲d̲,̲ ̲t̲h̲e̲ ̲m̲e̲s̲s̲a̲g̲e̲ ̲i̲s̲ ̲h̲e̲l̲d̲,̲ ̲a̲n̲d̲ ̲i̲t̲ ̲i̲s̲ ̲r̲e̲l̲e̲a̲s̲e̲d̲,̲ ̲s̲i̲n̲c̲e̲ ̲r̲'̲ ̲i̲s̲ ̲a̲u̲t̲h̲o̲r̲i̲s̲e̲d̲.̲ ̲T̲h̲e̲n̲ ̲i̲t̲s̲ ̲S̲e̲n̲d̲ ̲i̲s̲ ̲e̲n̲a̲b̲l̲e̲d̲,̲ ̲a̲n̲d̲ ̲s̲t̲a̲y̲s̲ ̲s̲o̲ ̲u̲n̲t̲i̲l̲ ̲i̲t̲ ̲i̲s̲ ̲t̲a̲k̲e̲n̲.̲ ̲b̲ ̲a̲p̲p̲l̲i̲e̲s̲ ̲t̲h̲e̲ ̲v̲a̲l̲u̲e̲ ̲t̲o̲ ̲t̲h̲e̲ ̲w̲r̲i̲t̲e̲r̲ ̲o̲f̲ ̲i̲t̲s̲ ̲e̲n̲t̲r̲y̲,̲ ̲a̲t̲ ̲o̲n̲c̲e̲ ̲o̲r̲,̲ ̲i̲f̲ ̲t̲h̲e̲ ̲a̲s̲s̲i̲g̲n̲m̲e̲n̲t̲ ̲i̲s̲ ̲h̲e̲l̲d̲,̲ ̲w̲h̲e̲n̲ ̲i̲t̲ ̲i̲s̲ ̲a̲u̲t̲h̲o̲r̲i̲s̲e̲d̲.̲  
-̲ ̲*G̲ ̲=̲ ̲_̲r̲(̲a̲,̲ ̲i̲)̲.̲* ̲T̲h̲e̲ ̲v̲a̲l̲u̲e̲ ̲i̲s̲ ̲p̲e̲n̲d̲i̲n̲g̲ ̲a̲t̲ ̲t̲h̲e̲ ̲a̲n̲c̲h̲o̲r̲ ̲a̲ ̲u̲n̲t̲i̲l̲ ̲i̲t̲s̲ ̲a̲c̲k̲n̲o̲w̲l̲e̲d̲g̲e̲m̲e̲n̲t̲,̲ ̲w̲h̲i̲c̲h̲ ̲b̲ ̲a̲l̲o̲n̲e̲ ̲s̲e̲n̲d̲s̲,̲ ̲w̲h̲e̲n̲ ̲i̲t̲ ̲a̲p̲p̲l̲i̲e̲s̲ ̲t̲h̲e̲ ̲v̲a̲l̲u̲e̲.̲ ̲W̲e̲ ̲s̲h̲o̲w̲ ̲t̲h̲a̲t̲ ̲t̲h̲e̲ ̲v̲a̲l̲u̲e̲ ̲i̲s̲ ̲a̲d̲d̲r̲e̲s̲s̲e̲d̲ ̲t̲o̲ ̲b̲ ̲a̲n̲d̲ ̲t̲h̲a̲t̲ ̲t̲h̲i̲s̲ ̲S̲e̲n̲d̲ ̲s̲t̲a̲y̲s̲ ̲e̲n̲a̲b̲l̲e̲d̲ ̲u̲n̲t̲i̲l̲ ̲b̲ ̲a̲p̲p̲l̲i̲e̲s̲ ̲t̲h̲e̲ ̲v̲a̲l̲u̲e̲.̲ ̲C̲o̲n̲s̲i̲d̲e̲r̲ ̲t̲h̲e̲ ̲m̲e̲s̲s̲a̲g̲e̲ ̲w̲i̲t̲h̲ ̲w̲h̲i̲c̲h̲ ̲b̲ ̲l̲a̲s̲t̲ ̲r̲e̲c̲e̲i̲v̲e̲d̲ ̲t̲h̲e̲ ̲n̲a̲m̲e̲ ̲G̲.̲  
  -̲ ̲I̲t̲ ̲c̲a̲m̲e̲ ̲f̲r̲o̲m̲ ̲a̲,̲ ̲a̲n̲d̲ ̲i̲s̲ ̲n̲o̲t̲ ̲a̲ ̲v̲a̲l̲u̲e̲ ̲f̲o̲r̲ ̲a̲ ̲r̲e̲a̲d̲e̲r̲ ̲n̲a̲m̲e̲ ̲a̲d̲d̲r̲e̲s̲s̲e̲d̲ ̲t̲o̲ ̲s̲e̲v̲e̲r̲a̲l̲ ̲a̲g̲e̲n̲t̲s̲.̲ ̲T̲h̲e̲n̲ ̲b̲ ̲i̲s̲ ̲t̲h̲e̲ ̲d̲e̲s̲t̲i̲n̲a̲t̲i̲o̲n̲ ̲o̲f̲ ̲t̲h̲e̲ ̲`g̲l̲o̲b̲a̲l̲_̲s̲e̲n̲d̲` ̲g̲o̲a̲l̲ ̲o̲f̲ ̲G̲,̲ ̲o̲r̲ ̲a̲ ̲f̲o̲r̲w̲a̲r̲d̲e̲d̲ ̲i̲t̲s̲ ̲o̲w̲n̲ ̲n̲a̲m̲e̲,̲ ̲a̲n̲d̲ ̲r̲e̲c̲o̲r̲d̲e̲d̲ ̲b̲ ̲a̲s̲ ̲a̲ ̲h̲o̲l̲d̲e̲r̲ ̲a̲n̲d̲ ̲a̲d̲d̲r̲e̲s̲s̲e̲d̲ ̲a̲ ̲p̲e̲n̲d̲i̲n̲g̲ ̲v̲a̲l̲u̲e̲ ̲t̲o̲ ̲b̲ ̲(̲D̲e̲f̲i̲n̲i̲t̲i̲o̲n̲ ̲(̲G̲l̲o̲b̲a̲l̲i̲z̲e̲)̲)̲.̲ ̲I̲n̲ ̲b̲o̲t̲h̲ ̲c̲a̲s̲e̲s̲ ̲b̲ ̲m̲a̲y̲ ̲h̲a̲v̲e̲ ̲h̲a̲d̲ ̲t̲h̲e̲ ̲n̲a̲m̲e̲ ̲b̲e̲f̲o̲r̲e̲.̲ ̲T̲h̲e̲n̲ ̲b̲ ̲m̲a̲y̲ ̲h̲a̲v̲e̲ ̲d̲r̲o̲p̲p̲e̲d̲ ̲t̲h̲e̲ ̲c̲o̲p̲y̲ ̲b̲e̲f̲o̲r̲e̲ ̲t̲h̲e̲ ̲n̲a̲m̲e̲ ̲c̲a̲m̲e̲,̲ ̲a̲n̲d̲ ̲i̲t̲ ̲m̲a̲d̲e̲ ̲a̲ ̲r̲e̲q̲u̲e̲s̲t̲ ̲t̲o̲ ̲a̲,̲ ̲w̲h̲i̲c̲h̲ ̲i̲s̲ ̲n̲o̲t̲ ̲h̲e̲l̲d̲ ̲a̲t̲ ̲b̲.̲ ̲I̲t̲s̲ ̲S̲e̲n̲d̲ ̲i̲s̲ ̲t̲a̲k̲e̲n̲,̲ ̲a̲n̲d̲ ̲a̲ ̲c̲o̲p̲y̲ ̲a̲d̲d̲r̲e̲s̲s̲e̲d̲ ̲t̲o̲ ̲b̲ ̲i̲s̲ ̲t̲h̲e̲n̲ ̲u̲n̲d̲e̲l̲i̲v̲e̲r̲e̲d̲,̲ ̲a̲s̲ ̲i̲n̲ ̲t̲h̲e̲ ̲t̲h̲i̲r̲d̲ ̲c̲a̲s̲e̲ ̲b̲e̲l̲o̲w̲.̲  
  -̲ ̲I̲t̲ ̲c̲a̲m̲e̲ ̲f̲r̲o̲m̲ ̲a̲ ̲a̲n̲d̲ ̲i̲s̲ ̲a̲ ̲v̲a̲l̲u̲e̲ ̲f̲o̲r̲ ̲a̲ ̲r̲e̲a̲d̲e̲r̲ ̲n̲a̲m̲e̲.̲ ̲b̲ ̲a̲p̲p̲l̲i̲e̲d̲ ̲i̲t̲,̲ ̲a̲n̲d̲ ̲a̲c̲k̲n̲o̲w̲l̲e̲d̲g̲e̲d̲ ̲i̲t̲.̲ ̲I̲t̲s̲ ̲S̲e̲n̲d̲ ̲t̲o̲ ̲a̲ ̲i̲s̲ ̲t̲a̲k̲e̲n̲,̲ ̲a̲n̲d̲ ̲a̲ ̲t̲h̲e̲n̲ ̲r̲e̲c̲o̲r̲d̲s̲ ̲b̲ ̲a̲s̲ ̲a̲ ̲h̲o̲l̲d̲e̲r̲ ̲o̲f̲ ̲G̲,̲ ̲a̲n̲d̲ ̲a̲d̲d̲r̲e̲s̲s̲e̲s̲ ̲a̲ ̲p̲e̲n̲d̲i̲n̲g̲ ̲v̲a̲l̲u̲e̲ ̲o̲f̲ ̲G̲ ̲t̲o̲ ̲b̲,̲ ̲u̲n̲d̲e̲l̲i̲v̲e̲r̲e̲d̲.̲  
  -̲ ̲I̲t̲ ̲c̲a̲m̲e̲ ̲f̲r̲o̲m̲ ̲a̲n̲o̲t̲h̲e̲r̲ ̲a̲g̲e̲n̲t̲.̲ ̲b̲ ̲m̲a̲d̲e̲ ̲a̲ ̲r̲e̲q̲u̲e̲s̲t̲ ̲t̲o̲ ̲a̲,̲ ̲w̲h̲i̲c̲h̲ ̲i̲s̲ ̲h̲e̲l̲d̲ ̲a̲t̲ ̲b̲,̲ ̲r̲e̲p̲o̲r̲t̲e̲d̲ ̲a̲n̲d̲ ̲r̲e̲l̲e̲a̲s̲e̲d̲.̲ ̲I̲t̲s̲ ̲S̲e̲n̲d̲ ̲i̲s̲ ̲t̲a̲k̲e̲n̲.̲ ̲I̲f̲ ̲b̲ ̲i̲s̲ ̲n̲o̲t̲ ̲a̲ ̲r̲e̲c̲o̲r̲d̲e̲d̲ ̲h̲o̲l̲d̲e̲r̲ ̲o̲f̲ ̲G̲,̲ ̲t̲h̲e̲ ̲r̲e̲q̲u̲e̲s̲t̲ ̲i̲s̲ ̲h̲e̲l̲d̲ ̲a̲t̲ ̲a̲,̲ ̲r̲e̲p̲o̲r̲t̲e̲d̲ ̲a̲f̲t̲e̲r̲ ̲t̲h̲e̲ ̲r̲e̲q̲u̲e̲s̲t̲s̲ ̲b̲e̲f̲o̲r̲e̲ ̲i̲t̲,̲ ̲a̲n̲d̲ ̲a̲u̲t̲h̲o̲r̲i̲s̲e̲d̲.̲ ̲T̲h̲e̲n̲ ̲a̲ ̲r̲e̲c̲o̲r̲d̲s̲ ̲b̲,̲ ̲a̲n̲d̲ ̲a̲d̲d̲r̲e̲s̲s̲e̲s̲ ̲a̲ ̲p̲e̲n̲d̲i̲n̲g̲ ̲v̲a̲l̲u̲e̲ ̲t̲o̲ ̲b̲,̲ ̲u̲n̲d̲e̲l̲i̲v̲e̲r̲e̲d̲.̲ ̲I̲f̲ ̲b̲ ̲i̲s̲ ̲a̲ ̲r̲e̲c̲o̲r̲d̲e̲d̲ ̲h̲o̲l̲d̲e̲r̲,̲ ̲t̲h̲e̲ ̲c̲o̲p̲y̲ ̲a̲d̲d̲r̲e̲s̲s̲e̲d̲ ̲t̲o̲ ̲b̲ ̲b̲e̲c̲o̲m̲e̲s̲ ̲u̲n̲d̲e̲l̲i̲v̲e̲r̲e̲d̲.̲  
  A̲ ̲v̲a̲l̲u̲e̲ ̲t̲h̲a̲t̲ ̲i̲s̲ ̲n̲o̲t̲ ̲y̲e̲t̲ ̲p̲e̲n̲d̲i̲n̲g̲ ̲i̲s̲ ̲a̲d̲d̲r̲e̲s̲s̲e̲d̲ ̲t̲o̲ ̲e̲v̲e̲r̲y̲ ̲r̲e̲c̲o̲r̲d̲e̲d̲ ̲h̲o̲l̲d̲e̲r̲ ̲w̲h̲e̲n̲ ̲i̲t̲ ̲i̲s̲ ̲s̲e̲n̲t̲.̲ ̲I̲n̲ ̲e̲a̲c̲h̲ ̲c̲a̲s̲e̲ ̲a̲ ̲c̲o̲p̲y̲ ̲a̲d̲d̲r̲e̲s̲s̲e̲d̲ ̲t̲o̲ ̲b̲ ̲i̲s̲ ̲u̲n̲d̲e̲l̲i̲v̲e̲r̲e̲d̲ ̲a̲f̲t̲e̲r̲ ̲b̲ ̲h̲a̲s̲ ̲i̲t̲s̲ ̲e̲n̲t̲r̲y̲:̲ ̲a̲ ̲c̲o̲p̲y̲ ̲a̲d̲d̲r̲e̲s̲s̲e̲d̲ ̲t̲o̲ ̲b̲ ̲b̲e̲f̲o̲r̲e̲ ̲b̲ ̲f̲i̲r̲s̲t̲ ̲h̲a̲d̲ ̲a̲n̲ ̲e̲n̲t̲r̲y̲ ̲f̲o̲r̲ ̲G̲ ̲w̲a̲s̲ ̲e̲a̲r̲l̲y̲ ̲u̲n̲t̲i̲l̲ ̲t̲h̲e̲n̲.̲ ̲b̲ ̲h̲a̲s̲ ̲t̲h̲e̲ ̲e̲n̲t̲r̲y̲,̲ ̲s̲o̲ ̲t̲h̲e̲ ̲S̲e̲n̲d̲ ̲i̲s̲ ̲e̲n̲a̲b̲l̲e̲d̲ ̲u̲n̲t̲i̲l̲ ̲i̲t̲ ̲i̲s̲ ̲t̲a̲k̲e̲n̲.̲ ̲b̲ ̲t̲h̲e̲n̲ ̲a̲p̲p̲l̲i̲e̲s̲ ̲t̲h̲e̲ ̲v̲a̲l̲u̲e̲,̲ ̲a̲t̲ ̲o̲n̲c̲e̲ ̲o̲r̲,̲ ̲i̲f̲ ̲t̲h̲i̲s̲ ̲e̲n̲d̲ ̲i̲s̲ ̲h̲e̲l̲d̲,̲ ̲w̲h̲e̲n̲ ̲i̲t̲ ̲i̲s̲ ̲a̲u̲t̲h̲o̲r̲i̲s̲e̲d̲.̲  

## 59. IGLP, Correctness Proofs, Lemma (π is Correct)  (findings 15, 21; audit 4)

**Lemma (π is Correct).**  
For p̲r̲o̲g̲r̲a̲m̲s̲ ̲w̲i̲t̲h̲o̲u̲t̲ ̲w̲a̲i̲t̲i̲n̲g̲ ̲g̲u̲a̲r̲d̲s̲ ̲a̲n̲d̲ ̲f̲o̲r̲ authorised acyclic runs, ~~the implementation mapping π is correct.~~ π̲ ̲i̲s̲ ̲a̲ ̲c̲o̲r̲r̲e̲c̲t̲ ̲i̲m̲p̲l̲e̲m̲e̲n̲t̲a̲t̲i̲o̲n̲ ̲m̲a̲p̲p̲i̲n̲g̲ ̲f̲r̲o̲m̲ ̲m̲a̲d̲G̲L̲P̲ ̲t̲o̲ ̲m̲a̲G̲L̲P̲ ̲w̲i̲t̲h̲ ̲r̲e̲p̲o̲r̲t̲s̲.̲  

## 60. IGLP, Correctness Proofs, Proof of π is Correct, deleted  (findings 15, 21; audit 4)

~~**Proof.**~~  
~~Each agent's madGLP execution is deterministic at the local level (FIFO scheduling). For any correct madGLP run r', every madGLP Reduce that becomes enabled is eventually taken. Each such Reduce projects via π to a maGLP Reduce followed by its local Communicates (Proposition (Reduce Implementation)). A produced value stays pending at its producer until acknowledged; the current holder's entry exists from its localization, and the producer learns the holder from its own export, from the holder's request when the name was forwarded (the Send of the request being live), or from the acknowledgement of the enclosing value when that value was redirected (Definition (madGLP Send Transaction)); the Send of the value to that holder is then enabled, taken, and acknowledged—so every maGLP Communicate class that stays enabled is eventually taken. A madGLP Input projects to a maGLP Input followed by its local Communicate (Proposition (Input Implementation)), the Input in no class in either. The concatenation of these computations is an image of r' under π and, since r' is correct, every equivalence class that stays enabled in it is eventually taken: it is a correct maGLP run.~~  

## 61. IGLP, Correctness Proofs, Proof of π is Correct, new  (findings 15, 21; audit 4)

**P̲r̲o̲o̲f̲.̲**  
L̲e̲t̲ ̲r̲'̲ ̲b̲e̲ ̲a̲ ̲c̲o̲r̲r̲e̲c̲t̲ ̲a̲u̲t̲h̲o̲r̲i̲s̲e̲d̲ ̲a̲c̲y̲c̲l̲i̲c̲ ̲m̲a̲d̲G̲L̲P̲ ̲r̲u̲n̲ ̲o̲f̲ ̲a̲ ̲p̲r̲o̲g̲r̲a̲m̲ ̲w̲i̲t̲h̲o̲u̲t̲ ̲w̲a̲i̲t̲i̲n̲g̲ ̲g̲u̲a̲r̲d̲s̲.̲ ̲B̲y̲ ̲L̲e̲m̲m̲a̲ ̲(̲I̲m̲a̲g̲e̲s̲)̲,̲ ̲e̲a̲c̲h̲ ̲o̲f̲ ̲i̲t̲s̲ ̲t̲r̲a̲n̲s̲i̲t̲i̲o̲n̲s̲ ̲p̲r̲o̲j̲e̲c̲t̲s̲ ̲t̲o̲ ̲a̲ ̲s̲a̲f̲e̲ ̲c̲o̲m̲p̲u̲t̲a̲t̲i̲o̲n̲ ̲f̲r̲o̲m̲ ̲π̲ ̲o̲f̲ ̲t̲h̲e̲ ̲p̲r̲e̲f̲i̲x̲ ̲b̲e̲f̲o̲r̲e̲ ̲i̲t̲ ̲t̲o̲ ̲π̲ ̲o̲f̲ ̲t̲h̲e̲ ̲p̲r̲e̲f̲i̲x̲ ̲a̲f̲t̲e̲r̲ ̲i̲t̲.̲ ̲T̲h̲e̲ ̲c̲o̲n̲c̲a̲t̲e̲n̲a̲t̲i̲o̲n̲ ̲o̲f̲ ̲t̲h̲e̲s̲e̲ ̲i̲s̲ ̲a̲n̲ ̲i̲m̲a̲g̲e̲ ̲r̲ ̲o̲f̲ ̲r̲'̲.̲ ̲W̲e̲ ̲s̲h̲o̲w̲ ̲t̲h̲a̲t̲ ̲r̲ ̲i̲s̲ ̲l̲i̲v̲e̲.̲ ̲A̲s̲s̲u̲m̲e̲ ̲t̲h̲a̲t̲ ̲a̲ ̲c̲l̲a̲s̲s̲ ̲i̲s̲ ̲e̲n̲a̲b̲l̲e̲d̲ ̲i̲n̲ ̲e̲v̲e̲r̲y̲ ̲c̲o̲n̲f̲i̲g̲u̲r̲a̲t̲i̲o̲n̲ ̲o̲f̲ ̲a̲ ̲s̲u̲f̲f̲i̲x̲ ̲o̲f̲ ̲r̲,̲ ̲a̲n̲d̲ ̲t̲h̲a̲t̲ ̲n̲o̲ ̲m̲e̲m̲b̲e̲r̲ ̲o̲f̲ ̲t̲h̲e̲ ̲c̲l̲a̲s̲s̲ ̲o̲c̲c̲u̲r̲s̲ ̲i̲n̲ ̲t̲h̲e̲ ̲s̲u̲f̲f̲i̲x̲.̲  
*S̲t̲a̲r̲t̲ ̲p̲.̲* ̲T̲h̲e̲ ̲a̲g̲e̲n̲t̲ ̲p̲ ̲i̲s̲ ̲i̲n̲ ̲s̲₀̲ ̲i̲n̲ ̲t̲h̲e̲ ̲s̲u̲f̲f̲i̲x̲ ̲o̲f̲ ̲r̲,̲ ̲a̲n̲d̲ ̲s̲o̲ ̲i̲n̲ ̲a̲ ̲s̲u̲f̲f̲i̲x̲ ̲o̲f̲ ̲r̲'̲.̲ ̲I̲t̲s̲ ̲S̲t̲a̲r̲t̲ ̲i̲s̲ ̲e̲n̲a̲b̲l̲e̲d̲ ̲t̲h̲e̲r̲e̲,̲ ̲a̲n̲d̲ ̲i̲s̲ ̲t̲a̲k̲e̲n̲.̲  
*R̲e̲d̲u̲c̲e̲ ̲p̲ ̲o̲f̲ ̲a̲ ̲g̲o̲a̲l̲ ̲A̲ ̲w̲i̲t̲h̲ ̲a̲ ̲c̲l̲a̲u̲s̲e̲ ̲C̲.̲* ̲A̲ ̲i̲s̲ ̲a̲ ̲g̲o̲a̲l̲ ̲o̲f̲ ̲p̲ ̲t̲h̲r̲o̲u̲g̲h̲o̲u̲t̲ ̲t̲h̲e̲ ̲s̲u̲f̲f̲i̲x̲,̲ ̲s̲i̲n̲c̲e̲ ̲a̲ ̲R̲e̲d̲u̲c̲e̲ ̲w̲i̲t̲h̲ ̲a̲n̲o̲t̲h̲e̲r̲ ̲c̲l̲a̲u̲s̲e̲ ̲r̲e̲m̲o̲v̲e̲s̲ ̲i̲t̲,̲ ̲a̲n̲d̲ ̲a̲f̲t̲e̲r̲ ̲i̲t̲ ̲t̲h̲e̲ ̲c̲l̲a̲s̲s̲ ̲i̲s̲ ̲n̲o̲t̲ ̲e̲n̲a̲b̲l̲e̲d̲.̲ ̲B̲y̲ ̲L̲e̲m̲m̲a̲ ̲(̲I̲m̲a̲g̲e̲s̲)̲,̲ ̲m̲a̲d̲G̲L̲P̲ ̲h̲a̲s̲ ̲a̲ ̲g̲o̲a̲l̲ ̲o̲f̲ ̲p̲ ̲w̲i̲t̲h̲ ̲t̲h̲e̲ ̲i̲d̲e̲n̲t̲i̲f̲i̲e̲r̲ ̲o̲f̲ ̲A̲ ̲w̲h̲o̲s̲e̲ ̲i̲m̲a̲g̲e̲ ̲i̲s̲ ̲A̲,̲ ̲b̲u̲t̲ ̲f̲o̲r̲ ̲t̲h̲e̲ ̲r̲e̲a̲d̲e̲r̲s̲ ̲i̲n̲ ̲t̲h̲e̲ ̲p̲l̲a̲c̲e̲s̲ ̲o̲f̲ ̲r̲e̲a̲d̲e̲r̲s̲ ̲t̲h̲a̲t̲ ̲s̲t̲a̲y̲.̲ ̲S̲o̲ ̲w̲i̲t̲h̲ ̲e̲a̲c̲h̲ ̲c̲l̲a̲u̲s̲e̲ ̲t̲h̲e̲ ̲r̲e̲d̲u̲c̲t̲i̲o̲n̲s̲ ̲o̲f̲ ̲t̲h̲e̲ ̲t̲w̲o̲ ̲b̲o̲t̲h̲ ̲s̲u̲c̲c̲e̲e̲d̲,̲ ̲b̲o̲t̲h̲ ̲s̲u̲s̲p̲e̲n̲d̲ ̲o̲r̲ ̲b̲o̲t̲h̲ ̲f̲a̲i̲l̲.̲ ̲A̲s̲ ̲i̲n̲ ̲t̲h̲e̲ ̲p̲r̲o̲o̲f̲ ̲o̲f̲ ̲L̲e̲m̲m̲a̲ ̲(̲τ̲ ̲i̲s̲ ̲C̲o̲r̲r̲e̲c̲t̲)̲:̲  
-̲ ̲I̲f̲ ̲i̲t̲ ̲i̲s̲ ̲i̲n̲ ̲F̲ₚ̲,̲ ̲n̲o̲ ̲c̲l̲a̲u̲s̲e̲ ̲s̲u̲c̲c̲e̲e̲d̲s̲ ̲l̲a̲t̲e̲r̲.̲ ̲T̲h̲e̲ ̲g̲o̲a̲l̲ ̲`p̲e̲r̲s̲o̲n̲`,̲ ̲w̲h̲i̲c̲h̲ ̲I̲n̲p̲u̲t̲ ̲c̲h̲a̲n̲g̲e̲s̲,̲ ̲h̲a̲s̲ ̲n̲o̲ ̲c̲l̲a̲u̲s̲e̲.̲  
-̲ ̲I̲f̲ ̲i̲t̲ ̲i̲s̲ ̲i̲n̲ ̲S̲ₚ̲ ̲w̲i̲t̲h̲ ̲t̲h̲e̲ ̲s̲u̲s̲p̲e̲n̲s̲i̲o̲n̲ ̲s̲e̲t̲ ̲W̲,̲ ̲n̲o̲ ̲c̲l̲a̲u̲s̲e̲ ̲s̲u̲c̲c̲e̲e̲d̲s̲ ̲w̲h̲i̲l̲e̲ ̲n̲o̲ ̲r̲e̲a̲d̲e̲r̲ ̲o̲f̲ ̲W̲ ̲i̲s̲ ̲a̲s̲s̲i̲g̲n̲e̲d̲,̲ ̲a̲n̲d̲ ̲w̲h̲e̲n̲ ̲o̲n̲e̲ ̲i̲s̲ ̲a̲s̲s̲i̲g̲n̲e̲d̲ ̲t̲h̲e̲ ̲g̲o̲a̲l̲ ̲i̲s̲ ̲m̲o̲v̲e̲d̲ ̲t̲o̲ ̲A̲ₚ̲.̲  
-̲ ̲I̲f̲ ̲i̲t̲ ̲i̲s̲ ̲i̲n̲ ̲A̲ₚ̲,̲ ̲i̲t̲ ̲c̲o̲m̲e̲s̲ ̲t̲o̲ ̲t̲h̲e̲ ̲h̲e̲a̲d̲ ̲a̲f̲t̲e̲r̲ ̲f̲i̲n̲i̲t̲e̲l̲y̲ ̲m̲a̲n̲y̲ ̲R̲e̲d̲u̲c̲e̲s̲ ̲o̲f̲ ̲p̲,̲ ̲e̲a̲c̲h̲ ̲o̲f̲ ̲w̲h̲i̲c̲h̲ ̲i̲s̲ ̲t̲a̲k̲e̲n̲.̲ ̲T̲h̲e̲ ̲c̲l̲a̲s̲s̲ ̲i̲s̲ ̲e̲n̲a̲b̲l̲e̲d̲ ̲t̲h̲e̲n̲,̲ ̲s̲o̲ ̲t̲h̲e̲ ̲R̲e̲d̲u̲c̲e̲ ̲o̲f̲ ̲m̲a̲d̲G̲L̲P̲ ̲i̲s̲ ̲w̲i̲t̲h̲ ̲C̲,̲ ̲a̲n̲d̲ ̲i̲t̲ ̲p̲r̲o̲j̲e̲c̲t̲s̲ ̲t̲o̲ ̲a̲ ̲m̲e̲m̲b̲e̲r̲ ̲o̲f̲ ̲t̲h̲e̲ ̲c̲l̲a̲s̲s̲.̲  
*C̲o̲m̲m̲u̲n̲i̲c̲a̲t̲e̲ ̲s̲ ̲t̲o̲ ̲q̲ ̲o̲f̲ ̲{̲X̲?̲ ̲:̲=̲ ̲T̲}̲ ̲t̲o̲ ̲a̲ ̲g̲o̲a̲l̲ ̲A̲.̲* ̲X̲?̲ ̲o̲c̲c̲u̲r̲s̲ ̲i̲n̲ ̲A̲ ̲i̲n̲ ̲t̲h̲e̲ ̲s̲u̲f̲f̲i̲x̲,̲ ̲i̲n̲ ̲o̲n̲e̲ ̲p̲l̲a̲c̲e̲.̲ ̲I̲f̲ ̲A̲ ̲i̲s̲ ̲t̲h̲e̲ ̲g̲o̲a̲l̲ ̲`n̲e̲t̲w̲o̲r̲k̲`,̲ ̲f̲i̲n̲i̲t̲e̲l̲y̲ ̲m̲a̲n̲y̲ ̲m̲e̲s̲s̲a̲g̲e̲s̲ ̲a̲r̲e̲ ̲b̲e̲f̲o̲r̲e̲ ̲t̲h̲a̲t̲ ̲o̲f̲ ̲X̲?̲ ̲i̲n̲ ̲i̲t̲s̲ ̲l̲i̲s̲t̲,̲ ̲s̲o̲ ̲f̲r̲o̲m̲ ̲s̲o̲m̲e̲ ̲c̲o̲n̲f̲i̲g̲u̲r̲a̲t̲i̲o̲n̲ ̲o̲n̲ ̲t̲h̲e̲ ̲p̲l̲a̲c̲e̲ ̲i̲s̲ ̲t̲h̲e̲ ̲s̲a̲m̲e̲.̲ ̲B̲y̲ ̲L̲e̲m̲m̲a̲ ̲(̲I̲m̲a̲g̲e̲s̲)̲,̲ ̲t̲h̲e̲ ̲g̲o̲a̲l̲ ̲o̲f̲ ̲q̲ ̲i̲n̲ ̲r̲'̲ ̲w̲i̲t̲h̲ ̲t̲h̲e̲ ̲i̲d̲e̲n̲t̲i̲f̲i̲e̲r̲ ̲o̲f̲ ̲A̲ ̲h̲a̲s̲ ̲i̲n̲ ̲t̲h̲i̲s̲ ̲p̲l̲a̲c̲e̲ ̲a̲ ̲r̲e̲a̲d̲e̲r̲ ̲o̲r̲ ̲a̲ ̲r̲e̲a̲d̲e̲r̲ ̲n̲a̲m̲e̲ ̲u̲.̲  
-̲ ̲*u̲ ̲s̲t̲a̲y̲s̲,̲ ̲f̲r̲o̲m̲ ̲s̲o̲m̲e̲ ̲c̲o̲n̲f̲i̲g̲u̲r̲a̲t̲i̲o̲n̲ ̲o̲n̲.̲* ̲I̲f̲ ̲T̲ ̲i̲s̲ ̲a̲ ̲r̲e̲a̲d̲e̲r̲,̲ ̲s̲t̲e̲p̲ ̲4̲ ̲o̲f̲ ̲π̲ ̲m̲a̲k̲e̲s̲ ̲t̲h̲e̲ ̲C̲o̲m̲m̲u̲n̲i̲c̲a̲t̲e̲.̲ ̲I̲f̲ ̲T̲ ̲i̲s̲ ̲n̲o̲t̲ ̲a̲ ̲r̲e̲a̲d̲e̲r̲,̲ ̲l̲e̲t̲ ̲u̲ ̲b̲e̲ ̲a̲ ̲l̲o̲c̲a̲l̲ ̲r̲e̲a̲d̲e̲r̲.̲ ̲I̲t̲s̲ ̲i̲m̲a̲g̲e̲ ̲u̲n̲f̲o̲l̲d̲s̲ ̲t̲o̲ ̲X̲?̲,̲ ̲a̲n̲d̲ ̲s̲o̲ ̲t̲o̲ ̲T̲,̲ ̲w̲h̲i̲c̲h̲ ̲c̲o̲n̲t̲r̲a̲d̲i̲c̲t̲s̲ ̲L̲e̲m̲m̲a̲ ̲(̲D̲e̲l̲i̲v̲e̲r̲y̲)̲.̲ ̲L̲e̲t̲ ̲u̲ ̲b̲e̲ ̲a̲ ̲g̲l̲o̲b̲a̲l̲ ̲n̲a̲m̲e̲.̲ ̲T̲h̲e̲n̲ ̲i̲t̲ ̲i̲s̲ ̲i̲n̲ ̲a̲ ̲c̲o̲l̲d̲ ̲c̲a̲l̲l̲ ̲i̲n̲ ̲M̲_̲q̲.̲ ̲T̲h̲e̲ ̲r̲u̲n̲ ̲i̲s̲ ̲a̲u̲t̲h̲o̲r̲i̲s̲e̲d̲,̲ ̲s̲o̲ ̲t̲h̲e̲ ̲c̲o̲l̲d̲ ̲c̲a̲l̲l̲ ̲i̲s̲ ̲t̲o̲ ̲a̲n̲ ̲a̲g̲e̲n̲t̲ ̲o̲f̲ ̲P̲,̲ ̲w̲h̲i̲c̲h̲ ̲s̲t̲a̲r̲t̲s̲.̲ ̲S̲o̲ ̲t̲h̲e̲ ̲S̲e̲n̲d̲ ̲o̲f̲ ̲t̲h̲e̲ ̲c̲o̲l̲d̲ ̲c̲a̲l̲l̲ ̲i̲s̲ ̲t̲a̲k̲e̲n̲,̲ ̲a̲n̲d̲ ̲u̲ ̲d̲o̲e̲s̲ ̲n̲o̲t̲ ̲s̲t̲a̲y̲.̲  
-̲ ̲*N̲o̲ ̲r̲e̲a̲d̲e̲r̲ ̲o̲r̲ ̲r̲e̲a̲d̲e̲r̲ ̲n̲a̲m̲e̲ ̲s̲t̲a̲y̲s̲ ̲i̲n̲ ̲t̲h̲e̲ ̲p̲l̲a̲c̲e̲.̲* ̲B̲y̲ ̲s̲t̲e̲p̲ ̲3̲ ̲o̲f̲ ̲π̲,̲ ̲X̲?̲ ̲i̲s̲ ̲t̲h̲e̲ ̲i̲m̲a̲g̲e̲ ̲o̲f̲ ̲e̲a̲c̲h̲ ̲o̲f̲ ̲t̲h̲e̲m̲.̲ ̲I̲f̲ ̲o̲n̲e̲ ̲l̲o̲c̲a̲l̲ ̲r̲e̲a̲d̲e̲r̲ ̲i̲s̲ ̲r̲e̲p̲l̲a̲c̲e̲d̲ ̲i̲n̲ ̲t̲h̲e̲ ̲p̲l̲a̲c̲e̲ ̲b̲y̲ ̲a̲n̲o̲t̲h̲e̲r̲,̲ ̲t̲h̲e̲ ̲i̲m̲a̲g̲e̲ ̲o̲f̲ ̲t̲h̲e̲ ̲f̲i̲r̲s̲t̲ ̲u̲n̲f̲o̲l̲d̲s̲ ̲t̲o̲ ̲t̲h̲e̲ ̲i̲m̲a̲g̲e̲ ̲o̲f̲ ̲t̲h̲e̲ ̲s̲e̲c̲o̲n̲d̲ ̲b̲y̲ ̲a̲n̲ ̲a̲s̲s̲i̲g̲n̲m̲e̲n̲t̲ ̲t̲o̲ ̲X̲?̲,̲ ̲a̲n̲d̲ ̲t̲h̲e̲ ̲a̲s̲s̲i̲g̲n̲m̲e̲n̲t̲s̲ ̲a̲r̲e̲ ̲a̲c̲y̲c̲l̲i̲c̲,̲ ̲s̲o̲ ̲t̲h̲e̲ ̲i̲m̲a̲g̲e̲s̲ ̲d̲i̲f̲f̲e̲r̲.̲ ̲A̲ ̲R̲e̲d̲u̲c̲e̲ ̲o̲f̲ ̲`s̲e̲n̲d̲_̲t̲o̲_̲n̲e̲t̲` ̲r̲e̲p̲l̲a̲c̲e̲s̲ ̲a̲ ̲l̲o̲c̲a̲l̲ ̲r̲e̲a̲d̲e̲r̲ ̲b̲y̲ ̲a̲ ̲n̲a̲m̲e̲,̲ ̲a̲n̲d̲ ̲t̲h̲e̲ ̲S̲e̲n̲d̲ ̲o̲f̲ ̲t̲h̲e̲ ̲c̲o̲l̲d̲ ̲c̲a̲l̲l̲ ̲i̲s̲ ̲t̲h̲e̲n̲ ̲t̲a̲k̲e̲n̲,̲ ̲a̲s̲ ̲a̲b̲o̲v̲e̲.̲ ̲A̲f̲t̲e̲r̲ ̲i̲t̲ ̲X̲?̲ ̲d̲o̲e̲s̲ ̲n̲o̲t̲ ̲o̲c̲c̲u̲r̲ ̲i̲n̲ ̲A̲,̲ ̲s̲o̲ ̲t̲h̲e̲ ̲c̲l̲a̲s̲s̲ ̲i̲s̲ ̲n̲o̲t̲ ̲e̲n̲a̲b̲l̲e̲d̲.̲  
*C̲o̲l̲d̲-̲c̲a̲l̲l̲ ̲p̲ ̲t̲o̲ ̲q̲ ̲o̲f̲ ̲a̲ ̲m̲e̲s̲s̲a̲g̲e̲.̲* ̲T̲h̲e̲ ̲m̲e̲s̲s̲a̲g̲e̲ ̲i̲s̲ ̲i̲n̲ ̲t̲h̲e̲ ̲l̲i̲s̲t̲ ̲S̲ ̲o̲f̲ ̲t̲h̲e̲ ̲g̲o̲a̲l̲ ̲`n̲e̲t̲w̲o̲r̲k̲` ̲o̲f̲ ̲p̲,̲ ̲a̲n̲d̲ ̲t̲h̲e̲ ̲f̲i̲r̲s̲t̲ ̲a̲r̲g̲u̲m̲e̲n̲t̲s̲ ̲o̲f̲ ̲t̲h̲e̲ ̲m̲e̲s̲s̲a̲g̲e̲s̲ ̲b̲e̲f̲o̲r̲e̲ ̲i̲t̲ ̲a̲r̲e̲ ̲g̲r̲o̲u̲n̲d̲.̲ ̲I̲f̲ ̲i̲t̲ ̲i̲s̲ ̲i̲n̲ ̲t̲h̲e̲ ̲a̲r̲g̲u̲m̲e̲n̲t̲ ̲o̲f̲ ̲`s̲e̲n̲d̲_̲t̲o̲_̲n̲e̲t̲`,̲ ̲t̲h̲i̲s̲ ̲g̲o̲a̲l̲ ̲d̲o̲e̲s̲ ̲n̲o̲t̲ ̲s̲u̲s̲p̲e̲n̲d̲ ̲o̲n̲ ̲a̲ ̲m̲e̲s̲s̲a̲g̲e̲ ̲b̲e̲f̲o̲r̲e̲ ̲i̲t̲.̲ ̲S̲o̲ ̲i̲t̲ ̲i̲s̲ ̲r̲e̲d̲u̲c̲e̲d̲ ̲o̲n̲c̲e̲ ̲f̲o̲r̲ ̲e̲a̲c̲h̲ ̲o̲f̲ ̲t̲h̲e̲m̲ ̲a̲n̲d̲ ̲f̲o̲r̲ ̲t̲h̲i̲s̲ ̲m̲e̲s̲s̲a̲g̲e̲,̲ ̲w̲h̲i̲c̲h̲ ̲i̲s̲ ̲t̲h̲e̲n̲ ̲i̲n̲ ̲M̲ₚ̲.̲ ̲I̲t̲s̲ ̲S̲e̲n̲d̲ ̲i̲s̲ ̲e̲n̲a̲b̲l̲e̲d̲,̲ ̲s̲i̲n̲c̲e̲ ̲q̲ ̲h̲a̲s̲ ̲a̲ ̲g̲o̲a̲l̲ ̲`n̲e̲t̲w̲o̲r̲k̲` ̲a̲n̲d̲ ̲a̲ ̲c̲o̲l̲d̲ ̲c̲a̲l̲l̲ ̲i̲s̲ ̲n̲o̲t̲ ̲h̲e̲l̲d̲.̲ ̲S̲o̲ ̲t̲h̲e̲ ̲S̲e̲n̲d̲ ̲i̲s̲ ̲t̲a̲k̲e̲n̲,̲ ̲a̲n̲d̲ ̲i̲t̲ ̲p̲r̲o̲j̲e̲c̲t̲s̲ ̲t̲o̲ ̲a̲ ̲m̲e̲m̲b̲e̲r̲ ̲o̲f̲ ̲t̲h̲e̲ ̲c̲l̲a̲s̲s̲.̲  
E̲a̲c̲h̲ ̲c̲a̲s̲e̲ ̲c̲o̲n̲t̲r̲a̲d̲i̲c̲t̲s̲ ̲t̲h̲e̲ ̲a̲s̲s̲u̲m̲p̲t̲i̲o̲n̲.̲ ̲I̲n̲p̲u̲t̲ ̲a̲n̲d̲ ̲R̲e̲p̲o̲r̲t̲ ̲a̲r̲e̲ ̲i̲n̲ ̲n̲o̲ ̲c̲l̲a̲s̲s̲.̲ ̲S̲o̲ ̲r̲ ̲i̲s̲ ̲a̲ ̲c̲o̲r̲r̲e̲c̲t̲ ̲r̲u̲n̲ ̲o̲f̲ ̲m̲a̲G̲L̲P̲ ̲w̲i̲t̲h̲ ̲r̲e̲p̲o̲r̲t̲s̲.̲  

## 62. IGLP, Correctness, paragraph  (findings 15, 21; audit 4)

Global links implement maGLP shared variable pairs via message passing; Definition (Global Link) treats the case of a writer at p and reader at q (Section (Implementing Multiagent GLP with Deterministic Agents)), with the mirror case alongside. The implementation mapping π from ~~madGLP configurations~~ t̲h̲e̲ ̲r̲u̲n̲s̲ ̲o̲f̲ ̲m̲a̲d̲G̲L̲P̲ ̲a̲n̲d̲ ̲t̲h̲e̲i̲r̲ ̲f̲i̲n̲i̲t̲e̲ ̲p̲r̲e̲f̲i̲x̲e̲s̲ to maGLP configurations reconstructs the resolvent and readers substitution while forgetting implementation details (goal classification, global writers tables, message queues, `global_send` goals).  

## 63. IGLP, Correctness, paragraph  (findings 15, 21; audit 4)

The agent-deterministic, message-passing execution takes only steps that maGLP's nondeterministic shared-variable semantics admits, and every step it requires: ~~each of its runs~~ a̲ ̲c̲o̲r̲r̲e̲c̲t̲ ̲r̲u̲n̲ ̲o̲f̲ ̲i̲t̲,̲ ̲a̲u̲t̲h̲o̲r̲i̲s̲e̲d̲ ̲a̲n̲d̲ ̲a̲c̲y̲c̲l̲i̲c̲,̲ ̲o̲f̲ ̲a̲ ̲p̲r̲o̲g̲r̲a̲m̲ ̲w̲i̲t̲h̲o̲u̲t̲ ̲w̲a̲i̲t̲i̲n̲g̲ ̲g̲u̲a̲r̲d̲s̲ ̲(̲R̲e̲m̲a̲r̲k̲ ̲(̲A̲u̲t̲h̲o̲r̲i̲s̲e̲d̲ ̲R̲u̲n̲s̲)̲)̲,̲ has an image that is a correct maGLP run, and ~~so gives~~ s̲o̲,̲ ̲i̲f̲ ̲i̲t̲ ̲i̲s̲ ̲f̲i̲n̲i̲t̲e̲,̲ ̲h̲a̲s̲ one of the outcomes maGLP ~~admits.[full~~ a̲d̲m̲i̲t̲s̲.̲ ̲W̲h̲e̲n̲ ̲t̲h̲e̲ ̲r̲u̲n̲t̲i̲m̲e̲ ̲h̲o̲l̲d̲s̲ ̲a̲ ̲f̲o̲r̲w̲a̲r̲d̲e̲d̲ ̲l̲i̲n̲k̲ ̲i̲t̲ ̲r̲e̲p̲o̲r̲t̲s̲ ̲i̲t̲ ̲t̲o̲ ̲t̲h̲e̲ ̲p̲r̲o̲g̲r̲a̲m̲ ̲i̲n̲ ̲t̲h̲e̲ ̲n̲e̲t̲w̲o̲r̲k̲ ̲i̲n̲p̲u̲t̲ ̲s̲t̲r̲e̲a̲m̲,̲ ̲a̲n̲d̲ ̲t̲h̲e̲ ̲m̲a̲G̲L̲P̲ ̲t̲h̲a̲t̲ ̲m̲a̲d̲G̲L̲P̲ ̲i̲m̲p̲l̲e̲m̲e̲n̲t̲s̲ ̲h̲a̲s̲ ̲t̲h̲e̲s̲e̲ ̲r̲e̲p̲o̲r̲t̲s̲ ̲(̲D̲e̲f̲i̲n̲i̲t̲i̲o̲n̲ ̲(̲m̲a̲G̲L̲P̲ ̲w̲i̲t̲h̲ ̲R̲e̲p̲o̲r̲t̲s̲)̲)̲.̲[̲f̲u̲l̲l̲ version: | short version: The full proof appears in the full version.]  

## 64. IGLP, Correctness, Theorem (madGLP Correctly Implements maGLP)  (findings 15, 21; audit 4)

**Theorem (madGLP Correctly Implements maGLP).**  
~~[full version: For authorised acyclic runs (Remark (Authorised Runs)), the | short version: The]~~ F̲o̲r̲ ̲p̲r̲o̲g̲r̲a̲m̲s̲ ̲w̲i̲t̲h̲o̲u̲t̲ ̲w̲a̲i̲t̲i̲n̲g̲ ̲g̲u̲a̲r̲d̲s̲ ̲a̲n̲d̲ ̲f̲o̲r̲ ̲a̲u̲t̲h̲o̲r̲i̲s̲e̲d̲ ̲a̲c̲y̲c̲l̲i̲c̲ ̲r̲u̲n̲s̲,̲ ̲t̲h̲e̲ implementation (madGLP, π) of maGLP ~~is correct.~~ w̲i̲t̲h̲ ̲r̲e̲p̲o̲r̲t̲s̲ ̲i̲s̲ ̲c̲o̲r̲r̲e̲c̲t̲.̲ ̲T̲h̲e̲ ̲i̲m̲a̲g̲e̲ ̲o̲f̲ ̲a̲ ̲r̲u̲n̲ ̲t̲h̲a̲t̲ ̲r̲e̲p̲o̲r̲t̲s̲ ̲n̲o̲ ̲l̲i̲n̲k̲ ̲i̲s̲ ̲a̲ ̲r̲u̲n̲ ̲o̲f̲ ̲m̲a̲G̲L̲P̲.̲  

## 65. IGLP, Correctness, Proof of madGLP Correctly Implements maGLP  (findings 15, 21; audit 4)

**Proof.**  
By Lemma (π is Correct). A̲ ̲r̲u̲n̲ ̲t̲h̲a̲t̲ ̲r̲e̲p̲o̲r̲t̲s̲ ̲n̲o̲ ̲l̲i̲n̲k̲ ̲h̲a̲s̲ ̲a̲n̲ ̲i̲m̲a̲g̲e̲ ̲w̲i̲t̲h̲ ̲n̲o̲ ̲R̲e̲p̲o̲r̲t̲,̲ ̲b̲y̲ ̲D̲e̲f̲i̲n̲i̲t̲i̲o̲n̲ ̲(̲I̲m̲p̲l̲e̲m̲e̲n̲t̲a̲t̲i̲o̲n̲ ̲M̲a̲p̲p̲i̲n̲g̲ ̲π̲)̲.̲  

## 66. IGLP, Correctness, Corollary (Global Links Correctly Implement Shared Variables)  (findings 15, 21; audit 4)

**Corollary (Global Links Correctly Implement Shared Variables).**  
Two local pairs joined by a global link together with its `global_send` goal correctly implement a maGLP shared variable ~~pair[full~~ p̲a̲i̲r̲,̲ ̲i̲n̲ ̲a̲u̲t̲h̲o̲r̲i̲s̲e̲d̲ ̲a̲c̲y̲c̲l̲i̲c̲ ̲r̲u̲n̲s̲ ̲o̲f̲ ̲p̲r̲o̲g̲r̲a̲m̲s̲ ̲w̲i̲t̲h̲o̲u̲t̲ ̲w̲a̲i̲t̲i̲n̲g̲ ̲g̲u̲a̲r̲d̲s̲[̲f̲u̲l̲l̲ version: , including the case where both ends of a pair are exported].  

## 67. IGLP, madGLP is Grassroots, paragraph  (finding 8; audit 5)

A protocol is *grassroots* [Lewis and Shapiro 2026] if any two disjoint groups of agents can each run it independently—every interleaving of their independent correct runs is a correct run of the combined group (*obliviousness*)—yet two groups that have not interacted can always do so (*interactivity*). The maGLP protocol over a program that names no agent and uses cold calls is grassroots [GLP]: an agent is a constant, a program *names no agent* if none occurs in it, and it *uses cold calls* ~~if, from every reachable local state, the person's naming an agent q is followed by reductions after which the program cold-calls q.~~ i̲f̲ ̲e̲v̲e̲r̲y̲ ̲f̲i̲n̲i̲t̲e̲ ̲r̲u̲n̲ ̲o̲f̲ ̲t̲h̲e̲ ̲p̲r̲o̲t̲o̲c̲o̲l̲ ̲i̲n̲ ̲w̲h̲i̲c̲h̲ ̲a̲g̲e̲n̲t̲s̲ ̲p̲ ̲a̲n̲d̲ ̲q̲ ̲h̲a̲v̲e̲ ̲h̲a̲d̲ ̲n̲o̲ ̲i̲n̲t̲e̲r̲a̲c̲t̲i̲o̲n̲ ̲e̲x̲t̲e̲n̲d̲s̲ ̲t̲o̲ ̲o̲n̲e̲ ̲a̲t̲ ̲w̲h̲o̲s̲e̲ ̲l̲a̲s̲t̲ ̲c̲o̲n̲f̲i̲g̲u̲r̲a̲t̲i̲o̲n̲ ̲p̲ ̲c̲a̲n̲ ̲c̲o̲l̲d̲-̲c̲a̲l̲l̲ ̲q̲.̲ ̲I̲n̲ ̲m̲a̲G̲L̲P̲ ̲t̲h̲i̲s̲ ̲m̲e̲a̲n̲s̲ ̲t̲h̲a̲t̲ ̲C̲o̲l̲d̲-̲c̲a̲l̲l̲ ̲p̲ ̲t̲o̲ ̲q̲ ̲i̲s̲ ̲e̲n̲a̲b̲l̲e̲d̲,̲ ̲a̲n̲d̲ ̲i̲n̲ ̲m̲a̲d̲G̲L̲P̲ ̲t̲h̲a̲t̲ ̲t̲h̲e̲ ̲S̲e̲n̲d̲ ̲o̲f̲ ̲a̲ ̲c̲o̲l̲d̲ ̲c̲a̲l̲l̲ ̲f̲r̲o̲m̲ ̲p̲ ̲t̲o̲ ̲q̲,̲ ̲w̲h̲i̲c̲h̲ ̲q̲ ̲d̲o̲e̲s̲ ̲n̲o̲t̲ ̲d̲r̲o̲p̲,̲ ̲i̲s̲ ̲e̲n̲a̲b̲l̲e̲d̲.̲ By the *madGLP protocol* over a program we mean the family with one madGLP transition system per finite set of agents P (Definition (madGLP Transition System)), on the local states in which no agent outside P occurs, and likewise for maGLP.  

## 68. IGLP, madGLP is Grassroots, Theorem (madGLP is Grassroots)  (finding 8; audit 5)

**Theorem (madGLP is Grassroots).**  
The madGLP protocol over a program that names no agent and uses cold calls i̲n̲ ̲t̲h̲i̲s̲ ̲p̲r̲o̲t̲o̲c̲o̲l̲ is grassroots.  

## 69. IGLP, Transactions-Based Grassroots Protocols, Proof of madGLP is Grassroots  (finding 8; audit 5)

**Proof (Proof of Theorem (madGLP is Grassroots)).**  
Let ℱ̲ ̲b̲e̲ ̲t̲h̲e̲ ̲m̲a̲d̲G̲L̲P̲ ̲p̲r̲o̲t̲o̲c̲o̲l̲ ̲o̲v̲e̲r̲ ̲M̲,̲ ̲a̲n̲d̲ ̲l̲e̲t̲ M name no agent and use cold ~~calls, and ℱ be the madGLP protocol over M: for~~ c̲a̲l̲l̲s̲ ̲i̲n̲ ̲i̲t̲.̲ ̲F̲o̲r̲ a finite P ⊂ Π, S(P) is the set of madGLP local states in which no agent outside P ~~occurs, an agent occurring~~ o̲c̲c̲u̲r̲s̲.̲ ̲A̲n̲ ̲a̲g̲e̲n̲t̲ ̲o̲c̲c̲u̲r̲s̲ in a local state as a constant in a ~~goal,~~ g̲o̲a̲l̲ ̲o̲r̲ ̲i̲n̲ ̲t̲h̲e̲ ̲t̲e̲r̲m̲ ̲o̲f̲ ̲a̲ ̲m̲e̲s̲s̲a̲g̲e̲,̲ as the anchor of a global name, in an entry of Wₚ or a record of Uₚ, ~~or~~ as the addressee of a message in ~~Mₚ; and~~ M̲ₚ̲,̲ ̲o̲r̲ ̲i̲n̲ ̲H̲ₚ̲,̲ ̲E̲ₚ̲ ̲o̲r̲ ̲B̲ₚ̲.̲ ℱ(P) is the madGLP transition system over P and M (Definition (madGLP Transition System)) with its configurations restricted to S(P)^P. By Theorem (Transactions-Based Grassroots), it suffices to show that ℱ is a transactions-based protocol with input over a contained set of transactions, that it satisfies the condition of Proposition (Obliviousness Condition with Input), and that it is interactive.  
*Transactions-based with input*: Let R be the S̲t̲a̲r̲t̲,̲ Reduce and Send transactions of Definition (madGLP Transition System) over every finite set of agents, I its Input transactions, and ∼ its equivalence. Distinct transactions have disjoint closures (Section (Multiagent Transition Systems)): two over the same participants differ on ~~them, and a Send, which removes a message from the sender's Mₚ or marks it pending, agrees on the sender with no Reduce or Input, which leave Mₚ as it is.~~ t̲h̲e̲m̲.̲ ̲F̲o̲r̲ ̲t̲w̲o̲ ̲o̲v̲e̲r̲ ̲d̲i̲f̲f̲e̲r̲e̲n̲t̲ ̲p̲a̲r̲t̲i̲c̲i̲p̲a̲n̲t̲s̲,̲ ̲c̲o̲n̲s̲i̲d̲e̲r̲ ̲t̲h̲e̲ ̲a̲g̲e̲n̲t̲s̲ ̲t̲h̲a̲t̲ ̲e̲a̲c̲h̲ ̲c̲h̲a̲n̲g̲e̲s̲.̲ ̲A̲ ̲S̲t̲a̲r̲t̲,̲ ̲a̲ ̲R̲e̲d̲u̲c̲e̲ ̲a̲n̲d̲ ̲a̲n̲ ̲I̲n̲p̲u̲t̲ ̲c̲h̲a̲n̲g̲e̲ ̲o̲n̲e̲ ̲a̲g̲e̲n̲t̲ ̲p̲.̲ ̲A̲ ̲S̲e̲n̲d̲ ̲f̲r̲o̲m̲ ̲p̲ ̲t̲o̲ ̲q̲ ̲c̲h̲a̲n̲g̲e̲s̲ ̲p̲,̲ ̲a̲n̲d̲ ̲i̲t̲ ̲c̲h̲a̲n̲g̲e̲s̲ ̲n̲o̲ ̲a̲g̲e̲n̲t̲ ̲b̲u̲t̲ ̲p̲ ̲a̲n̲d̲ ̲q̲.̲ ̲S̲o̲ ̲t̲h̲e̲ ̲c̲l̲o̲s̲u̲r̲e̲s̲ ̲o̲f̲ ̲t̲w̲o̲ ̲t̲r̲a̲n̲s̲a̲c̲t̲i̲o̲n̲s̲ ̲c̲a̲n̲ ̲h̲a̲v̲e̲ ̲a̲ ̲t̲r̲a̲n̲s̲i̲t̲i̲o̲n̲ ̲i̲n̲ ̲c̲o̲m̲m̲o̲n̲ ̲o̲n̲l̲y̲ ̲i̲f̲ ̲b̲o̲t̲h̲ ̲c̲h̲a̲n̲g̲e̲ ̲p̲ ̲a̲n̲d̲ ̲n̲o̲b̲o̲d̲y̲ ̲e̲l̲s̲e̲,̲ ̲o̲n̲e̲ ̲i̲s̲ ̲a̲ ̲S̲e̲n̲d̲ ̲f̲r̲o̲m̲ ̲p̲ ̲t̲o̲ ̲s̲o̲m̲e̲ ̲q̲ ̲≠̲ ̲p̲ ̲t̲h̲a̲t̲ ̲c̲h̲a̲n̲g̲e̲s̲ ̲n̲o̲t̲h̲i̲n̲g̲ ̲a̲t̲ ̲q̲,̲ ̲a̲n̲d̲ ̲t̲h̲e̲ ̲o̲t̲h̲e̲r̲ ̲i̲s̲ ̲a̲ ̲t̲r̲a̲n̲s̲a̲c̲t̲i̲o̲n̲ ̲o̲f̲ ̲p̲ ̲a̲l̲o̲n̲e̲ ̲o̲r̲ ̲a̲ ̲S̲e̲n̲d̲ ̲f̲r̲o̲m̲ ̲p̲ ̲t̲o̲ ̲a̲ ̲t̲h̲i̲r̲d̲ ̲a̲g̲e̲n̲t̲.̲ ̲T̲h̲e̲ ̲S̲e̲n̲d̲ ̲t̲o̲ ̲q̲ ̲c̲h̲a̲n̲g̲e̲s̲ ̲n̲o̲t̲h̲i̲n̲g̲ ̲o̲f̲ ̲p̲ ̲b̲u̲t̲ ̲a̲ ̲m̲e̲s̲s̲a̲g̲e̲ ̲i̲n̲ ̲M̲ₚ̲ ̲a̲d̲d̲r̲e̲s̲s̲e̲d̲ ̲t̲o̲ ̲q̲,̲ ̲w̲h̲i̲c̲h̲ ̲i̲t̲ ̲r̲e̲m̲o̲v̲e̲s̲ ̲o̲r̲ ̲m̲a̲r̲k̲s̲ ̲p̲e̲n̲d̲i̲n̲g̲.̲ ̲A̲ ̲S̲t̲a̲r̲t̲,̲ ̲a̲ ̲R̲e̲d̲u̲c̲e̲ ̲o̲r̲ ̲a̲n̲ ̲I̲n̲p̲u̲t̲ ̲o̲f̲ ̲p̲ ̲c̲h̲a̲n̲g̲e̲s̲ ̲t̲h̲e̲ ̲r̲e̲s̲o̲l̲v̲e̲n̲t̲ ̲o̲f̲ ̲p̲.̲ ̲A̲ ̲S̲e̲n̲d̲ ̲f̲r̲o̲m̲ ̲p̲ ̲t̲o̲ ̲a̲ ̲t̲h̲i̲r̲d̲ ̲a̲g̲e̲n̲t̲,̲ ̲o̲r̲ ̲t̲o̲ ̲p̲,̲ ̲r̲e̲m̲o̲v̲e̲s̲ ̲o̲r̲ ̲m̲a̲r̲k̲s̲ ̲a̲ ̲m̲e̲s̲s̲a̲g̲e̲ ̲a̲d̲d̲r̲e̲s̲s̲e̲d̲ ̲t̲o̲ ̲t̲h̲a̲t̲ ̲a̲g̲e̲n̲t̲.̲ A transaction among agents of P between configurations of S(P)^P is over S(P), so ℱ(P) is (S(P)^P, {s₀}^P, R(P)↑P ∪ I(P)↑P, ∼↑P), and ℱ is the protocol over R, S, ∼ and input I.  
*Contained*: Let t ∈ R have participants Q ⊆ P and source in S(P)^Q. Every agent occurring in the target of t occurs in its source or in ~~M.~~ M̲,̲ ̲o̲r̲ ̲i̲s̲ ̲a̲ ̲p̲a̲r̲t̲i̲c̲i̲p̲a̲n̲t̲.̲ ̲S̲t̲a̲r̲t̲ ̲p̲ ̲p̲u̲t̲s̲ ̲g̲o̲a̲l̲s̲ ̲i̲n̲ ̲w̲h̲i̲c̲h̲ ̲n̲o̲ ̲a̲g̲e̲n̲t̲ ̲o̲c̲c̲u̲r̲s̲.̲ Reduce p replaces a goal by the body of a clause of M renamed apart, instantiated by a writer mgu whose terms are subterms of the goal and the ~~clause; a `'_send'` it reduces~~ c̲l̲a̲u̲s̲e̲.̲ ̲A̲ ̲`'̲_̲s̲e̲n̲d̲'̲` ̲t̲h̲a̲t̲ ̲i̲t̲ ̲e̲x̲e̲c̲u̲t̲e̲s̲ globalizes a term of the goal, ~~allocating~~ a̲n̲d̲ ̲a̲l̲l̲o̲c̲a̲t̲e̲s̲ names anchored at p and entries ~~recording~~ t̲h̲a̲t̲ ̲r̲e̲c̲o̲r̲d̲ the agent the goal ~~addresses, and~~ a̲d̲d̲r̲e̲s̲s̲e̲s̲.̲ ̲I̲t̲ adds to Mₚ a message addressed to that ~~agent.~~ a̲g̲e̲n̲t̲ ̲a̲n̲d̲ ̲t̲o̲ ̲e̲a̲c̲h̲ ̲r̲e̲c̲o̲r̲d̲e̲d̲ ̲h̲o̲l̲d̲e̲r̲.̲ ̲T̲h̲e̲ ̲o̲t̲h̲e̲r̲ ̲b̲o̲d̲y̲ ̲k̲e̲r̲n̲e̲l̲s̲ ̲t̲a̲k̲e̲ ̲t̲h̲e̲ ̲a̲g̲e̲n̲t̲s̲ ̲t̲h̲a̲t̲ ̲t̲h̲e̲y̲ ̲r̲e̲c̲o̲r̲d̲ ̲f̲r̲o̲m̲ ̲t̲h̲e̲ ̲g̲o̲a̲l̲,̲ ̲f̲r̲o̲m̲ ̲H̲ₚ̲ ̲o̲r̲ ̲f̲r̲o̲m̲ ̲a̲ ̲h̲e̲l̲d̲ ̲m̲e̲s̲s̲a̲g̲e̲.̲ Send p to q removes a message from Mₚ and applies it at ~~q: localization~~ q̲.̲ ̲L̲o̲c̲a̲l̲i̲z̲a̲t̲i̲o̲n̲ creates entries and records ~~naming the anchors the message carries and p,~~ t̲h̲a̲t̲ ̲n̲a̲m̲e̲ ̲p̲ ̲a̲n̲d̲ ̲t̲h̲e̲ ̲a̲n̲c̲h̲o̲r̲s̲ ̲i̲n̲ ̲t̲h̲e̲ ̲m̲e̲s̲s̲a̲g̲e̲,̲ and adds requests a̲n̲d̲ ̲m̲e̲s̲s̲a̲g̲e̲s̲ ̲g̲o̲n̲e̲ addressed to those ~~anchors~~ a̲n̲c̲h̲o̲r̲s̲,̲ and an acknowledgement addressed to ~~p; a~~ p̲.̲ ̲A̲ request records p and re-addresses a pending value to ~~p;~~ p̲,̲ ̲a̲n̲d̲ an acknowledgement records p̲.̲ ̲A̲ ̲m̲e̲s̲s̲a̲g̲e̲ ̲t̲h̲a̲t̲ ̲q̲ ̲h̲o̲l̲d̲s̲ ̲i̲s̲ ̲p̲u̲t̲ ̲i̲n̲ ̲H̲_̲q̲ ̲w̲i̲t̲h̲ ̲i̲t̲s̲ ̲s̲e̲n̲d̲e̲r̲ ̲p̲.̲ ̲A̲ ̲r̲e̲p̲o̲r̲t̲ ̲n̲a̲m̲e̲s̲ ̲t̲h̲e̲ ̲a̲n̲c̲h̲o̲r̲ ̲o̲f̲ ̲t̲h̲e̲ ̲l̲i̲n̲k̲ ̲a̲n̲d̲ ̲p̲.̲ ̲E̲_̲q̲ ̲g̲e̲t̲s̲ ̲t̲h̲e̲ ̲i̲n̲c̲a̲r̲n̲a̲t̲i̲o̲n̲ ̲o̲f̲ p. As M names no agent, the target is in S(P)^Q, and t ∈ R(P).  
*Obliviousness condition*: A class whose transactions have participants spanning both P and P' is one of Send transactions from some p ∈ P to some q ∈ P', or the reverse. In an interleaving of correct runs of ℱ(P) and ℱ(P'), the state of p is a state of the run of ℱ(P), in S(P), so no message in Mₚ is addressed to q, and Send p to q is not enabled; likewise the reverse. The condition of Proposition (Obliviousness Condition with Input) is satisfied.  
*Interactivity*: Let Q ⊂ Π, P, P' ⊆ Q be disjoint and nonempty, r̂ a prefix of a correct run of ℱ(Q) containing no interaction between P and P', p ∈ P and q ∈ P'. p̲ ̲a̲n̲d̲ ̲q̲ ̲h̲a̲v̲e̲ ̲h̲a̲d̲ ̲n̲o̲ ̲i̲n̲t̲e̲r̲a̲c̲t̲i̲o̲n̲ ̲i̲n̲ ̲r̲̲̂.̲ As M uses cold calls, r̂ ~~extends, by an Input p writing a term in which q occurs and by Reduce transactions of p,~~ e̲x̲t̲e̲n̲d̲s̲ to a finite safe run of ℱ(Q) at whose last configuration ~~p's network output stream holds msg(q, T); the Reduce of `send_to_net` (Remark (Network Output Processing)) then adds to Mₚ the serializer message addressed to q, and Send p to q is enabled; extend~~ t̲h̲e̲ ̲S̲e̲n̲d̲ ̲o̲f̲ ̲a̲ ̲c̲o̲l̲d̲ ̲c̲a̲l̲l̲ ̲f̲r̲o̲m̲ ̲p̲ ̲t̲o̲ ̲q̲,̲ ̲w̲h̲i̲c̲h̲ ̲q̲ ̲d̲o̲e̲s̲ ̲n̲o̲t̲ ̲d̲r̲o̲p̲,̲ ̲i̲s̲ ̲e̲n̲a̲b̲l̲e̲d̲.̲ ̲E̲x̲t̲e̲n̲d̲ the run by it. The Send changes the states of p and ~~q, and p's step~~ q̲.̲ ̲T̲h̲e̲ ̲s̲t̲e̲p̲ ̲o̲f̲ ̲p̲ is not a transition of ℱ({p}), ~~its source naming q ∉ {p}; so it~~ s̲i̲n̲c̲e̲ ̲i̲t̲s̲ ̲s̲o̲u̲r̲c̲e̲ ̲n̲a̲m̲e̲s̲ ̲q̲ ̲∉̲ ̲{̲p̲}̲.̲ ̲S̲o̲ ̲t̲h̲e̲ ̲S̲e̲n̲d̲ is an interaction between p and q (Definition (Interaction, Interactive Run)), and hence between P and P'. The result is a finite safe run of ℱ(Q) having r̂ as a prefix and containing an interaction between P and P', and by Lemma (Extension) it is a prefix of a correct run of ℱ(Q). Hence ℱ is interactive.  

## 70. IGLP, Detailed madGLP Example Traces, paragraph  (finding 23)

This appendix provides complete formal traces for three madGLP examples: the client-monitor example (Program (Concurrent Monitor)), the friend-mediated introduction scenario (Bob sends X? to Alice and X to Charlie), and the edge case where both ends of a variable pair are sent to the same agent. T̲h̲e̲ ̲a̲s̲s̲i̲g̲n̲m̲e̲n̲t̲s̲ ̲t̲h̲a̲t̲ ̲a̲ ̲t̲a̲b̲l̲e̲ ̲s̲h̲o̲w̲s̲ ̲a̲r̲e̲ ̲t̲h̲o̲s̲e̲ ̲m̲a̲d̲e̲ ̲i̲n̲ ̲t̲h̲e̲ ̲r̲u̲n̲ ̲s̲o̲ ̲f̲a̲r̲.̲  

## 73. IGLP, Detailed madGLP Example Traces, Example 2, the changed parts  (the join)

Variable ‖ X_b (writer)  
Global name ‖ _w(b, ~~2)~~ 1̲)̲  
Entry at Bob ‖ (X_b, c) at index ~~2~~ 1̲  
Spawned goal ‖ (none—incoming link)  

Global name ‖ _w(b, ~~2)~~ 1̲)̲  
New pair ‖ (X_c, X_c?)  
In term ‖ X_c (writer)  
Entry at Charlie ‖ (none—outgoing link)  
Record at Charlie ‖ (X_c, b, ~~2,~~ 1̲,̲ b)  
Spawned goal ‖ `global_send`(X_c?, ~~_w(b,2),~~ _̲w̲(̲b̲,̲1̲)̲,̲ b)  

**madGLP State after Stage 2**  
**Agent a (Alice)** ‖ **Agent b (Bob)** ‖ **Agent c (Charlie)**  
**Resolvents (including global_send goals)**  
Xₐ, Xₐ? ‖ X_b, X_b?, ‖ X_c, X_c?,  
‖ `global_send`(X_b?, _r(b,1), a) ‖ `global_send`(X_c?, ~~_w(b,2),~~ _̲w̲(̲b̲,̲1̲)̲,̲ b)  
**Global Writers Tables**  
k ‖ entry  
1 ‖ (Xₐ, b, 1)  
‖  
i ‖ entry  
~~2~~ 1̲ ‖ (X_b, c)  
‖  
(empty)  

Bob globalized writer X_b as ~~_w(b,2),~~ _̲w̲(̲b̲,̲1̲)̲,̲ creating entry (X_b, c) at index ~~2~~ 1̲,̲ ̲t̲h̲e̲ ̲i̲n̲d̲e̲x̲ ̲o̲f̲ ̲_̲r̲(̲b̲,̲1̲)̲,̲ ̲s̲i̲n̲c̲e̲ ̲X̲_̲b̲?̲ ̲h̲a̲s̲ ̲i̲t̲ (Definition (Globalize), case 1). Bob will receive the assignment on this link. Charlie localized ~~_w(b,2),~~ _̲w̲(̲b̲,̲1̲)̲,̲ placing writer X_c in his term, recording (X_c, b, ~~2,~~ 1̲,̲ b), and spawning `global_send`(X_c?, ~~_w(b,2),~~ _̲w̲(̲b̲,̲1̲)̲,̲ b) (Definition (Localize), case 1). Charlie can assign X_c.  

**Link** ‖ **Entry at** ‖ **Entry** ‖ **global_send at**  
_r(b,1) ‖ Alice ‖ (Xₐ, b, 1) ‖ Bob  
~~_w(b,2)~~ _̲w̲(̲b̲,̲1̲)̲ ‖ Bob (index ~~2)~~ 1̲)̲ ‖ (X_b, c) ‖ Charlie  

**madGLP State after Charlie's assignment**  
**Agent a (Alice)** ‖ **Agent b (Bob)** ‖ **Agent c (Charlie)**  
**Resolvents**  
Xₐ, Xₐ? ‖ X_b, X_b?, ‖ (goal completed)  
‖ `global_send`(X_b?, _r(b,1), a) ‖  
**Assignments**  
(none) ‖ (none) ‖ X_c := T, X_c? := T  
**Pending Messages**  
~~(_w(b,2)~~ (̲_̲w̲(̲b̲,̲1̲)̲ := T↑, b) from Charlie  

The `global_send`(X_c?, ~~_w(b,2),~~ _̲w̲(̲b̲,̲1̲)̲,̲ b) goal fired because X_c? became known. It sent message ~~(_w(b,2)~~ (̲_̲w̲(̲b̲,̲1̲)̲ := T↑, b).  

Bob receives message ~~(_w(b,2)~~ (̲_̲w̲(̲b̲,̲1̲)̲ := T↑). He finds entry (X_b, c) at index ~~2~~ 1̲ and assigns X_b := T↓.  

Entry at index ~~2~~ 1̲ at Bob was removed after the assignment; a writer-name value is not acknowledged—its anchor entry is fixed. The `global_send` goal fired and sent message (_r(b,1) := T↑, a).  

**Summary:** Bob acted as a relay. Charlie assigned his writer X_c, the value flowed to Bob via the ~~_w(b,2)~~ _̲w̲(̲b̲,̲1̲)̲ link, Bob's local pair (X_b, X_b?) received it, and the `global_send` goal watching X_b? forwarded it to Alice via the _r(b,1) link. Alice's reader Xₐ? now has the value T.  

## 74. IGLP, Detailed madGLP Example Traces, Example 3, whole  (the join)

~~\subsection{Example 3: Both Ends to Same Agent}~~  

~~This example demonstrates the edge case where Bob sends both writer X and reader X? to Alice in the same term [X, X?]. Bob's local pair acts as a relay: when Alice assigns her writer Yₐ (from the writer global name _w(b,1)), the value flows through Bob back to Alice's reader Zₐ? (from the reader global name _r(b,2)).~~  

~~**Stage 0: Initial State.**~~  

~~Bob has a local variable pair (X_b, X_b?) and will send term [X_b, X_b?] to Alice.~~  

~~**madGLP State**~~  
~~**Agent a (Alice)**  ‖  **Agent b (Bob)**~~  
~~**Resolvents**~~  
~~(empty)  ‖  X_b, X_b?~~  
~~**Global Writers Tables**~~  
~~(empty)  ‖  (empty)~~  

~~**Stage 1: Bob Sends [X_b, X_b?] to Alice via Cold-call.**~~  

~~Bob globalizes term [X_b, X_b?] for Alice. Both the writer and reader are processed:~~  

~~**Globalization at Bob:**~~  

~~**Variable**  ‖  **X_b (writer)**  ‖  **X_b? (reader)**~~  
~~Global name  ‖  _w(b, 1)  ‖  _r(b, 2)~~  
~~Entry at Bob  ‖  (X_b, a) at index 1  ‖  (none—outgoing)~~  
~~Spawned goal  ‖  (none—incoming)  ‖  `global_send`(X_b?, _r(b,2), a)~~  

~~**Globalized term:** [_w(b,1), _r(b,2)]~~  

~~**Localization at Alice:**~~  

~~**Global name**  ‖  **_w(b, 1)**  ‖  **_r(b, 2)**~~  
~~New pair  ‖  (Yₐ, Yₐ?)  ‖  (Zₐ, Zₐ?)~~  
~~In term  ‖  Yₐ (writer)  ‖  Zₐ? (reader)~~  
~~Entry at Alice  ‖  (none—outgoing)  ‖  (Zₐ, b, 2)~~  
~~Record at Alice  ‖  (Yₐ, b, 1, b)  ‖  (none)~~  
~~Spawned goal  ‖  `global_send`(Yₐ?, _w(b,1), b)  ‖  (none—incoming)~~  

~~**Localized term:** [Yₐ, Zₐ?]~~  

~~**madGLP State after Stage 1**~~  
~~**Agent a (Alice)**  ‖  **Agent b (Bob)**~~  
~~**Resolvents (including global_send goals)**~~  
~~Yₐ, Yₐ?, Zₐ, Zₐ?,  ‖  X_b, X_b?,~~  
~~`global_send`(Yₐ?, _w(b,1), b)  ‖  `global_send`(X_b?, _r(b,2), a)~~  
~~**Global Writers Tables**~~  
~~k  ‖  entry~~  
~~1  ‖  (Zₐ, b, 2)~~  
~~‖~~  
~~i  ‖  entry~~  
~~1  ‖  (X_b, a)~~  

~~Alice's term is [Yₐ, Zₐ?]: she has writer Yₐ (can assign values) and reader Zₐ? (will receive values). These are two *independent* pairs at Alice—she doesn't know they're connected through Bob.~~  

~~Writer X_b was globalized as _w(b,1) with entry (X_b, a) at Bob (Definition (Globalize), case 1); Alice localized it as writer Yₐ with the record (Yₐ, b, 1, b) and a `global_send` goal (Definition (Localize), case 1). Reader X_b? was globalized as _r(b,2) with `global_send` at Bob (Definition (Globalize), case 2); Alice localized it as reader Zₐ? with entry (Zₐ, b, 2) (Definition (Localize), case 2).~~  

~~**Stage 2: Alice Assigns Yₐ := T.**~~  

~~Alice assigns Yₐ := T. This makes Yₐ? known, triggering her `global_send` goal.~~  

~~**madGLP State after Alice's assignment**~~  
~~**Agent a (Alice)**  ‖  **Agent b (Bob)**~~  
~~**Resolvents**~~  
~~Zₐ, Zₐ?  ‖  X_b, X_b?,~~  
~~(goal completed)  ‖  `global_send`(X_b?, _r(b,2), a)~~  
~~**Assignments**~~  
~~Yₐ := T, Yₐ? := T  ‖  (none)~~  
~~**Global Writers Tables**~~  
~~k  ‖  entry~~  
~~1  ‖  (Zₐ, b, 2)~~  
~~‖~~  
~~i  ‖  entry~~  
~~1  ‖  (X_b, a)~~  
~~**Pending Messages**~~  
~~(_w(b,1) := T↑, b) from Alice~~  

~~The `global_send` goal sent message (_w(b,1) := T↑, b).~~  

~~**Stage 3: Send Alice to Bob.**~~  

~~Bob receives message (_w(b,1) := T↑). He finds entry (X_b, a) at index 1 and assigns X_b := T↓.~~  

~~This makes X_b? known, triggering his `global_send`(X_b?, _r(b,2), a) goal.~~  

~~**madGLP State after Bob receives**~~  
~~**Agent a (Alice)**  ‖  **Agent b (Bob)**~~  
~~**Resolvents**~~  
~~Zₐ, Zₐ?  ‖  (goal completed)~~  
~~**Assignments**~~  
~~Yₐ := T, Yₐ? := T  ‖  X_b := T, X_b? := T~~  
~~**Global Writers Tables**~~  
~~k  ‖  entry~~  
~~1  ‖  (Zₐ, b, 2)~~  
~~‖~~  
~~(empty)~~  
~~**Pending Messages**~~  
~~(_r(b,2) := T↑, a) from Bob~~  

~~Entry at index 1 at Bob was removed after the assignment. The `global_send` goal fired and sent message (_r(b,2) := T↑, a).~~  

~~**Stage 4: Send Bob to Alice.**~~  

~~Alice receives message (_r(b,2) := T↑). She searches for entry with remote agent b and remote index 2, finds (Zₐ, b, 2), and assigns Zₐ := T↓.~~  

~~**Final madGLP State**~~  
~~**Agent a (Alice)**  ‖  **Agent b (Bob)**~~  
~~**Assignments**~~  
~~Yₐ := T, Yₐ? := T  ‖  X_b := T, X_b? := T~~  
~~Zₐ := T, Zₐ? := T  ‖~~  
~~**Global Writers Tables**~~  
~~(empty)  ‖  (empty)~~  

~~All entries have been removed. Bob's value to Alice, carried by the reader name _r(b,2), is acknowledged by Alice; Alice's value to Bob, carried by the writer name _w(b,1), needs no acknowledgement.~~  

~~**Summary:** Alice received term [Yₐ, Zₐ?] with two independent pairs. When she assigned Yₐ := T, the value flowed to Bob via the _w(b,1) link. Bob's local pair received it, and his `global_send` goal forwarded it back to Alice via the _r(b,2) link. Now both Yₐ? and Zₐ? equal T—the two pairs at Alice are semantically linked through Bob's relay, even though Alice sees them as independent.~~  

~~This correctly implements the maGLP semantics: in maGLP, Alice would have received [X, X?] where both variables refer to the same shared pair. Assigning the writer makes the value available to the reader. In madGLP, this is achieved through Bob's relay.~~  

\̲s̲u̲b̲s̲e̲c̲t̲i̲o̲n̲{̲E̲x̲a̲m̲p̲l̲e̲ ̲3̲:̲ ̲B̲o̲t̲h̲ ̲E̲n̲d̲s̲ ̲t̲o̲ ̲S̲a̲m̲e̲ ̲A̲g̲e̲n̲t̲}̲  

T̲h̲i̲s̲ ̲e̲x̲a̲m̲p̲l̲e̲ ̲s̲h̲o̲w̲s̲ ̲t̲h̲e̲ ̲j̲o̲i̲n̲.̲ ̲B̲o̲b̲ ̲s̲e̲n̲d̲s̲ ̲A̲l̲i̲c̲e̲ ̲t̲h̲e̲ ̲w̲r̲i̲t̲e̲r̲ ̲X̲ ̲a̲n̲d̲ ̲t̲h̲e̲ ̲r̲e̲a̲d̲e̲r̲ ̲X̲?̲ ̲i̲n̲ ̲o̲n̲e̲ ̲t̲e̲r̲m̲ ̲[̲X̲,̲ ̲X̲?̲]̲.̲ ̲T̲h̲e̲ ̲t̲w̲o̲ ̲h̲a̲v̲e̲ ̲n̲a̲m̲e̲s̲ ̲o̲f̲ ̲o̲n̲e̲ ̲i̲n̲d̲e̲x̲,̲ ̲s̲o̲ ̲A̲l̲i̲c̲e̲'̲s̲ ̲r̲u̲n̲t̲i̲m̲e̲ ̲m̲a̲k̲e̲s̲ ̲o̲n̲e̲ ̲p̲a̲i̲r̲ ̲f̲o̲r̲ ̲t̲h̲e̲m̲,̲ ̲a̲s̲ ̲i̲n̲ ̲m̲a̲G̲L̲P̲.̲  

**S̲t̲a̲g̲e̲ ̲0̲:̲ ̲I̲n̲i̲t̲i̲a̲l̲ ̲S̲t̲a̲t̲e̲.̲**  

B̲o̲b̲ ̲h̲a̲s̲ ̲a̲ ̲l̲o̲c̲a̲l̲ ̲v̲a̲r̲i̲a̲b̲l̲e̲ ̲p̲a̲i̲r̲ ̲(̲X̲_̲b̲,̲ ̲X̲_̲b̲?̲)̲ ̲a̲n̲d̲ ̲w̲i̲l̲l̲ ̲s̲e̲n̲d̲ ̲t̲e̲r̲m̲ ̲[̲X̲_̲b̲,̲ ̲X̲_̲b̲?̲]̲ ̲t̲o̲ ̲A̲l̲i̲c̲e̲.̲  

**m̲a̲d̲G̲L̲P̲ ̲S̲t̲a̲t̲e̲**  
**A̲g̲e̲n̲t̲ ̲a̲ ̲(̲A̲l̲i̲c̲e̲)̲** ̲‖̲ ̲**A̲g̲e̲n̲t̲ ̲b̲ ̲(̲B̲o̲b̲)̲**  
**R̲e̲s̲o̲l̲v̲e̲n̲t̲s̲**  
(̲e̲m̲p̲t̲y̲)̲ ̲‖̲ ̲X̲_̲b̲,̲ ̲X̲_̲b̲?̲  
**G̲l̲o̲b̲a̲l̲ ̲W̲r̲i̲t̲e̲r̲s̲ ̲T̲a̲b̲l̲e̲s̲**  
(̲e̲m̲p̲t̲y̲)̲ ̲‖̲ ̲(̲e̲m̲p̲t̲y̲)̲  

**S̲t̲a̲g̲e̲ ̲1̲:̲ ̲B̲o̲b̲ ̲S̲e̲n̲d̲s̲ ̲[̲X̲_̲b̲,̲ ̲X̲_̲b̲?̲]̲ ̲t̲o̲ ̲A̲l̲i̲c̲e̲ ̲v̲i̲a̲ ̲C̲o̲l̲d̲-̲c̲a̲l̲l̲.̲**  

B̲o̲b̲ ̲g̲l̲o̲b̲a̲l̲i̲z̲e̲s̲ ̲t̲e̲r̲m̲ ̲[̲X̲_̲b̲,̲ ̲X̲_̲b̲?̲]̲ ̲f̲o̲r̲ ̲A̲l̲i̲c̲e̲.̲ ̲B̲o̲t̲h̲ ̲t̲h̲e̲ ̲w̲r̲i̲t̲e̲r̲ ̲a̲n̲d̲ ̲r̲e̲a̲d̲e̲r̲ ̲a̲r̲e̲ ̲p̲r̲o̲c̲e̲s̲s̲e̲d̲:̲  

**G̲l̲o̲b̲a̲l̲i̲z̲a̲t̲i̲o̲n̲ ̲a̲t̲ ̲B̲o̲b̲:̲**  

**V̲a̲r̲i̲a̲b̲l̲e̲** ̲‖̲ ̲**X̲_̲b̲ ̲(̲w̲r̲i̲t̲e̲r̲)̲** ̲‖̲ ̲**X̲_̲b̲?̲ ̲(̲r̲e̲a̲d̲e̲r̲)̲**  
G̲l̲o̲b̲a̲l̲ ̲n̲a̲m̲e̲ ̲‖̲ ̲_̲w̲(̲b̲,̲ ̲1̲)̲ ̲‖̲ ̲_̲r̲(̲b̲,̲ ̲1̲)̲  
E̲n̲t̲r̲y̲ ̲a̲t̲ ̲B̲o̲b̲ ̲‖̲ ̲(̲X̲_̲b̲,̲ ̲a̲)̲ ̲a̲t̲ ̲i̲n̲d̲e̲x̲ ̲1̲ ̲‖̲ ̲(̲n̲o̲n̲e̲—̲o̲u̲t̲g̲o̲i̲n̲g̲)̲  
S̲p̲a̲w̲n̲e̲d̲ ̲g̲o̲a̲l̲ ̲‖̲ ̲(̲n̲o̲n̲e̲—̲i̲n̲c̲o̲m̲i̲n̲g̲)̲ ̲‖̲ ̲`g̲l̲o̲b̲a̲l̲_̲s̲e̲n̲d̲`(̲X̲_̲b̲?̲,̲ ̲_̲r̲(̲b̲,̲1̲)̲,̲ ̲a̲)̲  

**G̲l̲o̲b̲a̲l̲i̲z̲e̲d̲ ̲t̲e̲r̲m̲:̲** ̲[̲_̲w̲(̲b̲,̲1̲)̲,̲ ̲_̲r̲(̲b̲,̲1̲)̲]̲  

**L̲o̲c̲a̲l̲i̲z̲a̲t̲i̲o̲n̲ ̲a̲t̲ ̲A̲l̲i̲c̲e̲:̲** ̲A̲l̲i̲c̲e̲ ̲f̲i̲r̲s̲t̲ ̲l̲o̲c̲a̲l̲i̲z̲e̲s̲ ̲_̲w̲(̲b̲,̲1̲)̲.̲ ̲S̲h̲e̲ ̲h̲a̲s̲ ̲n̲o̲ ̲e̲n̲t̲r̲y̲ ̲f̲o̲r̲ ̲_̲r̲(̲b̲,̲1̲)̲,̲ ̲s̲o̲ ̲s̲h̲e̲ ̲c̲r̲e̲a̲t̲e̲s̲ ̲t̲h̲e̲ ̲p̲a̲i̲r̲ ̲(̲Y̲ₐ̲,̲ ̲Y̲ₐ̲?̲)̲,̲ ̲t̲h̲e̲ ̲r̲e̲c̲o̲r̲d̲ ̲(̲Y̲ₐ̲,̲ ̲b̲,̲ ̲1̲,̲ ̲b̲)̲ ̲a̲n̲d̲ ̲t̲h̲e̲ ̲g̲o̲a̲l̲ ̲`g̲l̲o̲b̲a̲l̲_̲s̲e̲n̲d̲`(̲Y̲ₐ̲?̲,̲ ̲_̲w̲(̲b̲,̲1̲)̲,̲ ̲b̲)̲,̲ ̲a̲n̲d̲ ̲p̲u̲t̲s̲ ̲Y̲ₐ̲ ̲i̲n̲ ̲t̲h̲e̲ ̲t̲e̲r̲m̲ ̲(̲D̲e̲f̲i̲n̲i̲t̲i̲o̲n̲ ̲(̲L̲o̲c̲a̲l̲i̲z̲e̲)̲,̲ ̲c̲a̲s̲e̲ ̲1̲)̲.̲ ̲T̲h̲e̲n̲ ̲s̲h̲e̲ ̲l̲o̲c̲a̲l̲i̲z̲e̲s̲ ̲_̲r̲(̲b̲,̲1̲)̲.̲ ̲S̲h̲e̲ ̲h̲a̲s̲ ̲t̲h̲e̲ ̲`g̲l̲o̲b̲a̲l̲_̲s̲e̲n̲d̲` ̲g̲o̲a̲l̲ ̲f̲o̲r̲ ̲_̲w̲(̲b̲,̲1̲)̲,̲ ̲s̲o̲ ̲s̲h̲e̲ ̲j̲o̲i̲n̲s̲ ̲t̲h̲e̲ ̲t̲w̲o̲ ̲e̲n̲d̲s̲:̲ ̲s̲h̲e̲ ̲p̲u̲t̲s̲ ̲Y̲ₐ̲?̲ ̲i̲n̲ ̲t̲h̲e̲ ̲t̲e̲r̲m̲,̲ ̲r̲e̲m̲o̲v̲e̲s̲ ̲t̲h̲e̲ ̲g̲o̲a̲l̲ ̲a̲n̲d̲ ̲t̲h̲e̲ ̲r̲e̲c̲o̲r̲d̲,̲ ̲a̲n̲d̲ ̲a̲d̲d̲s̲ ̲t̲w̲o̲ ̲m̲e̲s̲s̲a̲g̲e̲s̲ ̲t̲o̲ ̲B̲o̲b̲.̲  

**L̲o̲c̲a̲l̲i̲z̲e̲d̲ ̲t̲e̲r̲m̲:̲** ̲[̲Y̲ₐ̲,̲ ̲Y̲ₐ̲?̲]̲  

**m̲a̲d̲G̲L̲P̲ ̲S̲t̲a̲t̲e̲ ̲a̲f̲t̲e̲r̲ ̲S̲t̲a̲g̲e̲ ̲1̲**  
**A̲g̲e̲n̲t̲ ̲a̲ ̲(̲A̲l̲i̲c̲e̲)̲** ̲‖̲ ̲**A̲g̲e̲n̲t̲ ̲b̲ ̲(̲B̲o̲b̲)̲**  
**R̲e̲s̲o̲l̲v̲e̲n̲t̲s̲ ̲(̲i̲n̲c̲l̲u̲d̲i̲n̲g̲ ̲g̲l̲o̲b̲a̲l̲_̲s̲e̲n̲d̲ ̲g̲o̲a̲l̲s̲)̲**  
Y̲ₐ̲,̲ ̲Y̲ₐ̲?̲ ̲‖̲ ̲`g̲l̲o̲b̲a̲l̲_̲s̲e̲n̲d̲`(̲X̲_̲b̲?̲,̲ ̲_̲r̲(̲b̲,̲1̲)̲,̲ ̲a̲)̲  
**G̲l̲o̲b̲a̲l̲ ̲W̲r̲i̲t̲e̲r̲s̲ ̲T̲a̲b̲l̲e̲s̲**  
(̲e̲m̲p̲t̲y̲)̲  
‖̲  
i̲ ̲‖̲ ̲e̲n̲t̲r̲y̲  
1̲ ̲‖̲ ̲(̲X̲_̲b̲,̲ ̲a̲)̲  
**O̲u̲t̲g̲o̲i̲n̲g̲ ̲M̲e̲s̲s̲a̲g̲e̲s̲**  
(̲g̲o̲n̲e̲(̲_̲w̲(̲b̲,̲1̲)̲)̲,̲ ̲b̲)̲ ̲a̲n̲d̲ ̲(̲g̲o̲n̲e̲(̲_̲r̲(̲b̲,̲1̲)̲)̲,̲ ̲b̲)̲ ̲f̲r̲o̲m̲ ̲A̲l̲i̲c̲e̲  

**S̲t̲a̲g̲e̲ ̲2̲:̲ ̲S̲e̲n̲d̲ ̲A̲l̲i̲c̲e̲ ̲t̲o̲ ̲B̲o̲b̲,̲ ̲T̲w̲i̲c̲e̲.̲**  

B̲o̲b̲ ̲r̲e̲c̲e̲i̲v̲e̲s̲ ̲g̲o̲n̲e̲(̲_̲w̲(̲b̲,̲1̲)̲)̲ ̲a̲n̲d̲ ̲r̲e̲m̲o̲v̲e̲s̲ ̲h̲i̲s̲ ̲e̲n̲t̲r̲y̲ ̲a̲t̲ ̲i̲n̲d̲e̲x̲ ̲1̲.̲ ̲H̲e̲ ̲r̲e̲c̲e̲i̲v̲e̲s̲ ̲g̲o̲n̲e̲(̲_̲r̲(̲b̲,̲1̲)̲)̲ ̲a̲n̲d̲ ̲r̲e̲m̲o̲v̲e̲s̲ ̲h̲i̲s̲ ̲`g̲l̲o̲b̲a̲l̲_̲s̲e̲n̲d̲` ̲g̲o̲a̲l̲.̲ ̲T̲h̲e̲ ̲l̲i̲n̲k̲ ̲i̲s̲ ̲c̲l̲o̲s̲e̲d̲ ̲a̲t̲ ̲b̲o̲t̲h̲ ̲a̲g̲e̲n̲t̲s̲.̲  

**S̲t̲a̲g̲e̲ ̲3̲:̲ ̲A̲l̲i̲c̲e̲ ̲A̲s̲s̲i̲g̲n̲s̲ ̲Y̲ₐ̲ ̲:̲=̲ ̲T̲.̲**  

T̲h̲e̲ ̲R̲e̲d̲u̲c̲e̲ ̲t̲h̲a̲t̲ ̲a̲s̲s̲i̲g̲n̲s̲ ̲Y̲ₐ̲ ̲:̲=̲ ̲T̲ ̲r̲e̲p̲l̲a̲c̲e̲s̲ ̲Y̲ₐ̲?̲ ̲b̲y̲ ̲T̲ ̲i̲n̲ ̲t̲h̲e̲ ̲g̲o̲a̲l̲s̲ ̲o̲f̲ ̲A̲l̲i̲c̲e̲,̲ ̲a̲s̲ ̲i̲n̲ ̲d̲G̲L̲P̲.̲ ̲N̲o̲ ̲m̲e̲s̲s̲a̲g̲e̲ ̲i̲s̲ ̲s̲e̲n̲t̲.̲  

**S̲u̲m̲m̲a̲r̲y̲:̲** ̲I̲n̲ ̲m̲a̲G̲L̲P̲ ̲A̲l̲i̲c̲e̲ ̲r̲e̲c̲e̲i̲v̲e̲s̲ ̲[̲X̲,̲ ̲X̲?̲]̲,̲ ̲a̲n̲d̲ ̲a̲ ̲g̲o̲a̲l̲ ̲o̲f̲ ̲h̲e̲r̲s̲ ̲t̲h̲a̲t̲ ̲h̲a̲s̲ ̲b̲o̲t̲h̲ ̲u̲s̲e̲s̲ ̲t̲h̲e̲ ̲v̲a̲l̲u̲e̲ ̲o̲f̲ ̲X̲ ̲a̲t̲ ̲o̲n̲c̲e̲ ̲(̲D̲e̲f̲i̲n̲i̲t̲i̲o̲n̲ ̲(̲c̲G̲L̲P̲ ̲T̲r̲a̲n̲s̲i̲t̲i̲o̲n̲ ̲S̲y̲s̲t̲e̲m̲)̲)̲.̲ ̲I̲n̲ ̲m̲a̲d̲G̲L̲P̲ ̲A̲l̲i̲c̲e̲ ̲h̲a̲s̲ ̲t̲h̲e̲ ̲p̲a̲i̲r̲ ̲(̲Y̲ₐ̲,̲ ̲Y̲ₐ̲?̲)̲,̲ ̲a̲n̲d̲ ̲s̲o̲ ̲d̲o̲e̲s̲ ̲t̲h̲e̲ ̲s̲a̲m̲e̲.̲ ̲I̲f̲ ̲B̲o̲b̲ ̲s̲e̲n̲d̲s̲ ̲X̲ ̲a̲n̲d̲ ̲X̲?̲ ̲i̲n̲ ̲t̲w̲o̲ ̲m̲e̲s̲s̲a̲g̲e̲s̲,̲ ̲o̲r̲ ̲o̲t̲h̲e̲r̲ ̲a̲g̲e̲n̲t̲s̲ ̲f̲o̲r̲w̲a̲r̲d̲ ̲t̲h̲e̲m̲ ̲t̲o̲ ̲A̲l̲i̲c̲e̲,̲ ̲s̲h̲e̲ ̲j̲o̲i̲n̲s̲ ̲t̲h̲e̲m̲ ̲w̲h̲e̲n̲ ̲t̲h̲e̲ ̲s̲e̲c̲o̲n̲d̲ ̲c̲o̲m̲e̲s̲.̲  


# TGLP

## 75. TGLP, Soundness of Well-Typing, Proof of Extension to Subtyping  (finding 1; audit 6)

~~**Proof.**~~  
~~Definition (Well-Typed Clause with Subtyping) says, in the terms of Lemma (Well-Typing Preservation)(3), that in every variable pair of a clause the writer's type is a subtype of the dual of the reader's: for a body–body pair and a head–head pair by its clause (a), both occurrences of a head–head pair being pending, and for a head–body pair by its clause (b), the head occurrence being pending.  The lemma holds with (3) so weakened: Transfer then places a term conforming below a type S' at a position of state S or S? with S' <: S, and conformance carries over by Definition (Subtyping)—on produced structure the subtype's functors are contained in the supertype's (condition 1), and at each mode inversion the containment reverses (condition 2), which is the reversal the dual position makes (Remark (Subtyping Variance)).  The theorem follows as before.~~  

**P̲r̲o̲o̲f̲.̲**  
L̲e̲t̲ ̲ρ̲:̲(̲G̲₀̲,̲∅̲)̲→̲⋯̲→̲(̲G̲ₙ̲,̲σ̲ₙ̲)̲ ̲b̲e̲ ̲a̲ ̲p̲r̲o̲p̲e̲r̲ ̲r̲u̲n̲ ̲o̲f̲ ̲a̲ ̲p̲r̲o̲g̲r̲a̲m̲ ̲t̲h̲a̲t̲ ̲i̲s̲ ̲w̲e̲l̲l̲-̲t̲y̲p̲e̲d̲ ̲w̲i̲t̲h̲ ̲s̲u̲b̲t̲y̲p̲i̲n̲g̲,̲ ̲f̲r̲o̲m̲ ̲a̲ ̲w̲e̲l̲l̲-̲t̲y̲p̲e̲d̲ ̲i̲n̲i̲t̲i̲a̲l̲ ̲g̲o̲a̲l̲ ̲G̲₀̲,̲ ̲w̲h̲o̲s̲e̲ ̲v̲a̲r̲i̲a̲b̲l̲e̲ ̲p̲a̲i̲r̲s̲ ̲s̲a̲t̲i̲s̲f̲y̲ ̲c̲o̲n̲d̲i̲t̲i̲o̲n̲ ̲(̲a̲)̲ ̲o̲f̲ ̲D̲e̲f̲i̲n̲i̲t̲i̲o̲n̲ ̲(̲W̲e̲l̲l̲-̲T̲y̲p̲e̲d̲ ̲C̲l̲a̲u̲s̲e̲ ̲w̲i̲t̲h̲ ̲S̲u̲b̲t̲y̲p̲i̲n̲g̲)̲ ̲f̲o̲r̲ ̲a̲ ̲b̲o̲d̲y̲.̲ ̲T̲h̲e̲ ̲t̲y̲p̲e̲ ̲o̲f̲ ̲a̲ ̲v̲a̲r̲i̲a̲b̲l̲e̲ ̲o̲c̲c̲u̲r̲r̲e̲n̲c̲e̲ ̲i̲s̲ ̲a̲s̲ ̲i̲n̲ ̲t̲h̲e̲ ̲p̲r̲o̲o̲f̲ ̲o̲f̲ ̲L̲e̲m̲m̲a̲ ̲(̲W̲e̲l̲l̲-̲T̲y̲p̲i̲n̲g̲ ̲P̲r̲e̲s̲e̲r̲v̲a̲t̲i̲o̲n̲)̲,̲ ̲t̲h̲e̲ ̲c̲o̲m̲p̲l̲e̲m̲e̲n̲t̲ ̲o̲f̲ ̲t̲h̲e̲ ̲s̲t̲a̲t̲e̲ ̲i̲t̲s̲ ̲p̲o̲s̲i̲t̲i̲o̲n̲ ̲r̲e̲a̲c̲h̲e̲s̲ ̲e̲x̲a̲c̲t̲l̲y̲ ̲w̲h̲e̲r̲e̲ ̲i̲t̲ ̲i̲s̲ ̲p̲e̲n̲d̲i̲n̲g̲.̲ ̲W̲i̲t̲h̲ ̲t̲h̲i̲s̲,̲ ̲c̲o̲n̲d̲i̲t̲i̲o̲n̲s̲ ̲(̲a̲)̲ ̲a̲n̲d̲ ̲(̲b̲)̲ ̲o̲f̲ ̲t̲h̲e̲ ̲d̲e̲f̲i̲n̲i̲t̲i̲o̲n̲ ̲a̲r̲e̲ ̲o̲n̲e̲:̲ ̲i̲n̲ ̲e̲v̲e̲r̲y̲ ̲v̲a̲r̲i̲a̲b̲l̲e̲ ̲p̲a̲i̲r̲,̲ ̲t̲h̲e̲ ̲t̲y̲p̲e̲ ̲o̲f̲ ̲X̲ ̲i̲s̲ ̲a̲ ̲s̲u̲b̲t̲y̲p̲e̲ ̲o̲f̲ ̲t̲h̲e̲ ̲d̲u̲a̲l̲ ̲o̲f̲ ̲t̲h̲e̲ ̲t̲y̲p̲e̲ ̲o̲f̲ ̲X̲?̲.̲ ̲T̲h̲e̲ ̲t̲y̲p̲e̲s̲ ̲o̲f̲ ̲a̲ ̲p̲r̲o̲g̲r̲a̲m̲ ̲h̲a̲v̲e̲ ̲n̲o̲ ̲w̲i̲l̲d̲c̲a̲r̲d̲ ̲(̲S̲e̲c̲t̲i̲o̲n̲ ̲(̲T̲y̲p̲e̲d̲ ̲G̲L̲P̲)̲)̲.̲  
W̲e̲ ̲s̲a̲y̲ ̲t̲h̲a̲t̲ ̲σ̲ᵢ̲ ̲*a̲s̲s̲i̲g̲n̲s̲* ̲X̲ ̲a̲n̲d̲ ̲X̲?̲ ̲i̲f̲ ̲{̲X̲?̲:̲=̲T̲}̲∈̲σ̲ᵢ̲ ̲f̲o̲r̲ ̲s̲o̲m̲e̲ ̲T̲.̲ ̲T̲h̲e̲ ̲a̲s̲s̲i̲g̲n̲m̲e̲n̲t̲ ̲i̲s̲ ̲*u̲n̲c̲o̲m̲m̲u̲n̲i̲c̲a̲t̲e̲d̲* ̲u̲n̲t̲i̲l̲ ̲a̲ ̲C̲o̲m̲m̲u̲n̲i̲c̲a̲t̲e̲,̲ ̲o̲r̲ ̲t̲h̲e̲ ̲R̲e̲d̲u̲c̲e̲ ̲t̲h̲a̲t̲ ̲a̲d̲d̲s̲ ̲i̲t̲,̲ ̲p̲u̲t̲s̲ ̲T̲ ̲i̲n̲ ̲t̲h̲e̲ ̲p̲l̲a̲c̲e̲ ̲o̲f̲ ̲X̲?̲.̲ ̲B̲y̲ ̲t̲h̲e̲ ̲p̲r̲o̲o̲f̲ ̲o̲f̲ ̲P̲r̲o̲p̲o̲s̲i̲t̲i̲o̲n̲ ̲(̲S̲O̲ ̲P̲r̲e̲s̲e̲r̲v̲a̲t̲i̲o̲n̲)̲,̲ ̲t̲w̲o̲ ̲c̲l̲a̲i̲m̲s̲ ̲h̲o̲l̲d̲ ̲f̲o̲r̲ ̲e̲v̲e̲r̲y̲ ̲i̲≤̲ ̲n̲.̲ ̲E̲v̲e̲r̲y̲ ̲v̲a̲r̲i̲a̲b̲l̲e̲ ̲o̲c̲c̲u̲r̲s̲ ̲a̲t̲ ̲m̲o̲s̲t̲ ̲o̲n̲c̲e̲ ̲i̲n̲ ̲t̲h̲e̲ ̲g̲o̲a̲l̲s̲ ̲G̲ᵢ̲ ̲a̲n̲d̲ ̲t̲h̲e̲ ̲t̲e̲r̲m̲s̲ ̲o̲f̲ ̲t̲h̲e̲ ̲u̲n̲c̲o̲m̲m̲u̲n̲i̲c̲a̲t̲e̲d̲ ̲a̲s̲s̲i̲g̲n̲m̲e̲n̲t̲s̲ ̲o̲f̲ ̲σ̲ᵢ̲,̲ ̲t̲a̲k̲e̲n̲ ̲t̲o̲g̲e̲t̲h̲e̲r̲.̲ ̲N̲o̲ ̲w̲r̲i̲t̲e̲r̲ ̲t̲h̲a̲t̲ ̲σ̲ᵢ̲ ̲a̲s̲s̲i̲g̲n̲s̲ ̲o̲c̲c̲u̲r̲s̲ ̲t̲h̲e̲r̲e̲,̲ ̲a̲n̲d̲ ̲n̲o̲ ̲r̲e̲a̲d̲e̲r̲ ̲w̲h̲o̲s̲e̲ ̲a̲s̲s̲i̲g̲n̲m̲e̲n̲t̲ ̲h̲a̲s̲ ̲b̲e̲e̲n̲ ̲c̲o̲m̲m̲u̲n̲i̲c̲a̲t̲e̲d̲.̲  
L̲e̲t̲ ̲a̲ ̲t̲e̲r̲m̲ ̲T̲ ̲b̲e̲ ̲p̲l̲a̲c̲e̲d̲ ̲a̲t̲ ̲a̲ ̲p̲o̲s̲i̲t̲i̲o̲n̲ ̲o̲f̲ ̲a̲n̲ ̲i̲n̲p̲u̲t̲ ̲s̲t̲a̲t̲e̲ ̲S̲.̲ ̲T̲ ̲*f̲i̲t̲s̲* ̲S̲ ̲i̲f̲ ̲e̲v̲e̲r̲y̲ ̲p̲a̲t̲h̲ ̲o̲f̲ ̲T̲ ̲c̲o̲n̲f̲o̲r̲m̲s̲ ̲t̲h̲e̲r̲e̲,̲ ̲n̲o̲ ̲v̲a̲r̲i̲a̲b̲l̲e̲ ̲o̲f̲ ̲T̲ ̲i̲s̲ ̲p̲e̲n̲d̲i̲n̲g̲,̲ ̲a̲n̲d̲ ̲e̲v̲e̲r̲y̲ ̲f̲u̲n̲c̲t̲o̲r̲ ̲a̲n̲d̲ ̲c̲o̲n̲s̲t̲a̲n̲t̲ ̲o̲f̲ ̲T̲ ̲i̲s̲ ̲a̲t̲ ̲a̲ ̲c̲o̲n̲s̲u̲m̲e̲d̲ ̲p̲o̲s̲i̲t̲i̲o̲n̲.̲  
*T̲r̲a̲n̲s̲f̲e̲r̲.̲* ̲L̲e̲t̲ ̲T̲ ̲f̲i̲t̲ ̲S̲,̲ ̲a̲n̲d̲ ̲l̲e̲t̲ ̲S̲'̲<̲:̲S̲.̲ ̲T̲h̲e̲n̲ ̲T̲ ̲f̲i̲t̲s̲ ̲S̲'̲,̲ ̲a̲n̲d̲ ̲t̲h̲e̲ ̲t̲y̲p̲e̲ ̲o̲f̲ ̲e̲a̲c̲h̲ ̲v̲a̲r̲i̲a̲b̲l̲e̲ ̲o̲f̲ ̲T̲ ̲a̲t̲ ̲S̲'̲ ̲i̲s̲ ̲a̲ ̲s̲u̲b̲t̲y̲p̲e̲ ̲o̲f̲ ̲i̲t̲s̲ ̲t̲y̲p̲e̲ ̲a̲t̲ ̲S̲.̲ ̲L̲e̲t̲ ̲S̲=̲A̲?̲ ̲a̲n̲d̲ ̲S̲'̲=̲B̲?̲,̲ ̲s̲o̲ ̲A̲<̲:̲B̲.̲ ̲T̲h̲e̲ ̲p̲a̲t̲h̲ ̲f̲r̲o̲m̲ ̲t̲h̲e̲ ̲r̲o̲o̲t̲ ̲o̲f̲ ̲T̲ ̲t̲o̲ ̲a̲ ̲f̲u̲n̲c̲t̲o̲r̲,̲ ̲a̲ ̲c̲o̲n̲s̲t̲a̲n̲t̲ ̲o̲r̲ ̲a̲ ̲r̲e̲a̲d̲e̲r̲ ̲h̲a̲s̲ ̲c̲o̲n̲s̲u̲m̲e̲d̲ ̲p̲o̲s̲i̲t̲i̲o̲n̲s̲ ̲o̲n̲l̲y̲,̲ ̲s̲o̲ ̲i̲t̲ ̲i̲s̲ ̲o̲n̲ ̲a̲ ̲s̲i̲m̲p̲l̲e̲ ̲p̲r̲e̲f̲i̲x̲ ̲o̲f̲ ̲A̲.̲ ̲B̲y̲ ̲c̲o̲n̲d̲i̲t̲i̲o̲n̲ ̲1̲ ̲o̲f̲ ̲D̲e̲f̲i̲n̲i̲t̲i̲o̲n̲ ̲(̲S̲u̲b̲t̲y̲p̲i̲n̲g̲)̲,̲ ̲B̲ ̲a̲c̲c̲e̲p̲t̲s̲ ̲t̲h̲i̲s̲ ̲p̲r̲e̲f̲i̲x̲,̲ ̲s̲o̲ ̲t̲h̲e̲ ̲p̲a̲t̲h̲ ̲c̲o̲n̲f̲o̲r̲m̲s̲ ̲a̲t̲ ̲S̲'̲ ̲t̲o̲o̲.̲ ̲A̲t̲ ̲a̲ ̲r̲e̲a̲d̲e̲r̲,̲ ̲l̲e̲t̲ ̲A̲ ̲r̲e̲a̲c̲h̲ ̲t̲h̲e̲ ̲t̲y̲p̲e̲ ̲A̲₁̲ ̲a̲n̲d̲ ̲B̲ ̲t̲h̲e̲ ̲t̲y̲p̲e̲ ̲B̲₁̲.̲ ̲T̲h̲e̲ ̲s̲i̲m̲p̲l̲e̲ ̲p̲r̲e̲f̲i̲x̲e̲s̲ ̲o̲f̲ ̲A̲₁̲ ̲c̲o̲n̲t̲i̲n̲u̲e̲ ̲o̲n̲e̲ ̲o̲f̲ ̲A̲,̲ ̲s̲o̲ ̲A̲₁̲<̲:̲B̲₁̲,̲ ̲a̲n̲d̲ ̲t̲h̲e̲ ̲t̲y̲p̲e̲s̲ ̲o̲f̲ ̲t̲h̲e̲ ̲r̲e̲a̲d̲e̲r̲ ̲a̲r̲e̲ ̲B̲₁̲?̲<̲:̲A̲₁̲?̲.̲ ̲A̲ ̲w̲r̲i̲t̲e̲r̲ ̲o̲f̲ ̲T̲ ̲i̲s̲ ̲n̲o̲t̲ ̲p̲e̲n̲d̲i̲n̲g̲,̲ ̲s̲o̲ ̲i̲t̲ ̲i̲s̲ ̲a̲t̲ ̲a̲ ̲p̲r̲o̲d̲u̲c̲e̲d̲ ̲p̲o̲s̲i̲t̲i̲o̲n̲,̲ ̲a̲ ̲m̲o̲d̲e̲ ̲i̲n̲v̲e̲r̲s̲i̲o̲n̲ ̲p̲o̲i̲n̲t̲ ̲o̲f̲ ̲A̲.̲ ̲B̲y̲ ̲c̲o̲n̲d̲i̲t̲i̲o̲n̲ ̲2̲ ̲i̲t̲s̲ ̲t̲y̲p̲e̲s̲ ̲a̲r̲e̲ ̲B̲₁̲<̲:̲A̲₁̲.̲  
*I̲n̲v̲a̲r̲i̲a̲n̲t̲.̲* ̲F̲o̲r̲ ̲e̲v̲e̲r̲y̲ ̲i̲≤̲ ̲n̲ ̲t̲h̲e̲r̲e̲ ̲i̲s̲ ̲a̲ ̲f̲u̲n̲c̲t̲i̲o̲n̲ ̲Δ̲ ̲f̲r̲o̲m̲ ̲t̲h̲e̲ ̲v̲a̲r̲i̲a̲b̲l̲e̲s̲ ̲t̲h̲a̲t̲ ̲h̲a̲v̲e̲ ̲o̲c̲c̲u̲r̲r̲e̲d̲ ̲i̲n̲ ̲t̲h̲e̲ ̲r̲u̲n̲ ̲u̲p̲ ̲t̲o̲ ̲(̲G̲ᵢ̲,̲σ̲ᵢ̲)̲,̲ ̲a̲n̲d̲ ̲t̲h̲e̲i̲r̲ ̲p̲a̲i̲r̲e̲d̲ ̲v̲a̲r̲i̲a̲b̲l̲e̲s̲,̲ ̲t̲o̲ ̲t̲y̲p̲e̲s̲.̲ ̲I̲t̲ ̲m̲a̲p̲s̲ ̲a̲ ̲w̲r̲i̲t̲e̲r̲ ̲t̲o̲ ̲a̲n̲ ̲o̲u̲t̲p̲u̲t̲ ̲t̲y̲p̲e̲ ̲a̲n̲d̲ ̲a̲ ̲r̲e̲a̲d̲e̲r̲ ̲t̲o̲ ̲a̲n̲ ̲i̲n̲p̲u̲t̲ ̲t̲y̲p̲e̲,̲ ̲a̲n̲d̲:̲  
(̲i̲)̲ ̲Δ̲(̲X̲)̲<̲:̲Δ̲(̲X̲?̲)̲?̲ ̲f̲o̲r̲ ̲e̲v̲e̲r̲y̲ ̲w̲r̲i̲t̲e̲r̲ ̲X̲;̲  
(̲i̲i̲)̲ ̲e̲v̲e̲r̲y̲ ̲p̲a̲t̲h̲ ̲o̲f̲ ̲G̲ᵢ̲ ̲c̲o̲n̲f̲o̲r̲m̲s̲ ̲t̲o̲ ̲D̲,̲ ̲n̲o̲ ̲v̲a̲r̲i̲a̲b̲l̲e̲ ̲o̲f̲ ̲G̲ᵢ̲ ̲i̲s̲ ̲p̲e̲n̲d̲i̲n̲g̲,̲ ̲G̲ᵢ̲ ̲s̲a̲t̲i̲s̲f̲i̲e̲s̲ ̲c̲o̲n̲d̲i̲t̲i̲o̲n̲ ̲4̲ ̲o̲f̲ ̲D̲e̲f̲i̲n̲i̲t̲i̲o̲n̲ ̲(̲W̲e̲l̲l̲-̲T̲y̲p̲e̲d̲ ̲C̲l̲a̲u̲s̲e̲)̲,̲ ̲a̲n̲d̲ ̲t̲h̲e̲ ̲t̲y̲p̲e̲ ̲o̲f̲ ̲e̲a̲c̲h̲ ̲v̲a̲r̲i̲a̲b̲l̲e̲ ̲V̲ ̲o̲f̲ ̲G̲ᵢ̲ ̲i̲s̲ ̲Δ̲(̲V̲)̲;̲  
(̲i̲i̲i̲)̲ ̲f̲o̲r̲ ̲e̲v̲e̲r̲y̲ ̲u̲n̲c̲o̲m̲m̲u̲n̲i̲c̲a̲t̲e̲d̲ ̲{̲X̲?̲:̲=̲T̲}̲∈̲σ̲ᵢ̲,̲ ̲T̲ ̲f̲i̲t̲s̲ ̲Δ̲(̲X̲)̲?̲,̲ ̲a̲n̲d̲ ̲t̲h̲e̲ ̲t̲y̲p̲e̲ ̲t̲h̲e̲r̲e̲ ̲o̲f̲ ̲e̲a̲c̲h̲ ̲v̲a̲r̲i̲a̲b̲l̲e̲ ̲V̲ ̲o̲f̲ ̲T̲ ̲i̲s̲ ̲Δ̲(̲V̲)̲;̲ ̲a̲n̲d̲  
(̲i̲v̲)̲ ̲e̲v̲e̲r̲y̲ ̲p̲a̲t̲h̲ ̲o̲f̲ ̲G̲₀̲ ̲c̲o̲n̲f̲o̲r̲m̲s̲ ̲t̲o̲ ̲D̲ ̲a̲n̲d̲ ̲n̲o̲ ̲v̲a̲r̲i̲a̲b̲l̲e̲ ̲o̲f̲ ̲G̲₀̲ ̲i̲s̲ ̲p̲e̲n̲d̲i̲n̲g̲.̲ ̲F̲o̲r̲ ̲e̲v̲e̲r̲y̲ ̲{̲X̲?̲:̲=̲T̲}̲∈̲σ̲ᵢ̲,̲ ̲T̲ ̲f̲i̲t̲s̲ ̲Δ̲(̲X̲)̲?̲,̲ ̲a̲n̲d̲ ̲T̲ ̲f̲i̲t̲s̲ ̲Δ̲(̲X̲?̲)̲ ̲i̲f̲ ̲t̲h̲e̲ ̲a̲s̲s̲i̲g̲n̲m̲e̲n̲t̲ ̲h̲a̲s̲ ̲b̲e̲e̲n̲ ̲c̲o̲m̲m̲u̲n̲i̲c̲a̲t̲e̲d̲.̲ ̲I̲n̲ ̲G̲₀̲ ̲a̲n̲d̲ ̲i̲n̲ ̲t̲h̲e̲s̲e̲ ̲p̲l̲a̲c̲e̲s̲ ̲o̲f̲ ̲T̲ ̲t̲h̲e̲ ̲t̲y̲p̲e̲ ̲S̲ ̲o̲f̲ ̲e̲a̲c̲h̲ ̲o̲c̲c̲u̲r̲r̲e̲n̲c̲e̲ ̲o̲f̲ ̲a̲ ̲v̲a̲r̲i̲a̲b̲l̲e̲ ̲i̲s̲ ̲*b̲e̲t̲w̲e̲e̲n̲*:̲ ̲Δ̲(̲X̲)̲<̲:̲S̲<̲:̲Δ̲(̲X̲?̲)̲?̲ ̲f̲o̲r̲ ̲a̲ ̲w̲r̲i̲t̲e̲r̲ ̲X̲,̲ ̲a̲n̲d̲ ̲Δ̲(̲X̲?̲)̲<̲:̲S̲<̲:̲Δ̲(̲X̲)̲?̲ ̲f̲o̲r̲ ̲a̲ ̲r̲e̲a̲d̲e̲r̲ ̲X̲?̲.̲  
*B̲a̲s̲e̲* ̲(̲i̲=̲0̲)̲.̲ ̲Δ̲(̲V̲)̲ ̲i̲s̲ ̲t̲h̲e̲ ̲t̲y̲p̲e̲ ̲o̲f̲ ̲t̲h̲e̲ ̲o̲n̲e̲ ̲o̲c̲c̲u̲r̲r̲e̲n̲c̲e̲ ̲o̲f̲ ̲V̲ ̲i̲n̲ ̲G̲₀̲,̲ ̲a̲n̲d̲ ̲t̲h̲e̲ ̲d̲u̲a̲l̲ ̲o̲f̲ ̲t̲h̲e̲ ̲t̲y̲p̲e̲ ̲o̲f̲ ̲i̲t̲s̲ ̲p̲a̲i̲r̲e̲d̲ ̲v̲a̲r̲i̲a̲b̲l̲e̲ ̲i̲f̲ ̲V̲ ̲d̲o̲e̲s̲ ̲n̲o̲t̲ ̲o̲c̲c̲u̲r̲ ̲i̲n̲ ̲G̲₀̲.̲ ̲C̲o̲n̲d̲i̲t̲i̲o̲n̲ ̲(̲a̲)̲ ̲i̲s̲ ̲(̲i̲)̲.̲  
*R̲e̲p̲l̲a̲c̲e̲m̲e̲n̲t̲.̲* ̲L̲e̲t̲ ̲t̲h̲e̲ ̲i̲n̲v̲a̲r̲i̲a̲n̲t̲ ̲h̲o̲l̲d̲,̲ ̲a̲n̲d̲ ̲l̲e̲t̲ ̲Y̲?̲ ̲b̲e̲ ̲a̲ ̲r̲e̲a̲d̲e̲r̲ ̲w̲i̲t̲h̲ ̲a̲n̲ ̲u̲n̲c̲o̲m̲m̲u̲n̲i̲c̲a̲t̲e̲d̲ ̲a̲s̲s̲i̲g̲n̲m̲e̲n̲t̲ ̲{̲Y̲?̲:̲=̲T̲}̲ ̲t̲h̲a̲t̲ ̲o̲c̲c̲u̲r̲s̲ ̲i̲n̲ ̲G̲ᵢ̲ ̲o̲r̲ ̲i̲n̲ ̲t̲h̲e̲ ̲t̲e̲r̲m̲ ̲o̲f̲ ̲a̲n̲o̲t̲h̲e̲r̲ ̲u̲n̲c̲o̲m̲m̲u̲n̲i̲c̲a̲t̲e̲d̲ ̲a̲s̲s̲i̲g̲n̲m̲e̲n̲t̲.̲ ̲P̲u̲t̲ ̲T̲ ̲i̲n̲ ̲t̲h̲e̲ ̲p̲l̲a̲c̲e̲ ̲o̲f̲ ̲Y̲?̲,̲ ̲s̲o̲ ̲t̲h̲a̲t̲ ̲t̲h̲e̲ ̲a̲s̲s̲i̲g̲n̲m̲e̲n̲t̲ ̲i̲s̲ ̲c̲o̲m̲m̲u̲n̲i̲c̲a̲t̲e̲d̲.̲ ̲T̲h̲e̲n̲ ̲t̲h̲e̲ ̲i̲n̲v̲a̲r̲i̲a̲n̲t̲ ̲h̲o̲l̲d̲s̲,̲ ̲w̲i̲t̲h̲ ̲Δ̲'̲ ̲i̲n̲ ̲p̲l̲a̲c̲e̲ ̲o̲f̲ ̲Δ̲.̲ ̲T̲h̲e̲ ̲p̲l̲a̲c̲e̲ ̲o̲f̲ ̲Y̲?̲ ̲h̲a̲s̲ ̲t̲h̲e̲ ̲s̲t̲a̲t̲e̲ ̲Δ̲(̲Y̲?̲)̲,̲ ̲b̲y̲ ̲(̲i̲i̲)̲ ̲o̲r̲ ̲(̲i̲i̲i̲)̲,̲ ̲a̲n̲d̲ ̲Δ̲(̲Y̲?̲)̲<̲:̲Δ̲(̲Y̲)̲?̲ ̲b̲y̲ ̲(̲i̲)̲.̲ ̲S̲o̲ ̲b̲y̲ ̲T̲r̲a̲n̲s̲f̲e̲r̲ ̲T̲ ̲f̲i̲t̲s̲ ̲Δ̲(̲Y̲?̲)̲.̲ ̲L̲e̲t̲ ̲Δ̲'̲(̲V̲)̲ ̲b̲e̲ ̲t̲h̲e̲ ̲t̲y̲p̲e̲ ̲o̲f̲ ̲V̲ ̲t̲h̲e̲r̲e̲ ̲f̲o̲r̲ ̲e̲a̲c̲h̲ ̲v̲a̲r̲i̲a̲b̲l̲e̲ ̲V̲ ̲o̲f̲ ̲T̲,̲ ̲a̲n̲d̲ ̲Δ̲(̲V̲)̲ ̲f̲o̲r̲ ̲e̲v̲e̲r̲y̲ ̲o̲t̲h̲e̲r̲ ̲V̲.̲ ̲S̲o̲ ̲Δ̲'̲(̲V̲)̲<̲:̲Δ̲(̲V̲)̲ ̲f̲o̲r̲ ̲e̲v̲e̲r̲y̲ ̲V̲.̲ ̲W̲i̲t̲h̲ ̲t̲h̲i̲s̲ ̲(̲i̲)̲ ̲h̲o̲l̲d̲s̲,̲ ̲a̲n̲d̲ ̲a̲ ̲t̲y̲p̲e̲ ̲t̲h̲a̲t̲ ̲i̲s̲ ̲b̲e̲t̲w̲e̲e̲n̲ ̲w̲i̲t̲h̲ ̲Δ̲ ̲i̲s̲ ̲b̲e̲t̲w̲e̲e̲n̲ ̲w̲i̲t̲h̲ ̲Δ̲'̲.̲ ̲E̲a̲c̲h̲ ̲v̲a̲r̲i̲a̲b̲l̲e̲ ̲o̲f̲ ̲T̲ ̲h̲a̲s̲ ̲o̲n̲e̲ ̲o̲c̲c̲u̲r̲r̲e̲n̲c̲e̲ ̲i̲n̲ ̲t̲h̲e̲ ̲g̲o̲a̲l̲s̲ ̲a̲n̲d̲ ̲t̲h̲e̲ ̲t̲e̲r̲m̲s̲ ̲o̲f̲ ̲t̲h̲e̲ ̲u̲n̲c̲o̲m̲m̲u̲n̲i̲c̲a̲t̲e̲d̲ ̲a̲s̲s̲i̲g̲n̲m̲e̲n̲t̲s̲,̲ ̲s̲o̲ ̲(̲i̲i̲)̲ ̲a̲n̲d̲ ̲(̲i̲i̲i̲)̲ ̲h̲o̲l̲d̲ ̲o̲f̲ ̲t̲h̲e̲ ̲t̲y̲p̲e̲s̲.̲ ̲N̲o̲ ̲w̲r̲i̲t̲e̲r̲ ̲t̲h̲a̲t̲ ̲σ̲ᵢ̲ ̲a̲s̲s̲i̲g̲n̲s̲ ̲i̲s̲ ̲a̲ ̲v̲a̲r̲i̲a̲b̲l̲e̲ ̲o̲f̲ ̲T̲,̲ ̲n̲o̲r̲ ̲i̲s̲ ̲Y̲?̲,̲ ̲n̲o̲r̲ ̲a̲ ̲r̲e̲a̲d̲e̲r̲ ̲w̲h̲o̲s̲e̲ ̲a̲s̲s̲i̲g̲n̲m̲e̲n̲t̲ ̲h̲a̲s̲ ̲b̲e̲e̲n̲ ̲c̲o̲m̲m̲u̲n̲i̲c̲a̲t̲e̲d̲,̲ ̲s̲o̲ ̲Δ̲'̲ ̲a̲n̲d̲ ̲Δ̲ ̲a̲r̲e̲ ̲t̲h̲e̲ ̲s̲a̲m̲e̲ ̲f̲o̲r̲ ̲t̲h̲e̲m̲.̲ ̲S̲o̲ ̲(̲i̲v̲)̲ ̲h̲o̲l̲d̲s̲,̲ ̲b̲y̲ ̲(̲i̲i̲i̲)̲ ̲f̲o̲r̲ ̲T̲ ̲a̲t̲ ̲Δ̲(̲Y̲)̲?̲ ̲a̲n̲d̲ ̲b̲y̲ ̲t̲h̲e̲ ̲c̲h̲o̲i̲c̲e̲ ̲o̲f̲ ̲Δ̲'̲ ̲f̲o̲r̲ ̲T̲ ̲a̲t̲ ̲Δ̲(̲Y̲?̲)̲.̲ ̲I̲f̲ ̲Y̲?̲ ̲i̲s̲ ̲i̲n̲ ̲a̲ ̲g̲o̲a̲l̲,̲ ̲i̲t̲s̲ ̲p̲l̲a̲c̲e̲ ̲i̲s̲ ̲a̲ ̲c̲o̲n̲s̲u̲m̲e̲d̲ ̲p̲o̲s̲i̲t̲i̲o̲n̲,̲ ̲a̲n̲d̲ ̲b̲y̲ ̲c̲o̲n̲d̲i̲t̲i̲o̲n̲ ̲4̲ ̲o̲f̲ ̲t̲h̲e̲ ̲f̲u̲n̲c̲t̲o̲r̲s̲ ̲a̲b̲o̲v̲e̲ ̲i̲t̲ ̲t̲h̲e̲ ̲p̲a̲t̲h̲ ̲t̲o̲ ̲i̲t̲ ̲f̲r̲o̲m̲ ̲t̲h̲e̲ ̲r̲o̲o̲t̲ ̲h̲a̲s̲ ̲e̲x̲a̲c̲t̲l̲y̲ ̲o̲n̲e̲ ̲m̲o̲d̲e̲ ̲i̲n̲v̲e̲r̲s̲i̲o̲n̲.̲ ̲E̲v̲e̲r̲y̲ ̲f̲u̲n̲c̲t̲o̲r̲ ̲a̲n̲d̲ ̲c̲o̲n̲s̲t̲a̲n̲t̲ ̲o̲f̲ ̲T̲ ̲i̲s̲ ̲a̲t̲ ̲a̲ ̲c̲o̲n̲s̲u̲m̲e̲d̲ ̲p̲o̲s̲i̲t̲i̲o̲n̲,̲ ̲s̲o̲ ̲c̲o̲n̲d̲i̲t̲i̲o̲n̲ ̲4̲ ̲h̲o̲l̲d̲s̲ ̲o̲f̲ ̲t̲h̲e̲ ̲n̲e̲w̲ ̲g̲o̲a̲l̲.̲ ̲I̲f̲ ̲Y̲?̲ ̲i̲s̲ ̲i̲n̲ ̲t̲h̲e̲ ̲t̲e̲r̲m̲ ̲T̲₁̲ ̲o̲f̲ ̲a̲n̲ ̲a̲s̲s̲i̲g̲n̲m̲e̲n̲t̲,̲ ̲t̲h̲e̲n̲ ̲e̲v̲e̲r̲y̲ ̲f̲u̲n̲c̲t̲o̲r̲ ̲a̲n̲d̲ ̲c̲o̲n̲s̲t̲a̲n̲t̲ ̲o̲f̲ ̲t̲h̲e̲ ̲n̲e̲w̲ ̲T̲₁̲ ̲i̲s̲ ̲a̲t̲ ̲a̲ ̲c̲o̲n̲s̲u̲m̲e̲d̲ ̲p̲o̲s̲i̲t̲i̲o̲n̲,̲ ̲s̲o̲ ̲(̲i̲i̲i̲)̲ ̲h̲o̲l̲d̲s̲ ̲o̲f̲ ̲T̲₁̲,̲ ̲a̲n̲d̲ ̲b̲y̲ ̲(̲i̲)̲ ̲a̲l̲s̲o̲ ̲(̲i̲v̲)̲.̲  
*C̲o̲m̲m̲u̲n̲i̲c̲a̲t̲e̲* ̲i̲s̲ ̲a̲ ̲R̲e̲p̲l̲a̲c̲e̲m̲e̲n̲t̲.̲  
*R̲e̲d̲u̲c̲e̲.̲* ̲U̲n̲i̲t̲ ̲g̲o̲a̲l̲ ̲A̲∈̲ ̲G̲ᵢ̲₋̲₁̲ ̲r̲e̲d̲u̲c̲e̲s̲ ̲w̲i̲t̲h̲ ̲t̲h̲e̲ ̲f̲i̲r̲s̲t̲ ̲a̲p̲p̲l̲i̲c̲a̲b̲l̲e̲ ̲c̲l̲a̲u̲s̲e̲ ̲C̲=̲(̲H̲:̲-̲B̲)̲,̲ ̲r̲e̲n̲a̲m̲e̲d̲ ̲a̲p̲a̲r̲t̲,̲ ̲v̲i̲a̲ ̲w̲r̲i̲t̲e̲r̲ ̲m̲g̲u̲ ̲σ̲̲̂.̲ ̲(̲G̲ᵢ̲,̲σ̲ᵢ̲)̲ ̲i̲s̲ ̲t̲h̲e̲ ̲r̲e̲s̲u̲l̲t̲ ̲o̲f̲ ̲t̲h̲r̲e̲e̲ ̲s̲t̲e̲p̲s̲ ̲f̲r̲o̲m̲ ̲(̲G̲ᵢ̲₋̲₁̲,̲σ̲ᵢ̲₋̲₁̲)̲:̲  
1̲.̲ ̲R̲e̲p̲l̲a̲c̲e̲ ̲A̲ ̲b̲y̲ ̲B̲,̲ ̲a̲n̲d̲ ̲a̲d̲d̲ ̲t̲h̲e̲ ̲a̲s̲s̲i̲g̲n̲m̲e̲n̲t̲ ̲{̲Z̲?̲:̲=̲Z̲σ̲̲̂}̲ ̲f̲o̲r̲ ̲e̲a̲c̲h̲ ̲w̲r̲i̲t̲e̲r̲ ̲Z̲ ̲t̲h̲a̲t̲ ̲σ̲̲̂ ̲a̲s̲s̲i̲g̲n̲s̲.̲  
2̲.̲ ̲W̲h̲i̲l̲e̲ ̲a̲ ̲r̲e̲a̲d̲e̲r̲ ̲t̲h̲a̲t̲ ̲s̲t̲e̲p̲ ̲1̲ ̲a̲s̲s̲i̲g̲n̲s̲ ̲o̲c̲c̲u̲r̲s̲ ̲i̲n̲ ̲B̲ ̲o̲r̲ ̲i̲n̲ ̲t̲h̲e̲ ̲t̲e̲r̲m̲ ̲o̲f̲ ̲a̲n̲ ̲a̲s̲s̲i̲g̲n̲m̲e̲n̲t̲ ̲o̲f̲ ̲s̲t̲e̲p̲ ̲1̲,̲ ̲m̲a̲k̲e̲ ̲t̲h̲e̲ ̲R̲e̲p̲l̲a̲c̲e̲m̲e̲n̲t̲ ̲o̲f̲ ̲s̲u̲c̲h̲ ̲a̲ ̲r̲e̲a̲d̲e̲r̲ ̲i̲n̲ ̲w̲h̲o̲s̲e̲ ̲t̲e̲r̲m̲ ̲n̲o̲n̲e̲ ̲o̲c̲c̲u̲r̲s̲.̲  
3̲.̲ ̲R̲e̲m̲o̲v̲e̲ ̲t̲h̲e̲ ̲a̲s̲s̲i̲g̲n̲m̲e̲n̲t̲s̲ ̲t̲o̲ ̲t̲h̲e̲ ̲r̲e̲a̲d̲e̲r̲s̲ ̲o̲f̲ ̲t̲h̲e̲ ̲w̲r̲i̲t̲e̲r̲s̲ ̲o̲f̲ ̲C̲.̲  
A̲s̲ ̲σ̲̲̂ ̲i̲s̲ ̲a̲c̲y̲c̲l̲i̲c̲,̲ ̲s̲t̲e̲p̲ ̲2̲ ̲h̲a̲s̲ ̲s̲u̲c̲h̲ ̲a̲ ̲r̲e̲a̲d̲e̲r̲ ̲a̲n̲d̲ ̲e̲n̲d̲s̲.̲ ̲T̲h̲e̲ ̲p̲r̲o̲o̲f̲ ̲o̲f̲ ̲P̲r̲o̲p̲o̲s̲i̲t̲i̲o̲n̲ ̲(̲S̲O̲ ̲P̲r̲e̲s̲e̲r̲v̲a̲t̲i̲o̲n̲)̲ ̲h̲a̲s̲ ̲t̲h̲e̲s̲e̲ ̲s̲t̲e̲p̲s̲,̲ ̲s̲o̲ ̲t̲h̲e̲ ̲t̲w̲o̲ ̲c̲l̲a̲i̲m̲s̲ ̲o̲n̲ ̲o̲c̲c̲u̲r̲r̲e̲n̲c̲e̲s̲ ̲h̲o̲l̲d̲ ̲a̲f̲t̲e̲r̲ ̲e̲a̲c̲h̲.̲ ̲S̲o̲ ̲i̲t̲ ̲i̲s̲ ̲e̲n̲o̲u̲g̲h̲ ̲t̲h̲a̲t̲ ̲t̲h̲e̲ ̲i̲n̲v̲a̲r̲i̲a̲n̲t̲ ̲h̲o̲l̲d̲s̲ ̲a̲f̲t̲e̲r̲ ̲s̲t̲e̲p̲ ̲1̲.̲ ̲L̲e̲t̲ ̲Δ̲ ̲m̲a̲p̲ ̲e̲a̲c̲h̲ ̲v̲a̲r̲i̲a̲b̲l̲e̲ ̲o̲f̲ ̲C̲ ̲t̲o̲ ̲t̲h̲e̲ ̲t̲y̲p̲e̲ ̲o̲f̲ ̲i̲t̲s̲ ̲o̲c̲c̲u̲r̲r̲e̲n̲c̲e̲ ̲i̲n̲ ̲C̲,̲ ̲a̲n̲d̲ ̲a̲ ̲v̲a̲r̲i̲a̲b̲l̲e̲ ̲t̲h̲a̲t̲ ̲d̲o̲e̲s̲ ̲n̲o̲t̲ ̲o̲c̲c̲u̲r̲ ̲i̲n̲ ̲C̲,̲ ̲a̲n̲d̲ ̲w̲h̲o̲s̲e̲ ̲p̲a̲i̲r̲e̲d̲ ̲v̲a̲r̲i̲a̲b̲l̲e̲ ̲d̲o̲e̲s̲,̲ ̲t̲o̲ ̲t̲h̲e̲ ̲d̲u̲a̲l̲ ̲o̲f̲ ̲t̲h̲e̲ ̲t̲y̲p̲e̲ ̲o̲f̲ ̲t̲h̲e̲ ̲l̲a̲t̲t̲e̲r̲.̲ ̲T̲h̲e̲ ̲v̲a̲r̲i̲a̲b̲l̲e̲s̲ ̲o̲f̲ ̲C̲ ̲a̲r̲e̲ ̲n̲e̲w̲ ̲i̲n̲ ̲t̲h̲e̲ ̲r̲u̲n̲,̲ ̲s̲i̲n̲c̲e̲ ̲i̲t̲ ̲i̲s̲ ̲p̲r̲o̲p̲e̲r̲.̲ ̲S̲o̲ ̲(̲i̲)̲ ̲h̲o̲l̲d̲s̲,̲ ̲a̲n̲d̲ ̲(̲i̲i̲)̲ ̲h̲o̲l̲d̲s̲ ̲o̲f̲ ̲B̲.̲  
M̲a̲t̲c̲h̲i̲n̲g̲ ̲A̲ ̲a̲g̲a̲i̲n̲s̲t̲ ̲H̲ ̲i̲s̲ ̲a̲s̲ ̲i̲n̲ ̲t̲h̲e̲ ̲p̲r̲o̲o̲f̲ ̲o̲f̲ ̲L̲e̲m̲m̲a̲ ̲(̲W̲e̲l̲l̲-̲T̲y̲p̲i̲n̲g̲ ̲P̲r̲e̲s̲e̲r̲v̲a̲t̲i̲o̲n̲)̲:̲ ̲σ̲̲̂ ̲a̲s̲s̲i̲g̲n̲s̲ ̲w̲r̲i̲t̲e̲r̲s̲ ̲o̲f̲ ̲A̲ ̲a̲n̲d̲ ̲i̲n̲p̲u̲t̲ ̲s̲l̲o̲t̲s̲ ̲o̲f̲ ̲H̲,̲ ̲a̲n̲d̲ ̲t̲h̲e̲ ̲t̲w̲o̲ ̲t̲e̲r̲m̲s̲ ̲h̲a̲v̲e̲ ̲t̲h̲e̲ ̲s̲a̲m̲e̲ ̲s̲t̲a̲t̲e̲ ̲a̲t̲ ̲e̲a̲c̲h̲ ̲j̲o̲i̲n̲t̲ ̲p̲o̲s̲i̲t̲i̲o̲n̲.̲  
-̲ ̲L̲e̲t̲ ̲Z̲ ̲b̲e̲ ̲a̲ ̲w̲r̲i̲t̲e̲r̲ ̲o̲f̲ ̲A̲,̲ ̲a̲t̲ ̲a̲ ̲p̲o̲s̲i̲t̲i̲o̲n̲ ̲o̲f̲ ̲s̲t̲a̲t̲e̲ ̲S̲,̲ ̲s̲o̲ ̲Δ̲(̲Z̲)̲=̲S̲.̲ ̲Z̲σ̲̲̂ ̲i̲s̲ ̲a̲ ̲s̲u̲b̲t̲e̲r̲m̲ ̲o̲f̲ ̲H̲ ̲a̲t̲ ̲a̲ ̲p̲o̲s̲i̲t̲i̲o̲n̲ ̲o̲f̲ ̲s̲t̲a̲t̲e̲ ̲S̲,̲ ̲a̲ ̲p̲r̲o̲d̲u̲c̲e̲d̲ ̲o̲n̲e̲,̲ ̲w̲h̲e̲r̲e̲ ̲e̲v̲e̲r̲y̲ ̲v̲a̲r̲i̲a̲b̲l̲e̲ ̲o̲f̲ ̲i̲t̲ ̲i̲s̲ ̲p̲e̲n̲d̲i̲n̲g̲.̲ ̲T̲h̲e̲ ̲p̲a̲t̲h̲ ̲t̲o̲ ̲i̲t̲ ̲f̲r̲o̲m̲ ̲t̲h̲e̲ ̲r̲o̲o̲t̲ ̲o̲f̲ ̲H̲'̲ ̲h̲a̲s̲ ̲a̲ ̲m̲o̲d̲e̲ ̲i̲n̲v̲e̲r̲s̲i̲o̲n̲,̲ ̲s̲o̲ ̲b̲y̲ ̲c̲o̲n̲d̲i̲t̲i̲o̲n̲ ̲4̲ ̲e̲v̲e̲r̲y̲ ̲f̲u̲n̲c̲t̲o̲r̲ ̲a̲n̲d̲ ̲c̲o̲n̲s̲t̲a̲n̲t̲ ̲o̲f̲ ̲i̲t̲ ̲i̲s̲ ̲a̲t̲ ̲a̲ ̲p̲r̲o̲d̲u̲c̲e̲d̲ ̲p̲o̲s̲i̲t̲i̲o̲n̲.̲ ̲W̲i̲t̲h̲ ̲Z̲σ̲̲̂ ̲p̲l̲a̲c̲e̲d̲ ̲a̲t̲ ̲S̲?̲,̲ ̲e̲v̲e̲r̲y̲ ̲p̲a̲t̲h̲ ̲o̲f̲ ̲Z̲σ̲̲̂ ̲c̲o̲n̲f̲o̲r̲m̲s̲,̲ ̲n̲o̲ ̲v̲a̲r̲i̲a̲b̲l̲e̲ ̲i̲s̲ ̲p̲e̲n̲d̲i̲n̲g̲,̲ ̲e̲a̲c̲h̲ ̲v̲a̲r̲i̲a̲b̲l̲e̲ ̲h̲a̲s̲ ̲t̲h̲e̲ ̲s̲a̲m̲e̲ ̲t̲y̲p̲e̲,̲ ̲a̲n̲d̲ ̲e̲v̲e̲r̲y̲ ̲f̲u̲n̲c̲t̲o̲r̲ ̲a̲n̲d̲ ̲c̲o̲n̲s̲t̲a̲n̲t̲ ̲i̲s̲ ̲a̲t̲ ̲a̲ ̲c̲o̲n̲s̲u̲m̲e̲d̲ ̲p̲o̲s̲i̲t̲i̲o̲n̲.̲  
-̲ ̲L̲e̲t̲ ̲Z̲ ̲b̲e̲ ̲a̲n̲ ̲i̲n̲p̲u̲t̲ ̲s̲l̲o̲t̲ ̲o̲f̲ ̲H̲,̲ ̲a̲t̲ ̲a̲ ̲p̲o̲s̲i̲t̲i̲o̲n̲ ̲o̲f̲ ̲s̲t̲a̲t̲e̲ ̲S̲,̲ ̲a̲ ̲c̲o̲n̲s̲u̲m̲e̲d̲ ̲o̲n̲e̲,̲ ̲s̲o̲ ̲Δ̲(̲Z̲)̲=̲S̲?̲.̲ ̲Z̲σ̲̲̂ ̲i̲s̲ ̲a̲ ̲s̲u̲b̲t̲e̲r̲m̲ ̲o̲f̲ ̲A̲ ̲a̲t̲ ̲a̲ ̲p̲o̲s̲i̲t̲i̲o̲n̲ ̲o̲f̲ ̲s̲t̲a̲t̲e̲ ̲S̲,̲ ̲w̲h̲e̲r̲e̲ ̲n̲o̲ ̲v̲a̲r̲i̲a̲b̲l̲e̲ ̲o̲f̲ ̲i̲t̲ ̲i̲s̲ ̲p̲e̲n̲d̲i̲n̲g̲.̲ ̲T̲h̲e̲ ̲p̲a̲t̲h̲ ̲t̲o̲ ̲i̲t̲ ̲f̲r̲o̲m̲ ̲t̲h̲e̲ ̲r̲o̲o̲t̲ ̲o̲f̲ ̲A̲'̲ ̲h̲a̲s̲ ̲a̲ ̲m̲o̲d̲e̲ ̲i̲n̲v̲e̲r̲s̲i̲o̲n̲,̲ ̲s̲o̲ ̲b̲y̲ ̲c̲o̲n̲d̲i̲t̲i̲o̲n̲ ̲4̲ ̲e̲v̲e̲r̲y̲ ̲f̲u̲n̲c̲t̲o̲r̲ ̲a̲n̲d̲ ̲c̲o̲n̲s̲t̲a̲n̲t̲ ̲o̲f̲ ̲i̲t̲ ̲i̲s̲ ̲a̲t̲ ̲a̲ ̲c̲o̲n̲s̲u̲m̲e̲d̲ ̲p̲o̲s̲i̲t̲i̲o̲n̲.̲  
I̲n̲ ̲b̲o̲t̲h̲ ̲c̲a̲s̲e̲s̲ ̲Z̲σ̲̲̂ ̲f̲i̲t̲s̲ ̲Δ̲(̲Z̲)̲?̲,̲ ̲a̲n̲d̲ ̲t̲h̲e̲ ̲t̲y̲p̲e̲ ̲t̲h̲e̲r̲e̲ ̲o̲f̲ ̲e̲a̲c̲h̲ ̲v̲a̲r̲i̲a̲b̲l̲e̲ ̲V̲ ̲o̲f̲ ̲i̲t̲ ̲i̲s̲ ̲Δ̲(̲V̲)̲.̲ ̲B̲y̲ ̲(̲i̲)̲ ̲t̲h̲i̲s̲ ̲t̲y̲p̲e̲ ̲i̲s̲ ̲b̲e̲t̲w̲e̲e̲n̲.̲ ̲S̲o̲ ̲(̲i̲i̲i̲)̲ ̲a̲n̲d̲ ̲(̲i̲v̲)̲ ̲h̲o̲l̲d̲.̲  
*O̲u̲t̲c̲o̲m̲e̲.̲* ̲G̲₀̲σ̲ᵢ̲⋆̲ ̲i̲s̲ ̲t̲h̲e̲ ̲r̲e̲s̲u̲l̲t̲ ̲o̲f̲ ̲f̲i̲n̲i̲t̲e̲l̲y̲ ̲m̲a̲n̲y̲ ̲s̲t̲e̲p̲s̲ ̲f̲r̲o̲m̲ ̲G̲₀̲,̲ ̲e̲a̲c̲h̲ ̲o̲f̲ ̲w̲h̲i̲c̲h̲ ̲r̲e̲p̲l̲a̲c̲e̲s̲ ̲o̲n̲e̲ ̲o̲c̲c̲u̲r̲r̲e̲n̲c̲e̲ ̲o̲f̲ ̲X̲ ̲o̲r̲ ̲o̲f̲ ̲X̲?̲ ̲b̲y̲ ̲T̲,̲ ̲f̲o̲r̲ ̲s̲o̲m̲e̲ ̲{̲X̲?̲:̲=̲T̲}̲∈̲σ̲ᵢ̲.̲ ̲W̲e̲ ̲s̲h̲o̲w̲ ̲t̲h̲a̲t̲ ̲a̲f̲t̲e̲r̲ ̲e̲a̲c̲h̲ ̲s̲t̲e̲p̲ ̲e̲v̲e̲r̲y̲ ̲p̲a̲t̲h̲ ̲c̲o̲n̲f̲o̲r̲m̲s̲ ̲t̲o̲ ̲D̲,̲ ̲a̲n̲d̲ ̲t̲h̲a̲t̲ ̲f̲o̲r̲ ̲e̲a̲c̲h̲ ̲o̲c̲c̲u̲r̲r̲e̲n̲c̲e̲ ̲o̲f̲ ̲a̲ ̲v̲a̲r̲i̲a̲b̲l̲e̲ ̲t̲h̲a̲t̲ ̲σ̲ᵢ̲ ̲a̲s̲s̲i̲g̲n̲s̲,̲ ̲i̲t̲s̲ ̲t̲y̲p̲e̲ ̲S̲ ̲i̲s̲ ̲b̲e̲t̲w̲e̲e̲n̲,̲ ̲o̲r̲ ̲t̲h̲e̲ ̲v̲a̲r̲i̲a̲b̲l̲e̲ ̲i̲s̲ ̲a̲ ̲r̲e̲a̲d̲e̲r̲ ̲X̲?̲ ̲w̲i̲t̲h̲ ̲a̲n̲ ̲u̲n̲c̲o̲m̲m̲u̲n̲i̲c̲a̲t̲e̲d̲ ̲a̲s̲s̲i̲g̲n̲m̲e̲n̲t̲ ̲a̲n̲d̲ ̲S̲<̲:̲Δ̲(̲X̲)̲?̲.̲ ̲A̲t̲ ̲f̲i̲r̲s̲t̲ ̲t̲h̲i̲s̲ ̲h̲o̲l̲d̲s̲ ̲b̲y̲ ̲(̲i̲v̲)̲.̲ ̲L̲e̲t̲ ̲a̲ ̲s̲t̲e̲p̲ ̲r̲e̲p̲l̲a̲c̲e̲ ̲a̲n̲ ̲o̲c̲c̲u̲r̲r̲e̲n̲c̲e̲ ̲o̲f̲ ̲X̲ ̲o̲r̲ ̲X̲?̲,̲ ̲o̲f̲ ̲t̲y̲p̲e̲ ̲S̲.̲ ̲L̲e̲t̲ ̲M̲ ̲b̲e̲ ̲S̲ ̲f̲o̲r̲ ̲X̲?̲ ̲a̲n̲d̲ ̲S̲?̲ ̲f̲o̲r̲ ̲X̲,̲ ̲s̲o̲ ̲T̲ ̲c̲o̲m̲e̲s̲ ̲t̲o̲ ̲a̲ ̲p̲o̲s̲i̲t̲i̲o̲n̲ ̲o̲f̲ ̲s̲t̲a̲t̲e̲ ̲M̲ ̲o̲r̲ ̲M̲?̲,̲ ̲a̲n̲d̲ ̲M̲<̲:̲Δ̲(̲X̲)̲?̲.̲ ̲T̲ ̲f̲i̲t̲s̲ ̲Δ̲(̲X̲)̲?̲,̲ ̲s̲o̲ ̲b̲y̲ ̲T̲r̲a̲n̲s̲f̲e̲r̲ ̲T̲ ̲f̲i̲t̲s̲ ̲M̲.̲ ̲S̲o̲ ̲e̲v̲e̲r̲y̲ ̲p̲a̲t̲h̲ ̲o̲f̲ ̲T̲ ̲c̲o̲n̲f̲o̲r̲m̲s̲ ̲a̲t̲ ̲M̲,̲ ̲a̲n̲d̲ ̲a̲t̲ ̲M̲?̲,̲ ̲w̲h̲e̲r̲e̲ ̲t̲h̲e̲ ̲m̲o̲d̲e̲s̲ ̲a̲r̲e̲ ̲c̲o̲m̲p̲l̲e̲m̲e̲n̲t̲e̲d̲,̲ ̲a̲n̲d̲ ̲e̲a̲c̲h̲ ̲v̲a̲r̲i̲a̲b̲l̲e̲ ̲o̲f̲ ̲T̲ ̲h̲a̲s̲ ̲o̲n̲e̲ ̲t̲y̲p̲e̲ ̲a̲t̲ ̲t̲h̲e̲ ̲t̲w̲o̲.̲  
-̲ ̲I̲f̲ ̲t̲h̲e̲ ̲a̲s̲s̲i̲g̲n̲m̲e̲n̲t̲ ̲h̲a̲s̲ ̲b̲e̲e̲n̲ ̲c̲o̲m̲m̲u̲n̲i̲c̲a̲t̲e̲d̲,̲ ̲t̲h̲e̲n̲ ̲Δ̲(̲X̲?̲)̲<̲:̲M̲,̲ ̲a̲n̲d̲ ̲T̲ ̲f̲i̲t̲s̲ ̲Δ̲(̲X̲?̲)̲ ̲t̲o̲o̲.̲ ̲B̲y̲ ̲T̲r̲a̲n̲s̲f̲e̲r̲ ̲f̲r̲o̲m̲ ̲Δ̲(̲X̲)̲?̲ ̲t̲o̲ ̲M̲,̲ ̲a̲n̲d̲ ̲f̲r̲o̲m̲ ̲M̲ ̲t̲o̲ ̲Δ̲(̲X̲?̲)̲,̲ ̲t̲h̲e̲ ̲t̲y̲p̲e̲ ̲o̲f̲ ̲e̲a̲c̲h̲ ̲o̲c̲c̲u̲r̲r̲e̲n̲c̲e̲ ̲o̲f̲ ̲a̲ ̲v̲a̲r̲i̲a̲b̲l̲e̲ ̲o̲f̲ ̲T̲ ̲a̲t̲ ̲M̲ ̲i̲s̲ ̲b̲e̲t̲w̲e̲e̲n̲ ̲i̲t̲s̲ ̲t̲y̲p̲e̲s̲ ̲a̲t̲ ̲Δ̲(̲X̲?̲)̲ ̲a̲n̲d̲ ̲Δ̲(̲X̲)̲?̲.̲ ̲B̲o̲t̲h̲ ̲a̲r̲e̲ ̲b̲e̲t̲w̲e̲e̲n̲ ̲b̲y̲ ̲(̲i̲v̲)̲,̲ ̲a̲n̲d̲ ̲s̲o̲ ̲i̲t̲ ̲i̲s̲.̲  
-̲ ̲I̲f̲ ̲i̲t̲ ̲i̲s̲ ̲u̲n̲c̲o̲m̲m̲u̲n̲i̲c̲a̲t̲e̲d̲,̲ ̲l̲e̲t̲ ̲V̲ ̲b̲e̲ ̲a̲ ̲v̲a̲r̲i̲a̲b̲l̲e̲ ̲o̲f̲ ̲T̲.̲ ̲B̲y̲ ̲(̲i̲i̲i̲)̲ ̲a̲n̲d̲ ̲T̲r̲a̲n̲s̲f̲e̲r̲,̲ ̲i̲t̲s̲ ̲t̲y̲p̲e̲ ̲a̲t̲ ̲M̲ ̲i̲s̲ ̲a̲ ̲s̲u̲b̲t̲y̲p̲e̲ ̲o̲f̲ ̲Δ̲(̲V̲)̲.̲ ̲N̲o̲ ̲w̲r̲i̲t̲e̲r̲ ̲t̲h̲a̲t̲ ̲σ̲ᵢ̲ ̲a̲s̲s̲i̲g̲n̲s̲ ̲o̲c̲c̲u̲r̲s̲ ̲i̲n̲ ̲T̲,̲ ̲a̲n̲d̲ ̲n̲o̲ ̲r̲e̲a̲d̲e̲r̲ ̲w̲h̲o̲s̲e̲ ̲a̲s̲s̲i̲g̲n̲m̲e̲n̲t̲ ̲h̲a̲s̲ ̲b̲e̲e̲n̲ ̲c̲o̲m̲m̲u̲n̲i̲c̲a̲t̲e̲d̲.̲ ̲S̲o̲ ̲i̲f̲ ̲σ̲ᵢ̲ ̲a̲s̲s̲i̲g̲n̲s̲ ̲V̲,̲ ̲t̲h̲e̲n̲ ̲V̲ ̲i̲s̲ ̲a̲ ̲r̲e̲a̲d̲e̲r̲ ̲Z̲?̲ ̲w̲i̲t̲h̲ ̲a̲n̲ ̲u̲n̲c̲o̲m̲m̲u̲n̲i̲c̲a̲t̲e̲d̲ ̲a̲s̲s̲i̲g̲n̲m̲e̲n̲t̲,̲ ̲a̲n̲d̲ ̲Δ̲(̲Z̲?̲)̲<̲:̲Δ̲(̲Z̲)̲?̲ ̲b̲y̲ ̲(̲i̲)̲.̲  
S̲o̲ ̲e̲v̲e̲r̲y̲ ̲p̲a̲t̲h̲ ̲o̲f̲ ̲t̲h̲e̲ ̲m̲o̲d̲e̲d̲-̲a̲t̲o̲m̲s̲ ̲o̲u̲t̲c̲o̲m̲e̲ ̲o̲f̲ ̲ρ̲ ̲c̲o̲n̲f̲o̲r̲m̲s̲ ̲t̲o̲ ̲D̲,̲ ̲i̲n̲ ̲p̲a̲r̲t̲i̲c̲u̲l̲a̲r̲ ̲e̲v̲e̲r̲y̲ ̲o̲u̲t̲p̲u̲t̲ ̲p̲a̲t̲h̲.̲  
