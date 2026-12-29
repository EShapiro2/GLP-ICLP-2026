# GLP, IGLP and TGLP | Audit of the 117 marked changes

**29 December 2026 · Recommendation to Udi Shapiro**

**Return the package for revision.** The original defects warrant changes. I would retain the common unguarded core, subject to a decision about scheduling, the stronger freshness rule, the pending-assignment invariant, the dGLP propagation repair, the explicit runtime endpoints and the proposed direction for subtyping. I would withhold approval of the guard proof, maGLP Input, the madGLP simulation and grassroots proof, and the full subtyping proof.

The most important choice is whether cGLP should admit an extra answer even on a finite, acyclic computation. That choice is independent of permitting cycles. Two direct errors in the new rules are failure to instantiate repeated ground writers and duplication of both ends of a fresh pair in Input.

I reviewed the supplied *GLP IGLP TGLP marked items.md*, including items 110–117, against the cited papers. Item numbers below are the numbers in that document. The register at the end covers every item exactly once. I would keep 24 items within the stated scope, revise 57, hold 26 for correction or proof, and decide the semantics underlying 10. These counts group dependent edits, so 26 holds do not mean 26 independent defects. The Lean findings use a separate numbering.

## 1. A decision about the language, even without cycles

**Items 2, 28 and 90.** In [GLP § Operational Semantics](https://github.com/EShapiro2/GLP-ICLP-2026/blob/6596c6ba16c551551882557726d772577671f789/sections/glp.tex#L93-L106) and [IGLP](https://github.com/EShapiro2/CGLP/blob/e48554cd0808b8c4cd7f5badd463122186ec8505/sections/concurrent-glp.tex#L127-L138) the old rule closes the reduction's assignments on the new body. The proposed rule applies only the clause-side reader assignments, once. A pending reader may consequently be visible when the next clause is chosen.

```prolog
p(a, W, U?) :- d(W?, U).
d(a, yes).
d(T, no) :- drop(T?).
drop(a).
```

Start with `p(Y, Y?, Z)`. The match gives `Y := a`, `W := Y?`, `Z := U?`. Every clause satisfies SRSW. The first clause of `d` must precede the second.

| Rule and schedule | Next call and selected clause | Final Z |
|---|---|---|
| Old body closure | `d(a,U)` selects the first clause | `yes` |
| Marked rule, Communicate first | `d(Y?,U)` becomes `d(a,U)` | `yes` |
| Marked rule, Reduce first | The first clause suspends on `Y?`. The second succeeds. Communicate then enables `drop(a)`. | `no` |

Both marked runs finish with no goals and are live. Here the old rule is evaluated with its intended fixed-point body application, setting aside the old defect in its definition of a readers substitution. I enumerated all schedules of this example. The difference comes from the body step alone.

**Recommendation.** If the intent is to let every goal-writer value travel asynchronously, accept the extra behaviour, print this example, and state that dGLP chooses the eager schedule. If the old set of answers is required, withhold this change and specify how same-step values are propagated before a new body is schedulable. Removing the occurs check does not decide this question. No equivalence with the old semantics follows from the Lean results.

### What the core needs

- **Freshness and identities.** A clause fresh only for `p` in `p, r(Z), t(Z?)` can replace `p` by `s(Z,Z?)`. Freshen against all of G and σ, including right sides, by *pair name*. Use one renaming throughout the step. Carry occurrence identifiers through every queue and set. Otherwise even two identical failed ground goals can collapse. Distinct identifiers also make `p :- p.` a genuine transition.
- **Assignments.** Use a finite partial map applied simultaneously once. Distinct domains suffice for functionality. The live goals and the right sides of pending assignments jointly satisfy SO. The entire history need not. For example, `X? := f(Y?)` and `Y? := a` give a one-step map that is not idempotent. Distinguish it explicitly from the [LP convention](https://github.com/EShapiro2/GLP-ICLP-2026/blob/6596c6ba16c551551882557726d772577671f789/sections/appendix-lp.tex#L12). For the reverse counterpart, `X? := f(X)` passes the new right-side test but `X := f(X)` violates writer SO. Exclude the paired writer X from its own right side or restrict the converse to reachable assignments. Continue to allow `X? := f(X?)`.
- **Acyclicity.** Permit cyclic Reduce steps if that is the intended no-occurs-check semantics. Define an edge from X to the base name of each variable in its assigned term, in either polarity. Define finite pair completion by a well-founded expansion on this graph, as in [Lean](https://github.com/EShapiro2/Lean-Grassroots/blob/a79676a3a908a6f5a08ef4088d1569aa9ad1541d/Grassroots/GLP/Deduction.lean#L454-L464). Specify whether trivial aliases are discarded first. The assignment `X? := X?` stabilises as a reader map yet has a self-edge. Operational success, an empty goal, can coexist with an undefined finite outcome. State what “successful” means here. Correctness as a run simulation is independent of an outcome function.
- **Proof scope.** Items 17–19 work for unguarded matching with a consistent fresh clause instance. Apply the final solution to every intermediate goal, count pending occurrences only, and distinguish persistent matching from persistent first choice. A new earlier clause may win. A guard such as `unknown` can cease to succeed when its argument becomes known. State a separate hypothesis before extending monotonicity to guards.

## 2. Two direct failures of single occurrence

### Ground-guarded writers still occur twice

**Items 6–8 and 20, also 38 and 58.** Counting defined guards with the body is necessary when a defined guard transfers a nonground value. The proposed proof then silently applies a ground instantiation to both polarities. The new transition applies η only to readers.

```prolog
p(X) :- ground(X?) | q(X,X).
q(a,a).
```

Item 7 admits the clause. Every ground instantiation gives `q(t,t)` with t ground. For `p(a)`, the head assigns `X := a`. The guard succeeds. The definition returns the original body, and η maps only `X?` to `a`. The computed body is **`q(X,X)`**, whereas the proof uses **`q(a,a)`**. If the state space already requires SO, the specified step has no legal target. This also conflicts with the [guard catalogue](https://github.com/EShapiro2/GLP-ICLP-2026/blob/6596c6ba16c551551882557726d772577671f789/sections/appendix-guards.tex#L11) and the [runtime regression examples](https://github.com/EShapiro2/GLP/blob/403072f669be4817738ab0a5565c591cfab7bff0/glp_runtime/test/compiler/srsw_head_writer_test.dart#L346-L390).

**Repair.** After guard success, instantiate both polarities of every ground-guarded variable throughout the residual clause and exported assignment terms, including occurrences inside terms. Apply the ordinary reader-only rule to the remaining linear part. Carry this through dGLP, madGLP and TGLP. Give each defined guard's unit clause fresh names disjoint from the entire configuration, the containing clause and all other guard instances. Explain matching for repeated ground-guarded head writers separately, since the [term-matching table](https://github.com/EShapiro2/GLP-ICLP-2026/blob/6596c6ba16c551551882557726d772577671f789/sections/appendix-term-matching.tex#L5-L18) assumes joint SO.

### Input duplicates a fresh pair

**Items 10, 12, 21, 46, 51 and 59.** Immediately after Start, take the person's input tail U and let

```text
T                         = [f(Z,Z?) | Y?]
term retained by person   = [f(Z?,Z) | Y]
new assignment            = U? := [f(Z,Z?) | Y?]
```

Z and Y are fresh. T is SO because Z and Z? are distinct variables. Each now occurs twice across the person goal and pending right side. This refutes the proposed global invariant with one Input, even under properness. The next communication would duplicate them in the goals.

**Local repair.** Require that the variable occurrences of a person-supplied T have pairwise distinct, globally fresh *base names*, including the fresh tail. Alternatively specify which ends the person actually retains and retain only those. Ordinary SO alone is insufficient. For Cold-call take the new tail writer from the writer set, not the union of both polarities. Reserve `person/2` and `network/2` against user creation as well as user definition, or tag their occurrences. Update the [protocol state space](https://github.com/EShapiro2/GLP-ICLP-2026/blob/6596c6ba16c551551882557726d772577671f789/sections/grassroots.tex#L13-L15) to include them. In item 59 perform the explicit replacement of X in the stored person goal before applying μ. The displayed equations alone replace only X?.

The common initial state and unary Start are reasonable. Keep the history of assignments for outcomes, since Communicate removes assignments. For the pure program, the per-agent argument in 22 works once the runtime goals are distinguished. This establishes per-agent entailment from M. It drops the earlier [lifted-system simulation](https://github.com/EShapiro2/GLP-ICLP-2026/blob/6596c6ba16c551551882557726d772577671f789/sections/maglp.tex#L102-L106). Keep that stronger claim only with its own construction.

## 3. The dGLP repair is close

**Items 25–44.** The implementation map can depend on a finite safe prefix. Account explicitly for the choice of fresh clause instance even if a variable disappears from the final queue. For instance, reducing the sole goal `p(Y)` by `p(f(V,V?)).` leaves an empty triple for every choice of fresh V, while the abstract assignment records that name. Choose a canonical fresh representative or record the instance on the step. An equivalent presentation stores the assignment history as proof-only state. The [definition of correctness](https://github.com/EShapiro2/CGLP/blob/e48554cd0808b8c4cd7f5badd463122186ec8505/sections/ts-implementations.tex#L40-L47) asks for a correct image. Item 26 still says it depends on outcomes, and the preceding paragraph describes outcomes as total on complete runs. Correct both.

- Delete 30–35. The substitutions `X := f(Y)` and `Y := a` have disjoint domains but compose differently on X. The outcome lemma loses its proof. No replacement is needed for the proposed direct simulation.
- In 37 a head `p(value(S?)) :- emit(S).` can match an instance of `p(X?)` with `X? := value(V)` for a fresh writer V. No ground value suffices. Use the clash and blocking traversal for the actual suspension set, with guard blockers handled separately. The unchanged [merge example](https://github.com/EShapiro2/CGLP/blob/e48554cd0808b8c4cd7f5badd463122186ec8505/sections/dglp.tex#L19-L24) is wrong too. With `Ys? = []`, the third clause matches `merge(hello, [], Zs)`.
- In 38 take `p(Y,Y?)` against `p(a,W) :- q(W?).`. One reader pass leaves `q(Y?)`. Repetition gives `q(a)`. The key invariant is that no reader with an earlier assignment occurs in a stored goal at a dispatch boundary. Fresh names cannot reintroduce an old assigned reader, and values in a match come from the current goal or fresh clause. This explains why repeating just the new bindings suffices here. For the waiting argument show that a permanent clash stays a clash, and that a suspended goal cannot become reducible without a watched reader changing.
- Order the reactivation **set** before concatenating it to a queue. Fix initial order, allocation and IDs, or specify determinism up to renaming. History-dependent freshness needs an allocator, canonical names, or an explicit history semantics. In [bounded scheduling](https://github.com/EShapiro2/CGLP/blob/e48554cd0808b8c4cd7f5badd463122186ec8505/sections/dglp.tex#L119-L134), allowing one bypass already differs from FIFO. Count the initial dispatch toward b if b = 1 is to mean strict FIFO. Describe a schedule variant since bypassing a queued head is not a restriction of strict FIFO.

## 4. Why the madGLP implementation theorem must wait

The three original objections to π are valid. A remote alias may never be sent, a forwarding anchor can receive a value before the actual holder, and an outgoing cold call must remain visible somewhere. History and original-pair identity help with all three. The proposed mapping still fails the following tests.

### Safety of a projected step

1. **A message can disappear between two goals (53, 58, 68, 71–72, 77–78).** With empty outbox, reduce `send_to_net([msg(q,a)|R?])`. Its [actual clause](https://github.com/EShapiro2/CGLP/blob/e48554cd0808b8c4cd7f5badd463122186ec8505/sections/madglp-spec.tex#L156-L165) spawns `'_send'(...)` and `send_to_net(R?)`. Under item 58 the body is queued. Until the builtin runs, the message is in neither the remaining stream nor the outbox. Item 68 also leaves the builtin in the abstract resolvent. This is not the claimed stutter. Make the enqueue atomic in the rule, or project the pending builtin back into the stream and hide it. Do the same for `global_send`. Specify one serializer route, as item 53 and the example use different ones. Preserve issuance order among outstanding serials because M is a set and the abstract stream is ordered. Even after `send_to_net([])` ends, undelivered calls must remain. The empty list terminates the reconstructed list.
2. **Authorisation is visible (54–60, 68, 75–81).** When a third agent localises a forwarded reader, its request is held. The [held-link rule](https://github.com/EShapiro2/CGLP/blob/e48554cd0808b8c4cd7f5badd463122186ec8505/sections/madglp-spec.tex#L183-L204) appends `pending_link(G,S)` to the program's network input. It can select a program clause. maGLP adds a `msg(q,T)` for a cold call and has no such report step. Eventual approval does not erase this intermediate observation. Moreover a retained value may be applied by `'_authorise_link'`, after its Send. The abstract Communicate belongs at the **application** event. Either model reports and answers abstractly, or state and prove a result for a fragment with no such observable effects. Merely dropping the reports from π is unsound if the program branches on them.
3. **Remote Input of a reader (68–74).** At p the person has X from a question, and a program goal at q holds X?. Input assigns `X := Y?` with fresh Y. Item 68 immediately replaces X? by Y? at q and removes the assignment. Items 73–74 instead leave it in p's store because q differs from p. Require the same repeated alias communications after every event that exposes a reader. Keep a record of the resulting abstract occurrence. If Y is later assigned `a`, the physical delivery into the local representative of X? must discharge the *abstract* assignment for Y?, not reapply the eliminated alias.
4. **Transactions need complete effects (55–60, 75–78).** [Localize](https://github.com/EShapiro2/CGLP/blob/e48554cd0808b8c4cd7f5badd463122186ec8505/sections/madglp.tex#L39-L45) may add a watcher, a record or a request. Specify their insertion and ordering with the displayed queue update. In particular the equations must preserve the newly spawned watchers. Include held inbound data, reports, requester records and the relevant counters in the state or derive them explicitly. A serializer or writer-name value has no reader-name acknowledgement. A past-holder drop, an early arrival, an authorised release, a duplicate and a real installation have different effects. Before Start, let π return the common unstarted state without consulting a missing serializer. Specify the single combined local update when p = q. A self-send has one participant. Identify equal payloads by occurrence or serial where delivery of each is intended.

**Suggested form of proof.** Define the abstract state inductively on the prefix, starting with the identical unstarted state. Maintain the original pair and the unique visible end of each live occurrence, the ordered outstanding cold calls and the pending assignments at their abstract producers. For each concrete event, specify a finite sequence of abstract steps, then close exposed reader aliases. Discharge a pending assignment only when its abstract occurrence is replaced. Prove that the resulting state has the advertised relation to the concrete queues, local variable pairs and in-flight messages. This supplies the missing invariant for relays. It still requires a model of visible control traffic.

### Liveness is a separate obligation

**Items 56, 58, 79–81, 112.** Reduce classes are keyed by agent, goal identity and clause. No clause is selected on Suspend or Fail. This matters immediately after Start. Take

```prolog
agent(P,N) :- work(P?,N?).
work(P,N) :- work(P?,N?).
```

With the listed queue order, dispatching `agent` puts `work` behind `person` and `send_to_net`. The head `person` can only Fail. If clause-free dispatch has no class, a finite single-agent run can stop here. There is no Start or Send left and Input is voluntary. The maGLP image still has an enabled `work` reduction. If a special Fail tag was intended, write it down. A simpler repair is one dispatch class per agent and head-goal ID, encompassing success, suspension and failure. This also avoids requiring clause stability at the queue head. Give each kernel action a progress rule.

Show that a **continuously enabled abstract delivery** eventually has a concrete producer, route and stable recipient. Account for a request overtaking a value, a value overtaking the name, a holder returning after forwarding, and any required release. Weak fairness for a continuously enabled Send alone says nothing about a message still held or lacking an entry. Specify the failure-free interval of the theorem. Graceful resume preserves state, whereas a crash that forgets state has no corresponding maGLP reset in these rules. Use the same scope in the abstract, theorem, corollary and short version. The unchanged [correctness paragraph](https://github.com/EShapiro2/CGLP/blob/e48554cd0808b8c4cd7f5badd463122186ec8505/sections/madglp-correctness.tex#L2-L11) claims a correct image for *each* run and an outcome even when none exists.

## 5. Two different grassroots obligations

**Items 16 and 23.** The revised hypothesis is sufficient for abstract interactivity. Choose p and q in the two groups, extend by the allowed steps and then take the Cold-call. Keep Starts optional when already taken. Restrict the premise to finite safe prefixes and ensure the local fresh-name discipline is implementable without inspecting another group's state. No global freshness test should introduce a remote participant.

**Item 24.** The [printed social graph](https://github.com/EShapiro2/GLP-ICLP-2026/blob/6596c6ba16c551551882557726d772577671f789/sections/social-graph.tex#L24-L32) tests that Target is ground. The proposed Input rule permits `msg(person,p,connect(ch([],[])))`. The target is a ground compound, hence cannot be an agent constant. On the printed dispatch rule this puts a message to a non-agent at the front of the network stream. Item 10 only selects a message in a prefix whose **every** destination is an agent. No later call to q can pass that element. If a helper drops invalid requests, specify it and prove the property at that boundary. Otherwise validate destinations or constrain the admissible input protocol explicitly, then prove progress through every earlier input. Also check the actual [agent dispatcher](https://github.com/EShapiro2/GLP/blob/403072f669be4817738ab0a5565c591cfab7bff0/programs/social/graph/core/agent.glp#L92-L106) and [connect handler](https://github.com/EShapiro2/GLP/blob/403072f669be4817738ab0a5565c591cfab7bff0/programs/social/graph/core/agent.glp#L156-L163). They distinguish stranger, known and friend. They do not implement the single unconditional `intro` branch displayed here. Do not assume that friendship and direct interaction are equivalent. Establish the relationship for mediated introductions as well.

**Items 82–83.** An existential maGLP continuation need not be available under FIFO and eager delivery. Section 1 demonstrates the scheduling obstruction. A forward implementation proof gives the other direction. Moreover an abstract interaction in the projected history can join different agents from those of a concrete relay. Prove local progress toward a cold call for the deterministic program from every relevant concrete prefix, or require a schedule-robust hypothesis and show it holds for the example. Also correct the claim that Reduce leaves M unchanged. The very operation that enqueues a send can change it. Include all agent-bearing state fields in containment, and account for a receiver that drops a message without changing state.

## 6. TGLP needs a restriction and a stronger proof

**I favour condition 4 over invariant input types.** It addresses the observed fault while retaining contravariance. Exact typing alone does not require this restriction for the stated core soundness argument. Applying it uniformly would impose an additional language discipline. The [proposed checker branch](https://github.com/EShapiro2/GLP/blob/b2f0573e44a738e42d2611474ea45bbc54dcea33/glp_runtime/lib/analysis/type_checker/well_typed_clause.dart#L2329-L2363) walks nonvariable nodes and skips variable leaves. The diff includes four affected program files, one converted to an expected rejection. I did not independently reproduce the 4/800 count.

### A counterexample independent of the head-pair ambiguity

**Items 97–100.** Use these types and declarations for the counterexample to the old system.

```prolog
Zero ::= zero.
Nat  ::= zero ; five.
R    ::= r(Nat?).
Q    ::= r(Zero?).

procedure p(R).
p(r(five)).
procedure c(Q?, Q).
c(X, X?).
procedure main(Q).
main(Y?) :- p(X), c(X?, Y).
```

Here R <: Q by contravariance. The only strict comparison is between goals in the body of `main`. The copy clause has exact duals even within its head, avoiding the conflict in item 100 between [Well-Typed Moded Term](https://github.com/EShapiro2/Moded-Types/blob/95fb7ab956882c5782c729038df43438d6f20aa8/sections/well-typing.tex#L75-L77) and [Well-Typed Clause with Subtyping](https://github.com/EShapiro2/Moded-Types/blob/95fb7ab956882c5782c729038df43438d6f20aa8/sections/well-typing.tex#L246-L253). All three finite schedules in the check give `main(r(five))`. The path to `five` in the head of p has modes ↓ ↑ ↓. A body also needs the restriction. For example, take `id(R?,R)` with `id(A,A?).` and `main(Q)` with `main(Y?) :- id(r(five),Y).` The body path has modes ↑ ↓ ↑. The head–body comparison permits the R output to flow to Q.

**Suggested wording for 97.** “For the moded head, with root ↓, and every moded body atom, with root ↑, the path from the root to each occurrence of a functor or constant contains at most one change of mode. This includes internal functor nodes. The final edge to a variable is unrestricted by this condition.” Apply the body rule to the initial goal explicitly. [Moded Paths](https://github.com/EShapiro2/Moded-Types/blob/95fb7ab956882c5782c729038df43438d6f20aa8/sections/well-typing.tex#L19-L25) currently describes paths ending at primitive terms.

### What item 104 still has to prove

1. **Fix the inherited prefix definition.** [Simple Prefix](https://github.com/EShapiro2/Moded-Types/blob/95fb7ab956882c5782c729038df43438d6f20aa8/sections/well-typing.tex#L209-L234) lists only the produced wildcard and a mode inversion as endpoints. Read exhaustively, this gives a type consisting of the single constant `five` no completed simple prefix, so its inclusion in `Zero` passes vacuously. A clause `main(X?) :- make(X).` with `make(Five)`, `make(five).` and `main(Zero)` would then violate soundness without any second inversion. Include constants, primitive and opaque endpoints and every finite produced constructor prefix, including on recursive paths. Compare an inversion at the boundary before recurring with reversed variance. The intended interpretation is evident from the examples but must be in the definition.
2. **Separate paths from pair compatibility.** The existing term judgement requires exact duality, even if clause condition 3 is relaxed. Consider `main :- pipe(X,Y?), id(X?,Y).` with `pipe(Zero,Nat?)` and `id(Zero?,Zero)`, `id(A,A?).` The body–body inequalities hold. Reducing id and communicating gives `pipe(X,X?)`. The occurrences now have types Zero and Nat?, compatible by subtyping but not exact duals. A legal definition for pipe is `pipe(A?,B) :- make(A), eat(B?).` with `make(Zero)` producing zero and `eat(Nat?)` accepting zero and five. Item 104 changes claim (3) while retaining (2). Use the relaxed judgement within each term and across the entire resolvent, or make (2) about paths and put all pair constraints in (3).
3. **The transfer assertion is too broad.** It assumes conformance and produced constructors. Take the ordinary writer term X at Zero, its reader at Zero?, and widen the writer position to Nat. There are no constructors to violate the premise. The moved writer now has type Nat, and Nat is not a subtype of Zero. The proof's claim that every such writer lies at an inversion does not follow. Require a *pending* term at a produced root, with readers in produced positions and writers only at the first reversed boundary. Give the dual case for an input subterm. This objection concerns the stated lemma. It does not show that the intended soundness theorem is false.
4. **Complete the induction.** A reader in a raw goal can already have a binding in σ. It has disappeared from the completed resolvent on which (3a–b) are stated. The proof uses inequalities for raw occurrences as well. Maintain typed raw goals, pending right sides and the original observations together, or first prove that matching a chosen clause on the completed goal gives the same completed result. In the latter route prove matching, not first-clause priority. Show in dependency order that each expansion meets every surviving observation, including occurrences under a reversed slot. Handle readers and writers separately. The exact-type induction in 102 is a useful starting point.

A useful test is `p(R)` with `p(r(X)) :- read(X?).`, `read(Nat?)` accepting both constants, `test(R?)` with `test(B) :- q(B?).` and `q(Q?)` with `q(r(zero)).` From `p(Y), test(Y?)`, one obtains `Y? := r(X)` and `X? := zero`. Reader-only expansion of the first right side leaves `r(X)`. Full pair completion gives `r(zero)`. These are genuinely different proof obligations.

## 7. Scope of the evidence

I compared the [GLP source](https://github.com/EShapiro2/GLP-ICLP-2026/blob/6596c6ba16c551551882557726d772577671f789/sections/glp.tex), [IGLP source](https://github.com/EShapiro2/CGLP/blob/e48554cd0808b8c4cd7f5badd463122186ec8505/sections/concurrent-glp.tex) and [TGLP source](https://github.com/EShapiro2/Moded-Types/blob/95fb7ab956882c5782c729038df43438d6f20aa8/sections/well-typing.tex) at 6596c6b, e48554c and 95fb7ab respectively with the [three pending diffs](https://github.com/EShapiro2/GLP-ICLP-2026/tree/a55a511deecb970f8f65d269a4401d16a93acb3a/docs/pending-2026-12-29/lean-findings). All diff context and deletion lines matched the base files. The main and section TeX files were unchanged at the repository tips inspected, a55a511, a61b594 and 95fb7ab. Links in the discussion point to the source **before** the pending edits. I also checked the [findings](https://github.com/EShapiro2/Lean-Grassroots/blob/a79676a3a908a6f5a08ef4088d1569aa9ad1541d/docs/findings-GLP-IGLP-TGLP-2026-12-29.md) and [follow-up corrections](https://github.com/EShapiro2/Lean-Grassroots/blob/a79676a3a908a6f5a08ef4088d1569aa9ad1541d/docs/repairs-GLP-IGLP-TGLP-2026-12-29.md) at a79676a.

| Result | What the Lean source supports |
|---|---|
| cGLP | The [rule](https://github.com/EShapiro2/Lean-Grassroots/blob/a79676a3a908a6f5a08ef4088d1569aa9ad1541d/Grassroots/GLP/Semantics.lean#L49-L80), [SO invariant](https://github.com/EShapiro2/Lean-Grassroots/blob/a79676a3a908a6f5a08ef4088d1569aa9ad1541d/Grassroots/GLP/Semantics.lean#L175-L185), [matching](https://github.com/EShapiro2/Lean-Grassroots/blob/a79676a3a908a6f5a08ef4088d1569aa9ad1541d/Grassroots/GLP/Deduction.lean#L157-L170) and [deduction](https://github.com/EShapiro2/Lean-Grassroots/blob/a79676a3a908a6f5a08ef4088d1569aa9ad1541d/Grassroots/GLP/Deduction.lean#L434-L458) concern the linear core. The guarded extension needs its own proof. |
| dGLP | [DConf and DStep](https://github.com/EShapiro2/Lean-Grassroots/blob/a79676a3a908a6f5a08ef4088d1569aa9ad1541d/Grassroots/GLP/DGLP.lean#L408-L436) store σ and use rounds of the accumulated assignment map. [dglp_image](https://github.com/EShapiro2/Lean-Grassroots/blob/a79676a3a908a6f5a08ef4088d1569aa9ad1541d/Grassroots/GLP/DGLP.lean#L502-L509) establishes reachability up to permutation. The step argument is relevant, but the marked presentation needs the correspondence with a history map, newly generated bindings and FIFO progress. |
| maGLP | [MStep](https://github.com/EShapiro2/Lean-Grassroots/blob/a79676a3a908a6f5a08ef4088d1569aa9ad1541d/Grassroots/GLP/MaGLP.lean#L29-L59) represents the person and network by reductions using environment clauses. [maglp_so_preservation and maglp_deduction](https://github.com/EShapiro2/Lean-Grassroots/blob/a79676a3a908a6f5a08ef4088d1569aa9ad1541d/Grassroots/GLP/MaGLP.lean#L176-L201) assume SO of these clauses and derive the latter result over M ++ E with the combined residual goals. There is no automatic identification with items 10 and 46 or the per-agent M-only conclusion in 15. |
| TGLP | [HasT](https://github.com/EShapiro2/Lean-Grassroots/blob/a79676a3a908a6f5a08ef4088d1569aa9ad1541d/Grassroots/GLP/Typing.lean#L43-L78) uses a common type environment. [value_soundness](https://github.com/EShapiro2/Lean-Grassroots/blob/a79676a3a908a6f5a08ef4088d1569aa9ad1541d/Grassroots/GLP/Typing.lean#L443-L460) uses reader iteration. [soundness](https://github.com/EShapiro2/Lean-Grassroots/blob/a79676a3a908a6f5a08ef4088d1569aa9ad1541d/Grassroots/GLP/Typing.lean#L520-L529) covers both polarities with equality of related types. The full subtyping conclusion in 104 goes further. |
| madGLP | The projection, message protocol and grassroots theorems require independent arguments. The cited Lean GLP files do not establish them. |

I ran the accompanying independent finite checks in Python. They enumerate the small unguarded programs and evaluate selected equations. They do not execute Dart or certify any general theorem. I inspected Lean source without rebuilding Lean, and did not rerun the paper builds or the 800-program survey. The [incarnation proposal](https://github.com/EShapiro2/CGLP/blob/a61b594058fe948caf8ef3643cae06cd98fdbd2d/docs/pending-2026-12-29/iglp-incarnation/question.md) is separate. I checked the overlap with Start, without auditing that proposal or the older arXiv GLP source. Finding 13 is an optional reformulation. Finding 24 remains outside these 117 changes. No repository files were edited.

## 8. Disposition of all 117 items

**Keep** means the proposed change is justified for the indicated scope. **Decide** calls for an explicit semantic choice. **Revise** means retain the aim but change the text or rule. **Hold** identifies a false step or a claim that still needs proof. Grouped entries share a disposition.

| Marked items | Verdict | Reason or action |
|---|---|---|
| 1, 27, 89 | Revise | Keep distinct domains and SO of each right side. Define the operational assignment map and repair the reverse counterpart. |
| 2, 28, 90 | Decide | Require freshness against the whole configuration and keep occurrence identifiers. The one-pass body rule changes answers. TGLP can explicitly take the projection that forgets identity and fairness. |
| 3, 4, 29, 40, 91, 92, 103 | Decide | Allow cyclic steps if intended. Make outcomes partial and distinguish success from existence of a finite answer. In 3, a concrete step may represent zero or several abstract steps. |
| 5, 19, 94 | Keep | For the unguarded core, distinguish matching from first-clause selection. State the identity of the surviving goal and quantify over each later configuration. |
| 6, 7 | Revise | Count defined guards in the linearity check. Preserve the existing ground repetition exception explicitly, including in the remark. |
| 8, 20 | Hold | The returned body and the proof disagree on repeated ground-guarded writers. Guard-local names also need joint freshness. |
| 9, 45 | Keep | Start is a clean way to preserve the common initial state. Describe the runtime as writing the paired writers after Start. |
| 10, 46 | Revise | Keep explicit endpoints, reordered delivery, remote replies and self-calls. Fix Input, the sort of the fresh network tail, reserved predicates and freshness. |
| 11, 47, 48, 49 | Revise | Keep the explanation and degrees. The second person argument retains a stream with an open tail. Specify who may fill writers nested in earlier input. |
| 12, 21, 51 | Hold | The global invariant is the right one. The submitted Input transition falsifies it. |
| 13, 50 | Keep | Use the history of additions for finite proper runs. Use the program goals just after Start, with the explicit unstarted case. |
| 14, 15, 22 | Revise | The per-agent deduction argument works for the pure core with reserved runtime goals and repaired Input. It replaces a stronger simulation claim. State that change. |
| 16, 23 | Revise | The noninteraction premise suffices for the conditional maGLP theorem. Quantify over finite safe prefixes and allow zero or more steps of the indicated kinds. |
| 17, 18 | Keep | The final solution proof and the pending-occurrence induction work for the unguarded core under the clarified conventions. |
| 24 | Hold | An open stream alone does not establish the extension property. The stated Input domain admits malformed destinations. |
| 25 | Keep | A prefix mapping works. Use finite safe prefixes and finite matching segments, including an empty segment on equality. Include the initial state in an all-stutter image. |
| 26 | Revise | Correct Implementation asks for a correct image. It mentions no outcome function. |
| 30–35 | Keep | Delete both unused arguments and associated claims. The second proof fails. This does not settle a suitably qualified version of its statement. |
| 36, 37 | Revise | Use fresh pair identities. Allow nonground reader values. Give the clash and blocking traversal priority and avoid capture by hypothetical substitutions. |
| 38, 39 | Revise | Keep repeated application and the history map. Specify IDs, fresh allocation and the order of reactivation. Preserve the selected clause instance. |
| 41–44 | Revise | The unguarded simulation is sound in outline. Supply the normality and waiting arguments and state the bounded scheduling variant precisely. |
| 52, 53 | Revise | Keep the serializer tail reader and duplicate filter. Reconcile the two sending paths, self-delivery and the restricted acknowledgement rule. |
| 54–57 | Revise | Keep the corrected tuple and serializer entry. Represent held state, define pre-Start values and assign classes to every local dispatch. |
| 58–60 | Hold | Keep propagation into sleeping and failed goals. Complete the state updates, including Input, localisation, kernel effects, delayed delivery and self-send. |
| 61–63 | Revise | Limit delivery to persistent eligible messages. Treat crash recovery separately and reconcile the two incarnation proposals. |
| 64–67 | Revise | Replace the old reconstruction. Keep original pair identity through forwarding, while distinguishing internal routing endpoints from visible occurrences. |
| 68–72 | Hold | The projection loses intermediate sends, lacks an ordering rule and omits program-visible reports. Define a history invariant before proving stuttering. |
| 73, 74 | Hold | An Input whose value is a reader requires immediate abstract communication even to a remote holder. |
| 75–78 | Hold | Cover aliases, control traffic, buffered and held values, real delivery time and the position of a cold call in transit. |
| 79–81 | Hold | The safety and progress arguments are incomplete. Use the same qualifications in both versions. |
| 82, 83 | Hold | The maGLP extension need not follow the deterministic schedule. Supply a separate realisability argument for madGLP. |
| 84–86 | Revise | The tail polarities are corrected. Show historical events separately from pending state and explain the shared-pair starting point. |
| 87, 96–99 | Revise | Adopt the intended condition 4 for subtyping, with an explicit path-prefix definition. Applying it to exact typing as well is a language choice. |
| 88 | Keep | Only the first merge clause swaps. Make the identical correction in IGLP. |
| 93, 95, 106–109 | Keep | Reuse GLP proofs once the common core, hypotheses, and forgotten structure are explicit. |
| 100 | Revise | The defect is real. Use a same-type copy to avoid depending on an ambiguous within-head relaxation. |
| 101, 102 | Revise | The exact-type proof has the right invariant. Ground the induction in pair freshness, acyclic expansion and the stated fragment. |
| 104 | Hold | The general transfer step is false as stated. Reconcile the subtyping definitions and prove full pair completion. |
| 105 | Keep | The added observation preserves condition 4 under the stated mode-preserving opaque instantiation. Its use for soundness still depends on 104. |
| 110, 111 | Revise | Remove dependence on commutativity. Limit the implementation and grassroots claims to what is proved. |
| 112, 113 | Revise | A failed person goal still receives input. Cover the period before it fails, the Fail class and unary sends. |
| 114–117 | Revise | Keep history-based simulation. Fix the outbox exception, qualified correctness, determinism and partial-outcome language. One delivery may trigger several abstract communications. |
