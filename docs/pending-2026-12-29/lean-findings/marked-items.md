# The repairs of Lean's findings on GLP, IGLP and TGLP: 117 items, marked

By GLP T24, 2026-12-29.

The findings are Lean T3's, 1 to 24, in Lean-Grassroots at a79676a, `docs/findings-GLP-IGLP-TGLP-2026-12-29.md` and `docs/repairs-GLP-IGLP-TGLP-2026-12-29.md`.
Each item names the finding that it repairs.
The texts are GLP-ICLP-2026 at 6596c6b, CGLP at e48554c and Moded-Types at 95fb7ab.
The items are revised after two reviews.

1. GLP #21 asked for one initial local state of all agents: items 9, 10, 13, 16, 21 to 24, 45, 46, 49, 50, 52, 56, 58, 60, 62, 63, 66, 71, 72, 80, 82 and 83.
2. GLP #22 asked for a change in items 1, 27 and 89, and for the new items 110 to 117.
   - In items 1, 27 and 89 a reader assignment has a term that satisfies SO.
   - Items 110 to 117 have the sentences of IGLP that did not follow the other items.

An inserted text is underlined, and a deleted one is struck out.
A paragraph that is rewritten is shown whole, first deleted and then inserted.

**What changes**

1. cGLP: items 1 to 8, 17 to 20, 27 to 44, and 88 to 95.
   - Reduce has one definition in the three papers.
   - It has no condition of acyclicity, so each step of an implementation is a step of cGLP.
   - A reduction with a cyclic result is now a transition.
   - IGLP loses two lemmas that no proof uses now, items 30 to 35.
2. maGLP: items 9 to 16, 21 to 24, and 45 to 51.
   - The runtime's ends of the two channels are two goals, `person` and `network`.
   - The definitions of Input and Cold-call are on these goals.
   - All agents have one initial state, as before, the goal `agent(ch(_?,_),ch(_?,_))`.
   - The first transaction of an agent is new, Start: with it the agent has its four variables and the two goals.
3. madGLP: items 25, 26, 52 to 86, and 110 to 117.
   - The mapping π to maGLP has a new definition, on finite runs, and new proofs.
4. TGLP: items 87 and 96 to 109.
   - A well-typed clause has one more condition, condition 4 of item 97.
   - A well-typed program without this condition may write an output of the wrong type.

**Finding 1 has two repairs**

I recommend the first.

1. Condition 4 of item 97.
   - The paper has it now as a remark on heads.
   - Lean has a proof of it, but for the values of the writers in an output.
   - Item 104 proves these by hand.
   - Cost: it refuses 4 of the 800 programs that load without others.
   - I correct the 4.
2. Subtyping that requires the same type at each mode inversion.
   - Cost: subtyping is no longer contravariant in inputs, as it is for session types.
   - Cost: the example of channels in Section Parameterised Types is lost.
   - It refuses 1 of the 800 programs, a test of contravariance.
   - Lean has no proof of it.

**Finding 25 is mine**

The papers permit a reader both in a defined guard and in the body.
A variable may then occur twice.
The runtime refuses such a clause now.

**The proofs**

1. Lean has SO Preservation, Monotonicity, Computation is Deduction, the image of dGLP, and Well-Typing Preservation.
2. Lean has SO Preservation and Computation is Deduction of maGLP too.
3. The other proofs are by hand: SO with guards, π, and the grassroots theorems.

**What is not here**

1. Finding 13, a simplification of the typing of heads.
   It repairs no fault.
2. Finding 24, the names of an agent run out.
   It goes with the question on the incarnation at a first start.
3. The arXiv version of the GLP paper.
   It takes the same items.
4. LaTeX labels.
   The three papers compile with the changes, and each reference has its label.

# The GLP paper

## 1. The GLP paper, Operational Semantics, Definition (Substitutions and Assignments)  (finding 9, 14, 15)

**Definition (Substitutions and Assignments).**  
A GLP *writer assignment* is a term of the form X := T, X∈𝒱, T∉𝒱, satisfying SO. Similarly, a GLP *reader assignment* is a term of the form X? := T, X?∈𝒱?, T∉𝒱, ~~satisfying~~ w̲h̲e̲r̲e̲ ̲T̲ ̲s̲a̲t̲i̲s̲f̲i̲e̲s̲ SO. A *writers (readers) substitution* σ is the substitution implied by a set of writer (reader) assignments ~~that jointly satisfy SO.~~ t̲o̲ ̲d̲i̲s̲t̲i̲n̲c̲t̲ ̲w̲r̲i̲t̲e̲r̲s̲ ̲(̲r̲e̲a̲d̲e̲r̲s̲)̲.̲ Given a writers assignment X := T, its *readers counterpart* is X? := T, and given a writers substitution σ, its *readers counterpart* σ? is the readers substitution defined by X?σ? = Xσ. Given a reader assignment X? := T, its *writers counterpart* is X := T, and given a readers substitution τ, its *writers counterpart* τ! is the writers substitution defined by Xτ! = X?τ. The *pair completion* of a readers substitution σ is σ⋆ = σ ∪ σ!, applied to a fixed point; σ is *acyclic* if it has ~~one, and a writers substitution is acyclic if its readers counterpart is.~~ o̲n̲e̲.̲  

## 2. The GLP paper, Operational Semantics, Definition (cGLP Transition System)  (finding 2, 9, 10, 14, 15)

**Definition (cGLP Transition System).**  
Given a GLP program P, an *asynchronous resolvent* over P is a pair (G, σ) where G ∈ ~~𝒢̂(P)~~ 𝒢̲̲̂(̲P̲)̲,̲ ̲e̲a̲c̲h̲ ̲u̲n̲i̲t̲ ̲g̲o̲a̲l̲ ̲o̲f̲ ̲G̲ ̲h̲a̲v̲i̲n̲g̲ ̲i̲t̲s̲ ̲i̲d̲e̲n̲t̲i̲f̲i̲e̲r̲ ̲(̲D̲e̲f̲i̲n̲i̲t̲i̲o̲n̲ ̲(̲G̲o̲a̲l̲ ̲I̲d̲e̲n̲t̲i̲t̲y̲)̲)̲,̲ and σ is a readers substitution.  
A transition system cGLP = (𝒞, c₀, 𝒯, ∼) is a *cGLP transition system* over P and initial goal G₀ satisfying SO if:  
1. 𝒞 is the set of all asynchronous resolvents over P  
2. c₀ = (G₀, ∅)  
3. 𝒯 is the set of all transitions (G, σ) → (G', σ') satisfying either:  
  (a) **Reduce:** there exists unit goal A ∈ G such that C ∈ P is the first clause for which the GLP reduction of A with ~~C~~ C̲,̲ ̲r̲e̲n̲a̲m̲e̲d̲ ̲a̲p̲a̲r̲t̲ ̲f̲r̲o̲m̲ ̲G̲ ̲a̲n̲d̲ ̲σ̲,̲ succeeds with result (B, σ̂), ~~σ̂ is acyclic,~~ G' = (G ∖ {A}) ∪ ~~B(σ̂?)⋆,~~ B̲η̲,̲ and σ' = σ ~~∘ τ is acyclic, where τ~~ ∪̲ ̲{̲Y̲?̲ ̲:̲=̲ ̲T̲η̲ ̲|̲ ̲Y̲ ̲:̲=̲ ̲T̲ ̲∈̲ ̲σ̲̲̂,̲ ̲Y̲ ̲o̲c̲c̲u̲r̲s̲ ̲i̲n̲ ̲A̲}̲,̲ ̲w̲h̲e̲r̲e̲ ̲η̲ is the restriction of ~~(σ̂?)⋆~~ σ̲̲̂?̲ to the readers of the writers of ~~A~~ t̲h̲e̲ ̲c̲l̲a̲u̲s̲e̲  
  (b) **Communicate:** {X? := T} ∈ σ, X?∈ G, G' = G{X? := T}, and σ' = σ  
4. ∼, the *cGLP transition equivalence*, relates t₁ ∼ t₂ iff either both are Reduce transitions reducing the same goal (by identity, Definition (Goal Identity)) with the same clause, or both are Communicate transitions applying the counterpart of the same writer assignment to the same goal (by identity)  

## 3. The GLP paper, Operational Semantics, paragraph  (finding 15)

A writer mgu may be cyclic. The unit clause `p(f(X?), X)` and the goal `p(Y, Y?)` have the writer mgu {`Y := f(X?)`, `X := Y?`}, ~~whose pair completion would assign `Y?` a term in which `Y?` occurs.~~ a̲n̲d̲ ̲t̲h̲e̲ ̲R̲e̲d̲u̲c̲e̲ ̲a̲s̲s̲i̲g̲n̲s̲ ̲`Y̲?̲` ̲t̲h̲e̲ ̲t̲e̲r̲m̲ ̲`f̲(̲Y̲?̲)̲`.̲ Two reductions may be cyclic together though neither is alone: with the further unit clause `q(g(X?), X)` and the goal `p(Y, Z?), q(Z, Y?)`, the first reduction assigns `Y?` the term `f(Z?)` and the second assigns `Z?` the term `g(Y?)`. ~~cGLP has no such Reduce, so the terms~~ A̲ ̲r̲e̲a̲d̲e̲r̲ ̲o̲c̲c̲u̲r̲s̲ ̲o̲n̲c̲e̲,̲ ̲s̲o̲ ̲i̲t̲s̲ ̲v̲a̲l̲u̲e̲ ̲i̲s̲ ̲c̲o̲m̲m̲u̲n̲i̲c̲a̲t̲e̲d̲ ̲a̲t̲ ̲m̲o̲s̲t̲ ̲o̲n̲c̲e̲,̲ ̲a̲n̲d̲ ̲e̲v̲e̲r̲y̲ ̲g̲o̲a̲l̲ of a cGLP run ~~are finite.~~ i̲s̲ ̲f̲i̲n̲i̲t̲e̲.̲ ̲A̲ ̲r̲e̲a̲d̲e̲r̲ ̲w̲i̲t̲h̲ ̲a̲ ̲c̲i̲r̲c̲u̲l̲a̲r̲ ̲a̲s̲s̲i̲g̲n̲m̲e̲n̲t̲ ̲o̲c̲c̲u̲r̲s̲ ̲i̲n̲ ̲t̲h̲e̲ ̲t̲e̲r̲m̲ ̲o̲f̲ ̲a̲ ̲c̲i̲r̲c̲u̲l̲a̲r̲ ̲a̲s̲s̲i̲g̲n̲m̲e̲n̲t̲,̲ ̲a̲n̲d̲ ̲s̲o̲ ̲i̲n̲ ̲n̲o̲ ̲g̲o̲a̲l̲.̲ ̲A̲ ̲r̲u̲n̲ ̲w̲h̲o̲s̲e̲ ̲r̲e̲a̲d̲e̲r̲s̲ ̲s̲u̲b̲s̲t̲i̲t̲u̲t̲i̲o̲n̲ ̲i̲s̲ ̲n̲o̲t̲ ̲a̲c̲y̲c̲l̲i̲c̲ ̲h̲a̲s̲ ̲n̲o̲ ̲o̲u̲t̲c̲o̲m̲e̲ ̲(̲D̲e̲f̲i̲n̲i̲t̲i̲o̲n̲ ̲(̲c̲G̲L̲P̲ ̲P̲r̲o̲p̲e̲r̲ ̲R̲u̲n̲,̲ ̲O̲u̲t̲c̲o̲m̲e̲)̲)̲.̲ An implementation of GLP makes no occurs check, as is customary for logic programming ~~languages: the two goals may be at two agents (Section (Multiagent GLP)), neither of which can tell, and at one agent the check would scan every term a goal passes on. An implementation thus takes a step cGLP does not have, and builds a circular term. The properties stated in this paper are of the runs of cGLP and of maGLP, which the runs of an implementation that take no such step implement~~ l̲a̲n̲g̲u̲a̲g̲e̲s̲,̲ ̲a̲n̲d̲ ̲e̲a̲c̲h̲ ̲o̲f̲ ̲i̲t̲s̲ ̲s̲t̲e̲p̲s̲ ̲i̲s̲ ̲a̲ ̲s̲t̲e̲p̲ ̲o̲f̲ ̲c̲G̲L̲P̲ [IGLP].  

## 4. The GLP paper, Operational Semantics, Definition (cGLP Proper Run, Outcome)  (finding 15)

**Definition (cGLP Proper Run, Outcome).**  
The *variables of a configuration* (G,σ) are those of G and of σ, its readers and the terms assigned to them. A cGLP run ρ: (G₀,σ₀) → ⋯ → (Gₙ, σₙ) is *proper* if for any 1≤ i< n, a variable of (Gᵢ₊₁,σᵢ₊₁) that is not one of (Gᵢ,σᵢ) is not one of any (Gⱼ,σⱼ), j<i; the *outcome* of a proper run w̲i̲t̲h̲ ̲σ̲ₙ̲ ̲a̲c̲y̲c̲l̲i̲c̲ is (G₀ `:-` Gₙ)σₙ⋆; and the run is *successful* if Gₙ=∅.  

## 5. The GLP paper, Operational Semantics, Proposition (Monotonicity)  (finding 3)

**Proposition (Monotonicity).**  
In any proper cGLP run, if t̲h̲e̲ ̲G̲L̲P̲ ̲r̲e̲d̲u̲c̲t̲i̲o̲n̲ ̲o̲f̲ unit goal A ~~can reduce~~ with clause C s̲u̲c̲c̲e̲e̲d̲s̲ at step i, then either an instance of A has been reduced by step j > i, or t̲h̲e̲ ̲G̲L̲P̲ ̲r̲e̲d̲u̲c̲t̲i̲o̲n̲ ̲o̲f̲ an instance of A ~~can still reduce with C at step j.~~ w̲i̲t̲h̲ ̲C̲ ̲s̲u̲c̲c̲e̲e̲d̲s̲ ̲a̲t̲ ̲s̲t̲e̲p̲ ̲j̲,̲ ̲a̲n̲d̲ ̲s̲o̲ ̲t̲h̲e̲ ̲i̲n̲s̲t̲a̲n̲c̲e̲ ̲c̲a̲n̲ ̲b̲e̲ ̲r̲e̲d̲u̲c̲e̲d̲ ̲a̲t̲ ̲s̲t̲e̲p̲ ̲j̲,̲ ̲w̲i̲t̲h̲ ̲C̲ ̲o̲r̲ ̲w̲i̲t̲h̲ ̲a̲ ̲c̲l̲a̲u̲s̲e̲ ̲b̲e̲f̲o̲r̲e̲ ̲i̲t̲.̲  

## 6. The GLP paper, Guards, Remark (Guards and SRSW)  (finding 25)

**Remark (Guards and SRSW).**  
Guard occurrences count toward SRSW satisfaction: if X? occurs in a guard, its paired writer X must occur in the head and X? may additionally occur once in the ~~body;~~ b̲o̲d̲y̲,̲ ̲b̲u̲t̲ ̲w̲h̲e̲r̲e̲ ̲t̲h̲e̲ ̲g̲u̲a̲r̲d̲ ̲i̲s̲ ̲a̲ ̲d̲e̲f̲i̲n̲e̲d̲ ̲g̲u̲a̲r̲d̲ ̲o̲n̲l̲y̲ ̲i̲f̲ ̲X̲ ̲i̲s̲ ̲g̲r̲o̲u̲n̲d̲-̲g̲u̲a̲r̲d̲e̲d̲ ̲(̲D̲e̲f̲i̲n̲i̲t̲i̲o̲n̲ ̲(̲G̲r̲o̲u̲n̲d̲ ̲P̲o̲s̲i̲t̲i̲o̲n̲,̲ ̲G̲r̲o̲u̲n̲d̲-̲G̲u̲a̲r̲d̲e̲d̲ ̲W̲r̲i̲t̲e̲r̲)̲)̲;̲ if X occurs in a defined guard, X? occurs in the clause; if X occurs in a `widowed_writer` guard, X? occurs in the head, X in the guard, and neither elsewhere in the clause; and if X? occurs in a `widowed_reader` guard, X occurs in the head, X? in the guard, and neither elsewhere in the clause.  

## 7. The GLP paper, Guards, Definition (Ground Instantiation, SRSW of a Guarded Clause)  (finding 25)

**Definition (Ground Instantiation, SRSW of a Guarded Clause).**  
A *ground instantiation* of a guarded clause C is θ ∪ θ?, for a writers substitution θ whose domain is the set of ground-guarded writers of C and whose terms are ground. A guarded clause C = H `:-` G `|` B *satisfies SRSW* if, for every ground instantiation θ̄ of C, (H `:-` ~~B)θ̄ satisfies SO~~ D̲,̲ ̲B̲)̲θ̲̲̄ ̲s̲a̲t̲i̲s̲f̲i̲e̲s̲ ̲S̲O̲,̲ ̲D̲ ̲b̲e̲i̲n̲g̲ ̲t̲h̲e̲ ̲d̲e̲f̲i̲n̲e̲d̲ ̲g̲u̲a̲r̲d̲s̲ ̲o̲f̲ ̲G̲,̲ and a variable occurs in Cθ̄ iff its paired variable does, but for a variable occurring in a `widowed_writer` or `widowed_reader` guard of C, whose paired variable occurs in the head of C, and neither occurs elsewhere in C.  

## 8. The GLP paper, Guards, Definition (GLP Reduction of a Guarded Clause)  (finding 14, 15, 25)

**Definition (GLP Reduction of a Guarded Clause).**  
Given a GLP unit goal A and a guarded clause C satisfying SRSW, with H `:-` G `|` B being the result of the GLP renaming of C apart from A, the *GLP reduction* of A with C *succeeds with result* (B, σ̂ ∪ τ̂) if A and H have a writer mgu σ̂ and ~~G(σ̂?)⋆ succeeds with τ̂, the union of the writer mgus of the term matchings of its defined guards, each~~ G̲η̲ ̲s̲u̲c̲c̲e̲e̲d̲s̲,̲ ̲w̲h̲e̲r̲e̲ ̲η̲ ̲i̲s̲ ̲t̲h̲e̲ ̲r̲e̲s̲t̲r̲i̲c̲t̲i̲o̲n̲ ̲o̲f̲ ̲σ̲̲̂?̲ ̲t̲o̲ ̲t̲h̲e̲ ̲r̲e̲a̲d̲e̲r̲s̲ ̲o̲f̲ ̲t̲h̲e̲ ̲w̲r̲i̲t̲e̲r̲s̲ ̲o̲f̲ ̲H̲,̲ ̲a̲n̲d̲ ̲τ̲̲̂ ̲i̲s̲ ̲t̲h̲e̲ ̲s̲e̲t̲ ̲o̲f̲ ̲t̲h̲e̲ ̲a̲s̲s̲i̲g̲n̲m̲e̲n̲t̲s̲ ̲o̲f̲ ̲t̲h̲e̲ ̲d̲e̲f̲i̲n̲e̲d̲ ̲g̲u̲a̲r̲d̲s̲ ̲o̲f̲ ̲G̲η̲.̲ ̲A̲ ̲d̲e̲f̲i̲n̲e̲d̲ ̲g̲u̲a̲r̲d̲ ̲g̲,̲ ̲m̲a̲t̲c̲h̲e̲d̲ with its unit clause renamed ~~apart.~~ a̲p̲a̲r̲t̲ ̲b̲y̲ ̲t̲h̲e̲ ̲w̲r̲i̲t̲e̲r̲ ̲m̲g̲u̲ ̲θ̲,̲ ̲h̲a̲s̲ ̲t̲h̲e̲ ̲a̲s̲s̲i̲g̲n̲m̲e̲n̲t̲s̲ ̲{̲Y̲ ̲:̲=̲ ̲T̲η̲_̲g̲ ̲|̲ ̲Y̲ ̲:̲=̲ ̲T̲ ̲∈̲ ̲θ̲,̲ ̲Y̲ ̲o̲c̲c̲u̲r̲s̲ ̲i̲n̲ ̲g̲}̲,̲ ̲w̲h̲e̲r̲e̲ ̲η̲_̲g̲ ̲i̲s̲ ̲t̲h̲e̲ ̲r̲e̲s̲t̲r̲i̲c̲t̲i̲o̲n̲ ̲o̲f̲ ̲θ̲?̲ ̲t̲o̲ ̲t̲h̲e̲ ̲r̲e̲a̲d̲e̲r̲s̲ ̲o̲f̲ ̲t̲h̲e̲ ̲w̲r̲i̲t̲e̲r̲s̲ ̲o̲f̲ ̲t̲h̲e̲ ̲u̲n̲i̲t̲ ̲c̲l̲a̲u̲s̲e̲.̲  

## 9. The GLP paper, From cGLP to maGLP, paragraph  (finding 18)

We resolve this in two steps. First, we employ only anonymous logic variables “`_`” in the initial local states of agents: Anonymous variables are, on the one hand, syntactically identical, hence allow all initial states to be syntactically identical, and on the other hand represent unique variables, hence semantically all initial goals have unique, local, non-shared variables. The initial state of all agents is the atomic goal `agent(ch(_?,_),ch(_?,_))`, providing two bidirectional channels: the first to the person operating the machine, and the second to the network. The runtime writes its two anonymous readers: the person's responses to the first (the Input transaction below), and other agents' messages to the second (the Cold-call transaction below; Remark (Anonymous Variables)). The first t̲r̲a̲n̲s̲a̲c̲t̲i̲o̲n̲ ̲o̲f̲ ̲a̲n̲ ̲a̲g̲e̲n̲t̲,̲ ̲S̲t̲a̲r̲t̲,̲ ̲n̲a̲m̲e̲s̲ ̲t̲h̲e̲ ̲f̲o̲u̲r̲ ̲v̲a̲r̲i̲a̲b̲l̲e̲s̲,̲ ̲a̲n̲d̲ ̲p̲u̲t̲s̲ ̲t̲h̲e̲i̲r̲ ̲o̲t̲h̲e̲r̲ ̲e̲n̲d̲s̲ ̲i̲n̲ ̲t̲w̲o̲ ̲g̲o̲a̲l̲s̲ ̲o̲f̲ ̲t̲h̲e̲ ̲r̲u̲n̲t̲i̲m̲e̲,̲ ̲`p̲e̲r̲s̲o̲n̲` ̲a̲n̲d̲ ̲`n̲e̲t̲w̲o̲r̲k̲` ̲(̲D̲e̲f̲i̲n̲i̲t̲i̲o̲n̲ ̲(̲M̲u̲l̲t̲i̲a̲g̲e̲n̲t̲ ̲G̲L̲P̲)̲)̲.̲ ̲T̲h̲e̲ ̲f̲i̲r̲s̲t̲ channel is a bidirectional stream of GLP messages between the machine and the person, mediated by runtime UI support below the GLP layer and by physical UI hardware; messages flowing toward the person are rendered as UI elements, and the person's responses flow back as GLP messages. A person scripted in GLP is a program the runtime runs at the person's channel in the person's place, its writes being the Input transactions. With appropriate UI runtime support, a GLP message to the user may contain a writer, in which case the runtime presents it as a question and an eventual response from the person becomes the corresponding assignment. The second channel carries communication with other agents.  

## 10. The GLP paper, From cGLP to maGLP, Definition (Multiagent GLP)  (finding 8, 16, 17, 18)

**Definition (Multiagent GLP).**  
Given agents P⊂ Π and GLP program M, the *maGLP transition system* over P and M is the transactions-based multiagent transition system (Definition (Transactions-Based Multiagent Transition System)) over P, local states being asynchronous resolvents (Gₚ, σₚ) over ~~M,~~ M̲ ̲a̲n̲d̲ ̲t̲h̲e̲ ̲p̲r̲e̲d̲i̲c̲a̲t̲e̲s̲ ̲`p̲e̲r̲s̲o̲n̲/̲2̲` ̲a̲n̲d̲ ̲`n̲e̲t̲w̲o̲r̲k̲/̲2̲`,̲ ̲f̲o̲r̲ ̲w̲h̲i̲c̲h̲ ̲M̲ ̲h̲a̲s̲ ̲n̲o̲ ̲c̲l̲a̲u̲s̲e̲s̲,̲ initial local state s₀ = ({`agent(ch(_?,_),ch(_?,_))`}, ∅), ~~whose anonymous variables at agent p are variables of 𝒱̂ₚ,~~ the following transactions c→ c', and the equivalence ∼ given below:  
1. **S̲t̲a̲r̲t̲ ̲p̲:̲** ̲A̲ ̲u̲n̲a̲r̲y̲ ̲t̲r̲a̲n̲s̲a̲c̲t̲i̲o̲n̲ ̲w̲i̲t̲h̲ ̲p̲a̲r̲t̲i̲c̲i̲p̲a̲n̲t̲ ̲p̲ ̲w̲h̲e̲r̲e̲ ̲c̲ₚ̲ ̲=̲ ̲s̲₀̲ ̲a̲n̲d̲ ̲c̲'̲ₚ̲ ̲=̲ ̲(̲{̲`a̲g̲e̲n̲t̲(̲c̲h̲(̲U̲?̲,̲V̲)̲,̲c̲h̲(̲N̲?̲,̲O̲)̲)̲`,̲ ̲`p̲e̲r̲s̲o̲n̲(̲V̲?̲,̲U̲)̲`,̲ ̲`n̲e̲t̲w̲o̲r̲k̲(̲O̲?̲,̲N̲)̲`}̲,̲ ̲∅̲)̲,̲ ̲w̲h̲e̲r̲e̲ ̲U̲,̲ ̲V̲,̲ ̲N̲ ̲a̲n̲d̲ ̲O̲ ̲a̲r̲e̲ ̲d̲i̲s̲t̲i̲n̲c̲t̲ ̲f̲r̲e̲s̲h̲ ̲v̲a̲r̲i̲a̲b̲l̲e̲s̲ ̲o̲f̲ ̲𝒱̲ₚ̲.̲  
2̲.̲ **Reduce p:** A unary transaction with participant p where c̲ₚ̲ ̲≠̲ ̲s̲₀̲ ̲a̲n̲d̲ cₚ → c'ₚ is a cGLP Reduce transition (Definition (cGLP Transition System)) whose GLP renaming maps the clause into 𝒱̂ₚ.  
~~2.~~ 3̲.̲ **Communicate p to q:** A transaction with participants p,q∈ P where {X? := T} ∈ σₚ, X? occurs in G_q, and c'ₚ = (Gₚ, σₚ ∖ {X? := T}) and c'_q = (G_q{X? := T}, σ_q) if p ≠ q, and c'ₚ = (Gₚ{X? := T}, σₚ ∖ {X? := T}) if p = q.  
~~3. **Cold-call p to q:** A binary~~ 4̲.̲ ̲**C̲o̲l̲d̲-̲c̲a̲l̲l̲ ̲p̲ ̲t̲o̲ ̲q̲:̲** ̲A̲ transaction with participants ~~p≠ q ∈ P where the network output stream in cₚ has a new message `msg`(q,X), c'ₚ is the result of advancing the network output stream in cₚ,~~ p̲,̲q̲∈̲ ̲P̲ ̲w̲h̲e̲r̲e̲ ̲`n̲e̲t̲w̲o̲r̲k̲`(̲S̲,̲N̲)̲ ̲∈̲ ̲G̲ₚ̲,̲ ̲S̲ ̲=̲ ̲[̲`m̲s̲g̲`(̲q̲₁̲,̲T̲₁̲)̲,̲…̲,̲`m̲s̲g̲`(̲q̲ₖ̲,̲T̲ₖ̲)̲|̲S̲₀̲]̲,̲ ̲k̲ ̲≥̲ ̲1̲,̲ ̲w̲i̲t̲h̲ ̲e̲a̲c̲h̲ ̲q̲ᵢ̲ ̲a̲n̲ ̲a̲g̲e̲n̲t̲,̲ ̲`m̲s̲g̲`(̲q̲,̲T̲)̲ ̲i̲s̲ ̲o̲n̲e̲ ̲o̲f̲ ̲t̲h̲e̲s̲e̲ ̲k̲ ̲m̲e̲s̲s̲a̲g̲e̲s̲,̲ ̲a̲n̲d̲ ̲`n̲e̲t̲w̲o̲r̲k̲`(̲S̲'̲,̲N̲'̲)̲ ̲∈̲ ̲G̲_̲q̲.̲ ̲c̲'̲ₚ̲ ̲i̲s̲ ̲c̲ₚ̲ ̲w̲i̲t̲h̲ ̲t̲h̲i̲s̲ ̲m̲e̲s̲s̲a̲g̲e̲ ̲r̲e̲m̲o̲v̲e̲d̲ ̲f̲r̲o̲m̲ ̲S̲,̲ and c'_q is ~~the result of adding `msg`(q,X) to the network input stream in c_q.~~ c̲_̲q̲ ̲w̲i̲t̲h̲ ̲N̲'̲ ̲r̲e̲p̲l̲a̲c̲e̲d̲ ̲b̲y̲ ̲a̲ ̲f̲r̲e̲s̲h̲ ̲v̲a̲r̲i̲a̲b̲l̲e̲ ̲N̲'̲'̲ ̲o̲f̲ ̲𝒱̲̲̂_̲q̲ ̲i̲n̲ ̲i̲t̲s̲ ̲g̲o̲a̲l̲ ̲`n̲e̲t̲w̲o̲r̲k̲`,̲ ̲a̲n̲d̲ ̲w̲i̲t̲h̲ ̲{̲N̲'̲?̲ ̲:̲=̲ ̲[̲`m̲s̲g̲`(̲q̲,̲T̲)̲|̲N̲'̲'̲?̲]̲}̲ ̲a̲d̲d̲e̲d̲ ̲t̲o̲ ̲σ̲_̲q̲;̲ ̲i̲f̲ ̲p̲ ̲=̲ ̲q̲,̲ ̲b̲o̲t̲h̲ ̲c̲h̲a̲n̲g̲e̲s̲ ̲a̲r̲e̲ ̲m̲a̲d̲e̲ ̲t̲o̲ ̲c̲ₚ̲.̲  
~~4.~~ 5̲.̲ **Input p:** A unary transaction with participant p where ~~c'ₚ = (Gₚ, σₚ ∪ {X? := T}), X? occurs in Gₚ, X is the person's — the writer of the tail of the person's input stream, or a writer in a message on the person's output stream in cₚ — and T~~ t̲h̲e̲ ̲w̲r̲i̲t̲e̲r̲ ̲X̲ ̲o̲c̲c̲u̲r̲s̲ ̲i̲n̲ ̲t̲h̲e̲ ̲g̲o̲a̲l̲ ̲`p̲e̲r̲s̲o̲n̲`(̲S̲,̲U̲)̲ ̲o̲f̲ ̲G̲ₚ̲,̲ ̲a̲n̲d̲ ̲T̲ ̲∉̲ ̲𝒱̲ is a term whose variables are fresh variables of 𝒱̂ₚ. c̲'̲ₚ̲ ̲i̲s̲ ̲c̲ₚ̲ ̲w̲i̲t̲h̲ ̲{̲X̲?̲ ̲:̲=̲ ̲T̲}̲ ̲a̲d̲d̲e̲d̲ ̲t̲o̲ ̲σ̲ₚ̲,̲ ̲a̲n̲d̲ ̲w̲i̲t̲h̲ ̲X̲ ̲r̲e̲p̲l̲a̲c̲e̲d̲ ̲i̲n̲ ̲t̲h̲e̲ ̲g̲o̲a̲l̲ ̲`p̲e̲r̲s̲o̲n̲` ̲b̲y̲ ̲t̲h̲e̲ ̲t̲e̲r̲m̲ ̲T̲ ̲w̲i̲t̲h̲ ̲e̲a̲c̲h̲ ̲o̲f̲ ̲i̲t̲s̲ ̲v̲a̲r̲i̲a̲b̲l̲e̲s̲ ̲r̲e̲p̲l̲a̲c̲e̲d̲ ̲b̲y̲ ̲i̲t̲s̲ ̲p̲a̲i̲r̲e̲d̲ ̲v̲a̲r̲i̲a̲b̲l̲e̲.̲ ̲I̲f̲ ̲X̲ ̲i̲s̲ ̲t̲h̲e̲ ̲t̲a̲i̲l̲ ̲o̲f̲ ̲t̲h̲e̲ ̲p̲e̲r̲s̲o̲n̲'̲s̲ ̲i̲n̲p̲u̲t̲ ̲s̲t̲r̲e̲a̲m̲,̲ ̲t̲h̲a̲t̲ ̲i̲s̲ ̲U̲ ̲o̲r̲ ̲t̲h̲e̲ ̲t̲a̲i̲l̲ ̲o̲f̲ ̲t̲h̲e̲ ̲l̲i̲s̲t̲ ̲U̲,̲ ̲t̲h̲e̲n̲ ̲T̲ ̲i̲s̲ ̲a̲ ̲l̲i̲s̲t̲ ̲c̲e̲l̲l̲ ̲[̲M̲|̲Y̲?̲]̲.̲  
~~5.~~ 6̲.̲ ∼, the *maGLP transaction equivalence* on the transactions above, relates t₁ ∼ t₂ iff b̲o̲t̲h̲ ̲a̲r̲e̲ ̲S̲t̲a̲r̲t̲ ̲t̲r̲a̲n̲s̲a̲c̲t̲i̲o̲n̲s̲ ̲a̲t̲ ̲t̲h̲e̲ ̲s̲a̲m̲e̲ ̲a̲g̲e̲n̲t̲ ̲p̲,̲ both are Reduce transactions at the same agent p reducing the same goal (by identity, Definition (Goal Identity)) with the same clause, both are Communicate transactions from the same p to the same q applying the counterpart of the same writer assignment to the same goal (by identity), or both are Cold-call transactions from the same p to the same q delivering the same message; an Input transaction is related to none.  

## 11. The GLP paper, From cGLP to maGLP, paragraph  (finding 16, 17, 18)

Note that Communicate a̲n̲d̲ ̲C̲o̲l̲d̲-̲c̲a̲l̲l̲ may be unary or binary, depending on whether p=q. T̲h̲e̲ ̲g̲o̲a̲l̲s̲ ̲`p̲e̲r̲s̲o̲n̲` ̲a̲n̲d̲ ̲`n̲e̲t̲w̲o̲r̲k̲` ̲h̲o̲l̲d̲ ̲t̲h̲e̲ ̲r̲u̲n̲t̲i̲m̲e̲'̲s̲ ̲e̲n̲d̲s̲ ̲o̲f̲ ̲t̲h̲e̲ ̲t̲w̲o̲ ̲c̲h̲a̲n̲n̲e̲l̲s̲:̲ ̲t̲h̲e̲ ̲f̲i̲r̲s̲t̲ ̲a̲r̲g̲u̲m̲e̲n̲t̲ ̲o̲f̲ ̲e̲a̲c̲h̲ ̲i̲s̲ ̲t̲h̲e̲ ̲s̲t̲r̲e̲a̲m̲ ̲t̲h̲a̲t̲ ̲t̲h̲e̲ ̲p̲r̲o̲g̲r̲a̲m̲ ̲w̲r̲i̲t̲e̲s̲,̲ ̲w̲h̲i̲c̲h̲ ̲C̲o̲m̲m̲u̲n̲i̲c̲a̲t̲e̲ ̲e̲x̲t̲e̲n̲d̲s̲,̲ ̲a̲n̲d̲ ̲t̲h̲e̲ ̲s̲e̲c̲o̲n̲d̲ ̲t̲h̲e̲ ̲t̲a̲i̲l̲ ̲o̲f̲ ̲t̲h̲e̲ ̲s̲t̲r̲e̲a̲m̲ ̲t̲h̲a̲t̲ ̲t̲h̲e̲ ̲p̲r̲o̲g̲r̲a̲m̲ ̲r̲e̲a̲d̲s̲.̲ ̲A̲ ̲C̲o̲l̲d̲-̲c̲a̲l̲l̲ ̲t̲a̲k̲e̲s̲ ̲a̲n̲y̲ ̲m̲e̲s̲s̲a̲g̲e̲ ̲o̲f̲ ̲i̲t̲s̲ ̲l̲i̲s̲t̲,̲ ̲s̲i̲n̲c̲e̲ ̲a̲ ̲n̲e̲t̲w̲o̲r̲k̲ ̲m̲a̲y̲ ̲d̲e̲l̲i̲v̲e̲r̲ ̲m̲e̲s̲s̲a̲g̲e̲s̲ ̲i̲n̲ ̲a̲n̲y̲ ̲o̲r̲d̲e̲r̲.̲ Every participant of every maGLP transaction changes its state, so ∼↑P is a partial equivalence (Section (Multiagent Transition Systems)). Input is the person's act at their own agent, writing what the program handed them: the tail of the input stream, w̲h̲i̲c̲h̲ ̲t̲h̲e̲ ̲p̲e̲r̲s̲o̲n̲ ̲e̲x̲t̲e̲n̲d̲s̲ ̲a̲n̲d̲ ̲n̲e̲v̲e̲r̲ ̲c̲l̲o̲s̲e̲s̲,̲ or a writer in a question the program put on the output stream. It belongs to no class, since the person is under no obligation to act, as a volition change is in [Lewis and Shapiro 2026]; what the person writes may name any agent, and this is how an agent learns of an agent it has not met. Communicate transfers assignments from writers to readers between agents sharing a paired reader and writer. Cold-call transfers a term with its variables to q through the network streams established in each agent's initial configuration, enabling the creation of paired variables among previously-disconnected agents.  

## 12. The GLP paper, Safety Properties of maGLP, Proposition (maGLP SO Preservation)  (finding 20)

**Proposition (maGLP SO Preservation).**  
~~If the initial~~ T̲h̲r̲o̲u̲g̲h̲o̲u̲t̲ ̲a̲ ̲p̲r̲o̲p̲e̲r̲ ̲m̲a̲G̲L̲P̲ ̲r̲u̲n̲,̲ ̲e̲v̲e̲r̲y̲ ̲v̲a̲r̲i̲a̲b̲l̲e̲ ̲o̲c̲c̲u̲r̲s̲ ̲a̲t̲ ̲m̲o̲s̲t̲ ̲o̲n̲c̲e̲ ̲i̲n̲ ̲t̲h̲e̲ goals of all agents ~~satisfy SO, then~~ a̲n̲d̲ ̲t̲h̲e̲ ̲t̲e̲r̲m̲s̲ ̲o̲f̲ ̲t̲h̲e̲i̲r̲ ̲r̲e̲a̲d̲e̲r̲s̲ ̲s̲u̲b̲s̲t̲i̲t̲u̲t̲i̲o̲n̲s̲,̲ ̲t̲a̲k̲e̲n̲ ̲t̲o̲g̲e̲t̲h̲e̲r̲.̲ ̲I̲n̲ ̲p̲a̲r̲t̲i̲c̲u̲l̲a̲r̲,̲ every goal in every agent's resolvent ~~throughout a proper run~~ satisfies SO.  

## 13. The GLP paper, Safety Properties of maGLP, Definition (maGLP Proper Run, Outcome)  (finding 19)

~~**Definition (maGLP Proper Run, Outcome).**~~  
~~An maGLP run is *proper* if the run at each agent is proper (Definition (cGLP Proper Run, Outcome)). The *outcome* of a proper maGLP run is the tuple of per-agent outcomes.~~  

**D̲e̲f̲i̲n̲i̲t̲i̲o̲n̲ ̲(̲m̲a̲G̲L̲P̲ ̲P̲r̲o̲p̲e̲r̲ ̲R̲u̲n̲,̲ ̲O̲u̲t̲c̲o̲m̲e̲)̲.̲**  
A̲ ̲m̲a̲G̲L̲P̲ ̲r̲u̲n̲ ̲i̲s̲ ̲*p̲r̲o̲p̲e̲r̲* ̲i̲f̲ ̲e̲v̲e̲r̲y̲ ̲v̲a̲r̲i̲a̲b̲l̲e̲ ̲t̲h̲a̲t̲ ̲a̲ ̲t̲r̲a̲n̲s̲a̲c̲t̲i̲o̲n̲ ̲o̲f̲ ̲t̲h̲e̲ ̲r̲u̲n̲ ̲i̲n̲t̲r̲o̲d̲u̲c̲e̲s̲,̲ ̲i̲n̲ ̲a̲ ̲r̲e̲n̲a̲m̲e̲d̲ ̲c̲l̲a̲u̲s̲e̲ ̲o̲r̲ ̲a̲s̲ ̲a̲ ̲f̲r̲e̲s̲h̲ ̲v̲a̲r̲i̲a̲b̲l̲e̲,̲ ̲o̲c̲c̲u̲r̲s̲ ̲i̲n̲ ̲n̲o̲ ̲c̲o̲n̲f̲i̲g̲u̲r̲a̲t̲i̲o̲n̲ ̲b̲e̲f̲o̲r̲e̲ ̲t̲h̲e̲ ̲t̲r̲a̲n̲s̲a̲c̲t̲i̲o̲n̲.̲ ̲T̲h̲e̲ ̲*r̲e̲a̲d̲e̲r̲s̲ ̲s̲u̲b̲s̲t̲i̲t̲u̲t̲i̲o̲n̲* ̲σ̲ᵣ̲ ̲o̲f̲ ̲a̲ ̲f̲i̲n̲i̲t̲e̲ ̲r̲u̲n̲ ̲r̲ ̲i̲s̲ ̲t̲h̲e̲ ̲s̲e̲t̲ ̲o̲f̲ ̲a̲l̲l̲ ̲t̲h̲e̲ ̲r̲e̲a̲d̲e̲r̲ ̲a̲s̲s̲i̲g̲n̲m̲e̲n̲t̲s̲ ̲t̲h̲a̲t̲ ̲i̲t̲s̲ ̲t̲r̲a̲n̲s̲a̲c̲t̲i̲o̲n̲s̲ ̲a̲d̲d̲ ̲t̲o̲ ̲t̲h̲e̲ ̲a̲g̲e̲n̲t̲s̲'̲ ̲s̲u̲b̲s̲t̲i̲t̲u̲t̲i̲o̲n̲s̲,̲ ̲a̲n̲d̲ ̲r̲ ̲i̲s̲ ̲*a̲c̲y̲c̲l̲i̲c̲* ̲i̲f̲ ̲σ̲ᵣ̲ ̲i̲s̲.̲ ̲T̲h̲e̲ ̲*o̲u̲t̲c̲o̲m̲e̲* ̲o̲f̲ ̲a̲ ̲f̲i̲n̲i̲t̲e̲ ̲p̲r̲o̲p̲e̲r̲ ̲a̲c̲y̲c̲l̲i̲c̲ ̲r̲u̲n̲ ̲r̲ ̲i̲s̲ ̲t̲h̲e̲ ̲t̲u̲p̲l̲e̲,̲ ̲f̲o̲r̲ ̲p̲ ̲∈̲ ̲P̲,̲ ̲o̲f̲ ̲(̲G̲ₚ̲ ̲`:̲-̲` ̲G̲'̲ₚ̲)̲σ̲ᵣ̲⋆̲,̲ ̲w̲h̲e̲r̲e̲ ̲G̲'̲ₚ̲ ̲a̲r̲e̲ ̲t̲h̲e̲ ̲g̲o̲a̲l̲s̲ ̲o̲f̲ ̲p̲ ̲i̲n̲ ̲t̲h̲e̲ ̲l̲a̲s̲t̲ ̲c̲o̲n̲f̲i̲g̲u̲r̲a̲t̲i̲o̲n̲ ̲o̲f̲ ̲r̲,̲ ̲a̲n̲d̲ ̲G̲ₚ̲ ̲a̲r̲e̲ ̲i̲t̲s̲ ̲g̲o̲a̲l̲s̲ ̲a̲f̲t̲e̲r̲ ̲S̲t̲a̲r̲t̲ ̲p̲,̲ ̲o̲r̲ ̲i̲n̲ ̲s̲₀̲ ̲i̲f̲ ̲r̲ ̲h̲a̲s̲ ̲n̲o̲ ̲S̲t̲a̲r̲t̲ ̲p̲,̲ ̲b̲o̲t̲h̲ ̲w̲i̲t̲h̲o̲u̲t̲ ̲t̲h̲e̲ ̲g̲o̲a̲l̲s̲ ̲`p̲e̲r̲s̲o̲n̲` ̲a̲n̲d̲ ̲`n̲e̲t̲w̲o̲r̲k̲`.̲  

## 14. The GLP paper, Safety Properties of maGLP, paragraph  (finding 18)

~~To relate maGLP to deduction, consider the *lifted system* Lᵣ of a finite proper maGLP run r: the cGLP transition system whose resolvent is the union of all agents' local resolvents, whose initial goal includes a `network` goal with channels paired to each agent's network channels and, for each agent p, a `person`ₚ goal with channels paired to p's person channel, and whose program M'ᵣ is M augmented with the GLP definition of `network` and with a definition of each `person`ₚ whose clauses write, in order, the terms the Input transactions of r at p write. The run r is *acyclic* if the set of all the reader assignments its transactions add to the agents' substitutions is acyclic.~~  

A̲ ̲c̲o̲m̲p̲u̲t̲a̲t̲i̲o̲n̲ ̲o̲f̲ ̲e̲a̲c̲h̲ ̲a̲g̲e̲n̲t̲ ̲i̲s̲ ̲a̲ ̲d̲e̲d̲u̲c̲t̲i̲o̲n̲ ̲f̲r̲o̲m̲ ̲t̲h̲e̲ ̲p̲r̲o̲g̲r̲a̲m̲:̲ ̲t̲h̲e̲ ̲v̲a̲l̲u̲e̲s̲ ̲t̲h̲a̲t̲ ̲t̲h̲e̲ ̲a̲g̲e̲n̲t̲ ̲r̲e̲c̲e̲i̲v̲e̲s̲ ̲f̲r̲o̲m̲ ̲t̲h̲e̲ ̲p̲e̲r̲s̲o̲n̲ ̲a̲n̲d̲ ̲f̲r̲o̲m̲ ̲o̲t̲h̲e̲r̲ ̲a̲g̲e̲n̲t̲s̲ ̲i̲n̲s̲t̲a̲n̲t̲i̲a̲t̲e̲ ̲i̲t̲s̲ ̲g̲o̲a̲l̲s̲,̲ ̲a̲s̲ ̲t̲h̲e̲ ̲v̲a̲l̲u̲e̲s̲ ̲o̲f̲ ̲i̲t̲s̲ ̲o̲t̲h̲e̲r̲ ̲r̲e̲a̲d̲e̲r̲s̲ ̲d̲o̲.̲  

## 15. The GLP paper, Safety Properties of maGLP, Proposition (maGLP Computation is Deduction)  (finding 15, 19)

~~**Proposition.**~~ **P̲r̲o̲p̲o̲s̲i̲t̲i̲o̲n̲ ̲(̲m̲a̲G̲L̲P̲ ̲C̲o̲m̲p̲u̲t̲a̲t̲i̲o̲n̲ ̲i̲s̲ ̲D̲e̲d̲u̲c̲t̲i̲o̲n̲)̲.̲**  
~~Every~~ L̲e̲t̲ ̲(̲(̲G̲ₚ̲ ̲`:̲-̲` ̲G̲'̲ₚ̲)̲σ̲ᵣ̲⋆̲)̲_̲{̲p̲ ̲∈̲ ̲P̲}̲ ̲b̲e̲ ̲t̲h̲e̲ ̲o̲u̲t̲c̲o̲m̲e̲ ̲o̲f̲ ̲a̲ finite proper acyclic maGLP run r over P and ~~M is simulated by a proper cGLP run of Lᵣ whose outcome~~ M̲.̲ ̲T̲h̲e̲n̲ ̲(̲G̲ₚ̲ ̲`:̲-̲` ̲G̲'̲ₚ̲)̲σ̲ᵣ̲⋆̲/̲?̲ is a logical consequence of ~~M'ᵣ/?.~~ M̲/̲?̲,̲ ̲f̲o̲r̲ ̲e̲v̲e̲r̲y̲ ̲p̲ ̲∈̲ ̲P̲.̲  

## 16. The GLP paper, Multiagent GLP is Grassroots, Definition (Names No Agent, Uses Cold Calls)  (finding 8)

**Definition (Names No Agent, Uses Cold Calls).**  
A GLP program M *names no agent* if no agent occurs in M. It *uses cold calls* if for every ~~local state s of an agent p reachable in a~~ f̲i̲n̲i̲t̲e̲ ̲Q̲ ̲⊂̲ ̲Π̲,̲ ̲a̲l̲l̲ ̲p̲ ̲≠̲ ̲q̲ ̲∈̲ ̲Q̲,̲ ̲a̲n̲d̲ ̲e̲v̲e̲r̲y̲ ̲f̲i̲n̲i̲t̲e̲ run of the maGLP protocol over M ~~and every agent q, some Input p from s writing a term in which q occurs, followed by~~ a̲t̲ ̲Q̲ ̲i̲n̲ ̲w̲h̲i̲c̲h̲ ̲p̲ ̲a̲n̲d̲ ̲q̲ ̲h̲a̲v̲e̲ ̲h̲a̲d̲ ̲n̲o̲ ̲i̲n̲t̲e̲r̲a̲c̲t̲i̲o̲n̲ ̲(̲D̲e̲f̲i̲n̲i̲t̲i̲o̲n̲ ̲(̲I̲n̲t̲e̲r̲a̲c̲t̲i̲o̲n̲,̲ ̲I̲n̲t̲e̲r̲a̲c̲t̲i̲v̲e̲ ̲R̲u̲n̲)̲)̲,̲ ̲t̲h̲e̲ ̲r̲u̲n̲ ̲e̲x̲t̲e̲n̲d̲s̲ ̲b̲y̲ ̲S̲t̲a̲r̲t̲ ̲p̲,̲ ̲S̲t̲a̲r̲t̲ ̲q̲,̲ ̲I̲n̲p̲u̲t̲ ̲p̲,̲ Reduce p and Communicate p to p ~~transactions, reaches a local state in which~~ t̲r̲a̲n̲s̲a̲c̲t̲i̲o̲n̲s̲ ̲t̲o̲ ̲o̲n̲e̲ ̲a̲t̲ ̲w̲h̲o̲s̲e̲ ̲l̲a̲s̲t̲ ̲c̲o̲n̲f̲i̲g̲u̲r̲a̲t̲i̲o̲n̲ Cold-call p to q is enabled.  

## 17. The GLP paper, cGLP Proofs, Proof of cGLP Computation is Deduction  (finding 15)

~~**Proof.**~~  
~~The /? operator replaces every reader X? by its paired writer X, transforming GLP terms into LP terms; applied to a substitution θ whose readers and writers are paired, Xθ = X?θ for every writer X, it gives the LP substitution θ/? = {X := (Xθ)/? | X ∈ dom(θ)∩𝒱}, and (Tθ)/? = (T/?)(θ/?) for every term T. A pair completion σ⋆, applied to its fixed point, is such a substitution, Xσ⋆ and X?σ⋆ being the fixed point of one term.~~  
~~*Normalisation.* Let σ̂ be a writer mgu of the unit goal A and the head H, and let μ be (σ̂?)⋆ applied to its fixed point, which exists when σ̂ is acyclic (Definition (Substitutions and Assignments)). Each assignment of μ holds of μ itself, Vμ = (Vσ̂)μ, so Aμ = (Aσ̂)μ = (Hσ̂)μ = Hμ, and μ/? is a unifier of A/? and H/?. It is the normalisation of the projected assignments {X := (Xσ̂)/?}, not those assignments themselves: for the goal `p(Y, Z?)` and the head `p(f(X?), X)`, σ̂ = {`Y := f(X?)`, `X := Z?`}, projected directly {`Y := f(X)`, `X := Z`}, which does not unify `p(Y, Z)` and `p(f(X), X)` in one application, and normalised μ/? = {`Y := f(Z)`, `X := Z`}, which does. μ/? is an mgu: term matching (Definition (Term Matching)) decomposes A and H to the positions at which a writer faces a reader or a term, and the same decomposition of A/? and H/? gives the equations E = {X = (Xσ̂)/? | X ∈ dom(σ̂)}, which have the unifiers of A/? and H/?. The left sides of E are distinct writers, by SO, so where E has no cycle, eliminating its variables in the order of their dependence gives the idempotent μ/?, an mgu of E [lloyd1987foundations]. A cycle of E, X₁ in the term of X₂ and so on to X₁, lifts to a cycle of (σ̂?)⋆, in which Xᵢ and Xᵢ? are assigned one term, and conversely; so σ̂ is acyclic iff A/? and H/? are unifiable, the cGLP Reduce premise being the occurs check of LP.~~  
~~*The invariant.* Let κᵢ be σᵢ⋆ applied to its fixed point, which exists since σ₀ = ∅ and each Reduce requires σᵢ₊₁ acyclic. We show by induction on i that (G₀ `:-` Gᵢ)κᵢ/? is a logical consequence of P/?. For i = 0 it is G₀/? `:-` G₀/?. Two facts of a proper run are used: the variables of a clause renamed apart occur nowhere in the configuration, and a writer of a reduced goal A occurs, by SO, in no other goal, is assigned by that Reduce alone, and is not in the domain of σᵢ⋆ before it.~~  
~~- *Communicate* applies {X? := T} ∈ σᵢ to Gᵢ, and σᵢ₊₁ = σᵢ. As X?κᵢ = Tκᵢ, Gᵢ₊₁κᵢ₊₁ = Gᵢκᵢ: the step is the identity under /?, zero LP steps, and the invariant carries over unchanged.~~  
~~- *Reduce* reduces A ∈ Gᵢ with a clause renamed apart to H `:-` B, by the writer mgu σ̂, with μ as above; Gᵢ₊₁ = (Gᵢ ∖ {A}) ∪ Bμ and σᵢ₊₁ = σᵢ ∘ τ, τ the restriction of μ to the readers of the writers of A. Let κ' be the fixed point of the assignments of σᵢ⋆ and of μ together. It exists: those of σᵢ₊₁⋆ have one, by the Reduce premise, and the remaining ones, of μ to the variables of the clause, have terms over the variables of A and of the clause, while no term of the others holds a variable that μ assigns, μ being applied to its fixed point and the clause renamed apart. κ' satisfies every assignment of κᵢ and of μ, so Tκ' = (Tκᵢ)κ' = (Tμ)κ' for every term T, and three things follow. First, Aκ' = (Aμ)κ' = (Hμ)κ' = Hκ', so (A `:-` B)κ'/? = (H `:-` B)κ'/? is an instance of a clause of P/?. Second, (G₀ `:-` Gᵢ)κ'/? is an instance of (G₀ `:-` Gᵢ)κᵢ/?, a logical consequence of P/? by the induction hypothesis. Resolving the two on Aκ'/? gives that (G₀ `:-` (Gᵢ ∖ {A}) ∪ B)κ'/? is a logical consequence of P/?. Third, Bκ' = (Bμ)κ', and no variable that μ assigns to the clause occurs in G₀, in Gᵢ ∖ {A} or in Bμ, so on these κ' is κᵢ₊₁; hence that consequence is (G₀ `:-` Gᵢ₊₁)κᵢ₊₁/?. The step is the LP reduction of Aκᵢ/? with C/?, by the normalisation above applied to the instance Aκᵢ, whose readers pending in σᵢ face writers of H.~~  
~~At i = n, (G₀ `:-` Gₙ)σₙ⋆/? is a logical consequence of P/?. The run thus projects to an LP run of LP(P/?), each Reduce to one LP reduction and each Communicate to none, its outcome that of ρ under /?.~~  

**P̲r̲o̲o̲f̲.̲**  
T̲h̲e̲ ̲/̲?̲ ̲o̲p̲e̲r̲a̲t̲o̲r̲ ̲r̲e̲p̲l̲a̲c̲e̲s̲ ̲e̲v̲e̲r̲y̲ ̲r̲e̲a̲d̲e̲r̲ ̲X̲?̲ ̲b̲y̲ ̲i̲t̲s̲ ̲p̲a̲i̲r̲e̲d̲ ̲w̲r̲i̲t̲e̲r̲ ̲X̲,̲ ̲t̲r̲a̲n̲s̲f̲o̲r̲m̲i̲n̲g̲ ̲G̲L̲P̲ ̲t̲e̲r̲m̲s̲ ̲i̲n̲t̲o̲ ̲L̲P̲ ̲t̲e̲r̲m̲s̲.̲ ̲L̲e̲t̲ ̲κ̲ ̲b̲e̲ ̲σ̲ₙ̲⋆̲ ̲a̲p̲p̲l̲i̲e̲d̲ ̲t̲o̲ ̲i̲t̲s̲ ̲f̲i̲x̲e̲d̲ ̲p̲o̲i̲n̲t̲.̲ ̲T̲h̲e̲n̲ ̲X̲?̲κ̲ ̲=̲ ̲X̲κ̲ ̲=̲ ̲T̲κ̲ ̲f̲o̲r̲ ̲e̲v̲e̲r̲y̲ ̲{̲X̲?̲ ̲:̲=̲ ̲T̲}̲ ̲∈̲ ̲σ̲ₙ̲,̲ ̲a̲n̲d̲ ̲s̲o̲ ̲f̲o̲r̲ ̲e̲v̲e̲r̲y̲ ̲a̲s̲s̲i̲g̲n̲m̲e̲n̲t̲ ̲o̲f̲ ̲e̲v̲e̲r̲y̲ ̲σ̲ᵢ̲,̲ ̲s̲i̲n̲c̲e̲ ̲σ̲ᵢ̲ ̲⊆̲ ̲σ̲ₙ̲.̲ ̲A̲l̲s̲o̲ ̲(̲T̲κ̲)̲/̲?̲ ̲=̲ ̲(̲T̲/̲?̲)̲(̲κ̲/̲?̲)̲ ̲f̲o̲r̲ ̲e̲v̲e̲r̲y̲ ̲t̲e̲r̲m̲ ̲T̲,̲ ̲w̲h̲e̲r̲e̲ ̲κ̲/̲?̲ ̲i̲s̲ ̲t̲h̲e̲ ̲L̲P̲ ̲s̲u̲b̲s̲t̲i̲t̲u̲t̲i̲o̲n̲ ̲{̲X̲ ̲:̲=̲ ̲(̲X̲κ̲)̲/̲?̲ ̲|̲ ̲X̲ ̲∈̲ ̲𝒱̲}̲.̲ ̲W̲e̲ ̲s̲h̲o̲w̲ ̲b̲y̲ ̲i̲n̲d̲u̲c̲t̲i̲o̲n̲ ̲o̲n̲ ̲i̲ ̲t̲h̲a̲t̲ ̲(̲G̲₀̲ ̲`:̲-̲` ̲G̲ᵢ̲)̲κ̲/̲?̲ ̲i̲s̲ ̲a̲ ̲l̲o̲g̲i̲c̲a̲l̲ ̲c̲o̲n̲s̲e̲q̲u̲e̲n̲c̲e̲ ̲o̲f̲ ̲P̲/̲?̲;̲ ̲t̲h̲e̲ ̲c̲a̲s̲e̲ ̲i̲ ̲=̲ ̲n̲ ̲i̲s̲ ̲t̲h̲e̲ ̲p̲r̲o̲p̲o̲s̲i̲t̲i̲o̲n̲.̲ ̲F̲o̲r̲ ̲i̲ ̲=̲ ̲0̲ ̲i̲t̲ ̲i̲s̲ ̲G̲₀̲κ̲/̲?̲ ̲`:̲-̲` ̲G̲₀̲κ̲/̲?̲.̲  
-̲ ̲*C̲o̲m̲m̲u̲n̲i̲c̲a̲t̲e̲* ̲a̲p̲p̲l̲i̲e̲s̲ ̲{̲X̲?̲ ̲:̲=̲ ̲T̲}̲ ̲∈̲ ̲σ̲ᵢ̲ ̲t̲o̲ ̲G̲ᵢ̲.̲ ̲A̲s̲ ̲X̲?̲κ̲ ̲=̲ ̲T̲κ̲,̲ ̲G̲ᵢ̲₊̲₁̲κ̲ ̲=̲ ̲G̲ᵢ̲κ̲.̲  
-̲ ̲*R̲e̲d̲u̲c̲e̲* ̲r̲e̲d̲u̲c̲e̲s̲ ̲A̲ ̲∈̲ ̲G̲ᵢ̲ ̲w̲i̲t̲h̲ ̲a̲ ̲c̲l̲a̲u̲s̲e̲ ̲r̲e̲n̲a̲m̲e̲d̲ ̲t̲o̲ ̲H̲ ̲`:̲-̲` ̲B̲,̲ ̲b̲y̲ ̲t̲h̲e̲ ̲w̲r̲i̲t̲e̲r̲ ̲m̲g̲u̲ ̲σ̲̲̂,̲ ̲a̲n̲d̲ ̲G̲ᵢ̲₊̲₁̲ ̲=̲ ̲(̲G̲ᵢ̲ ̲∖̲ ̲{̲A̲}̲)̲ ̲∪̲ ̲B̲η̲,̲ ̲w̲i̲t̲h̲ ̲η̲ ̲a̲s̲ ̲i̲n̲ ̲D̲e̲f̲i̲n̲i̲t̲i̲o̲n̲ ̲(̲c̲G̲L̲P̲ ̲T̲r̲a̲n̲s̲i̲t̲i̲o̲n̲ ̲S̲y̲s̲t̲e̲m̲)̲.̲ ̲L̲e̲t̲ ̲κ̲'̲ ̲b̲e̲ ̲t̲h̲e̲ ̲s̲u̲b̲s̲t̲i̲t̲u̲t̲i̲o̲n̲ ̲w̲i̲t̲h̲ ̲X̲κ̲'̲ ̲=̲ ̲X̲?̲κ̲'̲ ̲=̲ ̲T̲κ̲ ̲f̲o̲r̲ ̲e̲v̲e̲r̲y̲ ̲X̲ ̲:̲=̲ ̲T̲ ̲∈̲ ̲σ̲̲̂ ̲w̲h̲e̲r̲e̲ ̲X̲ ̲o̲c̲c̲u̲r̲s̲ ̲i̲n̲ ̲H̲,̲ ̲a̲n̲d̲ ̲w̲i̲t̲h̲ ̲V̲κ̲'̲ ̲=̲ ̲V̲κ̲ ̲f̲o̲r̲ ̲e̲v̲e̲r̲y̲ ̲o̲t̲h̲e̲r̲ ̲v̲a̲r̲i̲a̲b̲l̲e̲ ̲V̲.̲ ̲T̲h̲e̲n̲ ̲(̲T̲η̲)̲κ̲ ̲=̲ ̲T̲κ̲'̲ ̲f̲o̲r̲ ̲e̲v̲e̲r̲y̲ ̲t̲e̲r̲m̲ ̲T̲ ̲i̲n̲ ̲w̲h̲i̲c̲h̲ ̲n̲o̲ ̲w̲r̲i̲t̲e̲r̲ ̲o̲f̲ ̲H̲ ̲t̲h̲a̲t̲ ̲σ̲̲̂ ̲a̲s̲s̲i̲g̲n̲s̲ ̲o̲c̲c̲u̲r̲s̲,̲ ̲a̲s̲ ̲i̲n̲ ̲B̲ ̲a̲n̲d̲ ̲i̲n̲ ̲t̲h̲e̲ ̲t̲e̲r̲m̲s̲ ̲t̲h̲a̲t̲ ̲σ̲̲̂ ̲a̲s̲s̲i̲g̲n̲s̲ ̲t̲o̲ ̲t̲h̲e̲ ̲w̲r̲i̲t̲e̲r̲s̲ ̲o̲f̲ ̲A̲,̲ ̲b̲y̲ ̲S̲O̲ ̲o̲f̲ ̲t̲h̲e̲ ̲c̲l̲a̲u̲s̲e̲.̲ ̲W̲e̲ ̲h̲a̲v̲e̲ ̲H̲κ̲'̲ ̲=̲ ̲A̲κ̲:̲ ̲t̲e̲r̲m̲ ̲m̲a̲t̲c̲h̲i̲n̲g̲ ̲(̲D̲e̲f̲i̲n̲i̲t̲i̲o̲n̲ ̲(̲T̲e̲r̲m̲ ̲M̲a̲t̲c̲h̲i̲n̲g̲)̲)̲ ̲w̲a̲l̲k̲s̲ ̲A̲ ̲a̲n̲d̲ ̲H̲ ̲j̲o̲i̲n̲t̲l̲y̲ ̲t̲o̲ ̲p̲o̲s̲i̲t̲i̲o̲n̲s̲ ̲o̲f̲ ̲t̲w̲o̲ ̲k̲i̲n̲d̲s̲.̲ ̲W̲h̲e̲r̲e̲ ̲a̲ ̲w̲r̲i̲t̲e̲r̲ ̲X̲ ̲o̲f̲ ̲H̲ ̲f̲a̲c̲e̲s̲ ̲a̲ ̲t̲e̲r̲m̲ ̲T̲ ̲o̲f̲ ̲A̲,̲ ̲X̲κ̲'̲ ̲=̲ ̲T̲κ̲.̲ ̲W̲h̲e̲r̲e̲ ̲a̲ ̲w̲r̲i̲t̲e̲r̲ ̲Y̲ ̲o̲f̲ ̲A̲ ̲f̲a̲c̲e̲s̲ ̲a̲ ̲t̲e̲r̲m̲ ̲T̲ ̲o̲f̲ ̲H̲,̲ ̲{̲Y̲?̲ ̲:̲=̲ ̲T̲η̲}̲ ̲∈̲ ̲σ̲ᵢ̲₊̲₁̲,̲ ̲s̲o̲ ̲Y̲κ̲ ̲=̲ ̲(̲T̲η̲)̲κ̲ ̲=̲ ̲T̲κ̲'̲.̲ ̲S̲o̲ ̲(̲A̲ ̲`:̲-̲` ̲B̲η̲)̲κ̲/̲?̲ ̲=̲ ̲(̲H̲ ̲`:̲-̲` ̲B̲)̲κ̲'̲/̲?̲,̲ ̲a̲n̲ ̲i̲n̲s̲t̲a̲n̲c̲e̲ ̲o̲f̲ ̲a̲ ̲c̲l̲a̲u̲s̲e̲ ̲o̲f̲ ̲P̲/̲?̲.̲ ̲R̲e̲s̲o̲l̲v̲i̲n̲g̲ ̲i̲t̲ ̲w̲i̲t̲h̲ ̲(̲G̲₀̲ ̲`:̲-̲` ̲G̲ᵢ̲)̲κ̲/̲?̲,̲ ̲a̲ ̲l̲o̲g̲i̲c̲a̲l̲ ̲c̲o̲n̲s̲e̲q̲u̲e̲n̲c̲e̲ ̲o̲f̲ ̲P̲/̲?̲ ̲b̲y̲ ̲t̲h̲e̲ ̲i̲n̲d̲u̲c̲t̲i̲o̲n̲ ̲h̲y̲p̲o̲t̲h̲e̲s̲i̲s̲,̲ ̲o̲n̲ ̲A̲κ̲/̲?̲ ̲g̲i̲v̲e̲s̲ ̲(̲G̲₀̲ ̲`:̲-̲` ̲G̲ᵢ̲₊̲₁̲)̲κ̲/̲?̲.̲  

## 18. The GLP paper, cGLP Proofs, Proof of SO Preservation  (finding 2, 9)

~~**Proof.**~~  
~~By induction on the length of the run. The base case is immediate: G₀ satisfies SO by assumption.~~  
~~For the inductive step, assume G satisfies SO and consider a transition (G, σ) → (G', σ'):~~  
~~- *Reduce transition*: Goal A ∈ G reduces with clause C = (H :- B) via writer mgu σ̂, yielding G' = (G ∖ {A}) ∪ B(σ̂?)⋆. Since C satisfies SRSW, it satisfies SO. Since C is renamed apart from G, the variables in B are fresh. σ̂ binds the writers of H to pairwise disjoint subterms of A and the writers of A to pairwise disjoint subterms of H, a writer of H occurs nowhere in B and its reader at most once in C (by SO of C), and a reader of a writer of A occurs at most once in G (by SO of G), so B(σ̂?)⋆ satisfies SO, and no variable of A occurs in G ∖ {A} (by SO of G). Since G ∖ {A} satisfies SO, B satisfies SO, and no variable of B occurs in G (by renaming apart), G' satisfies SO.~~  
~~- *Communicate transition*: G' = G{X? := T} with {X? := T} ∈ σ. Since G satisfies SO, X? occurs at most once in G. Replacing that occurrence by T, which satisfies SO (Definition (Substitutions and Assignments)), preserves SO provided no variable of T occurs elsewhere in G. A variable occurs in at most one term σ assigns: a clause variable occurs once in its clause, and matching binds the writers of a head to pairwise disjoint subterms of the goal. A variable of an assigned term enters a goal only by the Communicate of that assignment, since a Reduce brings into the goal the variables of a clause renamed apart, which by the proper run condition (Definition (cGLP Proper Run, Outcome)) are new to the configuration, and variables of the reduced goal, which it removes. So no variable of T occurs in G, and G' satisfies SO.~~  

**P̲r̲o̲o̲f̲.̲**  
B̲y̲ ̲i̲n̲d̲u̲c̲t̲i̲o̲n̲ ̲o̲n̲ ̲t̲h̲e̲ ̲l̲e̲n̲g̲t̲h̲ ̲o̲f̲ ̲t̲h̲e̲ ̲r̲u̲n̲.̲ ̲A̲n̲ ̲a̲s̲s̲i̲g̲n̲m̲e̲n̲t̲ ̲o̲f̲ ̲σ̲ ̲i̲s̲ ̲*p̲e̲n̲d̲i̲n̲g̲* ̲a̲t̲ ̲a̲ ̲c̲o̲n̲f̲i̲g̲u̲r̲a̲t̲i̲o̲n̲ ̲(̲G̲,̲ ̲σ̲)̲ ̲o̲f̲ ̲t̲h̲e̲ ̲r̲u̲n̲ ̲i̲f̲ ̲n̲o̲ ̲C̲o̲m̲m̲u̲n̲i̲c̲a̲t̲e̲ ̲b̲e̲f̲o̲r̲e̲ ̲i̲t̲ ̲h̲a̲s̲ ̲a̲p̲p̲l̲i̲e̲d̲ ̲t̲h̲e̲ ̲a̲s̲s̲i̲g̲n̲m̲e̲n̲t̲.̲ ̲W̲e̲ ̲s̲h̲o̲w̲ ̲f̲o̲r̲ ̲e̲v̲e̲r̲y̲ ̲c̲o̲n̲f̲i̲g̲u̲r̲a̲t̲i̲o̲n̲:̲  
1̲.̲ ̲e̲v̲e̲r̲y̲ ̲v̲a̲r̲i̲a̲b̲l̲e̲ ̲o̲c̲c̲u̲r̲s̲ ̲a̲t̲ ̲m̲o̲s̲t̲ ̲o̲n̲c̲e̲ ̲i̲n̲ ̲G̲ ̲a̲n̲d̲ ̲t̲h̲e̲ ̲t̲e̲r̲m̲s̲ ̲o̲f̲ ̲t̲h̲e̲ ̲p̲e̲n̲d̲i̲n̲g̲ ̲a̲s̲s̲i̲g̲n̲m̲e̲n̲t̲s̲ ̲o̲f̲ ̲σ̲,̲ ̲t̲a̲k̲e̲n̲ ̲t̲o̲g̲e̲t̲h̲e̲r̲;̲ ̲a̲n̲d̲  
2̲.̲ ̲n̲o̲ ̲w̲r̲i̲t̲e̲r̲ ̲t̲h̲a̲t̲ ̲a̲ ̲R̲e̲d̲u̲c̲e̲ ̲h̲a̲s̲ ̲a̲s̲s̲i̲g̲n̲e̲d̲,̲ ̲a̲n̲d̲ ̲n̲o̲ ̲r̲e̲a̲d̲e̲r̲ ̲w̲h̲o̲s̲e̲ ̲a̲s̲s̲i̲g̲n̲m̲e̲n̲t̲ ̲a̲ ̲C̲o̲m̲m̲u̲n̲i̲c̲a̲t̲e̲ ̲h̲a̲s̲ ̲a̲p̲p̲l̲i̲e̲d̲,̲ ̲o̲c̲c̲u̲r̲s̲ ̲i̲n̲ ̲t̲h̲e̲m̲.̲  
A̲t̲ ̲t̲h̲e̲ ̲i̲n̲i̲t̲i̲a̲l̲ ̲c̲o̲n̲f̲i̲g̲u̲r̲a̲t̲i̲o̲n̲,̲ ̲G̲₀̲ ̲s̲a̲t̲i̲s̲f̲i̲e̲s̲ ̲S̲O̲ ̲b̲y̲ ̲a̲s̲s̲u̲m̲p̲t̲i̲o̲n̲ ̲a̲n̲d̲ ̲σ̲₀̲ ̲i̲s̲ ̲e̲m̲p̲t̲y̲.̲ ̲C̲o̲n̲s̲i̲d̲e̲r̲ ̲a̲ ̲t̲r̲a̲n̲s̲i̲t̲i̲o̲n̲ ̲(̲G̲,̲ ̲σ̲)̲ ̲→̲ ̲(̲G̲'̲,̲ ̲σ̲'̲)̲:̲  
-̲ ̲*R̲e̲d̲u̲c̲e̲ ̲t̲r̲a̲n̲s̲i̲t̲i̲o̲n̲*:̲ ̲G̲o̲a̲l̲ ̲A̲ ̲∈̲ ̲G̲ ̲r̲e̲d̲u̲c̲e̲s̲ ̲w̲i̲t̲h̲ ̲t̲h̲e̲ ̲c̲l̲a̲u̲s̲e̲ ̲C̲ ̲=̲ ̲(̲H̲ ̲:̲-̲ ̲B̲)̲,̲ ̲r̲e̲n̲a̲m̲e̲d̲ ̲a̲p̲a̲r̲t̲ ̲f̲r̲o̲m̲ ̲G̲ ̲a̲n̲d̲ ̲σ̲,̲ ̲v̲i̲a̲ ̲w̲r̲i̲t̲e̲r̲ ̲m̲g̲u̲ ̲σ̲̲̂,̲ ̲y̲i̲e̲l̲d̲i̲n̲g̲ ̲G̲'̲ ̲=̲ ̲(̲G̲ ̲∖̲ ̲{̲A̲}̲)̲ ̲∪̲ ̲B̲η̲ ̲a̲n̲d̲ ̲t̲h̲e̲ ̲n̲e̲w̲ ̲a̲s̲s̲i̲g̲n̲m̲e̲n̲t̲s̲ ̲Y̲?̲ ̲:̲=̲ ̲T̲η̲,̲ ̲w̲h̲i̲c̲h̲ ̲a̲r̲e̲ ̲p̲e̲n̲d̲i̲n̲g̲.̲ ̲σ̲̲̂ ̲a̲s̲s̲i̲g̲n̲s̲ ̲t̲o̲ ̲t̲h̲e̲ ̲w̲r̲i̲t̲e̲r̲s̲ ̲o̲f̲ ̲H̲ ̲p̲a̲i̲r̲w̲i̲s̲e̲ ̲d̲i̲s̲j̲o̲i̲n̲t̲ ̲s̲u̲b̲t̲e̲r̲m̲s̲ ̲o̲f̲ ̲A̲,̲ ̲a̲n̲d̲ ̲t̲o̲ ̲t̲h̲e̲ ̲w̲r̲i̲t̲e̲r̲s̲ ̲o̲f̲ ̲A̲ ̲p̲a̲i̲r̲w̲i̲s̲e̲ ̲d̲i̲s̲j̲o̲i̲n̲t̲ ̲s̲u̲b̲t̲e̲r̲m̲s̲ ̲T̲ ̲o̲f̲ ̲H̲.̲ ̲A̲ ̲v̲a̲r̲i̲a̲b̲l̲e̲ ̲o̲f̲ ̲C̲ ̲o̲c̲c̲u̲r̲s̲ ̲a̲t̲ ̲m̲o̲s̲t̲ ̲o̲n̲c̲e̲ ̲i̲n̲ ̲B̲ ̲a̲n̲d̲ ̲t̲h̲e̲s̲e̲ ̲t̲e̲r̲m̲s̲ ̲T̲ ̲t̲o̲g̲e̲t̲h̲e̲r̲,̲ ̲b̲y̲ ̲S̲O̲ ̲o̲f̲ ̲C̲.̲ ̲A̲ ̲v̲a̲r̲i̲a̲b̲l̲e̲ ̲o̲f̲ ̲A̲ ̲o̲c̲c̲u̲r̲s̲ ̲i̲n̲ ̲a̲t̲ ̲m̲o̲s̲t̲ ̲o̲n̲e̲ ̲o̲f̲ ̲t̲h̲e̲ ̲v̲a̲l̲u̲e̲s̲ ̲t̲h̲a̲t̲ ̲η̲ ̲a̲p̲p̲l̲i̲e̲s̲,̲ ̲a̲n̲d̲ ̲t̲h̲e̲ ̲r̲e̲a̲d̲e̲r̲ ̲t̲h̲a̲t̲ ̲t̲h̲i̲s̲ ̲v̲a̲l̲u̲e̲ ̲r̲e̲p̲l̲a̲c̲e̲s̲ ̲o̲c̲c̲u̲r̲s̲ ̲a̲t̲ ̲m̲o̲s̲t̲ ̲o̲n̲c̲e̲ ̲i̲n̲ ̲B̲ ̲a̲n̲d̲ ̲t̲h̲e̲ ̲t̲e̲r̲m̲s̲ ̲T̲.̲ ̲S̲o̲ ̲e̲v̲e̲r̲y̲ ̲v̲a̲r̲i̲a̲b̲l̲e̲ ̲o̲c̲c̲u̲r̲s̲ ̲a̲t̲ ̲m̲o̲s̲t̲ ̲o̲n̲c̲e̲ ̲i̲n̲ ̲B̲η̲ ̲a̲n̲d̲ ̲t̲h̲e̲ ̲t̲e̲r̲m̲s̲ ̲T̲η̲ ̲t̲o̲g̲e̲t̲h̲e̲r̲.̲ ̲I̲f̲ ̲i̲t̲ ̲i̲s̲ ̲a̲ ̲v̲a̲r̲i̲a̲b̲l̲e̲ ̲o̲f̲ ̲C̲,̲ ̲i̲t̲ ̲o̲c̲c̲u̲r̲s̲ ̲n̲o̲w̲h̲e̲r̲e̲ ̲i̲n̲ ̲G̲ ̲a̲n̲d̲ ̲σ̲,̲ ̲b̲y̲ ̲t̲h̲e̲ ̲r̲e̲n̲a̲m̲i̲n̲g̲.̲ ̲I̲f̲ ̲i̲t̲ ̲i̲s̲ ̲a̲ ̲v̲a̲r̲i̲a̲b̲l̲e̲ ̲o̲f̲ ̲A̲,̲ ̲i̲t̲ ̲o̲c̲c̲u̲r̲s̲,̲ ̲b̲y̲ ̲(̲1̲)̲,̲ ̲n̲o̲w̲h̲e̲r̲e̲ ̲i̲n̲ ̲G̲ ̲∖̲ ̲{̲A̲}̲ ̲a̲n̲d̲ ̲t̲h̲e̲ ̲t̲e̲r̲m̲s̲ ̲o̲f̲ ̲t̲h̲e̲ ̲a̲s̲s̲i̲g̲n̲m̲e̲n̲t̲s̲ ̲t̲h̲a̲t̲ ̲w̲e̲r̲e̲ ̲p̲e̲n̲d̲i̲n̲g̲.̲ ̲T̲h̲i̲s̲ ̲g̲i̲v̲e̲s̲ ̲(̲1̲)̲.̲ ̲A̲ ̲w̲r̲i̲t̲e̲r̲ ̲t̲h̲a̲t̲ ̲σ̲̲̂ ̲a̲s̲s̲i̲g̲n̲s̲ ̲o̲c̲c̲u̲r̲s̲ ̲o̲n̲c̲e̲ ̲i̲n̲ ̲A̲ ̲o̲r̲ ̲o̲n̲c̲e̲ ̲i̲n̲ ̲H̲,̲ ̲o̲u̲t̲s̲i̲d̲e̲ ̲t̲h̲e̲ ̲s̲u̲b̲t̲e̲r̲m̲s̲ ̲t̲h̲a̲t̲ ̲σ̲̲̂ ̲a̲s̲s̲i̲g̲n̲s̲,̲ ̲s̲o̲ ̲i̲t̲ ̲d̲o̲e̲s̲ ̲n̲o̲t̲ ̲o̲c̲c̲u̲r̲ ̲a̲f̲t̲e̲r̲ ̲t̲h̲e̲ ̲R̲e̲d̲u̲c̲e̲,̲ ̲a̲n̲d̲ ̲w̲i̲t̲h̲ ̲t̲h̲e̲ ̲r̲e̲n̲a̲m̲i̲n̲g̲ ̲t̲h̲i̲s̲ ̲g̲i̲v̲e̲s̲ ̲(̲2̲)̲.̲  
-̲ ̲*C̲o̲m̲m̲u̲n̲i̲c̲a̲t̲e̲ ̲t̲r̲a̲n̲s̲i̲t̲i̲o̲n̲*:̲ ̲G̲'̲ ̲=̲ ̲G̲{̲X̲?̲ ̲:̲=̲ ̲T̲}̲ ̲w̲i̲t̲h̲ ̲{̲X̲?̲ ̲:̲=̲ ̲T̲}̲ ̲∈̲ ̲σ̲.̲ ̲S̲i̲n̲c̲e̲ ̲X̲?̲ ̲o̲c̲c̲u̲r̲s̲ ̲i̲n̲ ̲G̲,̲ ̲t̲h̲e̲ ̲a̲s̲s̲i̲g̲n̲m̲e̲n̲t̲ ̲i̲s̲ ̲p̲e̲n̲d̲i̲n̲g̲,̲ ̲b̲y̲ ̲(̲2̲)̲,̲ ̲a̲n̲d̲,̲ ̲b̲y̲ ̲(̲1̲)̲,̲ ̲X̲?̲ ̲o̲c̲c̲u̲r̲s̲ ̲o̲n̲c̲e̲ ̲i̲n̲ ̲G̲ ̲a̲n̲d̲ ̲n̲o̲t̲ ̲i̲n̲ ̲T̲,̲ ̲a̲n̲d̲ ̲n̲o̲ ̲v̲a̲r̲i̲a̲b̲l̲e̲ ̲o̲f̲ ̲T̲ ̲o̲c̲c̲u̲r̲s̲ ̲i̲n̲ ̲G̲ ̲o̲r̲ ̲i̲n̲ ̲t̲h̲e̲ ̲t̲e̲r̲m̲ ̲o̲f̲ ̲a̲n̲o̲t̲h̲e̲r̲ ̲p̲e̲n̲d̲i̲n̲g̲ ̲a̲s̲s̲i̲g̲n̲m̲e̲n̲t̲.̲ ̲T̲h̲e̲ ̲C̲o̲m̲m̲u̲n̲i̲c̲a̲t̲e̲ ̲p̲u̲t̲s̲ ̲T̲ ̲i̲n̲ ̲t̲h̲e̲ ̲p̲l̲a̲c̲e̲ ̲o̲f̲ ̲X̲?̲ ̲a̲n̲d̲ ̲t̲h̲e̲ ̲a̲s̲s̲i̲g̲n̲m̲e̲n̲t̲ ̲i̲s̲ ̲n̲o̲ ̲l̲o̲n̲g̲e̲r̲ ̲p̲e̲n̲d̲i̲n̲g̲,̲ ̲s̲o̲ ̲(̲1̲)̲ ̲a̲n̲d̲ ̲(̲2̲)̲ ̲h̲o̲l̲d̲.̲  
B̲y̲ ̲(̲1̲)̲,̲ ̲G̲ ̲s̲a̲t̲i̲s̲f̲i̲e̲s̲ ̲S̲O̲.̲ ̲B̲y̲ ̲(̲2̲)̲,̲ ̲a̲ ̲w̲r̲i̲t̲e̲r̲ ̲i̲s̲ ̲a̲s̲s̲i̲g̲n̲e̲d̲ ̲a̲t̲ ̲m̲o̲s̲t̲ ̲o̲n̲c̲e̲,̲ ̲s̲o̲ ̲σ̲ ̲i̲s̲ ̲a̲ ̲r̲e̲a̲d̲e̲r̲s̲ ̲s̲u̲b̲s̲t̲i̲t̲u̲t̲i̲o̲n̲ ̲(̲D̲e̲f̲i̲n̲i̲t̲i̲o̲n̲ ̲(̲S̲u̲b̲s̲t̲i̲t̲u̲t̲i̲o̲n̲s̲ ̲a̲n̲d̲ ̲A̲s̲s̲i̲g̲n̲m̲e̲n̲t̲s̲)̲)̲.̲  

## 19. The GLP paper, cGLP Proofs, Proof of Monotonicity  (finding 3)

**Proof.**  
Suppose ~~goal A can reduce~~ t̲h̲e̲ ̲G̲L̲P̲ ̲r̲e̲d̲u̲c̲t̲i̲o̲n̲ ̲o̲f̲ ̲g̲o̲a̲l̲ ̲A̲ with clause C s̲u̲c̲c̲e̲e̲d̲s̲ at step i, meaning ~~the writer mgu of~~ t̲h̲a̲t̲ A and the head H of (a renaming of) C ~~succeeds.~~ h̲a̲v̲e̲ ̲a̲ ̲w̲r̲i̲t̲e̲r̲ ̲m̲g̲u̲.̲ Consider what can change between steps i and j > i:  
- *Reduce transitions on other goals*: These do not affect A directly. By SO, no other goal shares a writer with A, so no other reduction can assign a writer in A.  
- *Communicate transitions*: These instantiate readers, not writers. A Communicate transition X? := T may instantiate a reader X? ∈ A, yielding A' = A{X? := T}. We show ~~A' can still reduce with C:~~ t̲h̲a̲t̲ ̲t̲h̲e̲ ̲G̲L̲P̲ ̲r̲e̲d̲u̲c̲t̲i̲o̲n̲ ̲o̲f̲ ̲A̲'̲ ̲w̲i̲t̲h̲ ̲C̲ ̲s̲u̲c̲c̲e̲e̲d̲s̲:̲  
  The original writer mgu ~~succeeded, meaning at~~ e̲x̲i̲s̲t̲s̲,̲ ̲s̲o̲ ̲H̲ ̲h̲a̲d̲ ̲a̲ ̲w̲r̲i̲t̲e̲r̲ ̲Y̲ ̲a̲t̲ ̲t̲h̲e̲ position p where X? occurred in A, ~~H had a writer Y at position p, yielding assignment Y := X?;~~ o̲r̲ ̲a̲b̲o̲v̲e̲ ̲i̲t̲,̲ ̲a̲s̲s̲i̲g̲n̲e̲d̲ ̲t̲h̲e̲ ̲s̲u̲b̲t̲e̲r̲m̲ ̲o̲f̲ ̲A̲ ̲t̲h̲e̲r̲e̲;̲ a reader or a non-variable term of H at position p would have caused failure or suspension, ~~respectively, contradicting the success of the writer mgu.~~ r̲e̲s̲p̲e̲c̲t̲i̲v̲e̲l̲y̲.̲  
  After the Communicate transition, A' has T at position p. The ~~clause C (renamed apart from A') has a fresh writer Y' at position p. The writer mgu now yields Y' := T, which succeeds.~~ w̲r̲i̲t̲e̲r̲ ̲Y̲'̲ ̲o̲f̲ ̲t̲h̲e̲ ̲c̲l̲a̲u̲s̲e̲ ̲C̲,̲ ̲r̲e̲n̲a̲m̲e̲d̲ ̲a̲p̲a̲r̲t̲ ̲f̲r̲o̲m̲ ̲A̲'̲,̲ ̲i̲s̲ ̲a̲s̲s̲i̲g̲n̲e̲d̲ ̲t̲h̲e̲ ̲s̲u̲b̲t̲e̲r̲m̲ ̲o̲f̲ ̲A̲'̲ ̲a̲t̲ ̲t̲h̲e̲ ̲p̲o̲s̲i̲t̲i̲o̲n̲ ̲o̲f̲ ̲Y̲,̲ ̲a̲n̲d̲ ̲t̲h̲e̲ ̲r̲e̲s̲t̲ ̲o̲f̲ ̲t̲h̲e̲ ̲m̲a̲t̲c̲h̲i̲n̲g̲ ̲i̲s̲ ̲u̲n̲c̲h̲a̲n̲g̲e̲d̲.̲ ̲S̲o̲ ̲A̲'̲ ̲a̲n̲d̲ ̲t̲h̲e̲ ̲h̲e̲a̲d̲ ̲h̲a̲v̲e̲ ̲a̲ ̲w̲r̲i̲t̲e̲r̲ ̲m̲g̲u̲.̲  
- *Reduce transition on A*: If A itself is reduced at some step k with i < k ≤ j, then an instance of A has been reduced, satisfying the proposition.  
Thus, if A has not been reduced by step j, the G̲L̲P̲ ̲r̲e̲d̲u̲c̲t̲i̲o̲n̲ ̲o̲f̲ ̲t̲h̲e̲ (possibly instantiated) goal A' at step j ~~can still reduce with a fresh renaming of C.~~ w̲i̲t̲h̲ ̲C̲ ̲s̲u̲c̲c̲e̲e̲d̲s̲.̲ ̲S̲o̲ ̲t̲h̲e̲r̲e̲ ̲i̲s̲ ̲a̲ ̲f̲i̲r̲s̲t̲ ̲c̲l̲a̲u̲s̲e̲ ̲f̲o̲r̲ ̲w̲h̲i̲c̲h̲ ̲t̲h̲e̲ ̲G̲L̲P̲ ̲r̲e̲d̲u̲c̲t̲i̲o̲n̲ ̲o̲f̲ ̲A̲'̲ ̲s̲u̲c̲c̲e̲e̲d̲s̲,̲ ̲C̲ ̲o̲r̲ ̲a̲ ̲c̲l̲a̲u̲s̲e̲ ̲b̲e̲f̲o̲r̲e̲ ̲i̲t̲,̲ ̲a̲n̲d̲ ̲R̲e̲d̲u̲c̲e̲ ̲i̲s̲ ̲e̲n̲a̲b̲l̲e̲d̲ ̲f̲o̲r̲ ̲A̲'̲.̲  

## 20. The GLP paper, cGLP Proofs, Proof of SO Preservation with Guards  (finding 14, 25)

**Proof.**  
Let a Reduce transition reduce A with the renamed guarded clause H `:-` G `|` B via writer mgu ~~σ̂.~~ σ̲̲̂,̲ ̲w̲i̲t̲h̲ ̲η̲ ̲a̲s̲ ̲i̲n̲ ̲D̲e̲f̲i̲n̲i̲t̲i̲o̲n̲ ̲(̲G̲L̲P̲ ̲R̲e̲d̲u̲c̲t̲i̲o̲n̲ ̲o̲f̲ ̲a̲ ̲G̲u̲a̲r̲d̲e̲d̲ ̲C̲l̲a̲u̲s̲e̲)̲,̲ ̲a̲n̲d̲ ̲l̲e̲t̲ ̲D̲ ̲b̲e̲ ̲t̲h̲e̲ ̲d̲e̲f̲i̲n̲e̲d̲ ̲g̲u̲a̲r̲d̲s̲ ̲o̲f̲ ̲G̲.̲ For each ground-guarded writer X, the success of ~~Gσ̂? implies that X?σ̂?~~ G̲η̲ ̲i̲m̲p̲l̲i̲e̲s̲ ̲t̲h̲a̲t̲ ̲X̲?̲η̲ is ground (Definition (Ground Position, Ground-Guarded Writer)). So θ̄ = θ ∪ θ?, with θ the restriction of ~~(σ̂?)⋆~~ σ̲̲̂ to the ground-guarded writers, is a ground instantiation of the clause, and (H `:-` D̲,̲ B)θ̄ satisfies SO (Definition (Ground Instantiation, SRSW of a Guarded Clause)). A and Hθ̄ have the writer mgu ~~σ̂'~~ obtained from σ̂ by removing the ~~bindings~~ a̲s̲s̲i̲g̲n̲m̲e̲n̲t̲s̲ of the ground-guarded writers and applying θ̄ to its terms, and ~~B(σ̂?)⋆ = (Bθ̄)(σ̂'?)⋆.~~ i̲t̲ ̲g̲i̲v̲e̲s̲ ̲t̲h̲e̲ ̲s̲a̲m̲e̲ ̲v̲a̲l̲u̲e̲s̲ ̲t̲o̲ ̲t̲h̲e̲ ̲r̲e̲s̲t̲ ̲o̲f̲ ̲t̲h̲e̲ ̲c̲l̲a̲u̲s̲e̲.̲ So the transition is the Reduce of A with the clause (H `:-` ~~B)θ̄, which satisfies SO, and a~~ D̲ ̲|̲ ̲B̲)̲θ̲̲̄.̲ ̲A̲ guard that is not defined adds no variable to the ~~configuration;~~ c̲o̲n̲f̲i̲g̲u̲r̲a̲t̲i̲o̲n̲,̲ ̲a̲n̲d̲ ̲w̲h̲e̲r̲e̲ ̲D̲ ̲i̲s̲ ̲e̲m̲p̲t̲y̲ the proof of Proposition (SO Preservation) applies. A defined ~~guard's τ̂ assigns writers of the clause, and writers in the values of its readers, terms of a unit clause renamed apart,~~ g̲u̲a̲r̲d̲ ̲g̲ ̲o̲f̲ ̲D̲θ̲̲̄η̲ ̲i̲s̲ ̲r̲e̲d̲u̲c̲e̲d̲ ̲a̲s̲ ̲a̲ ̲g̲o̲a̲l̲ ̲i̲s̲,̲ ̲w̲i̲t̲h̲ ̲i̲t̲s̲ ̲u̲n̲i̲t̲ ̲c̲l̲a̲u̲s̲e̲,̲ which satisfies SO and ~~whose variables are fresh; so B(σ̂ ∪ τ̂)?⋆ satisfies SO as B(σ̂?)⋆ does, and~~ h̲a̲s̲ ̲f̲r̲e̲s̲h̲ ̲v̲a̲r̲i̲a̲b̲l̲e̲s̲,̲ ̲a̲n̲d̲ ̲i̲t̲ ̲o̲c̲c̲u̲r̲s̲ ̲o̲n̲c̲e̲ ̲w̲i̲t̲h̲ ̲B̲,̲ ̲b̲y̲ ̲S̲O̲.̲ ̲S̲o̲ ̲t̲h̲e̲ ̲s̲t̲e̲p̲ ̲o̲f̲ ̲t̲h̲a̲t̲ ̲p̲r̲o̲o̲f̲ ̲f̲o̲r̲ ̲R̲e̲d̲u̲c̲e̲ ̲a̲p̲p̲l̲i̲e̲s̲ ̲t̲o̲ ̲g̲:̲ ̲e̲v̲e̲r̲y̲ ̲v̲a̲r̲i̲a̲b̲l̲e̲ ̲o̲c̲c̲u̲r̲s̲ ̲a̲t̲ ̲m̲o̲s̲t̲ ̲o̲n̲c̲e̲ ̲i̲n̲ ̲B̲ ̲a̲n̲d̲ ̲t̲h̲e̲ ̲t̲e̲r̲m̲s̲ ̲o̲f̲ the assignments of ~~τ̂ to the~~ g̲,̲ ̲t̲a̲k̲e̲n̲ ̲t̲o̲g̲e̲t̲h̲e̲r̲,̲ ̲a̲n̲d̲ ̲n̲o̲ ̲w̲r̲i̲t̲e̲r̲ ̲t̲h̲a̲t̲ ̲i̲s̲ ̲a̲s̲s̲i̲g̲n̲e̲d̲ ̲o̲c̲c̲u̲r̲s̲ ̲i̲n̲ ̲t̲h̲e̲m̲.̲ ̲T̲h̲e̲ ̲a̲s̲s̲i̲g̲n̲m̲e̲n̲t̲s̲ ̲o̲f̲ ̲g̲ ̲t̲o̲ ̲w̲r̲i̲t̲e̲r̲s̲ ̲o̲f̲ ̲t̲h̲e̲ ̲c̲l̲a̲u̲s̲e̲ ̲a̲r̲e̲ ̲t̲h̲e̲n̲ ̲a̲p̲p̲l̲i̲e̲d̲ ̲t̲o̲ ̲B̲ ̲a̲n̲d̲ ̲t̲o̲ ̲t̲h̲e̲ ̲t̲e̲r̲m̲s̲ ̲o̲f̲ ̲t̲h̲e̲ ̲n̲e̲w̲ ̲a̲s̲s̲i̲g̲n̲m̲e̲n̲t̲s̲,̲ ̲a̲n̲d̲ ̲t̲h̲o̲s̲e̲ ̲t̲o̲ writers of A are ~~communicated as those of σ̂ are, each to the one occurrence of its reader.~~ p̲e̲n̲d̲i̲n̲g̲.̲  

## 21. The GLP paper, maGLP Proofs, Proof of maGLP SO Preservation  (finding 20)

~~**Proof.**~~  
~~Reduce p preserves SO at agent p by the same argument as cGLP SO Preservation (Proposition (SO Preservation)), restricted to agent p's resolvent. Communicate p to q removes {X? := T} from σₚ (no change to Gₚ) and applies {X? := T} to G_q. The substitution preserves SO in G_q provided no variable of T occurs in G_q; this holds as in the cGLP case: a variable occurs in at most one assigned term, and enters a goal only by the Communicate of that assignment. For Cold-call p to q, the message `msg`(q,X) is transferred from p's network output stream to q's network input stream. The writers in X are no longer reachable from p's resolvent after advancing (the resolvent has iterated past the consumed stream element), so they occur only in q's resolvent. Input p adds {X? := T} to σₚ and changes no goal; the variables of T are fresh, so they occur in no goal until the Communicate of that assignment, which is the cGLP case. SO is preserved.~~  

**P̲r̲o̲o̲f̲.̲**  
B̲y̲ ̲i̲n̲d̲u̲c̲t̲i̲o̲n̲ ̲o̲n̲ ̲t̲h̲e̲ ̲l̲e̲n̲g̲t̲h̲ ̲o̲f̲ ̲t̲h̲e̲ ̲r̲u̲n̲,̲ ̲a̲s̲ ̲f̲o̲r̲ ̲c̲G̲L̲P̲ ̲(̲P̲r̲o̲p̲o̲s̲i̲t̲i̲o̲n̲ ̲(̲S̲O̲ ̲P̲r̲e̲s̲e̲r̲v̲a̲t̲i̲o̲n̲)̲)̲,̲ ̲w̲e̲ ̲s̲h̲o̲w̲ ̲w̲i̲t̲h̲ ̲t̲h̲e̲ ̲s̲t̲a̲t̲e̲m̲e̲n̲t̲ ̲t̲h̲a̲t̲ ̲n̲o̲ ̲w̲r̲i̲t̲e̲r̲ ̲t̲h̲a̲t̲ ̲w̲a̲s̲ ̲a̲s̲s̲i̲g̲n̲e̲d̲,̲ ̲a̲n̲d̲ ̲n̲o̲ ̲r̲e̲a̲d̲e̲r̲ ̲w̲h̲o̲s̲e̲ ̲a̲s̲s̲i̲g̲n̲m̲e̲n̲t̲ ̲w̲a̲s̲ ̲c̲o̲m̲m̲u̲n̲i̲c̲a̲t̲e̲d̲,̲ ̲o̲c̲c̲u̲r̲s̲ ̲i̲n̲ ̲t̲h̲e̲ ̲g̲o̲a̲l̲s̲ ̲o̲f̲ ̲t̲h̲e̲ ̲a̲g̲e̲n̲t̲s̲ ̲a̲n̲d̲ ̲t̲h̲e̲ ̲t̲e̲r̲m̲s̲ ̲o̲f̲ ̲t̲h̲e̲i̲r̲ ̲r̲e̲a̲d̲e̲r̲s̲ ̲s̲u̲b̲s̲t̲i̲t̲u̲t̲i̲o̲n̲s̲.̲ ̲I̲n̲ ̲t̲h̲e̲ ̲i̲n̲i̲t̲i̲a̲l̲ ̲c̲o̲n̲f̲i̲g̲u̲r̲a̲t̲i̲o̲n̲ ̲e̲a̲c̲h̲ ̲o̲c̲c̲u̲r̲r̲e̲n̲c̲e̲ ̲o̲f̲ ̲`_̲` ̲i̲s̲ ̲a̲ ̲v̲a̲r̲i̲a̲b̲l̲e̲ ̲o̲f̲ ̲i̲t̲s̲ ̲o̲w̲n̲.̲ ̲S̲t̲a̲r̲t̲ ̲p̲ ̲p̲u̲t̲s̲ ̲t̲h̲e̲ ̲p̲a̲i̲r̲s̲ ̲o̲f̲ ̲f̲o̲u̲r̲ ̲f̲r̲e̲s̲h̲ ̲v̲a̲r̲i̲a̲b̲l̲e̲s̲,̲ ̲e̲a̲c̲h̲ ̲v̲a̲r̲i̲a̲b̲l̲e̲ ̲o̲f̲ ̲t̲h̲e̲m̲ ̲o̲n̲c̲e̲,̲ ̲a̲n̲d̲ ̲t̲h̲e̲ ̲a̲g̲e̲n̲t̲s̲ ̲h̲a̲v̲e̲ ̲d̲i̲s̲j̲o̲i̲n̲t̲ ̲v̲a̲r̲i̲a̲b̲l̲e̲s̲ ̲(̲D̲e̲f̲i̲n̲i̲t̲i̲o̲n̲ ̲(̲V̲a̲r̲i̲a̲b̲l̲e̲s̲ ̲o̲f̲ ̲a̲n̲ ̲A̲g̲e̲n̲t̲)̲)̲.̲ ̲R̲e̲d̲u̲c̲e̲ ̲p̲ ̲i̲s̲ ̲t̲h̲e̲ ̲R̲e̲d̲u̲c̲e̲ ̲o̲f̲ ̲t̲h̲a̲t̲ ̲p̲r̲o̲o̲f̲:̲ ̲t̲h̲e̲ ̲v̲a̲r̲i̲a̲b̲l̲e̲s̲ ̲o̲f̲ ̲t̲h̲e̲ ̲r̲e̲n̲a̲m̲e̲d̲ ̲c̲l̲a̲u̲s̲e̲ ̲o̲c̲c̲u̲r̲ ̲i̲n̲ ̲n̲o̲ ̲c̲o̲n̲f̲i̲g̲u̲r̲a̲t̲i̲o̲n̲ ̲b̲e̲f̲o̲r̲e̲ ̲i̲t̲,̲ ̲s̲i̲n̲c̲e̲ ̲t̲h̲e̲ ̲r̲u̲n̲ ̲i̲s̲ ̲p̲r̲o̲p̲e̲r̲.̲ ̲C̲o̲m̲m̲u̲n̲i̲c̲a̲t̲e̲ ̲p̲ ̲t̲o̲ ̲q̲ ̲r̲e̲m̲o̲v̲e̲s̲ ̲{̲X̲?̲ ̲:̲=̲ ̲T̲}̲ ̲f̲r̲o̲m̲ ̲σ̲ₚ̲ ̲a̲n̲d̲ ̲p̲u̲t̲s̲ ̲T̲ ̲i̲n̲ ̲t̲h̲e̲ ̲p̲l̲a̲c̲e̲ ̲o̲f̲ ̲X̲?̲ ̲i̲n̲ ̲G̲_̲q̲,̲ ̲i̲t̲s̲ ̲o̲n̲e̲ ̲o̲c̲c̲u̲r̲r̲e̲n̲c̲e̲.̲ ̲C̲o̲l̲d̲-̲c̲a̲l̲l̲ ̲p̲ ̲t̲o̲ ̲q̲ ̲m̲o̲v̲e̲s̲ ̲`m̲s̲g̲`(̲q̲,̲T̲)̲ ̲f̲r̲o̲m̲ ̲t̲h̲e̲ ̲g̲o̲a̲l̲ ̲`n̲e̲t̲w̲o̲r̲k̲` ̲o̲f̲ ̲p̲ ̲t̲o̲ ̲t̲h̲e̲ ̲a̲s̲s̲i̲g̲n̲m̲e̲n̲t̲ ̲o̲f̲ ̲N̲'̲?̲ ̲i̲n̲ ̲σ̲_̲q̲,̲ ̲i̲n̲ ̲w̲h̲i̲c̲h̲ ̲t̲h̲e̲ ̲f̲r̲e̲s̲h̲ ̲N̲'̲'̲?̲ ̲o̲c̲c̲u̲r̲s̲ ̲o̲n̲c̲e̲,̲ ̲a̲n̲d̲ ̲r̲e̲p̲l̲a̲c̲e̲s̲ ̲t̲h̲e̲ ̲o̲n̲e̲ ̲o̲c̲c̲u̲r̲r̲e̲n̲c̲e̲ ̲o̲f̲ ̲N̲'̲ ̲b̲y̲ ̲N̲'̲'̲.̲ ̲I̲n̲p̲u̲t̲ ̲p̲ ̲r̲e̲p̲l̲a̲c̲e̲s̲ ̲t̲h̲e̲ ̲o̲n̲e̲ ̲o̲c̲c̲u̲r̲r̲e̲n̲c̲e̲ ̲o̲f̲ ̲X̲ ̲b̲y̲ ̲a̲ ̲t̲e̲r̲m̲ ̲w̲i̲t̲h̲ ̲t̲h̲e̲ ̲p̲a̲i̲r̲e̲d̲ ̲v̲a̲r̲i̲a̲b̲l̲e̲s̲ ̲o̲f̲ ̲T̲,̲ ̲a̲n̲d̲ ̲a̲d̲d̲s̲ ̲{̲X̲?̲ ̲:̲=̲ ̲T̲}̲ ̲t̲o̲ ̲σ̲ₚ̲;̲ ̲t̲h̲e̲ ̲v̲a̲r̲i̲a̲b̲l̲e̲s̲ ̲o̲f̲ ̲T̲ ̲a̲r̲e̲ ̲f̲r̲e̲s̲h̲.̲ ̲S̲o̲ ̲t̲h̲e̲ ̲t̲w̲o̲ ̲c̲l̲a̲i̲m̲s̲ ̲h̲o̲l̲d̲ ̲a̲f̲t̲e̲r̲ ̲e̲a̲c̲h̲ ̲t̲r̲a̲n̲s̲a̲c̲t̲i̲o̲n̲.̲  

## 22. The GLP paper, maGLP Proofs, Proof of maGLP Computation is Deduction  (finding 18, 19)

~~**Proof.**~~  
~~Let r = c⁰ → c¹ → ⋯ → cⁿ be a finite proper maGLP run over P and M, with cᵏₚ = (Gᵏₚ, σᵏₚ) for p ∈ P. We construct a proper cGLP run r̂ of Lᵣ such that, after simulating the k-th maGLP step, the goal of r̂ contains ⋃_{p ∈ P} Gᵏₚ and its substitution contains ⋃_{p ∈ P} σᵏₚ.~~  
~~The initial goal of Lᵣ is ⋃_{p ∈ P} G⁰ₚ together with the `network` goal and the `person`ₚ goals. It satisfies SO: within each agent's initial goal every variable occurs once, the agents' initial goals are variable-disjoint, the variables of each agent's being its own (Definition (Variables of an Agent)), and each agent's network-channel variables are paired one-for-one with those of the `network` goal, and its person-channel variables with those of its `person`ₚ goal. Hence by SO Preservation (Proposition (SO Preservation)) every goal of r̂ satisfies SO. We simulate each maGLP transaction.~~  
~~*Reduce p.* The step is a cGLP Reduce of some A ∈ Gᵏₚ with a clause C ∈ M ⊆ M'ᵣ. Since Gᵏₚ is part of the goal of r̂ and C ∈ M'ᵣ, and r is acyclic, the identical reduction is a cGLP Reduce step of Lᵣ, updating the goal and the substitution exactly as in maGLP and leaving the other agents' goals and the `network` and `person` goals untouched.~~  
~~*Input p.* The step adds {X? := T} to σᵏₚ, X the writer of the tail of p's person input stream or a writer in a message p put on its person output stream. In Lᵣ the `person`ₚ goal holds X: the input stream's tail from the initial goal, and a message's writer once a Communicate delivers the message to it, which r̂ takes first where r has not. The clause of `person`ₚ for this input has T at the position of X, so the Reduce of the `person`ₚ goal with it has the writer mgu {X := T}, adding {X? := T} to the substitution of r̂, as in maGLP; r is finite, so `person`ₚ has a clause per input.~~  
~~*Communicate p to q.* Here {X? := T} ∈ σᵏₚ and X? occurs in Gᵏ_q. Both lie in the substitution and the goal of r̂, so the cGLP Communicate applying {X? := T} is a step of Lᵣ; as X? occurs once in the goal, it instantiates exactly the occurrence in q's goal, as in maGLP. The maGLP step removes {X? := T} from σᵏₚ whereas the cGLP rule retains it, but X? then occurs nowhere, so neither any subsequent goal nor the outcome is affected. When p = q the transaction is unary and is itself a cGLP Communicate step of Lᵣ.~~  
~~*Cold-call p to q.* The network output stream of cᵏₚ has a new message `msg`(q, X), and the step adds `msg`(q, X) to the network input stream of cᵏ_q. In Lᵣ the `network` goal consumes `msg`(q, X) from p's network output stream and places `msg`(q, X) on q's network input stream, routing by the network-switch technique, generalised to P. This is a bounded sequence of cGLP steps of Lᵣ — a Communicate delivering `msg`(q, X) to the `network` goal, the Reduce of the routing clause, and a Communicate placing `msg`(q, X) on q's network input stream — after which `msg`(q, X) occurs on that stream, as in maGLP.~~  
~~Each maGLP step is simulated by cGLP transitions of Lᵣ, so r̂ is a run of Lᵣ. Reduce introduces only variables renamed apart, Input only fresh variables, and Communicate none, so r̂ inherits properness from r. By cGLP Computation is Deduction (Proposition (cGLP Computation is Deduction)) applied to Lᵣ over M'ᵣ, the outcome of r̂ is a logical consequence of M'ᵣ/?.~~  

**P̲r̲o̲o̲f̲.̲**  
L̲e̲t̲ ̲κ̲ ̲b̲e̲ ̲σ̲ᵣ̲⋆̲ ̲a̲p̲p̲l̲i̲e̲d̲ ̲t̲o̲ ̲i̲t̲s̲ ̲f̲i̲x̲e̲d̲ ̲p̲o̲i̲n̲t̲,̲ ̲s̲o̲ ̲t̲h̲a̲t̲ ̲X̲?̲κ̲ ̲=̲ ̲X̲κ̲ ̲=̲ ̲T̲κ̲ ̲f̲o̲r̲ ̲e̲v̲e̲r̲y̲ ̲a̲s̲s̲i̲g̲n̲m̲e̲n̲t̲ ̲{̲X̲?̲ ̲:̲=̲ ̲T̲}̲ ̲t̲h̲a̲t̲ ̲a̲ ̲t̲r̲a̲n̲s̲a̲c̲t̲i̲o̲n̲ ̲o̲f̲ ̲r̲ ̲a̲d̲d̲s̲,̲ ̲a̲n̲d̲ ̲l̲e̲t̲ ̲G̲ᵏ̲ₚ̲ ̲b̲e̲ ̲t̲h̲e̲ ̲g̲o̲a̲l̲s̲ ̲o̲f̲ ̲p̲ ̲i̲n̲ ̲t̲h̲e̲ ̲k̲-̲t̲h̲ ̲c̲o̲n̲f̲i̲g̲u̲r̲a̲t̲i̲o̲n̲ ̲o̲f̲ ̲r̲,̲ ̲w̲i̲t̲h̲o̲u̲t̲ ̲`p̲e̲r̲s̲o̲n̲` ̲a̲n̲d̲ ̲`n̲e̲t̲w̲o̲r̲k̲`.̲ ̲I̲f̲ ̲r̲ ̲h̲a̲s̲ ̲n̲o̲ ̲S̲t̲a̲r̲t̲ ̲p̲,̲ ̲t̲h̲e̲n̲ ̲G̲ₚ̲ ̲=̲ ̲G̲'̲ₚ̲,̲ ̲a̲n̲d̲ ̲t̲h̲e̲ ̲c̲l̲a̲i̲m̲ ̲h̲o̲l̲d̲s̲.̲ ̲O̲t̲h̲e̲r̲w̲i̲s̲e̲ ̲G̲ₚ̲ ̲=̲ ̲G̲ⁱ̲ₚ̲,̲ ̲w̲h̲e̲r̲e̲ ̲t̲h̲e̲ ̲i̲-̲t̲h̲ ̲c̲o̲n̲f̲i̲g̲u̲r̲a̲t̲i̲o̲n̲ ̲i̲s̲ ̲t̲h̲e̲ ̲o̲n̲e̲ ̲a̲f̲t̲e̲r̲ ̲S̲t̲a̲r̲t̲ ̲p̲.̲ ̲W̲e̲ ̲s̲h̲o̲w̲ ̲b̲y̲ ̲i̲n̲d̲u̲c̲t̲i̲o̲n̲ ̲o̲n̲ ̲k̲ ̲≥̲ ̲i̲ ̲t̲h̲a̲t̲ ̲(̲G̲ₚ̲ ̲`:̲-̲` ̲G̲ᵏ̲ₚ̲)̲κ̲/̲?̲ ̲i̲s̲ ̲a̲ ̲l̲o̲g̲i̲c̲a̲l̲ ̲c̲o̲n̲s̲e̲q̲u̲e̲n̲c̲e̲ ̲o̲f̲ ̲M̲/̲?̲,̲ ̲a̲s̲ ̲i̲n̲ ̲t̲h̲e̲ ̲p̲r̲o̲o̲f̲ ̲o̲f̲ ̲P̲r̲o̲p̲o̲s̲i̲t̲i̲o̲n̲ ̲(̲c̲G̲L̲P̲ ̲C̲o̲m̲p̲u̲t̲a̲t̲i̲o̲n̲ ̲i̲s̲ ̲D̲e̲d̲u̲c̲t̲i̲o̲n̲)̲.̲ ̲A̲ ̲R̲e̲d̲u̲c̲e̲ ̲p̲ ̲i̲s̲ ̲t̲h̲e̲ ̲R̲e̲d̲u̲c̲e̲ ̲o̲f̲ ̲t̲h̲a̲t̲ ̲p̲r̲o̲o̲f̲,̲ ̲a̲n̲d̲ ̲a̲ ̲C̲o̲m̲m̲u̲n̲i̲c̲a̲t̲e̲ ̲t̲o̲ ̲p̲ ̲f̲r̲o̲m̲ ̲a̲n̲y̲ ̲a̲g̲e̲n̲t̲ ̲i̲s̲ ̲i̲t̲s̲ ̲C̲o̲m̲m̲u̲n̲i̲c̲a̲t̲e̲:̲ ̲i̲t̲ ̲r̲e̲p̲l̲a̲c̲e̲s̲ ̲X̲?̲ ̲b̲y̲ ̲T̲,̲ ̲w̲i̲t̲h̲ ̲X̲?̲κ̲ ̲=̲ ̲T̲κ̲.̲ ̲N̲o̲ ̲o̲t̲h̲e̲r̲ ̲t̲r̲a̲n̲s̲a̲c̲t̲i̲o̲n̲ ̲c̲h̲a̲n̲g̲e̲s̲ ̲G̲ᵏ̲ₚ̲:̲ ̲C̲o̲l̲d̲-̲c̲a̲l̲l̲ ̲a̲n̲d̲ ̲I̲n̲p̲u̲t̲ ̲c̲h̲a̲n̲g̲e̲ ̲t̲h̲e̲ ̲g̲o̲a̲l̲s̲ ̲`n̲e̲t̲w̲o̲r̲k̲` ̲a̲n̲d̲ ̲`p̲e̲r̲s̲o̲n̲` ̲a̲n̲d̲ ̲t̲h̲e̲ ̲r̲e̲a̲d̲e̲r̲s̲ ̲s̲u̲b̲s̲t̲i̲t̲u̲t̲i̲o̲n̲s̲.̲  

## 23. The GLP paper, Grassroots Proofs, Proof of maGLP is Grassroots  (finding 8, 18)

**Proof.**  
Let M name no agent and use cold calls, and ℱ be the maGLP protocol over M. By Theorem (Transactions-Based Grassroots), it suffices to show that ℱ is a transactions-based protocol with input over a contained set of transactions, that it satisfies the condition of Proposition (Obliviousness Condition with Input), and that it is interactive.  
*Transactions-based with input*: Let R be the S̲t̲a̲r̲t̲,̲ Reduce, Communicate and Cold-call transactions of Definition (Multiagent GLP) over every finite set of agents, I its Input transactions, and ∼ the maGLP transaction equivalence. Every participant of every transaction changes its state, so distinct transactions have disjoint closures (Section (Multiagent Transition Systems)). A transaction among agents of P between configurations of S(P)^P is over S(P), so ℱ(P), the maGLP transition system over P and M restricted to S(P)^P, is (S(P)^P, {s₀}^P, R(P)↑P ∪ I(P)↑P, ∼↑P), and ℱ is the protocol over R, S, ∼ and input I.  
*Contained*: Let t ∈ R have participants Q ⊆ P and source in S(P)^Q. Every agent occurring in the target of t occurs in its source or in M: S̲t̲a̲r̲t̲ ̲p̲ ̲p̲u̲t̲s̲ ̲g̲o̲a̲l̲s̲ ̲i̲n̲ ̲w̲h̲i̲c̲h̲ ̲n̲o̲ ̲a̲g̲e̲n̲t̲ ̲o̲c̲c̲u̲r̲s̲;̲ Reduce p replaces a goal by the body of a clause of M renamed apart, instantiated by a writer mgu whose terms are subterms of the goal and the clause; Communicate p to q moves a term of σₚ into G_q; Cold-call p to q moves `msg`(q, ~~X) from p's network output stream to q's network input stream.~~ T̲)̲ ̲f̲r̲o̲m̲ ̲t̲h̲e̲ ̲g̲o̲a̲l̲ ̲`n̲e̲t̲w̲o̲r̲k̲` ̲o̲f̲ ̲p̲ ̲t̲o̲ ̲a̲n̲ ̲a̲s̲s̲i̲g̲n̲m̲e̲n̲t̲ ̲o̲f̲ ̲σ̲_̲q̲.̲ As M names no agent, the target is in S(P)^Q, and t ∈ R(P).  
*Obliviousness condition*: A class whose transactions have participants spanning both P and P' is one of Communicate or Cold-call transactions between some p ∈ P and q ∈ P'. In an interleaving of correct runs of ℱ(P) and ℱ(P'), the state of p is a state of the run of ℱ(P), in S(P), so no message `msg`(q, ~~X) is on p's network output stream,~~ T̲)̲ ̲i̲s̲ ̲i̲n̲ ̲t̲h̲e̲ ̲g̲o̲a̲l̲ ̲`n̲e̲t̲w̲o̲r̲k̲` ̲o̲f̲ ̲p̲,̲ and Cold-call p to q is not enabled. Communicate p to q requires p and q to share a variable pair. The variables at the agents of P in a run of ℱ(P) are in ⋃_{p ∈ P}𝒱̂ₚ: those ~~of the initial state at p,~~ S̲t̲a̲r̲t̲ ̲p̲ ̲p̲u̲t̲s̲,̲ those Reduce p renames into and those Input p writes are in 𝒱̂ₚ (Definition (Multiagent GLP)), and Communicate and Cold-call move variables among the agents of P. Likewise for P', and the two unions are disjoint (Definition (Variables of an Agent)), so Communicate p to q is not enabled. The condition of Proposition (Obliviousness Condition with Input) is satisfied.  
*Interactivity*: Let Q ⊂ Π, P, P' ⊆ Q be disjoint and nonempty, r̂ a prefix of a correct run of ℱ(Q) containing no interaction between P and P', p ∈ P and q ∈ P'. p̲ ̲a̲n̲d̲ ̲q̲ ̲h̲a̲v̲e̲ ̲h̲a̲d̲ ̲n̲o̲ ̲i̲n̲t̲e̲r̲a̲c̲t̲i̲o̲n̲ ̲i̲n̲ ̲r̲̲̂.̲ As M uses cold calls, r̂ ~~extends, by an Input p writing a term in which q occurs and by Reduce p and Communicate p to p transactions,~~ e̲x̲t̲e̲n̲d̲s̲ to a finite safe run of ℱ(Q) at whose last configuration Cold-call p to q is enabled; extend it by that Cold-call. The Cold-call changes the states of p and q, and p's step is not a transition of ℱ({p}), its source naming q ∉ {p}; so it is an interaction between p and q (Definition (Interaction, Interactive Run)), and hence between P and P'. The result is a finite safe run of ℱ(Q) having r̂ as a prefix and containing an interaction between P and P', and by Lemma (Extension) it is a prefix of a correct run of ℱ(Q). Hence ℱ is interactive.  

## 24. The GLP paper, Grassroots Proofs, Proof of The Social Graph is Grassroots  (finding 8)

**Proof.**  
The social graph program names no agent: its constants are message tags, and an agent's own identity and its friends' reach it through the person channel and the network. It uses cold ~~calls: in every state, the person's `connect(Target)` request naming an agent is followed by the reduction of~~ c̲a̲l̲l̲s̲.̲ ̲T̲h̲e̲ ̲i̲n̲p̲u̲t̲ ̲s̲t̲r̲e̲a̲m̲ ̲o̲f̲ ̲t̲h̲e̲ ̲p̲e̲r̲s̲o̲n̲ ̲o̲f̲ ̲p̲ ̲n̲e̲v̲e̲r̲ ̲e̲n̲d̲s̲ ̲(̲D̲e̲f̲i̲n̲i̲t̲i̲o̲n̲ ̲(̲M̲u̲l̲t̲i̲a̲g̲e̲n̲t̲ ̲G̲L̲P̲)̲)̲,̲ ̲a̲n̲d̲ ̲t̲h̲e̲ ̲`a̲g̲e̲n̲t̲` ̲g̲o̲a̲l̲ ̲o̲f̲ ̲p̲ ̲t̲a̲k̲e̲s̲ ̲e̲a̲c̲h̲ ̲o̲f̲ ̲i̲t̲s̲ ̲m̲e̲s̲s̲a̲g̲e̲s̲,̲ ̲t̲h̲e̲ ̲l̲a̲s̲t̲ ̲c̲l̲a̲u̲s̲e̲ ̲f̲o̲r̲ ̲t̲h̲e̲ ̲s̲t̲r̲e̲a̲m̲ ̲t̲a̲k̲i̲n̲g̲ ̲e̲v̲e̲r̲y̲ ̲m̲e̲s̲s̲a̲g̲e̲ ̲t̲h̲a̲t̲ ̲n̲o̲ ̲o̲t̲h̲e̲r̲ ̲c̲l̲a̲u̲s̲e̲ ̲t̲a̲k̲e̲s̲.̲ ̲A̲ ̲m̲e̲s̲s̲a̲g̲e̲ ̲t̲h̲a̲t̲ ̲w̲a̲i̲t̲s̲ ̲f̲o̲r̲ ̲a̲ ̲v̲a̲l̲u̲e̲ ̲w̲a̲i̲t̲s̲ ̲f̲o̲r̲ ̲o̲n̲e̲ ̲o̲f̲ ̲t̲h̲e̲ ̲p̲e̲r̲s̲o̲n̲'̲s̲,̲ ̲w̲h̲i̲c̲h̲ ̲I̲n̲p̲u̲t̲ ̲p̲ ̲w̲r̲i̲t̲e̲s̲.̲ ̲S̲o̲ ̲e̲v̲e̲r̲y̲ ̲f̲i̲n̲i̲t̲e̲ ̲r̲u̲n̲ ̲e̲x̲t̲e̲n̲d̲s̲,̲ ̲b̲y̲ ̲S̲t̲a̲r̲t̲ ̲p̲ ̲a̲n̲d̲ ̲S̲t̲a̲r̲t̲ ̲q̲ ̲i̲f̲ ̲i̲t̲ ̲h̲a̲s̲ ̲t̲h̲e̲m̲ ̲n̲o̲t̲,̲ ̲b̲y̲ ̲t̲h̲e̲ ̲I̲n̲p̲u̲t̲ ̲p̲ ̲o̲f̲ ̲`m̲s̲g̲`(̲p̲e̲r̲s̲o̲n̲,̲ ̲p̲,̲ ̲c̲o̲n̲n̲e̲c̲t̲(̲q̲)̲)̲ ̲a̲n̲d̲ ̲b̲y̲ ̲R̲e̲d̲u̲c̲e̲ ̲p̲ ̲a̲n̲d̲ ̲C̲o̲m̲m̲u̲n̲i̲c̲a̲t̲e̲ ̲p̲ ̲t̲o̲ ̲p̲ ̲t̲r̲a̲n̲s̲a̲c̲t̲i̲o̲n̲s̲,̲ ̲t̲o̲ ̲o̲n̲e̲ ̲i̲n̲ ̲w̲h̲i̲c̲h̲ ̲p̲ ̲h̲a̲s̲ ̲r̲e̲d̲u̲c̲e̲d̲ the clause of Section (The Grassroots Social Graph) ~~that sends `msg`(Target, intro(Id,~~ f̲o̲r̲ ̲t̲h̲i̲s̲ ̲m̲e̲s̲s̲a̲g̲e̲,̲ ̲w̲h̲i̲c̲h̲ ̲s̲e̲n̲d̲s̲ ̲`m̲s̲g̲`(̲q̲,̲ ̲i̲n̲t̲r̲o̲(̲p̲,̲ Resp)) on the network output stream, ~~at which Cold-call to `Target` is~~ a̲n̲d̲ ̲t̲h̲e̲ ̲m̲e̲s̲s̲a̲g̲e̲ ̲i̲s̲ ̲i̲n̲ ̲t̲h̲e̲ ̲g̲o̲a̲l̲ ̲`n̲e̲t̲w̲o̲r̲k̲` ̲o̲f̲ ̲p̲.̲ ̲C̲o̲l̲d̲-̲c̲a̲l̲l̲ ̲p̲ ̲t̲o̲ ̲q̲ ̲i̲s̲ ̲t̲h̲e̲n̲ enabled. By Theorem (maGLP grassroots), it is grassroots.  


# IGLP

## 25. IGLP, Implementations, Definition (Implementation)  (finding 11, 21)

**Definition (Implementation).**  
Given two transition systems TS = (C, c₀, T, ∼) (the *specification*) and TS' = (C', c'₀, T', ∼'), an *implementation of TS by TS'* is a function τ ~~: C' → C where τ(c'₀) =~~ f̲r̲o̲m̲ ̲t̲h̲e̲ ̲f̲i̲n̲i̲t̲e̲ ̲r̲u̲n̲s̲ ̲o̲f̲ ̲T̲S̲'̲ ̲t̲o̲ ̲C̲,̲ ̲w̲h̲e̲r̲e̲ ̲τ̲ ̲m̲a̲p̲s̲ ̲t̲h̲e̲ ̲r̲u̲n̲ ̲c̲'̲₀̲ ̲w̲i̲t̲h̲ ̲n̲o̲ ̲t̲r̲a̲n̲s̲i̲t̲i̲o̲n̲ ̲t̲o̲ c₀, in which case the pair (TS', τ) is referred to as *an implementation of TS*.  
Given a ~~computation r' = c'₁ → c'₂~~ r̲u̲n̲ ̲r̲'̲ ̲=̲ ̲c̲'̲₀̲ ̲→̲ ̲c̲'̲₁̲ → … of TS', ~~an~~ l̲e̲t̲ ̲r̲'̲ᵢ̲ ̲b̲e̲ ̲i̲t̲s̲ ̲p̲r̲e̲f̲i̲x̲ ̲t̲h̲a̲t̲ ̲e̲n̲d̲s̲ ̲a̲t̲ ̲c̲'̲ᵢ̲.̲ ̲A̲n̲ *image* of r' under τ is a ~~computation~~ r̲u̲n̲ of TS that is the concatenation, for i = ~~1, 2,~~ 0̲,̲ ̲1̲,̲ …, of a safe computation of TS from ~~τ(c'ᵢ) to τ(c'ᵢ₊₁),~~ τ̲(̲r̲'̲ᵢ̲)̲ ̲t̲o̲ ̲τ̲(̲r̲'̲ᵢ̲₊̲₁̲)̲,̲ empty if the two are equal, in which case the transition c'ᵢ → c'ᵢ₊₁ is a *stutter*.  

## 26. IGLP, Implementations, paragraph  (finding 11, 21)

The implementation mapping τ (written σ in [shapiro2021multiagent, Lewis and Shapiro ~~2026];~~ 2̲0̲2̲6̲]̲,̲ ̲w̲h̲e̲r̲e̲ ̲i̲t̲ ̲i̲s̲ ̲a̲ ̲f̲u̲n̲c̲t̲i̲o̲n̲ ̲o̲f̲ ̲t̲h̲e̲ ̲l̲a̲s̲t̲ ̲c̲o̲n̲f̲i̲g̲u̲r̲a̲t̲i̲o̲n̲ ̲o̲f̲ ̲t̲h̲e̲ ̲r̲u̲n̲;̲ we keep σ for substitutions) need not preserve transitions: an implementation transition ~~c' → d'~~ may be a ~~stutter (τ(c') = τ(d')),~~ s̲t̲u̲t̲t̲e̲r̲,̲ or several consecutive specification transitions may correspond to it. Correctness of the implementation is captured by the conditions of Definition (Correct Implementation), which depend in turn on the outcome function defined above.  

## 27. IGLP, GLP Syntax and Operational Semantics, Definition (Substitutions and Assignments)  (finding 9, 14, 15)

**Definition (Substitutions and Assignments [GLP]).**  
A GLP *writer assignment* is a term of the form X := T, X∈𝒱, T∉𝒱, satisfying SO. Similarly, a GLP *reader assignment* is a term of the form X? := T, X?∈𝒱?, T∉𝒱, ~~satisfying~~ w̲h̲e̲r̲e̲ ̲T̲ ̲s̲a̲t̲i̲s̲f̲i̲e̲s̲ SO. A *writers (readers) substitution* σ is the substitution implied by a set of writer (reader) assignments ~~that jointly satisfy SO.~~ t̲o̲ ̲d̲i̲s̲t̲i̲n̲c̲t̲ ̲w̲r̲i̲t̲e̲r̲s̲ ̲(̲r̲e̲a̲d̲e̲r̲s̲)̲.̲ Given a writers assignment X := T, its *readers counterpart* is X? := T, and given a writers substitution σ, its *readers counterpart* σ? is the readers substitution defined by X?σ? = Xσ. Given a reader assignment X? := T, its *writers counterpart* is X := T, and given a readers substitution σ, its *writers counterpart* σ! is the writers substitution defined by Xσ! = X?σ. The *pair completion* of a readers substitution σ is σ⋆ = σ ∪ σ!, applied to a fixed point; σ is *acyclic* if it has ~~one, and a writers substitution is acyclic if its readers counterpart is.~~ o̲n̲e̲.̲  

## 28. IGLP, GLP Syntax and Operational Semantics, Definition (cGLP Transition System)  (finding 2, 9, 10, 14, 15)

**Definition (cGLP Transition System [GLP]).**  
Given a GLP program P, an *asynchronous resolvent* over P is a pair (G, σ) where G ∈ ~~𝒢̂(P)~~ 𝒢̲̲̂(̲P̲)̲,̲ ̲e̲a̲c̲h̲ ̲u̲n̲i̲t̲ ̲g̲o̲a̲l̲ ̲o̲f̲ ̲G̲ ̲h̲a̲v̲i̲n̲g̲ ̲i̲t̲s̲ ̲i̲d̲e̲n̲t̲i̲f̲i̲e̲r̲ ̲(̲D̲e̲f̲i̲n̲i̲t̲i̲o̲n̲ ̲(̲G̲o̲a̲l̲ ̲I̲d̲e̲n̲t̲i̲t̲y̲)̲)̲,̲ and σ is a readers substitution.  
A transition system cGLP = (𝒞, c₀, 𝒯, ∼) is a *cGLP transition system* over P and initial goal G₀ satisfying SO if:  
1. 𝒞 is the set of all asynchronous resolvents over P  
2. c₀ = (G₀, ∅)  
3. 𝒯 is the set of all transitions (G, σ) → (G', σ') satisfying either:  
  (a) **Reduce:** there exists a unit goal A ∈ G such that C ∈ P is the first clause for which the GLP reduction of A with ~~C~~ C̲,̲ ̲r̲e̲n̲a̲m̲e̲d̲ ̲a̲p̲a̲r̲t̲ ̲f̲r̲o̲m̲ ̲G̲ ̲a̲n̲d̲ ̲σ̲,̲ succeeds with result (B, σ̂), ~~σ̂ is acyclic,~~ G' = (G ∖ {A}) ∪ ~~B(σ̂?)⋆,~~ B̲η̲,̲ and σ' = σ ~~∘ τ is acyclic, where τ~~ ∪̲ ̲{̲Y̲?̲ ̲:̲=̲ ̲T̲η̲ ̲|̲ ̲Y̲ ̲:̲=̲ ̲T̲ ̲∈̲ ̲σ̲̲̂,̲ ̲Y̲ ̲o̲c̲c̲u̲r̲s̲ ̲i̲n̲ ̲A̲}̲,̲ ̲w̲h̲e̲r̲e̲ ̲η̲ is the restriction of ~~(σ̂?)⋆~~ σ̲̲̂?̲ to the readers of the writers of ~~A.~~ t̲h̲e̲ ̲c̲l̲a̲u̲s̲e̲.̲  
  (b) **Communicate:** {X? := T} ∈ σ, X?∈ G, G' = G{X? := T}, and σ' = σ.  
4. ∼, the *cGLP transition equivalence*, relates t₁ ∼ t₂ iff either both are Reduce transitions reducing the same goal (by identity, Definition (Goal Identity)) with the same clause, or both are Communicate transitions applying the counterpart of the same writer assignment to the same goal (by identity)  

## 29. IGLP, GLP Syntax and Operational Semantics, Definition (Proper Run, Outcome)  (finding 15, 22)

**Definition (Proper Run, Outcome [GLP]).**  
T̲h̲e̲ ̲*v̲a̲r̲i̲a̲b̲l̲e̲s̲ ̲o̲f̲ ̲a̲ ̲c̲o̲n̲f̲i̲g̲u̲r̲a̲t̲i̲o̲n̲* ̲(̲G̲,̲σ̲)̲ ̲a̲r̲e̲ ̲t̲h̲o̲s̲e̲ ̲o̲f̲ ̲G̲ ̲a̲n̲d̲ ̲o̲f̲ ̲σ̲,̲ ̲i̲t̲s̲ ̲r̲e̲a̲d̲e̲r̲s̲ ̲a̲n̲d̲ ̲t̲h̲e̲ ̲t̲e̲r̲m̲s̲ ̲a̲s̲s̲i̲g̲n̲e̲d̲ ̲t̲o̲ ̲t̲h̲e̲m̲.̲ A cGLP run r: (G₀,σ₀) → ⋯ → (Gₙ, σₙ) is *proper* if for any 1≤ i< n, a variable ~~that occurs in Gᵢ₊₁ but not in Gᵢ also does not occur in any Gⱼ, j<i. If proper, the *outcome* of r~~ o̲f̲ ̲(̲G̲ᵢ̲₊̲₁̲,̲σ̲ᵢ̲₊̲₁̲)̲ ̲t̲h̲a̲t̲ ̲i̲s̲ ̲n̲o̲t̲ ̲o̲n̲e̲ ̲o̲f̲ ̲(̲G̲ᵢ̲,̲σ̲ᵢ̲)̲ ̲i̲s̲ ̲n̲o̲t̲ ̲o̲n̲e̲ ̲o̲f̲ ̲a̲n̲y̲ ̲(̲G̲ⱼ̲,̲σ̲ⱼ̲)̲,̲ ̲j̲<̲i̲.̲ ̲T̲h̲e̲ ̲*o̲u̲t̲c̲o̲m̲e̲* ̲o̲f̲ ̲a̲ ̲p̲r̲o̲p̲e̲r̲ ̲r̲u̲n̲ ̲w̲i̲t̲h̲ ̲σ̲ₙ̲ ̲a̲c̲y̲c̲l̲i̲c̲ is (G₀ `:-` Gₙ)σₙ⋆.  

## 30. IGLP, GLP Syntax and Operational Semantics, Lemma (Disjoint Substitution Commutativity), deleted  (finding 4)

~~**Lemma (Disjoint Substitution Commutativity).**~~  
~~Let σ̂₁ and σ̂₂ be writers substitutions produced by two cGLP Reduce transitions on distinct goals A₁ and A₂ in the same run. Then σ̂₁ and σ̂₂ assign disjoint sets of variables, and σ̂₁ ∘ σ̂₂ = σ̂₂ ∘ σ̂₁.~~  

## 31. IGLP, GLP Syntax and Operational Semantics, Proof of Disjoint Substitution Commutativity, deleted  (finding 4)

~~**Proof.**~~  
~~By the SO invariant, each writer occurs at most once in the goal multiset G. Since A₁ ≠ A₂ are distinct goals, they have disjoint writers. Each Reduce assigns only writers from its reduced goal (by Definition (Writer MGU)). Therefore σ̂₁ and σ̂₂ have disjoint domains. Substitutions with disjoint domains commute.~~  

## 32. IGLP, GLP Syntax and Operational Semantics, Lemma (Reduction Set Determines Outcome), deleted  (finding 4)

~~**Lemma (Reduction Set Determines Outcome).**~~  
~~Let r₁ and r₂ be two proper cGLP runs from (G₀, ∅) that perform pairwise equivalent sets of Reduce transitions—for each reduction of a goal (by identity) with a clause in r₁, there is an equivalent reduction in r₂, and vice versa. Then r₁ and r₂ have the same outcome.~~  

## 33. IGLP, GLP Syntax and Operational Semantics, Proof of Reduction Set Determines Outcome, deleted  (finding 4)

~~**Proof.**~~  
~~Let r₁ perform reductions in order R_π₁(1), …, R_π₁(k) and r₂ in order R_π₂(1), …, R_π₂(k) for permutations π₁, π₂, where Rᵢ and the corresponding reduction in the other run are equivalent (same goal by identity, same clause).~~  
~~Since each writer mgu assigns only writers (Definition (Substitutions and Assignments)), equivalent Reduce transitions produce the same writer mgu σ̂ᵢ regardless of which reader substitutions have been applied. By Lemma (Disjoint Substitution Commutativity), these substitutions have disjoint domains and commute. Therefore:~~  
~~σ̂_π₁(1) ∘ ⋯ ∘ σ̂_π₁(k) = σ̂_π₂(1) ∘ ⋯ ∘ σ̂_π₂(k)~~  
~~The final readers substitution σₙ is the composition of the communicated parts of the readers counterparts, which likewise commute.~~  
~~The final goal Gₙ consists of goals added by clause bodies (which depends only on which reductions occurred, not their order) with the accumulated substitution applied (which is the same by the above).~~  
~~Communicate transitions apply reader assignments but do not affect the outcome: they do not change σₙ and merely propagate existing assignments within goals; a head writer's value is applied to the body at the Reduce, the same in both runs. Therefore both runs have the same σₙ, hence the same pair completion σₙ⋆ and the same outcome (G₀ `:-` Gₙ)σₙ⋆.~~  

## 34. IGLP, GLP Syntax and Operational Semantics, paragraph, deleted  (finding 4)

~~Two properties of cGLP follow from the single-occurrence invariant: reductions at distinct goals assign disjoint variables and therefore commute (*disjoint substitution commutativity*); and the set of reductions performed, not their order, determines a run's outcome. Their statements and proofs appear in the full version.~~  

## 35. IGLP, GLP Syntax and Operational Semantics, paragraph, deleted  (finding 4)

~~Two equivalent Reduce transitions may operate on different instantiations of the same goal—with different reader substitutions applied—but produce the same writer mgu (since the writer mgu assigns only writers and is unaffected by reader substitutions).~~  

## 36. IGLP, GLP Syntax and Operational Semantics, Remark (Properness)  (finding 2)

**Remark (Properness).**  
The properness condition ensures fresh variables introduced by clause renaming are indeed fresh with respect to the entire computation history. ~~This is guaranteed by the GLP renaming-apart requirement in Definition (GLP Renaming, Renaming Apart).~~ R̲e̲d̲u̲c̲e̲ ̲r̲e̲n̲a̲m̲e̲s̲ ̲i̲t̲s̲ ̲c̲l̲a̲u̲s̲e̲ ̲a̲p̲a̲r̲t̲ ̲f̲r̲o̲m̲ ̲t̲h̲e̲ ̲p̲r̲e̲s̲e̲n̲t̲ ̲c̲o̲n̲f̲i̲g̲u̲r̲a̲t̲i̲o̲n̲ ̲(̲D̲e̲f̲i̲n̲i̲t̲i̲o̲n̲ ̲(̲c̲G̲L̲P̲ ̲T̲r̲a̲n̲s̲i̲t̲i̲o̲n̲ ̲S̲y̲s̲t̲e̲m̲)̲)̲.̲  

## 37. IGLP, GLP Syntax and Operational Semantics, Definition (Reduction Suspension and Failure)  (finding 6)

**Definition (Reduction Suspension and Failure).**  
Given unit goal A and clause C, with H `:-` B being the result of the GLP renaming of C apart from A:  
- The reduction *succeeds* if A and H have a writer mgu σ (Definition (GLP Goal/Clause Reduction))  
- The reduction *suspends with suspension set W* if no writer mgu exists, but there exists a set W ⊆ 𝒱? of readers occurring in A such that for some ~~ground~~ r̲e̲a̲d̲e̲r̲s̲ substitution θ on W, the terms Aθ and H have a writer mgu. W is the set of readers of A matched against a non-variable subterm of H.  
- The reduction *fails* if it neither succeeds nor suspends  

## 38. IGLP, Deterministic Implementation of cGLP, Definition (dGLP Transition System)  (finding 5)

**Definition (dGLP Transition System).**  
The transition system dGLP(P) = (𝒞, c₀, 𝒯, id) over GLP program P and initial goal G₀ satisfying SO is defined by:  
1. 𝒞 is the set of all dGLP configurations over P  
2. c₀ = (G₀, ∅, ∅)  
3. 𝒯 is the set of all transitions (Q, S, F) → (Q', S', F') where Q = A · Qᵣ (with · denoting the queue with head element A and remainder Qᵣ) and exactly one of the following holds:  
  (a) **Reduce:** There exists a first clause C ∈ P for which the GLP reduction of A with C (Definition (GLP Goal/Clause ~~Reduction))~~ R̲e̲d̲u̲c̲t̲i̲o̲n̲)̲)̲,̲ ̲r̲e̲n̲a̲m̲e̲d̲ ̲t̲o̲ ̲v̲a̲r̲i̲a̲b̲l̲e̲s̲ ̲n̲e̲w̲ ̲t̲o̲ ̲t̲h̲e̲ ̲r̲u̲n̲,̲ succeeds with (B, σ̂). Let R = reactivate(S, σ̂?). Then:  
    Q' = (Qᵣ · B · ~~R)σ̂σ̂?,~~ R̲)̲μ̲,̲ S' = (S ∖ {(G, W) : G ∈ ~~R})σ̂?, F' = Fσ̂?~~ R̲}̲)̲μ̲,̲ ̲F̲'̲ ̲=̲ ̲F̲μ̲  
    w̲h̲e̲r̲e̲ ̲μ̲ ̲a̲p̲p̲l̲i̲e̲s̲ ̲σ̲̲̂?̲ ̲t̲o̲ ̲a̲ ̲g̲o̲a̲l̲ ̲u̲n̲t̲i̲l̲ ̲n̲o̲ ̲r̲e̲a̲d̲e̲r̲ ̲t̲h̲a̲t̲ ̲σ̲̲̂?̲ ̲a̲s̲s̲i̲g̲n̲s̲ ̲o̲c̲c̲u̲r̲s̲ ̲i̲n̲ ̲i̲t̲.̲ ̲T̲h̲i̲s̲ ̲e̲n̲d̲s̲:̲ ̲a̲ ̲r̲e̲a̲d̲e̲r̲ ̲o̲c̲c̲u̲r̲s̲ ̲o̲n̲c̲e̲,̲ ̲s̲o̲ ̲i̲t̲s̲ ̲v̲a̲l̲u̲e̲ ̲i̲s̲ ̲a̲p̲p̲l̲i̲e̲d̲ ̲o̲n̲c̲e̲,̲ ̲a̲n̲d̲ ̲a̲ ̲r̲e̲a̲d̲e̲r̲ ̲w̲i̲t̲h̲ ̲a̲ ̲c̲i̲r̲c̲u̲l̲a̲r̲ ̲a̲s̲s̲i̲g̲n̲m̲e̲n̲t̲ ̲o̲c̲c̲u̲r̲s̲ ̲i̲n̲ ̲t̲h̲e̲ ̲t̲e̲r̲m̲ ̲o̲f̲ ̲a̲ ̲c̲i̲r̲c̲u̲l̲a̲r̲ ̲a̲s̲s̲i̲g̲n̲m̲e̲n̲t̲,̲ ̲a̲n̲d̲ ̲i̲n̲ ̲n̲o̲ ̲g̲o̲a̲l̲.̲  
  (b) **Suspend:** No clause succeeds, but the GLP reduction of A with at least one clause C ∈ P suspends. Let W = ⋃_{C ∈ P} W_C where W_C is the suspension set for clause C. Then:  
    Q' = Qᵣ, S' = S ∪ {(A, W)}, F' = F  
  (c) **Fail:** No clause succeeds and no clause suspends (all clauses fail outright). Then:  
    Q' = Qᵣ, S' = S, F' = F ∪ {A}  
4. ∼ is the identity relation: dGLP is deterministic, so each transition forms its own class  

## 39. IGLP, Deterministic Implementation of cGLP, Definition (Implementation Mapping τ)  (finding 9, 11)

**Definition (Implementation Mapping τ).**  
Given a ~~dGLP computation~~ f̲i̲n̲i̲t̲e̲ ̲d̲G̲L̲P̲ ̲r̲u̲n̲ r' = c'₀ → c'₁ → … → c'ₙ where c'ₙ = (Q, S, F), the implementation mapping τ is defined by:  
~~τ(c'ₙ)~~ τ̲(̲r̲'̲)̲ = (G, σᵣ)  
where G = Q ∪ {A : (A, W) ∈ S} ∪ F is the multiset union of active, suspended, and failed goals, and σᵣ ~~= τ₁ ∘ τ₂ ∘ … ∘ τₖ is the composition of the communicated parts of the readers substitutions produced by Reduce transitions along r', τᵢ the restriction of (σ̂ᵢ?)⋆ to the readers of the writers of the reduced goal~~ i̲s̲ ̲t̲h̲e̲ ̲s̲e̲t̲ ̲o̲f̲ ̲t̲h̲e̲ ̲a̲s̲s̲i̲g̲n̲m̲e̲n̲t̲s̲ ̲t̲h̲a̲t̲ ̲t̲h̲e̲ ̲c̲G̲L̲P̲ ̲R̲e̲d̲u̲c̲e̲ ̲o̲f̲ ̲t̲h̲e̲ ̲s̲a̲m̲e̲ ̲g̲o̲a̲l̲ ̲w̲i̲t̲h̲ ̲t̲h̲e̲ ̲s̲a̲m̲e̲ ̲c̲l̲a̲u̲s̲e̲ ̲a̲d̲d̲s̲ ̲t̲o̲ ̲i̲t̲s̲ ̲r̲e̲a̲d̲e̲r̲s̲ ̲s̲u̲b̲s̲t̲i̲t̲u̲t̲i̲o̲n̲ (Definition (cGLP Transition ~~System)).~~ S̲y̲s̲t̲e̲m̲)̲)̲,̲ ̲f̲o̲r̲ ̲e̲a̲c̲h̲ ̲R̲e̲d̲u̲c̲e̲ ̲t̲r̲a̲n̲s̲i̲t̲i̲o̲n̲ ̲o̲f̲ ̲r̲'̲.̲  

## 40. IGLP, Deterministic Implementation of cGLP, Remark (No Occurs Check)  (finding 15)

~~**Remark (No Occurs Check).**~~  
~~cGLP has no Reduce whose writer mgu, alone or composed with the readers substitution, is cyclic (Definition (cGLP Transition System)), as that of the goal `p(Y, Y?)` with the unit clause `p(f(X?), X)` [GLP]. dGLP makes no occurs check: its Reduce takes the writer mgu as it is, and a cyclic one binds a writer to a term that contains its reader. A dGLP run is *acyclic* if the writer mgu of each of its Reduce transitions is acyclic and so is σᵣ; τ is defined on acyclic runs, and the results below are of them.~~  

**R̲e̲m̲a̲r̲k̲ ̲(̲N̲o̲ ̲O̲c̲c̲u̲r̲s̲ ̲C̲h̲e̲c̲k̲)̲.̲**  
d̲G̲L̲P̲ ̲m̲a̲k̲e̲s̲ ̲n̲o̲ ̲o̲c̲c̲u̲r̲s̲ ̲c̲h̲e̲c̲k̲,̲ ̲a̲n̲d̲ ̲n̲e̲i̲t̲h̲e̲r̲ ̲d̲o̲e̲s̲ ̲c̲G̲L̲P̲:̲ ̲e̲a̲c̲h̲ ̲r̲e̲d̲u̲c̲e̲s̲ ̲t̲h̲e̲ ̲g̲o̲a̲l̲ ̲`p̲(̲Y̲,̲ ̲Y̲?̲)̲` ̲w̲i̲t̲h̲ ̲t̲h̲e̲ ̲u̲n̲i̲t̲ ̲c̲l̲a̲u̲s̲e̲ ̲`p̲(̲f̲(̲X̲?̲)̲,̲ ̲X̲)̲`,̲ ̲w̲h̲o̲s̲e̲ ̲w̲r̲i̲t̲e̲r̲ ̲m̲g̲u̲ ̲i̲s̲ ̲c̲y̲c̲l̲i̲c̲ ̲[̲G̲L̲P̲]̲.̲ ̲A̲ ̲r̲u̲n̲ ̲w̲h̲o̲s̲e̲ ̲r̲e̲a̲d̲e̲r̲s̲ ̲s̲u̲b̲s̲t̲i̲t̲u̲t̲i̲o̲n̲ ̲i̲s̲ ̲n̲o̲t̲ ̲a̲c̲y̲c̲l̲i̲c̲ ̲h̲a̲s̲ ̲n̲o̲ ̲o̲u̲t̲c̲o̲m̲e̲ ̲(̲D̲e̲f̲i̲n̲i̲t̲i̲o̲n̲ ̲(̲P̲r̲o̲p̲e̲r̲ ̲R̲u̲n̲,̲ ̲O̲u̲t̲c̲o̲m̲e̲)̲)̲.̲  

## 41. IGLP, Deterministic Implementation of cGLP, Lemma (τ is Correct)  (finding 15)

**Lemma (τ is Correct).**  
~~For acyclic runs, the~~ T̲h̲e̲ implementation mapping τ is correct.  

## 42. IGLP, Deterministic Implementation of cGLP, Proof of τ is Correct  (finding 5, 9, 11, 15)

**Proof.**  
Let r' be ~~an acyclic~~ a̲ dGLP run; being deterministic (Remark (Deterministic Scheduling)), it is correct if it is complete.  
*Image:* T̲h̲e̲ ̲i̲n̲v̲a̲r̲i̲a̲n̲t̲ ̲i̲s̲ ̲t̲h̲a̲t̲ ̲n̲o̲ ̲C̲o̲m̲m̲u̲n̲i̲c̲a̲t̲e̲ ̲i̲s̲ ̲e̲n̲a̲b̲l̲e̲d̲ ̲i̲n̲ ̲τ̲(̲r̲'̲)̲:̲ ̲n̲o̲ ̲r̲e̲a̲d̲e̲r̲ ̲t̲h̲a̲t̲ ̲σ̲ᵣ̲ ̲a̲s̲s̲i̲g̲n̲s̲ ̲o̲c̲c̲u̲r̲s̲ ̲i̲n̲ ̲a̲ ̲g̲o̲a̲l̲.̲ ̲I̲t̲ ̲h̲o̲l̲d̲s̲ ̲o̲f̲ ̲t̲h̲e̲ ̲i̲n̲i̲t̲i̲a̲l̲ ̲c̲o̲n̲f̲i̲g̲u̲r̲a̲t̲i̲o̲n̲,̲ ̲w̲h̲e̲r̲e̲ ̲σ̲ᵣ̲ ̲i̲s̲ ̲e̲m̲p̲t̲y̲.̲ A dGLP Reduce of A with clause C maps to the cGLP Reduce of A with C, followed by ~~the Communicate, to each goal holding its reader, of each assignment the Reduce adds to the readers substitution: the goal at the head of the queue has every communicated value applied,~~ C̲o̲m̲m̲u̲n̲i̲c̲a̲t̲e̲s̲ ̲o̲f̲ ̲t̲h̲e̲ ̲a̲s̲s̲i̲g̲n̲m̲e̲n̲t̲s̲ ̲t̲h̲a̲t̲ ̲i̲t̲ ̲a̲d̲d̲s̲,̲ ̲u̲n̲t̲i̲l̲ ̲n̲o̲n̲e̲ ̲o̲f̲ ̲t̲h̲e̲i̲r̲ ̲r̲e̲a̲d̲e̲r̲s̲ ̲o̲c̲c̲u̲r̲s̲ ̲i̲n̲ ̲a̲ ̲g̲o̲a̲l̲.̲ ̲B̲y̲ ̲t̲h̲e̲ ̲i̲n̲v̲a̲r̲i̲a̲n̲t̲ ̲A̲ ̲i̲s̲ ̲t̲h̲e̲ ̲s̲a̲m̲e̲ ̲g̲o̲a̲l̲ ̲i̲n̲ ̲b̲o̲t̲h̲,̲ so C is the first clause for which its reduction succeeds in cGLP ~~too, and dGLP applies the same values to the body and~~ t̲o̲o̲.̲ ̲μ̲ ̲a̲p̲p̲l̲i̲e̲s̲ ̲t̲h̲e̲ ̲v̲a̲l̲u̲e̲s̲ ̲o̲f̲ ̲t̲h̲e̲ ̲h̲e̲a̲d̲ ̲w̲r̲i̲t̲e̲r̲s̲ ̲t̲o̲ ̲t̲h̲e̲ ̲b̲o̲d̲y̲,̲ ̲a̲s̲ ̲t̲h̲e̲ ̲c̲G̲L̲P̲ ̲R̲e̲d̲u̲c̲e̲ ̲d̲o̲e̲s̲,̲ ̲a̲n̲d̲ ̲t̲h̲o̲s̲e̲ ̲o̲f̲ ̲t̲h̲e̲ ̲g̲o̲a̲l̲ ̲w̲r̲i̲t̲e̲r̲s̲ to the goals holding ~~the readers~~ t̲h̲e̲i̲r̲ ̲r̲e̲a̲d̲e̲r̲s̲,̲ ̲a̲s̲ ̲t̲h̲e̲ ̲C̲o̲m̲m̲u̲n̲i̲c̲a̲t̲e̲s̲ ̲d̲o̲ (Remark (Immediate Reader ~~Application)).~~ A̲p̲p̲l̲i̲c̲a̲t̲i̲o̲n̲)̲)̲,̲ ̲s̲o̲ ̲t̲h̲e̲ ̲i̲n̲v̲a̲r̲i̲a̲n̲t̲ ̲h̲o̲l̲d̲s̲ ̲a̲f̲t̲e̲r̲ ̲i̲t̲.̲ Suspend and Fail are stutters. The concatenation of these computations is an image of r', a run of cGLP.  
*Liveness, Reduce:* dGLP's FIFO scheduling eventually processes every goal that enters the queue, and a suspended goal is reactivated when a reader it suspends on is assigned; so a goal whose cGLP Reduce class stays enabled in the image is eventually reduced in it.  
*Liveness, Communicate:* The image applies each assignment to the goal holding its reader within the computation of the Reduce that adds it, so no cGLP Communicate class stays enabled.  
Therefore every correct ~~acyclic~~ dGLP run has an image that is a correct cGLP run.  

## 43. IGLP, Deterministic Implementation of cGLP, Theorem (dGLP Correctly Implements cGLP)  (finding 15)

**Theorem (dGLP Correctly Implements cGLP).**  
~~For acyclic runs, the~~ T̲h̲e̲ implementation (dGLP, τ) of cGLP is correct.  

## 44. IGLP, Deterministic Implementation of cGLP, Corollary (Bounded Tail Reduction Preserves Correctness)  (finding 15)

**Corollary (Bounded Tail Reduction Preserves Correctness).**  
For every b ≥ ~~1 and for acyclic runs,~~ 1̲,̲ (dGLP, τ) confined to b-bounded tail schedules is a correct implementation of cGLP.  

## 45. IGLP, Multiagent GLP, paragraph  (finding 18)

We resolve this in two steps. First, we employ only anonymous logic variables “`_`” in the initial local states of agents: Anonymous variables are, on the one hand, syntactically identical, hence allow all initial states to be syntactically identical, and on the other hand represent unique variables, hence semantically all initial goals have unique, local, non-shared variables. The initial state of all agents is the atomic goal `agent(ch(_?,_),ch(_?,_))`, providing two bidirectional channels: the first to the person operating the machine, and the second to the network. The runtime writes its two anonymous readers: the person's responses to the first (the Input transaction below), and other agents' messages to the second (the Cold-call transaction below); a clause has no anonymous reader [GLP]. The first t̲r̲a̲n̲s̲a̲c̲t̲i̲o̲n̲ ̲o̲f̲ ̲a̲n̲ ̲a̲g̲e̲n̲t̲,̲ ̲S̲t̲a̲r̲t̲,̲ ̲n̲a̲m̲e̲s̲ ̲t̲h̲e̲ ̲f̲o̲u̲r̲ ̲v̲a̲r̲i̲a̲b̲l̲e̲s̲,̲ ̲a̲n̲d̲ ̲p̲u̲t̲s̲ ̲t̲h̲e̲i̲r̲ ̲o̲t̲h̲e̲r̲ ̲e̲n̲d̲s̲ ̲i̲n̲ ̲t̲w̲o̲ ̲g̲o̲a̲l̲s̲ ̲o̲f̲ ̲t̲h̲e̲ ̲r̲u̲n̲t̲i̲m̲e̲,̲ ̲`p̲e̲r̲s̲o̲n̲` ̲a̲n̲d̲ ̲`n̲e̲t̲w̲o̲r̲k̲` ̲(̲D̲e̲f̲i̲n̲i̲t̲i̲o̲n̲ ̲(̲M̲u̲l̲t̲i̲a̲g̲e̲n̲t̲ ̲G̲L̲P̲)̲)̲.̲ ̲T̲h̲e̲ ̲f̲i̲r̲s̲t̲ channel is a bidirectional stream of GLP messages between the machine and the person, mediated by runtime UI support below the GLP layer and by physical UI hardware; messages flowing toward the person are rendered as UI elements, and the person's responses flow back as GLP messages. With appropriate UI runtime support, a GLP message to the person may contain a writer, in which case the runtime presents it as a question and an eventual response from the person becomes the corresponding assignment. The second channel carries communication with other agents.  

## 46. IGLP, Multiagent GLP, Definition (Multiagent GLP)  (finding 8, 16, 17, 18)

**Definition (Multiagent GLP [GLP]).**  
Given agents P⊂ Π and GLP program M, the *maGLP transition system* over P and M is the transactions-based multiagent transition system (Definition (Transactions-Based Multiagent Transition System)) over P, local states being asynchronous resolvents (Gₚ, σₚ) over ~~M,~~ M̲ ̲a̲n̲d̲ ̲t̲h̲e̲ ̲p̲r̲e̲d̲i̲c̲a̲t̲e̲s̲ ̲`p̲e̲r̲s̲o̲n̲/̲2̲` ̲a̲n̲d̲ ̲`n̲e̲t̲w̲o̲r̲k̲/̲2̲`,̲ ̲f̲o̲r̲ ̲w̲h̲i̲c̲h̲ ̲M̲ ̲h̲a̲s̲ ̲n̲o̲ ̲c̲l̲a̲u̲s̲e̲s̲,̲ initial local state s₀ = ~~({agent(ch(_?,_), ch(_?,_))}, ∅), whose anonymous variables at agent p are variables of 𝒱̂ₚ,~~ (̲{̲`a̲g̲e̲n̲t̲(̲c̲h̲(̲_̲?̲,̲_̲)̲,̲c̲h̲(̲_̲?̲,̲_̲)̲)̲`}̲,̲ ̲∅̲)̲,̲ the following transactions c→ c', and the equivalence ∼ given below:  
1. **S̲t̲a̲r̲t̲ ̲p̲:̲** ̲A̲ ̲u̲n̲a̲r̲y̲ ̲t̲r̲a̲n̲s̲a̲c̲t̲i̲o̲n̲ ̲w̲i̲t̲h̲ ̲p̲a̲r̲t̲i̲c̲i̲p̲a̲n̲t̲ ̲p̲ ̲w̲h̲e̲r̲e̲ ̲c̲ₚ̲ ̲=̲ ̲s̲₀̲ ̲a̲n̲d̲ ̲c̲'̲ₚ̲ ̲=̲ ̲(̲{̲`a̲g̲e̲n̲t̲(̲c̲h̲(̲U̲?̲,̲V̲)̲,̲c̲h̲(̲N̲?̲,̲O̲)̲)̲`,̲ ̲`p̲e̲r̲s̲o̲n̲(̲V̲?̲,̲U̲)̲`,̲ ̲`n̲e̲t̲w̲o̲r̲k̲(̲O̲?̲,̲N̲)̲`}̲,̲ ̲∅̲)̲,̲ ̲w̲h̲e̲r̲e̲ ̲U̲,̲ ̲V̲,̲ ̲N̲ ̲a̲n̲d̲ ̲O̲ ̲a̲r̲e̲ ̲d̲i̲s̲t̲i̲n̲c̲t̲ ̲f̲r̲e̲s̲h̲ ̲v̲a̲r̲i̲a̲b̲l̲e̲s̲ ̲o̲f̲ ̲𝒱̲ₚ̲.̲  
2̲.̲ **Reduce p:** A unary transaction with participant p where c̲ₚ̲ ̲≠̲ ̲s̲₀̲ ̲a̲n̲d̲ cₚ→ c'ₚ is a cGLP Reduce transition (Definition (cGLP Transition System)) whose GLP renaming maps the clause into 𝒱̂ₚ.  
~~2.~~ 3̲.̲ **Communicate p to q:** A transaction with participants p,q∈ P where {X? := T} ∈ σₚ, X? occurs in G_q, and c'ₚ = (Gₚ, σₚ ∖ {X? := T}) and c'_q = (G_q{X? := T}, σ_q) if p ≠ q, and c'ₚ = (Gₚ{X? := T}, σₚ ∖ {X? := T}) if p = q.  
~~3. **Cold-call p to q:** A binary~~ 4̲.̲ ̲**C̲o̲l̲d̲-̲c̲a̲l̲l̲ ̲p̲ ̲t̲o̲ ̲q̲:̲** ̲A̲ transaction with participants ~~p≠ q ∈ P where the network output stream in cₚ has a new message `msg`(q,X), c'ₚ is the result of advancing the network output stream in cₚ,~~ p̲,̲q̲∈̲ ̲P̲ ̲w̲h̲e̲r̲e̲ ̲`n̲e̲t̲w̲o̲r̲k̲`(̲S̲,̲N̲)̲ ̲∈̲ ̲G̲ₚ̲,̲ ̲S̲ ̲=̲ ̲[̲`m̲s̲g̲`(̲q̲₁̲,̲T̲₁̲)̲,̲…̲,̲`m̲s̲g̲`(̲q̲ₖ̲,̲T̲ₖ̲)̲|̲S̲₀̲]̲,̲ ̲k̲ ̲≥̲ ̲1̲,̲ ̲w̲i̲t̲h̲ ̲e̲a̲c̲h̲ ̲q̲ᵢ̲ ̲a̲n̲ ̲a̲g̲e̲n̲t̲,̲ ̲`m̲s̲g̲`(̲q̲,̲T̲)̲ ̲i̲s̲ ̲o̲n̲e̲ ̲o̲f̲ ̲t̲h̲e̲s̲e̲ ̲k̲ ̲m̲e̲s̲s̲a̲g̲e̲s̲,̲ ̲a̲n̲d̲ ̲`n̲e̲t̲w̲o̲r̲k̲`(̲S̲'̲,̲N̲'̲)̲ ̲∈̲ ̲G̲_̲q̲.̲ ̲c̲'̲ₚ̲ ̲i̲s̲ ̲c̲ₚ̲ ̲w̲i̲t̲h̲ ̲t̲h̲i̲s̲ ̲m̲e̲s̲s̲a̲g̲e̲ ̲r̲e̲m̲o̲v̲e̲d̲ ̲f̲r̲o̲m̲ ̲S̲,̲ and c'_q is ~~the result of adding `msg`(q,X) to the network input stream in c_q.~~ c̲_̲q̲ ̲w̲i̲t̲h̲ ̲N̲'̲ ̲r̲e̲p̲l̲a̲c̲e̲d̲ ̲b̲y̲ ̲a̲ ̲f̲r̲e̲s̲h̲ ̲v̲a̲r̲i̲a̲b̲l̲e̲ ̲N̲'̲'̲ ̲o̲f̲ ̲𝒱̲̲̂_̲q̲ ̲i̲n̲ ̲i̲t̲s̲ ̲g̲o̲a̲l̲ ̲`n̲e̲t̲w̲o̲r̲k̲`,̲ ̲a̲n̲d̲ ̲w̲i̲t̲h̲ ̲{̲N̲'̲?̲ ̲:̲=̲ ̲[̲`m̲s̲g̲`(̲q̲,̲T̲)̲|̲N̲'̲'̲?̲]̲}̲ ̲a̲d̲d̲e̲d̲ ̲t̲o̲ ̲σ̲_̲q̲;̲ ̲i̲f̲ ̲p̲ ̲=̲ ̲q̲,̲ ̲b̲o̲t̲h̲ ̲c̲h̲a̲n̲g̲e̲s̲ ̲a̲r̲e̲ ̲m̲a̲d̲e̲ ̲t̲o̲ ̲c̲ₚ̲.̲  
~~4.~~ 5̲.̲ **Input p:** A unary transaction with participant p where ~~c'ₚ = (Gₚ, σₚ ∪ {X? := T}), X? occurs in Gₚ, X is the person's — the writer of the tail of the person's input stream, or a writer in a message on the person's output stream in cₚ — and T~~ t̲h̲e̲ ̲w̲r̲i̲t̲e̲r̲ ̲X̲ ̲o̲c̲c̲u̲r̲s̲ ̲i̲n̲ ̲t̲h̲e̲ ̲g̲o̲a̲l̲ ̲`p̲e̲r̲s̲o̲n̲`(̲S̲,̲U̲)̲ ̲o̲f̲ ̲G̲ₚ̲,̲ ̲a̲n̲d̲ ̲T̲ ̲∉̲ ̲𝒱̲ is a term whose variables are fresh variables of 𝒱̂ₚ. c̲'̲ₚ̲ ̲i̲s̲ ̲c̲ₚ̲ ̲w̲i̲t̲h̲ ̲{̲X̲?̲ ̲:̲=̲ ̲T̲}̲ ̲a̲d̲d̲e̲d̲ ̲t̲o̲ ̲σ̲ₚ̲,̲ ̲a̲n̲d̲ ̲w̲i̲t̲h̲ ̲X̲ ̲r̲e̲p̲l̲a̲c̲e̲d̲ ̲i̲n̲ ̲t̲h̲e̲ ̲g̲o̲a̲l̲ ̲`p̲e̲r̲s̲o̲n̲` ̲b̲y̲ ̲t̲h̲e̲ ̲t̲e̲r̲m̲ ̲T̲ ̲w̲i̲t̲h̲ ̲e̲a̲c̲h̲ ̲o̲f̲ ̲i̲t̲s̲ ̲v̲a̲r̲i̲a̲b̲l̲e̲s̲ ̲r̲e̲p̲l̲a̲c̲e̲d̲ ̲b̲y̲ ̲i̲t̲s̲ ̲p̲a̲i̲r̲e̲d̲ ̲v̲a̲r̲i̲a̲b̲l̲e̲.̲ ̲I̲f̲ ̲X̲ ̲i̲s̲ ̲t̲h̲e̲ ̲t̲a̲i̲l̲ ̲o̲f̲ ̲t̲h̲e̲ ̲p̲e̲r̲s̲o̲n̲'̲s̲ ̲i̲n̲p̲u̲t̲ ̲s̲t̲r̲e̲a̲m̲,̲ ̲t̲h̲a̲t̲ ̲i̲s̲ ̲U̲ ̲o̲r̲ ̲t̲h̲e̲ ̲t̲a̲i̲l̲ ̲o̲f̲ ̲t̲h̲e̲ ̲l̲i̲s̲t̲ ̲U̲,̲ ̲t̲h̲e̲n̲ ̲T̲ ̲i̲s̲ ̲a̲ ̲l̲i̲s̲t̲ ̲c̲e̲l̲l̲ ̲[̲M̲|̲Y̲?̲]̲.̲  
~~5.~~ 6̲.̲ ∼, the *maGLP transaction equivalence* on the transactions above, relates t₁ ∼ t₂ iff b̲o̲t̲h̲ ̲a̲r̲e̲ ̲S̲t̲a̲r̲t̲ ̲t̲r̲a̲n̲s̲a̲c̲t̲i̲o̲n̲s̲ ̲a̲t̲ ̲t̲h̲e̲ ̲s̲a̲m̲e̲ ̲a̲g̲e̲n̲t̲ ̲p̲,̲ both are Reduce transactions at the same agent p reducing the same goal (by identity, Definition (Goal Identity)) with the same clause, both are Communicate transactions from the same p to the same q applying the counterpart of the same writer assignment to the same goal (by identity), or both are Cold-call transactions from the same p to the same q delivering the same message; an Input transaction is related to none.  

## 47. IGLP, Multiagent GLP, paragraph  (finding 8, 18)

In every transaction the non-participating agents are stationary (Definition (Transaction Closure)), and every participant changes its state, so ∼↑P is a partial equivalence (Section (Multiagent Transition Systems)); each agent has its own variables, so groups run apart share none. Input is the person's act at their own agent, writing what the program handed ~~them;~~ t̲h̲e̲m̲,̲ ̲t̲h̲e̲ ̲t̲a̲i̲l̲ ̲o̲f̲ ̲t̲h̲e̲ ̲i̲n̲p̲u̲t̲ ̲s̲t̲r̲e̲a̲m̲,̲ ̲w̲h̲i̲c̲h̲ ̲t̲h̲e̲ ̲p̲e̲r̲s̲o̲n̲ ̲e̲x̲t̲e̲n̲d̲s̲ ̲a̲n̲d̲ ̲n̲e̲v̲e̲r̲ ̲c̲l̲o̲s̲e̲s̲,̲ ̲o̲r̲ ̲a̲ ̲w̲r̲i̲t̲e̲r̲ ̲i̲n̲ ̲a̲ ̲q̲u̲e̲s̲t̲i̲o̲n̲;̲ it belongs to no class, since the person is under no obligation to act, as a volition change is in [Lewis and Shapiro 2026], and what the person writes may name any agent.  

## 48. IGLP, Multiagent GLP, paragraph  (finding 16, 17, 18)

Note that Communicate a̲n̲d̲ ̲C̲o̲l̲d̲-̲c̲a̲l̲l̲ may be unary or binary, depending on whether p=q. T̲h̲e̲ ̲g̲o̲a̲l̲s̲ ̲`p̲e̲r̲s̲o̲n̲` ̲a̲n̲d̲ ̲`n̲e̲t̲w̲o̲r̲k̲` ̲h̲o̲l̲d̲ ̲t̲h̲e̲ ̲r̲u̲n̲t̲i̲m̲e̲'̲s̲ ̲e̲n̲d̲s̲ ̲o̲f̲ ̲t̲h̲e̲ ̲t̲w̲o̲ ̲c̲h̲a̲n̲n̲e̲l̲s̲:̲ ̲t̲h̲e̲ ̲f̲i̲r̲s̲t̲ ̲a̲r̲g̲u̲m̲e̲n̲t̲ ̲o̲f̲ ̲e̲a̲c̲h̲ ̲i̲s̲ ̲t̲h̲e̲ ̲s̲t̲r̲e̲a̲m̲ ̲t̲h̲a̲t̲ ̲t̲h̲e̲ ̲p̲r̲o̲g̲r̲a̲m̲ ̲w̲r̲i̲t̲e̲s̲,̲ ̲w̲h̲i̲c̲h̲ ̲C̲o̲m̲m̲u̲n̲i̲c̲a̲t̲e̲ ̲e̲x̲t̲e̲n̲d̲s̲,̲ ̲a̲n̲d̲ ̲t̲h̲e̲ ̲s̲e̲c̲o̲n̲d̲ ̲t̲h̲e̲ ̲t̲a̲i̲l̲ ̲o̲f̲ ̲t̲h̲e̲ ̲s̲t̲r̲e̲a̲m̲ ̲t̲h̲a̲t̲ ̲t̲h̲e̲ ̲p̲r̲o̲g̲r̲a̲m̲ ̲r̲e̲a̲d̲s̲.̲ ̲A̲ ̲C̲o̲l̲d̲-̲c̲a̲l̲l̲ ̲t̲a̲k̲e̲s̲ ̲a̲n̲y̲ ̲m̲e̲s̲s̲a̲g̲e̲ ̲o̲f̲ ̲i̲t̲s̲ ̲l̲i̲s̲t̲,̲ ̲s̲i̲n̲c̲e̲ ̲a̲ ̲n̲e̲t̲w̲o̲r̲k̲ ̲m̲a̲y̲ ̲d̲e̲l̲i̲v̲e̲r̲ ̲m̲e̲s̲s̲a̲g̲e̲s̲ ̲i̲n̲ ̲a̲n̲y̲ ̲o̲r̲d̲e̲r̲.̲ Communicate transfers assignments from writers to readers within an agent or between agents sharing a paired reader and writer. Cold-call transfers a term with its variables to q through the network streams established in each agent's initial configuration, enabling the creation of paired variables among previously-disconnected agents.  

## 49. IGLP, Multiagent GLP, Remark (Transaction Degrees)  (finding 18)

**Remark (Transaction Degrees).**  
S̲t̲a̲r̲t̲,̲ Reduce and Input are unary; Communicate ~~is~~ a̲n̲d̲ ̲C̲o̲l̲d̲-̲c̲a̲l̲l̲ ̲a̲r̲e̲ binary, unary when p = ~~q; Cold-call is binary.~~ q̲.̲  

## 50. IGLP, Multiagent GLP, Definition (maGLP Proper Run, Outcome)  (finding 19)

~~**Definition (maGLP Proper Run, Outcome [GLP]).**~~  
~~An maGLP run is *proper* if the run at each agent is proper (Definition (Proper Run, Outcome)). The *outcome* of a proper maGLP run is the tuple, indexed by P, of the outcomes of the per-agent runs (Definition (Proper Run, Outcome)).~~  

**D̲e̲f̲i̲n̲i̲t̲i̲o̲n̲ ̲(̲m̲a̲G̲L̲P̲ ̲P̲r̲o̲p̲e̲r̲ ̲R̲u̲n̲,̲ ̲O̲u̲t̲c̲o̲m̲e̲ ̲[̲G̲L̲P̲]̲)̲.̲**  
A̲ ̲m̲a̲G̲L̲P̲ ̲r̲u̲n̲ ̲i̲s̲ ̲*p̲r̲o̲p̲e̲r̲* ̲i̲f̲ ̲e̲v̲e̲r̲y̲ ̲v̲a̲r̲i̲a̲b̲l̲e̲ ̲t̲h̲a̲t̲ ̲a̲ ̲t̲r̲a̲n̲s̲a̲c̲t̲i̲o̲n̲ ̲o̲f̲ ̲t̲h̲e̲ ̲r̲u̲n̲ ̲i̲n̲t̲r̲o̲d̲u̲c̲e̲s̲,̲ ̲i̲n̲ ̲a̲ ̲r̲e̲n̲a̲m̲e̲d̲ ̲c̲l̲a̲u̲s̲e̲ ̲o̲r̲ ̲a̲s̲ ̲a̲ ̲f̲r̲e̲s̲h̲ ̲v̲a̲r̲i̲a̲b̲l̲e̲,̲ ̲o̲c̲c̲u̲r̲s̲ ̲i̲n̲ ̲n̲o̲ ̲c̲o̲n̲f̲i̲g̲u̲r̲a̲t̲i̲o̲n̲ ̲b̲e̲f̲o̲r̲e̲ ̲t̲h̲e̲ ̲t̲r̲a̲n̲s̲a̲c̲t̲i̲o̲n̲.̲ ̲T̲h̲e̲ ̲*r̲e̲a̲d̲e̲r̲s̲ ̲s̲u̲b̲s̲t̲i̲t̲u̲t̲i̲o̲n̲* ̲σ̲ᵣ̲ ̲o̲f̲ ̲a̲ ̲f̲i̲n̲i̲t̲e̲ ̲r̲u̲n̲ ̲r̲ ̲i̲s̲ ̲t̲h̲e̲ ̲s̲e̲t̲ ̲o̲f̲ ̲a̲l̲l̲ ̲t̲h̲e̲ ̲r̲e̲a̲d̲e̲r̲ ̲a̲s̲s̲i̲g̲n̲m̲e̲n̲t̲s̲ ̲t̲h̲a̲t̲ ̲i̲t̲s̲ ̲t̲r̲a̲n̲s̲a̲c̲t̲i̲o̲n̲s̲ ̲a̲d̲d̲ ̲t̲o̲ ̲t̲h̲e̲ ̲a̲g̲e̲n̲t̲s̲'̲ ̲s̲u̲b̲s̲t̲i̲t̲u̲t̲i̲o̲n̲s̲,̲ ̲a̲n̲d̲ ̲r̲ ̲i̲s̲ ̲*a̲c̲y̲c̲l̲i̲c̲* ̲i̲f̲ ̲σ̲ᵣ̲ ̲i̲s̲.̲ ̲T̲h̲e̲ ̲*o̲u̲t̲c̲o̲m̲e̲* ̲o̲f̲ ̲a̲ ̲f̲i̲n̲i̲t̲e̲ ̲p̲r̲o̲p̲e̲r̲ ̲a̲c̲y̲c̲l̲i̲c̲ ̲r̲u̲n̲ ̲r̲ ̲i̲s̲ ̲t̲h̲e̲ ̲t̲u̲p̲l̲e̲,̲ ̲f̲o̲r̲ ̲p̲ ̲∈̲ ̲P̲,̲ ̲o̲f̲ ̲(̲G̲ₚ̲ ̲`:̲-̲` ̲G̲'̲ₚ̲)̲σ̲ᵣ̲⋆̲,̲ ̲w̲h̲e̲r̲e̲ ̲G̲'̲ₚ̲ ̲a̲r̲e̲ ̲t̲h̲e̲ ̲g̲o̲a̲l̲s̲ ̲o̲f̲ ̲p̲ ̲i̲n̲ ̲t̲h̲e̲ ̲l̲a̲s̲t̲ ̲c̲o̲n̲f̲i̲g̲u̲r̲a̲t̲i̲o̲n̲ ̲o̲f̲ ̲r̲,̲ ̲a̲n̲d̲ ̲G̲ₚ̲ ̲a̲r̲e̲ ̲i̲t̲s̲ ̲g̲o̲a̲l̲s̲ ̲a̲f̲t̲e̲r̲ ̲S̲t̲a̲r̲t̲ ̲p̲,̲ ̲o̲r̲ ̲i̲n̲ ̲s̲₀̲ ̲i̲f̲ ̲r̲ ̲h̲a̲s̲ ̲n̲o̲ ̲S̲t̲a̲r̲t̲ ̲p̲,̲ ̲b̲o̲t̲h̲ ̲w̲i̲t̲h̲o̲u̲t̲ ̲t̲h̲e̲ ̲g̲o̲a̲l̲s̲ ̲`p̲e̲r̲s̲o̲n̲` ̲a̲n̲d̲ ̲`n̲e̲t̲w̲o̲r̲k̲`.̲  

## 51. IGLP, Multiagent GLP, Proposition (maGLP SO Preservation)  (finding 20)

**Proposition (maGLP SO Preservation [GLP]).**  
~~If the initial~~ T̲h̲r̲o̲u̲g̲h̲o̲u̲t̲ ̲a̲ ̲p̲r̲o̲p̲e̲r̲ ̲m̲a̲G̲L̲P̲ ̲r̲u̲n̲,̲ ̲e̲v̲e̲r̲y̲ ̲v̲a̲r̲i̲a̲b̲l̲e̲ ̲o̲c̲c̲u̲r̲s̲ ̲a̲t̲ ̲m̲o̲s̲t̲ ̲o̲n̲c̲e̲ ̲i̲n̲ ̲t̲h̲e̲ goals of all agents ~~satisfy SO, then~~ a̲n̲d̲ ̲t̲h̲e̲ ̲t̲e̲r̲m̲s̲ ̲o̲f̲ ̲t̲h̲e̲i̲r̲ ̲r̲e̲a̲d̲e̲r̲s̲ ̲s̲u̲b̲s̲t̲i̲t̲u̲t̲i̲o̲n̲s̲,̲ ̲t̲a̲k̲e̲n̲ ̲t̲o̲g̲e̲t̲h̲e̲r̲.̲ ̲I̲n̲ ̲p̲a̲r̲t̲i̲c̲u̲l̲a̲r̲,̲ every goal in every agent's resolvent ~~throughout a proper run~~ satisfies SO.  

## 52. IGLP, Implementing Multiagent GLP with Deterministic Agents, paragraph  (finding 8, 18)

madGLP defines ~~three transactions.~~ f̲o̲u̲r̲ ̲t̲r̲a̲n̲s̲a̲c̲t̲i̲o̲n̲s̲.̲ ̲*S̲t̲a̲r̲t̲*,̲ ̲u̲n̲a̲r̲y̲,̲ ̲i̲s̲ ̲a̲n̲ ̲a̲g̲e̲n̲t̲'̲s̲ ̲f̲i̲r̲s̲t̲:̲ ̲i̲t̲ ̲g̲i̲v̲e̲s̲ ̲t̲h̲e̲ ̲a̲g̲e̲n̲t̲ ̲i̲t̲s̲ ̲c̲h̲a̲n̲n̲e̲l̲s̲ ̲t̲o̲ ̲t̲h̲e̲ ̲p̲e̲r̲s̲o̲n̲ ̲a̲n̲d̲ ̲t̲o̲ ̲t̲h̲e̲ ̲n̲e̲t̲w̲o̲r̲k̲.̲ *Reduce*, unary, performs a local reduction step at one agent. *Send p to q*, binary, takes a message from p's outgoing messages and applies it at q—a *value* is assigned to the local writer recorded for it in q's global writers table, reactivating any goals suspended on the corresponding reader, and is acknowledged; a *request* directs a pending value to its sender; an *acknowledgement* releases the pending value. *Input*, unary, writes the person's response at their agent, and belongs to no class. Cold-calls—messages between agents with no prior shared variables—are realised uniformly through a reserved index-0 serializer that lets multiple senders append to an agent's network input stream, so that a cold call is a Send like any other. Message delivery is the liveness of Send: a correct run takes every Send class that stays enabled. Two madGLP transitions are ∼-equivalent when they a̲r̲e̲ ̲S̲t̲a̲r̲t̲s̲ ̲o̲f̲ ̲t̲h̲e̲ ̲s̲a̲m̲e̲ ̲a̲g̲e̲n̲t̲,̲ ̲o̲r̲ perform the same Reduce (same agent, goal by identity, clause) or the same Send (same sender, receiver and message). The formal S̲t̲a̲r̲t̲,̲ Reduce, Send and Input transactions and this equivalence are defined in Definition (madGLP Transition System).  

## 53. IGLP, Index-0 Serializer for Cold-Calls, Remark (Cold-Call via Serializer)  (finding 23)

**Remark (Cold-Call via Serializer).**  
To send a cold-call message T to agent q, agent p spawns the goal global_send(T, _w(q,0), q). When T becomes known, the `'_send'` builtin detects that index is 0 and uses serializer semantics:  
1. The message sent is _w(q,0) := [T↑ | _w(q,0)], wrapping T in a list cell with the serializer writer as tail, under a serial i that p allocates from its global-name counter in its incarnation e (§(Networking Seam)), so that (p, e, i) is unique for the whole run as every global name is  
2. When q receives this message from p and (p, e, i) ∉ D_q, it assigns N_q := [T_q↓ | ~~N'_q]~~ N̲'̲_̲q̲?̲]̲ where N'_q is a fresh local writer; when (p, e, i) ∈ D_q the message is a repeat and is dropped  
3. The entry at index 0 is updated to (N'_q, D_q ∪ {(p, e, i)}), not removed  
This allows multiple agents to send cold-calls to q concurrently; messages are serialized onto q's network input stream in an arbitrary order determined by message arrival, and a message the network delivers twice is appended once.  

## 54. IGLP, Held Links, Remark (Authorised Runs)  (finding 15)

**Remark (Authorised Runs).**  
A refusal drops a link, and the retirement of an agent (Definition (Retire an Agent)) drops its links, so the value such a link would have carried never arrives and the maGLP Communicate it implements is never taken. The correctness results below concern *authorised runs*—runs in which every reported link is authorised and no agent is retired. ~~They concern acyclic runs: madGLP, as dGLP,~~ m̲a̲d̲G̲L̲P̲,̲ ̲a̲s̲ ̲d̲G̲L̲P̲ ̲a̲n̲d̲ ̲m̲a̲G̲L̲P̲,̲ makes no occurs check (Remark (No Occurs ~~Check)), and a madGLP run is *acyclic* if the writer mgu of each of its Reduce transactions is acyclic and the reconstructed readers substitution of each agent (Definition (Reconstructed Readers Substitution)) stays acyclic.~~ C̲h̲e̲c̲k̲)̲)̲.̲  

## 55. IGLP, madGLP Local States and Transitions, Definition (madGLP Local State)  (finding 23)

**Definition (madGLP Local State).**  
The local state of agent p ∈ Π is a tuple sₚ = (Rₚ, Wₚ, Uₚ, ~~Mₚ)~~ M̲ₚ̲,̲ ̲e̲ₚ̲,̲ ̲E̲ₚ̲,̲ ̲B̲ₚ̲)̲ where:  
1. Rₚ = (Aₚ, Sₚ, Fₚ) is a *deterministic resolvent*: Aₚ is a queue of active goals, Sₚ contains suspended goals paired with blocking readers, and Fₚ contains failed goals  
2. Wₚ is a *global writers table*  
3. Uₚ is a set of *imported-writer records* (Definition (Imported-Writer Records))  
4. Mₚ is a set of *outgoing messages*; a delivered reader-name value remains in Mₚ, marked *pending*, until acknowledged, and a held message remains marked *held* until authorised (§(Held Links))  
5. eₚ is the incarnation of p (Definition (Incarnation)), and Eₚ is the *known incarnations* of p: a partial function from agents to incarnations, and Bₚ is the set of *retired agents* of p, empty at the start  

## 56. IGLP, madGLP Local States and Transitions, Definition (madGLP Transition System)  (finding 18, 23)

**Definition (madGLP Transition System).**  
The *madGLP transition system* over agents P ⊂ Π and a GLP program is the multiagent transition system madGLP = (C, c₀, T, ∼) where C is the set of madGLP configurations, c₀ =̲ ̲{̲s̲₀̲}̲^̲P̲ is the initial ~~configuration with empty resolvents except for the initial `agent` goal and index-0 serializer entry,~~ c̲o̲n̲f̲i̲g̲u̲r̲a̲t̲i̲o̲n̲,̲ ̲s̲₀̲ ̲b̲e̲i̲n̲g̲ ̲t̲h̲e̲ ̲l̲o̲c̲a̲l̲ ̲s̲t̲a̲t̲e̲ ̲w̲h̲o̲s̲e̲ ̲r̲e̲s̲o̲l̲v̲e̲n̲t̲ ̲h̲a̲s̲ ̲t̲h̲e̲ ̲o̲n̲e̲ ̲g̲o̲a̲l̲ ̲`a̲g̲e̲n̲t̲(̲c̲h̲(̲_̲?̲,̲_̲)̲,̲c̲h̲(̲_̲?̲,̲_̲)̲)̲`,̲ ̲a̲c̲t̲i̲v̲e̲,̲ ̲a̲n̲d̲ ̲w̲h̲o̲s̲e̲ ̲o̲t̲h̲e̲r̲ ̲c̲o̲m̲p̲o̲n̲e̲n̲t̲s̲ ̲a̲r̲e̲ ̲e̲m̲p̲t̲y̲,̲ T is the set of t̲h̲e̲ ̲S̲t̲a̲r̲t̲ ̲t̲r̲a̲n̲s̲a̲c̲t̲i̲o̲n̲s̲,̲ ̲i̲n̲ ̲e̲a̲c̲h̲ ̲o̲f̲ ̲w̲h̲i̲c̲h̲ ̲a̲n̲ ̲a̲g̲e̲n̲t̲ ̲p̲ ̲w̲i̲t̲h̲ ̲s̲ₚ̲ ̲=̲ ̲s̲₀̲ ̲r̲e̲p̲l̲a̲c̲e̲s̲ ̲t̲h̲i̲s̲ ̲g̲o̲a̲l̲ ̲b̲y̲ ̲`a̲g̲e̲n̲t̲(̲c̲h̲(̲U̲?̲,̲V̲)̲,̲c̲h̲(̲N̲?̲,̲O̲)̲)̲`,̲ ̲`p̲e̲r̲s̲o̲n̲(̲V̲?̲,̲U̲)̲` ̲a̲n̲d̲ ̲`s̲e̲n̲d̲_̲t̲o̲_̲n̲e̲t̲(̲O̲?̲)̲`,̲ ̲w̲h̲e̲r̲e̲ ̲`U̲`,̲ ̲`V̲`,̲ ̲`N̲` ̲a̲n̲d̲ ̲`O̲` ̲a̲r̲e̲ ̲d̲i̲s̲t̲i̲n̲c̲t̲ ̲f̲r̲e̲s̲h̲ ̲v̲a̲r̲i̲a̲b̲l̲e̲s̲,̲ ̲p̲u̲t̲s̲ ̲t̲h̲e̲ ̲s̲e̲r̲i̲a̲l̲i̲z̲e̲r̲ ̲e̲n̲t̲r̲y̲ ̲(̲N̲,̲ ̲∅̲)̲ ̲a̲t̲ ̲i̲n̲d̲e̲x̲ ̲0̲ ̲o̲f̲ ̲W̲ₚ̲ ̲a̲n̲d̲ ̲p̲u̲t̲s̲ ̲i̲t̲s̲ ̲i̲n̲c̲a̲r̲n̲a̲t̲i̲o̲n̲ ̲i̲n̲ ̲e̲ₚ̲,̲ ̲a̲n̲d̲ ̲o̲f̲ ̲t̲h̲e̲ Reduce, Send and Input transactions defined below, o̲f̲ ̲w̲h̲i̲c̲h̲ ̲I̲n̲p̲u̲t̲ ̲a̲l̲o̲n̲e̲ ̲c̲h̲a̲n̲g̲e̲s̲ ̲t̲h̲e̲ ̲g̲o̲a̲l̲ ̲`p̲e̲r̲s̲o̲n̲` ̲o̲t̲h̲e̲r̲w̲i̲s̲e̲ ̲t̲h̲a̲n̲ ̲b̲y̲ ̲i̲n̲s̲t̲a̲n̲t̲i̲a̲t̲i̲o̲n̲,̲ and two transitions are ∼-equivalent when they a̲r̲e̲ ̲S̲t̲a̲r̲t̲s̲ ̲o̲f̲ ̲t̲h̲e̲ ̲s̲a̲m̲e̲ ̲a̲g̲e̲n̲t̲,̲ ̲o̲r̲ perform the same Reduce (same agent, goal by identity, clause) or the same Send (same sender, receiver and message); an Input transition is in no class.  

## 57. IGLP, madGLP Local States and Transitions, paragraph  (finding 23)

Entries in the global writers table Wₚ route incoming assignments to local writers: (X, q) at index i binds X to assignments arriving via _w(p,i) from q, and (X_q, p, i) binds X_q to assignments arriving via _r(p,i) from p. Index 0 holds the serializer entry (Nₚ, ~~∗),~~ D̲ₚ̲)̲,̲ which is updated (not removed) on each cold-call so that multiple senders can append to the network input stream.  

## 58. IGLP, madGLP Local States and Transitions, Definition (madGLP Reduce Transaction)  (finding 5)

**Definition (madGLP Reduce Transaction).**  
The unary Reduce transaction for agent p where s̲ₚ̲ ̲≠̲ ̲s̲₀̲ ̲a̲n̲d̲ Aₚ = A · Aᵣ transitions sₚ → s'ₚ with exactly one of the following holding:  
1. **Reduce:** The GLP reduction of A with the first applicable clause ~~C~~ C̲,̲ ̲r̲e̲n̲a̲m̲e̲d̲ ̲t̲o̲ ̲v̲a̲r̲i̲a̲b̲l̲e̲s̲ ̲o̲f̲ ̲p̲ ̲n̲e̲w̲ ̲t̲o̲ ̲t̲h̲e̲ ̲r̲u̲n̲,̲ succeeds with (B, σ̂). Let R = reactivate(Sₚ, σ̂?). Then:  
  A'ₚ = (Aᵣ · B · ~~R)σ̂σ̂?,~~ R̲)̲μ̲,̲ S'ₚ = (Sₚ ∖ {(G, W) : G ∈ ~~R})σ̂?, F'ₚ = Fₚσ̂?~~ R̲}̲)̲μ̲,̲ ̲F̲'̲ₚ̲ ̲=̲ ̲F̲ₚ̲μ̲  
  w̲h̲e̲r̲e̲,̲ ̲h̲e̲r̲e̲ ̲a̲n̲d̲ ̲b̲e̲l̲o̲w̲,̲ ̲μ̲ ̲a̲p̲p̲l̲i̲e̲s̲ ̲σ̲̲̂?̲ ̲t̲o̲ ̲a̲ ̲g̲o̲a̲l̲ ̲u̲n̲t̲i̲l̲ ̲n̲o̲ ̲r̲e̲a̲d̲e̲r̲ ̲t̲h̲a̲t̲ ̲σ̲̲̂?̲ ̲a̲s̲s̲i̲g̲n̲s̲ ̲o̲c̲c̲u̲r̲s̲ ̲i̲n̲ ̲i̲t̲ ̲(̲D̲e̲f̲i̲n̲i̲t̲i̲o̲n̲ ̲(̲d̲G̲L̲P̲ ̲T̲r̲a̲n̲s̲i̲t̲i̲o̲n̲ ̲S̲y̲s̲t̲e̲m̲)̲)̲.̲  
2. **Suspend:** No clause succeeds, but the GLP reduction of A with at least one clause suspends. Let W = ⋃_C W_C where W_C is the suspension set for clause C. Then:  
  A'ₚ = Aᵣ, S'ₚ = Sₚ ∪ {(A, W)}, F'ₚ = Fₚ  
3. **Fail:** No clause succeeds and no clause suspends. Then:  
  A'ₚ = Aᵣ, S'ₚ = Sₚ, F'ₚ = Fₚ ∪ {A}  

## 59. IGLP, madGLP Local States and Transitions, Definition (madGLP Input Transaction)  (finding 7, 8, 18)

**Definition (madGLP Input Transaction).**  
The unary Input transaction for agent p assigns a writer X ~~the program handed to the person—the writer of~~ t̲h̲a̲t̲ ̲o̲c̲c̲u̲r̲s̲ ̲i̲n̲ ̲t̲h̲e̲ ̲g̲o̲a̲l̲ ̲`p̲e̲r̲s̲o̲n̲` ̲o̲f̲ ̲p̲,̲ the tail of the person's input ~~stream,~~ s̲t̲r̲e̲a̲m̲ or a writer in a message on the person's output ~~stream—a term T~~ s̲t̲r̲e̲a̲m̲,̲ ̲a̲ ̲t̲e̲r̲m̲ ̲T̲ ̲∉̲ ̲𝒱̲ whose variables are ~~fresh.~~ f̲r̲e̲s̲h̲,̲ ̲a̲n̲d̲ ̲r̲e̲p̲l̲a̲c̲e̲s̲ ̲X̲ ̲i̲n̲ ̲t̲h̲e̲ ̲g̲o̲a̲l̲ ̲`p̲e̲r̲s̲o̲n̲` ̲b̲y̲ ̲t̲h̲e̲ ̲t̲e̲r̲m̲ ̲T̲ ̲w̲i̲t̲h̲ ̲e̲a̲c̲h̲ ̲o̲f̲ ̲i̲t̲s̲ ̲v̲a̲r̲i̲a̲b̲l̲e̲s̲ ̲r̲e̲p̲l̲a̲c̲e̲d̲ ̲b̲y̲ ̲i̲t̲s̲ ̲p̲a̲i̲r̲e̲d̲ ̲v̲a̲r̲i̲a̲b̲l̲e̲.̲ ̲I̲f̲ ̲X̲ ̲i̲s̲ ̲t̲h̲e̲ ̲t̲a̲i̲l̲ ̲o̲f̲ ̲t̲h̲e̲ ̲p̲e̲r̲s̲o̲n̲'̲s̲ ̲i̲n̲p̲u̲t̲ ̲s̲t̲r̲e̲a̲m̲,̲ ̲t̲h̲e̲n̲ ̲T̲ ̲i̲s̲ ̲a̲ ̲l̲i̲s̲t̲ ̲c̲e̲l̲l̲ ̲[̲M̲|̲Y̲?̲]̲.̲ Let σ̂ = {X := T} and R = reactivate(Sₚ, σ̂?). Then:  
A'ₚ = (Aₚ · ~~R)σ̂σ̂?, S'ₚ = Sₚ~~ R̲)̲μ̲,̲ ̲S̲'̲ₚ̲ ̲=̲ ̲(̲S̲ₚ̲ ∖ {(G, W) : G ∈ ~~R}, F'ₚ = Fₚ~~ R̲}̲)̲μ̲,̲ ̲F̲'̲ₚ̲ ̲=̲ ̲F̲ₚ̲μ̲  

## 60. IGLP, madGLP Local States and Transitions, Definition (madGLP Send Transaction)  (finding 7)

**Definition (madGLP Send Transaction).**  
The binary Send transaction from agent p to agent q is enabled when (m, q) ∈ Mₚ is undelivered and not held (§(Held ~~Links)).~~ L̲i̲n̲k̲s̲)̲)̲ ̲a̲n̲d̲ ̲s̲_̲q̲ ̲≠̲ ̲s̲₀̲.̲ It removes (m, q) from Mₚ—a reader-name value instead remains in Mₚ, marked *pending*, until acknowledged (§(Requests and Acknowledgements))—and, unless q drops m (below), applies m at q, with exactly one of the following holding:  
1. **Serializer (m = (_w(q, 0) := [T↑ | _w(q,0)]) under serial i of p's incarnation e):** q holds the entry (N_q, D_q) at index 0 in W_q. If (p, e, i) ∈ D_q, m is a repeat: nothing changes at q. Otherwise let N'_q be a fresh local writer, σ̂ = {N_q := [T_q↓ | N'_q?]}, and R = reactivate(S_q, σ̂?). Then:  
  A'_q = (A_q · ~~R)σ̂σ̂?, S'_q = S_q~~ R̲)̲μ̲,̲ ̲S̲'̲_̲q̲ ̲=̲ ̲(̲S̲_̲q̲ ∖ {(G, W) : G ∈ ~~R}, F'_q = F_q~~ R̲}̲)̲μ̲,̲ ̲F̲'̲_̲q̲ ̲=̲ ̲F̲_̲q̲μ̲  
  The entry at index 0 in W'_q becomes (N'_q, D_q ∪ {(p, e, i)}).  
2. **Writer (m = (_w(q, i) := T↑), i > 0):** q holds the entry (X, o) at index i in W_q; p need not be o, the name having been forwarded (Definition (Globalize)), and when p ≠ o the assignment is held at q and applied on authorisation (§(Held Links)). Let σ̂ = {X := T_q↓} and R = reactivate(S_q, σ̂?). Then:  
  A'_q = (A_q · ~~R)σ̂σ̂?, S'_q = S_q~~ R̲)̲μ̲,̲ ̲S̲'̲_̲q̲ ̲=̲ ̲(̲S̲_̲q̲ ∖ {(G, W) : G ∈ ~~R}, F'_q = F_q~~ R̲}̲)̲μ̲,̲ ̲F̲'̲_̲q̲ ̲=̲ ̲F̲_̲q̲μ̲  
  The entry at index i is removed from W'_q.  
3. **Reader (m = (_r(o, i) := T↑)):** q is the agent that localized _r(o,i), holding the entry (X_q, o, i) in W_q. Let σ̂ = {X_q := T_q↓} and R = reactivate(S_q, σ̂?). Then:  
  A'_q = (A_q · ~~R)σ̂σ̂?, S'_q = S_q~~ R̲)̲μ̲,̲ ̲S̲'̲_̲q̲ ̲=̲ ̲(̲S̲_̲q̲ ∖ {(G, W) : G ∈ ~~R}, F'_q = F_q~~ R̲}̲)̲μ̲,̲ ̲F̲'̲_̲q̲ ̲=̲ ̲F̲_̲q̲μ̲  
  The entry matching (o, i) is removed from W'_q, and (ack(_r(o,i)), p) is added to M'_q.  
4. **Request (m = req(_r(q, i))):** q is the anchor. A request repeating a (link, requester) pair already recorded is dropped, the link held, authorised or closed. Otherwise the request is held (§(Held Links)); on authorisation q records p among the holders of the link _r(q,i), and if a pending value addressed by _r(q,i) is in M_q, a copy addressed to p is added, undelivered (§(Requests and Acknowledgements)). A request for a closed link is dropped.  
5. **Acknowledgement (m = ack(_r(o, i))):** q is the sender of the acknowledged value; let V be the pending value addressed by _r(o,i) in M_q. q records p as the holder of every link whose reader name anchored at q occurs in V, re-addressing any pending value of such a link to p; it then removes V from M_q. An acknowledgement for a closed link is dropped.  
6. **Gone (m = gone(G)):** q retires its end of the link G, where it has one (Definition (Retire)): the entry, or the record and the `global_send` goal, and the messages of the link in M_q. Nothing else changes at q.  
In every case E'_q(p) is the incarnation m carries, and q retires (Definition (Retire)) every link end whose other end is at p and whose recorded incarnation of p is below it. Agent q drops m, and nothing changes at q, in two cases. One is p ∈ B_q, q having retired p (Definition (Retire an Agent)). The other is that m carries an incarnation below E_q(p), m being a message of an earlier incarnation of p. Agent q applies no value, request or acknowledgement addressed to an earlier incarnation of q: it adds (gone(G), p) to M'_q for the name G of the message, and nothing else changes at q.  

## 61. IGLP, madGLP Local States and Transitions, Remark (Message Delivery)  (finding 17, 18)

**Remark (Message Delivery).**  
Send p to q is the delivery of m: a Send class that stays enabled is taken in a correct run, as every class is, so every message is delivered. ~~The binary~~ Send is to madGLP what Communicate and Cold-call are to maGLP; the index-0 serializer lets several senders append to one agent's network input stream. The network below may carry a message more than once, the layer retransmitting after a lost acknowledgement. A repeat is harmless everywhere but at the serializer: a value finds its entry removed, a request or acknowledgement for a closed link is dropped (§(Requests and Acknowledgements)), a request repeating a recorded requester or an assignment for a link already holding one is dropped (§(Held Links)); the serializer appends a cold call once, by its serial (Definition (Index-0 Serializer)).  

## 62. IGLP, Graceful Exit, Crash and Restart, paragraph  (finding 8, 18)

A crash erases the local state. The agent ~~restarts in its initial local state,~~ s̲t̲a̲r̲t̲s̲ ̲a̲g̲a̲i̲n̲,̲ under the same key pair and in a new incarnation.  

## 63. IGLP, Graceful Exit, Crash and Restart, Definition (Restart after a Crash)  (finding 8, 18)

**Definition (Restart after a Crash).**  
The local state of agent p at a restart after a crash is ~~its initial local state,~~ t̲h̲a̲t̲ ̲a̲f̲t̲e̲r̲ ̲a̲ ̲S̲t̲a̲r̲t̲ ̲p̲,̲ with eₚ one above the incarnation p crashed in.  

## 64. IGLP, Correctness Proofs, Definition (Reconstructed Resolvent), deleted  (finding 21)

~~**Definition (Reconstructed Resolvent).**~~  
~~Given a madGLP local state (Rₚ, Wₚ, Uₚ, Mₚ) where Rₚ = (Aₚ, Sₚ, Fₚ), the *reconstructed resolvent* at agent p is:~~  
~~Gₚ = Aₚ ∪ {A : (A, W) ∈ Sₚ} ∪ Fₚ~~  

## 65. IGLP, Correctness Proofs, Definition (Reconstructed Readers Substitution), deleted  (finding 21)

~~**Definition (Reconstructed Readers Substitution).**~~  
~~Given a madGLP configuration c', the *reconstructed readers substitution* σₚ for agent p is derived from undelivered values: for each value produced at p whose link is still open—undelivered, or pending with its addressed entry not yet consumed—include the corresponding reader assignment in σₚ according to the variable correspondence.~~  

## 66. IGLP, Correctness Proofs, Definition (maGLP Pair), new  (finding 21)

**D̲e̲f̲i̲n̲i̲t̲i̲o̲n̲ ̲(̲m̲a̲G̲L̲P̲ ̲P̲a̲i̲r̲)̲.̲**  
E̲v̲e̲r̲y̲ ̲v̲a̲r̲i̲a̲b̲l̲e̲ ̲p̲a̲i̲r̲ ̲o̲f̲ ̲a̲ ̲m̲a̲d̲G̲L̲P̲ ̲r̲u̲n̲ ̲h̲a̲s̲ ̲a̲ ̲*m̲a̲G̲L̲P̲ ̲p̲a̲i̲r̲*.̲ ̲A̲ ̲p̲a̲i̲r̲ ̲o̲f̲ ̲a̲ ̲S̲t̲a̲r̲t̲,̲ ̲o̲f̲ ̲a̲ ̲r̲e̲n̲a̲m̲e̲d̲ ̲c̲l̲a̲u̲s̲e̲,̲ ̲o̲f̲ ̲t̲h̲e̲ ̲f̲r̲e̲s̲h̲ ̲v̲a̲r̲i̲a̲b̲l̲e̲s̲ ̲o̲f̲ ̲a̲n̲ ̲I̲n̲p̲u̲t̲ ̲o̲r̲ ̲o̲f̲ ̲a̲n̲ ̲e̲n̲t̲r̲y̲ ̲a̲t̲ ̲i̲n̲d̲e̲x̲ ̲0̲ ̲i̲s̲ ̲i̲t̲s̲ ̲o̲w̲n̲ ̲m̲a̲G̲L̲P̲ ̲p̲a̲i̲r̲.̲ ̲T̲h̲e̲ ̲p̲a̲i̲r̲ ̲t̲h̲a̲t̲ ̲L̲o̲c̲a̲l̲i̲z̲e̲ ̲c̲r̲e̲a̲t̲e̲s̲ ̲f̲o̲r̲ ̲a̲ ̲g̲l̲o̲b̲a̲l̲ ̲n̲a̲m̲e̲ ̲(̲D̲e̲f̲i̲n̲i̲t̲i̲o̲n̲ ̲(̲L̲o̲c̲a̲l̲i̲z̲e̲)̲)̲ ̲h̲a̲s̲ ̲t̲h̲e̲ ̲m̲a̲G̲L̲P̲ ̲p̲a̲i̲r̲ ̲o̲f̲ ̲t̲h̲e̲ ̲p̲a̲i̲r̲ ̲w̲h̲o̲s̲e̲ ̲v̲a̲r̲i̲a̲b̲l̲e̲ ̲w̲a̲s̲ ̲r̲e̲p̲l̲a̲c̲e̲d̲ ̲b̲y̲ ̲t̲h̲e̲ ̲n̲a̲m̲e̲ ̲w̲h̲e̲n̲ ̲t̲h̲e̲ ̲n̲a̲m̲e̲ ̲w̲a̲s̲ ̲a̲l̲l̲o̲c̲a̲t̲e̲d̲ ̲(̲D̲e̲f̲i̲n̲i̲t̲i̲o̲n̲ ̲(̲G̲l̲o̲b̲a̲l̲i̲z̲e̲)̲)̲.̲  

## 67. IGLP, Correctness Proofs, paragraph, new  (finding 21)

S̲o̲ ̲t̲h̲e̲ ̲t̲w̲o̲ ̲l̲o̲c̲a̲l̲ ̲p̲a̲i̲r̲s̲ ̲o̲f̲ ̲a̲ ̲g̲l̲o̲b̲a̲l̲ ̲l̲i̲n̲k̲ ̲(̲D̲e̲f̲i̲n̲i̲t̲i̲o̲n̲ ̲(̲G̲l̲o̲b̲a̲l̲ ̲L̲i̲n̲k̲)̲)̲ ̲h̲a̲v̲e̲ ̲o̲n̲e̲ ̲m̲a̲G̲L̲P̲ ̲p̲a̲i̲r̲.̲ ̲I̲t̲ ̲i̲s̲ ̲t̲h̲e̲ ̲a̲n̲c̲h̲o̲r̲'̲s̲,̲ ̲a̲s̲ ̲t̲h̲e̲ ̲g̲l̲o̲b̲a̲l̲ ̲n̲a̲m̲e̲ ̲i̲s̲ ̲k̲e̲y̲e̲d̲ ̲b̲y̲ ̲t̲h̲a̲t̲ ̲a̲g̲e̲n̲t̲ ̲(̲D̲e̲f̲i̲n̲i̲t̲i̲o̲n̲ ̲(̲V̲a̲r̲i̲a̲b̲l̲e̲s̲ ̲o̲f̲ ̲a̲n̲ ̲A̲g̲e̲n̲t̲)̲)̲.̲  

## 68. IGLP, Correctness Proofs, Definition (Implementation Mapping π)  (finding 21)

~~**Definition (Implementation Mapping π).**~~  
~~The implementation mapping π from madGLP configurations to maGLP configurations is defined as follows. For each agent p:~~  
~~πₚ(Rₚ, Wₚ, Uₚ, Mₚ) = (Gₚ, σₚ)~~  
~~where Gₚ is the reconstructed resolvent (Definition (Reconstructed Resolvent)) with `global_send` goals removed and each local variable replaced by its corresponding maGLP variable according to the variable correspondence (Definition (Global Link))—the two local pairs of a global link map to one maGLP variable, a variable of the link's anchor (Definition (Variables of an Agent)), as its global name is keyed by that agent—and σₚ is the reconstructed readers substitution (Definition (Reconstructed Readers Substitution)).~~  
~~The global mapping π: C' → C applies this construction to each agent's local state.~~  

**D̲e̲f̲i̲n̲i̲t̲i̲o̲n̲ ̲(̲I̲m̲p̲l̲e̲m̲e̲n̲t̲a̲t̲i̲o̲n̲ ̲M̲a̲p̲p̲i̲n̲g̲ ̲π̲)̲.̲**  
T̲h̲e̲ ̲i̲m̲p̲l̲e̲m̲e̲n̲t̲a̲t̲i̲o̲n̲ ̲m̲a̲p̲p̲i̲n̲g̲ ̲π̲ ̲m̲a̲p̲s̲ ̲a̲ ̲f̲i̲n̲i̲t̲e̲ ̲m̲a̲d̲G̲L̲P̲ ̲r̲u̲n̲ ̲r̲'̲ ̲t̲o̲ ̲t̲h̲e̲ ̲m̲a̲G̲L̲P̲ ̲c̲o̲n̲f̲i̲g̲u̲r̲a̲t̲i̲o̲n̲ ̲o̲f̲ ̲t̲h̲e̲ ̲l̲o̲c̲a̲l̲ ̲s̲t̲a̲t̲e̲s̲ ̲(̲G̲ₚ̲,̲ ̲σ̲ₚ̲)̲,̲ ̲p̲ ̲∈̲ ̲P̲,̲ ̲w̲h̲e̲r̲e̲:̲  
1̲.̲ ̲G̲ₚ̲ ̲h̲a̲s̲ ̲t̲h̲e̲ ̲a̲c̲t̲i̲v̲e̲,̲ ̲t̲h̲e̲ ̲s̲u̲s̲p̲e̲n̲d̲e̲d̲ ̲a̲n̲d̲ ̲t̲h̲e̲ ̲f̲a̲i̲l̲e̲d̲ ̲g̲o̲a̲l̲s̲ ̲o̲f̲ ̲p̲ ̲i̲n̲ ̲t̲h̲e̲ ̲l̲a̲s̲t̲ ̲c̲o̲n̲f̲i̲g̲u̲r̲a̲t̲i̲o̲n̲ ̲o̲f̲ ̲r̲'̲,̲ ̲w̲i̲t̲h̲o̲u̲t̲ ̲t̲h̲e̲ ̲`g̲l̲o̲b̲a̲l̲_̲s̲e̲n̲d̲` ̲g̲o̲a̲l̲s̲,̲ ̲a̲n̲d̲ ̲w̲i̲t̲h̲ ̲`n̲e̲t̲w̲o̲r̲k̲`(̲S̲,̲ ̲N̲ₚ̲)̲ ̲i̲n̲ ̲p̲l̲a̲c̲e̲ ̲o̲f̲ ̲t̲h̲e̲ ̲g̲o̲a̲l̲ ̲`s̲e̲n̲d̲_̲t̲o̲_̲n̲e̲t̲`.̲ ̲N̲ₚ̲ ̲i̲s̲ ̲t̲h̲e̲ ̲w̲r̲i̲t̲e̲r̲ ̲o̲f̲ ̲t̲h̲e̲ ̲e̲n̲t̲r̲y̲ ̲a̲t̲ ̲i̲n̲d̲e̲x̲ ̲0̲,̲ ̲a̲n̲d̲ ̲S̲ ̲i̲s̲ ̲t̲h̲e̲ ̲l̲i̲s̲t̲ ̲o̲f̲ ̲t̲h̲e̲ ̲c̲o̲l̲d̲ ̲c̲a̲l̲l̲s̲ ̲i̲n̲ ̲M̲ₚ̲ ̲w̲h̲o̲s̲e̲ ̲t̲a̲i̲l̲ ̲i̲s̲ ̲t̲h̲e̲ ̲a̲r̲g̲u̲m̲e̲n̲t̲ ̲o̲f̲ ̲`s̲e̲n̲d̲_̲t̲o̲_̲n̲e̲t̲`,̲ ̲o̲r̲ ̲`[̲]̲` ̲o̲n̲c̲e̲ ̲t̲h̲a̲t̲ ̲g̲o̲a̲l̲ ̲h̲a̲s̲ ̲e̲n̲d̲e̲d̲.̲  
2̲.̲ ̲σ̲ₚ̲ ̲h̲a̲s̲ ̲t̲h̲e̲ ̲a̲s̲s̲i̲g̲n̲m̲e̲n̲t̲s̲ ̲t̲h̲a̲t̲ ̲t̲h̲e̲ ̲R̲e̲d̲u̲c̲e̲ ̲p̲ ̲a̲n̲d̲ ̲I̲n̲p̲u̲t̲ ̲p̲ ̲t̲r̲a̲n̲s̲a̲c̲t̲i̲o̲n̲s̲ ̲o̲f̲ ̲r̲'̲,̲ ̲a̲n̲d̲ ̲t̲h̲e̲ ̲S̲e̲n̲d̲ ̲t̲r̲a̲n̲s̲a̲c̲t̲i̲o̲n̲s̲ ̲o̲f̲ ̲r̲'̲ ̲t̲h̲a̲t̲ ̲b̲r̲i̲n̲g̲ ̲a̲ ̲c̲o̲l̲d̲ ̲c̲a̲l̲l̲ ̲t̲o̲ ̲p̲,̲ ̲a̲d̲d̲ ̲t̲o̲ ̲t̲h̲e̲ ̲r̲e̲a̲d̲e̲r̲s̲ ̲s̲u̲b̲s̲t̲i̲t̲u̲t̲i̲o̲n̲ ̲o̲f̲ ̲p̲ ̲i̲n̲ ̲m̲a̲G̲L̲P̲ ̲(̲D̲e̲f̲i̲n̲i̲t̲i̲o̲n̲ ̲(̲M̲u̲l̲t̲i̲a̲g̲e̲n̲t̲ ̲G̲L̲P̲)̲)̲.̲ ̲A̲n̲ ̲a̲s̲s̲i̲g̲n̲m̲e̲n̲t̲ ̲{̲X̲?̲ ̲:̲=̲ ̲T̲}̲ ̲l̲e̲a̲v̲e̲s̲ ̲σ̲ₚ̲ ̲w̲h̲e̲n̲ ̲r̲'̲ ̲r̲e̲p̲l̲a̲c̲e̲s̲ ̲X̲?̲ ̲b̲y̲ ̲i̲t̲s̲ ̲v̲a̲l̲u̲e̲ ̲i̲n̲ ̲a̲ ̲g̲o̲a̲l̲ ̲o̲f̲ ̲G̲_̲q̲,̲ ̲f̲o̲r̲ ̲s̲o̲m̲e̲ ̲q̲ ̲∈̲ ̲P̲.̲  
3̲.̲ ̲E̲v̲e̲r̲y̲ ̲v̲a̲r̲i̲a̲b̲l̲e̲ ̲o̲f̲ ̲t̲h̲e̲s̲e̲ ̲g̲o̲a̲l̲s̲ ̲a̲n̲d̲ ̲a̲s̲s̲i̲g̲n̲m̲e̲n̲t̲s̲ ̲i̲s̲ ̲r̲e̲p̲l̲a̲c̲e̲d̲ ̲b̲y̲ ̲i̲t̲s̲ ̲c̲o̲u̲n̲t̲e̲r̲p̲a̲r̲t̲ ̲i̲n̲ ̲i̲t̲s̲ ̲m̲a̲G̲L̲P̲ ̲p̲a̲i̲r̲,̲ ̲a̲n̲d̲ ̲e̲v̲e̲r̲y̲ ̲g̲l̲o̲b̲a̲l̲ ̲n̲a̲m̲e̲ ̲i̲n̲ ̲a̲ ̲c̲o̲l̲d̲ ̲c̲a̲l̲l̲ ̲o̲f̲ ̲M̲ₚ̲ ̲b̲y̲ ̲t̲h̲e̲ ̲v̲a̲r̲i̲a̲b̲l̲e̲ ̲i̲t̲ ̲w̲a̲s̲ ̲a̲l̲l̲o̲c̲a̲t̲e̲d̲ ̲f̲o̲r̲.̲ ̲T̲h̲e̲n̲,̲ ̲w̲h̲e̲r̲e̲ ̲a̲ ̲r̲e̲a̲d̲e̲r̲ ̲X̲?̲ ̲o̲c̲c̲u̲r̲s̲ ̲i̲n̲ ̲a̲ ̲g̲o̲a̲l̲ ̲a̲n̲d̲ ̲s̲o̲m̲e̲ ̲σ̲_̲q̲ ̲h̲a̲s̲ ̲{̲X̲?̲ ̲:̲=̲ ̲Y̲?̲}̲,̲ ̲t̲h̲e̲ ̲v̲a̲l̲u̲e̲ ̲b̲e̲i̲n̲g̲ ̲a̲ ̲r̲e̲a̲d̲e̲r̲,̲ ̲Y̲?̲ ̲r̲e̲p̲l̲a̲c̲e̲s̲ ̲X̲?̲ ̲i̲n̲ ̲t̲h̲e̲ ̲g̲o̲a̲l̲ ̲a̲n̲d̲ ̲t̲h̲e̲ ̲a̲s̲s̲i̲g̲n̲m̲e̲n̲t̲ ̲l̲e̲a̲v̲e̲s̲ ̲σ̲_̲q̲,̲ ̲r̲e̲p̲e̲a̲t̲e̲d̲l̲y̲.̲  

## 69. IGLP, Correctness Proofs, paragraph, new  (finding 21)

T̲h̲e̲ ̲l̲a̲s̲t̲ ̲r̲e̲p̲l̲a̲c̲e̲m̲e̲n̲t̲ ̲i̲s̲ ̲n̲e̲e̲d̲e̲d̲ ̲s̲i̲n̲c̲e̲ ̲`g̲l̲o̲b̲a̲l̲_̲s̲e̲n̲d̲` ̲s̲e̲n̲d̲s̲ ̲a̲ ̲v̲a̲l̲u̲e̲ ̲o̲n̲c̲e̲ ̲i̲t̲ ̲i̲s̲ ̲k̲n̲o̲w̲n̲:̲ ̲m̲a̲d̲G̲L̲P̲ ̲d̲o̲e̲s̲ ̲n̲o̲t̲ ̲s̲e̲n̲d̲ ̲a̲ ̲r̲e̲a̲d̲e̲r̲ ̲t̲h̲a̲t̲ ̲i̲s̲ ̲a̲s̲s̲i̲g̲n̲e̲d̲ ̲t̲o̲ ̲a̲ ̲w̲r̲i̲t̲e̲r̲,̲ ̲a̲n̲d̲ ̲m̲a̲G̲L̲P̲ ̲c̲o̲m̲m̲u̲n̲i̲c̲a̲t̲e̲s̲ ̲i̲t̲.̲  

## 70. IGLP, Correctness Proofs, paragraph  (finding 21)

- The partition of goals into active, suspended, and failed  
- The suspension sets W for suspended goals  
- The global writers tables Wₚ and the imported-writer records Uₚ (routing information)  
- The message queues ~~Mₚ (except as they contribute to σ)~~ M̲ₚ̲,̲ ̲b̲u̲t̲ ̲f̲o̲r̲ ̲t̲h̲e̲i̲r̲ ̲c̲o̲l̲d̲ ̲c̲a̲l̲l̲s̲,̲ ̲a̲n̲d̲ ̲t̲h̲e̲ ̲i̲n̲c̲a̲r̲n̲a̲t̲i̲o̲n̲s̲ ̲a̲n̲d̲ ̲t̲h̲e̲ ̲r̲e̲t̲i̲r̲e̲d̲ ̲a̲g̲e̲n̲t̲s̲  
- The `global_send` goals (implementation mechanism)  
- The ~~pairing of~~ local variables—corresponding variables at different agents map to the same maGLP variable  

## 71. IGLP, Correctness Proofs, Proposition (Reduce Implementation)  (finding 21)

**Proposition (Reduce Implementation).**  
~~The madGLP Reduce transaction for~~ A̲ ̲S̲t̲a̲r̲t̲ ̲o̲f̲ agent p projects via π to ~~a maGLP Reduce transaction for p~~ t̲h̲e̲ ̲m̲a̲G̲L̲P̲ ̲S̲t̲a̲r̲t̲ ̲p̲.̲ ̲A̲ ̲R̲e̲d̲u̲c̲e̲ ̲o̲f̲ ̲p̲ ̲w̲i̲t̲h̲ ̲a̲ ̲c̲l̲a̲u̲s̲e̲ ̲o̲f̲ ̲t̲h̲e̲ ̲p̲r̲o̲g̲r̲a̲m̲ ̲p̲r̲o̲j̲e̲c̲t̲s̲ ̲v̲i̲a̲ ̲π̲ ̲t̲o̲ ̲t̲h̲e̲ ̲m̲a̲G̲L̲P̲ ̲R̲e̲d̲u̲c̲e̲ ̲p̲ ̲o̲f̲ ̲t̲h̲e̲ ̲s̲a̲m̲e̲ ̲g̲o̲a̲l̲ ̲w̲i̲t̲h̲ ̲t̲h̲e̲ ̲s̲a̲m̲e̲ ̲c̲l̲a̲u̲s̲e̲,̲ followed by the Communicate p to p transactions of the values it applies to the goals ~~holding their readers.~~ o̲f̲ ̲p̲,̲ ̲a̲n̲d̲ ̲b̲y̲ ̲t̲h̲e̲ ̲C̲o̲m̲m̲u̲n̲i̲c̲a̲t̲e̲s̲ ̲o̲f̲ ̲t̲h̲e̲ ̲a̲s̲s̲i̲g̲n̲m̲e̲n̲t̲s̲ ̲w̲h̲o̲s̲e̲ ̲v̲a̲l̲u̲e̲ ̲i̲s̲ ̲a̲ ̲r̲e̲a̲d̲e̲r̲ ̲t̲h̲a̲t̲ ̲o̲c̲c̲u̲r̲ ̲t̲h̲e̲n̲.̲ ̲E̲v̲e̲r̲y̲ ̲o̲t̲h̲e̲r̲ ̲R̲e̲d̲u̲c̲e̲ ̲t̲r̲a̲n̲s̲a̲c̲t̲i̲o̲n̲ ̲i̲s̲ ̲a̲ ̲s̲t̲u̲t̲t̲e̲r̲.̲  

## 72. IGLP, Correctness Proofs, Proof of Reduce Implementation  (finding 21)

**Proof.**  
~~madGLP Reduce selects~~ A̲ ̲S̲t̲a̲r̲t̲ ̲p̲u̲t̲s̲ ̲`s̲e̲n̲d̲_̲t̲o̲_̲n̲e̲t̲`(̲O̲?̲)̲ ̲a̲n̲d̲ ̲t̲h̲e̲ ̲e̲n̲t̲r̲y̲ ̲(̲N̲,̲ ̲∅̲)̲,̲ ̲a̲n̲d̲ ̲π̲ ̲h̲a̲s̲ ̲`n̲e̲t̲w̲o̲r̲k̲`(̲O̲?̲,̲N̲)̲ ̲f̲o̲r̲ ̲t̲h̲e̲m̲.̲ ̲B̲y̲ ̲t̲h̲e̲ ̲d̲e̲f̲i̲n̲i̲t̲i̲o̲n̲ ̲o̲f̲ ̲π̲,̲ ̲t̲h̲e̲ ̲g̲o̲a̲l̲ ̲A̲ ̲a̲t̲ the head of the active queue and ~~attempts reduction with the first applicable clause. If reduction succeeds with (B, σ̂), the body takes~~ i̲t̲s̲ ̲i̲m̲a̲g̲e̲ ̲d̲i̲f̲f̲e̲r̲ ̲i̲n̲ ̲t̲h̲e̲ ̲n̲a̲m̲e̲s̲ ̲o̲f̲ ̲t̲h̲e̲i̲r̲ ̲v̲a̲r̲i̲a̲b̲l̲e̲s̲,̲ ̲a̲ ̲r̲e̲a̲d̲e̲r̲ ̲f̲o̲r̲ ̲a̲ ̲r̲e̲a̲d̲e̲r̲ ̲a̲n̲d̲ ̲a̲ ̲w̲r̲i̲t̲e̲r̲ ̲f̲o̲r̲ ̲a̲ ̲w̲r̲i̲t̲e̲r̲.̲ ̲S̲o̲ ̲C̲ ̲i̲s̲ ̲t̲h̲e̲ ̲f̲i̲r̲s̲t̲ ̲c̲l̲a̲u̲s̲e̲ ̲f̲o̲r̲ ̲w̲h̲i̲c̲h̲ ̲t̲h̲e̲ ̲G̲L̲P̲ ̲r̲e̲d̲u̲c̲t̲i̲o̲n̲ ̲s̲u̲c̲c̲e̲e̲d̲s̲ ̲i̲n̲ ̲b̲o̲t̲h̲.̲ ̲μ̲ ̲a̲p̲p̲l̲i̲e̲s̲ the head writers' values t̲o̲ ̲t̲h̲e̲ ̲b̲o̲d̲y̲,̲ ̲a̲s̲ ̲m̲a̲G̲L̲P̲'̲s̲ ̲R̲e̲d̲u̲c̲e̲ ̲d̲o̲e̲s̲,̲ and the goal writers' values ~~are applied to the local goals~~ t̲o̲ ̲t̲h̲e̲ ̲g̲o̲a̲l̲s̲ ̲o̲f̲ ̲p̲ holding their readers, ~~which maGLP's Reduce and its~~ a̲s̲ Communicate p to p ~~do; a~~ d̲o̲e̲s̲.̲ ̲A̲ goal writer whose reader is at another agent has its value sent by a `global_send` goal (Proposition (Communicate ~~Implementation)). π maps the result to the result. If Suspend or Fail, the goal is reclassified but remains in Gₚ = π(Rₚ).~~ I̲m̲p̲l̲e̲m̲e̲n̲t̲a̲t̲i̲o̲n̲)̲)̲,̲ ̲a̲n̲d̲ ̲i̲t̲s̲ ̲a̲s̲s̲i̲g̲n̲m̲e̲n̲t̲ ̲s̲t̲a̲y̲s̲ ̲i̲n̲ ̲σ̲ₚ̲,̲ ̲u̲n̲l̲e̲s̲s̲ ̲t̲h̲e̲ ̲v̲a̲l̲u̲e̲ ̲i̲s̲ ̲a̲ ̲r̲e̲a̲d̲e̲r̲.̲ ̲T̲h̲e̲n̲ ̲t̲h̲e̲ ̲C̲o̲m̲m̲u̲n̲i̲c̲a̲t̲e̲ ̲t̲h̲a̲t̲ ̲π̲ ̲r̲e̲q̲u̲i̲r̲e̲s̲ ̲i̲s̲ ̲e̲n̲a̲b̲l̲e̲d̲ ̲w̲h̲e̲r̲e̲ ̲t̲h̲e̲ ̲r̲e̲a̲d̲e̲r̲ ̲i̲t̲ ̲r̲e̲p̲l̲a̲c̲e̲s̲ ̲o̲c̲c̲u̲r̲s̲ ̲i̲n̲ ̲a̲ ̲g̲o̲a̲l̲.̲ ̲A̲ ̲S̲u̲s̲p̲e̲n̲d̲ ̲o̲r̲ ̲a̲ ̲F̲a̲i̲l̲ ̲r̲e̲c̲l̲a̲s̲s̲i̲f̲i̲e̲s̲ ̲t̲h̲e̲ ̲g̲o̲a̲l̲,̲ ̲w̲h̲i̲c̲h̲ ̲r̲e̲m̲a̲i̲n̲s̲ ̲i̲n̲ ̲G̲ₚ̲.̲ ̲A̲ ̲R̲e̲d̲u̲c̲e̲ ̲o̲f̲ ̲`s̲e̲n̲d̲_̲t̲o̲_̲n̲e̲t̲` ̲m̲o̲v̲e̲s̲ ̲a̲ ̲c̲o̲l̲d̲ ̲c̲a̲l̲l̲ ̲f̲r̲o̲m̲ ̲i̲t̲s̲ ̲a̲r̲g̲u̲m̲e̲n̲t̲ ̲t̲o̲ ̲M̲ₚ̲,̲ ̲a̲n̲d̲ ̲S̲ ̲i̲s̲ ̲a̲s̲ ̲i̲t̲ ̲w̲a̲s̲.̲ ̲A̲ ̲R̲e̲d̲u̲c̲e̲ ̲o̲f̲ ̲`g̲l̲o̲b̲a̲l̲_̲s̲e̲n̲d̲` ̲c̲h̲a̲n̲g̲e̲s̲ ̲n̲e̲i̲t̲h̲e̲r̲ ̲G̲ₚ̲ ̲n̲o̲r̲ ̲σ̲ₚ̲.̲  

## 73. IGLP, Correctness Proofs, Proposition (Input Implementation)  (finding 21)

**Proposition (Input Implementation).**  
The madGLP Input transaction for agent p projects via π to ~~a~~ t̲h̲e̲ maGLP Input transaction for p ~~followed~~ o̲f̲ ̲t̲h̲e̲ ̲s̲a̲m̲e̲ ̲a̲s̲s̲i̲g̲n̲m̲e̲n̲t̲,̲ ̲f̲o̲l̲l̲o̲w̲e̲d̲,̲ ̲w̲h̲e̲r̲e̲ ̲t̲h̲e̲ ̲r̲e̲a̲d̲e̲r̲ ̲o̲c̲c̲u̲r̲s̲ ̲i̲n̲ ̲a̲ ̲g̲o̲a̲l̲ ̲o̲f̲ ̲p̲,̲ by the Communicate p to p of ~~its~~ t̲h̲e̲ assignment.  

## 74. IGLP, Correctness Proofs, Proof of Input Implementation  (finding 21)

**Proof.**  
madGLP Input assigns the person's writer X := ~~T~~ T̲,̲ ̲c̲h̲a̲n̲g̲e̲s̲ ̲t̲h̲e̲ ̲g̲o̲a̲l̲ ̲`p̲e̲r̲s̲o̲n̲` ̲a̲s̲ ̲m̲a̲G̲L̲P̲ ̲I̲n̲p̲u̲t̲ ̲d̲o̲e̲s̲,̲ and applies σ̂? to p's goals, reactivating those suspended on X?; maGLP Input adds {X? := T} to σₚ and Communicate p to p applies it to Gₚ. ~~π maps the result to the result.~~ W̲h̲e̲r̲e̲ ̲X̲?̲ ̲i̲s̲ ̲a̲t̲ ̲a̲n̲o̲t̲h̲e̲r̲ ̲a̲g̲e̲n̲t̲,̲ ̲i̲t̲s̲ ̲v̲a̲l̲u̲e̲ ̲i̲s̲ ̲s̲e̲n̲t̲ ̲b̲y̲ ̲a̲ ̲`g̲l̲o̲b̲a̲l̲_̲s̲e̲n̲d̲` ̲g̲o̲a̲l̲ ̲a̲n̲d̲ ̲t̲h̲e̲ ̲a̲s̲s̲i̲g̲n̲m̲e̲n̲t̲ ̲s̲t̲a̲y̲s̲ ̲i̲n̲ ̲σ̲ₚ̲.̲  

## 75. IGLP, Correctness Proofs, Proposition (Communicate Implementation)  (finding 21)

~~**Proposition (Communicate Implementation).**~~  
~~maGLP's binary Communicate transaction from p to q is correctly implemented by madGLP's mechanism: a `global_send` goal fires (via Reduce) at the writer-owner, then Send p to q applies the assignment at the reader-owner.~~  

**P̲r̲o̲p̲o̲s̲i̲t̲i̲o̲n̲ ̲(̲C̲o̲m̲m̲u̲n̲i̲c̲a̲t̲e̲ ̲I̲m̲p̲l̲e̲m̲e̲n̲t̲a̲t̲i̲o̲n̲)̲.̲**  
L̲e̲t̲ ̲a̲ ̲S̲e̲n̲d̲ ̲t̲o̲ ̲q̲ ̲a̲p̲p̲l̲y̲ ̲a̲ ̲v̲a̲l̲u̲e̲ ̲t̲o̲ ̲a̲ ̲g̲o̲a̲l̲ ̲o̲f̲ ̲q̲,̲ ̲a̲n̲d̲ ̲l̲e̲t̲ ̲s̲ ̲b̲e̲ ̲t̲h̲e̲ ̲a̲g̲e̲n̲t̲ ̲t̲h̲a̲t̲ ̲a̲s̲s̲i̲g̲n̲e̲d̲ ̲t̲h̲e̲ ̲v̲a̲l̲u̲e̲ ̲t̲o̲ ̲t̲h̲e̲ ̲m̲a̲G̲L̲P̲ ̲w̲r̲i̲t̲e̲r̲ ̲X̲.̲ ̲T̲h̲e̲ ̲S̲e̲n̲d̲ ̲p̲r̲o̲j̲e̲c̲t̲s̲ ̲v̲i̲a̲ ̲π̲ ̲t̲o̲ ̲t̲h̲e̲ ̲m̲a̲G̲L̲P̲ ̲C̲o̲m̲m̲u̲n̲i̲c̲a̲t̲e̲ ̲s̲ ̲t̲o̲ ̲q̲ ̲o̲f̲ ̲t̲h̲e̲ ̲a̲s̲s̲i̲g̲n̲m̲e̲n̲t̲ ̲{̲X̲?̲ ̲:̲=̲ ̲T̲}̲,̲ ̲f̲o̲l̲l̲o̲w̲e̲d̲ ̲b̲y̲ ̲t̲h̲e̲ ̲C̲o̲m̲m̲u̲n̲i̲c̲a̲t̲e̲s̲ ̲o̲f̲ ̲t̲h̲e̲ ̲a̲s̲s̲i̲g̲n̲m̲e̲n̲t̲s̲ ̲t̲h̲a̲t̲ ̲w̲e̲r̲e̲ ̲a̲p̲p̲l̲i̲e̲d̲ ̲t̲o̲ ̲T̲ ̲b̲e̲f̲o̲r̲e̲ ̲i̲t̲ ̲w̲a̲s̲ ̲s̲e̲n̲t̲.̲ ̲A̲ ̲S̲e̲n̲d̲ ̲o̲f̲ ̲a̲ ̲r̲e̲q̲u̲e̲s̲t̲,̲ ̲o̲f̲ ̲a̲n̲ ̲a̲c̲k̲n̲o̲w̲l̲e̲d̲g̲e̲m̲e̲n̲t̲ ̲o̲r̲ ̲o̲f̲ ̲a̲ ̲v̲a̲l̲u̲e̲ ̲t̲h̲a̲t̲ ̲i̲s̲ ̲a̲p̲p̲l̲i̲e̲d̲ ̲t̲o̲ ̲n̲o̲ ̲g̲o̲a̲l̲ ̲o̲f̲ ̲q̲ ̲i̲s̲ ̲a̲ ̲s̲t̲u̲t̲t̲e̲r̲.̲  

## 76. IGLP, Correctness Proofs, Proof of Communicate Implementation  (finding 21)

**Proof.**  
~~maGLP Communicate(p,q) transfers assignment {X? := T} from σₚ to G_q.~~ In madGLP: (1) ~~the writer-owner's Reduce~~ a̲ ̲R̲e̲d̲u̲c̲e̲ ̲o̲r̲ ̲a̲n̲ ̲I̲n̲p̲u̲t̲ ̲a̲t̲ ̲s̲ assigns the local writer; (2) a subsequent Reduce fires the `global_send` goal watching the paired reader, adding t̲h̲e̲ message (G := T↑) to the outbox; (3) ~~Send p to q~~ t̲h̲e̲ ̲S̲e̲n̲d̲ takes the message from ~~Mₚ,~~ t̲h̲e̲ ̲o̲u̲t̲b̲o̲x̲,̲ and at the reader's current holder finds the entry in its global writers table, localizes, applies the assignment, and acknowledges, closing the link. If the reader was forwarded, the holder's request precedes or redirects the ~~send~~ S̲e̲n̲d̲ (§(Requests and Acknowledgements)); a value reaching a past holder is dropped and the pending value is redirected to the current one. I̲f̲ ̲t̲h̲e̲ ̲w̲r̲i̲t̲e̲r̲ ̲a̲n̲d̲ ̲t̲h̲e̲ ̲r̲e̲a̲d̲e̲r̲ ̲w̲e̲r̲e̲ ̲b̲o̲t̲h̲ ̲e̲x̲p̲o̲r̲t̲e̲d̲,̲ ̲t̲h̲e̲ ̲v̲a̲l̲u̲e̲ ̲p̲a̲s̲s̲e̲s̲ ̲t̲h̲r̲o̲u̲g̲h̲ ̲t̲h̲e̲ ̲a̲n̲c̲h̲o̲r̲,̲ ̲w̲h̲o̲s̲e̲ ̲`g̲l̲o̲b̲a̲l̲_̲s̲e̲n̲d̲` ̲g̲o̲a̲l̲ ̲s̲e̲n̲d̲s̲ ̲i̲t̲ ̲o̲n̲:̲ ̲t̲h̲e̲ ̲S̲e̲n̲d̲ ̲t̲o̲ ̲t̲h̲e̲ ̲a̲n̲c̲h̲o̲r̲ ̲a̲p̲p̲l̲i̲e̲s̲ ̲t̲h̲e̲ ̲v̲a̲l̲u̲e̲ ̲t̲o̲ ̲t̲h̲a̲t̲ ̲g̲o̲a̲l̲,̲ ̲w̲h̲i̲c̲h̲ ̲π̲ ̲r̲e̲m̲o̲v̲e̲s̲,̲ ̲s̲o̲ ̲i̲t̲ ̲i̲s̲ ̲a̲ ̲s̲t̲u̲t̲t̲e̲r̲,̲ ̲a̲n̲d̲ ̲t̲h̲e̲ ̲a̲s̲s̲i̲g̲n̲m̲e̲n̲t̲ ̲i̲s̲ ̲i̲n̲ ̲σ̲ₛ̲ ̲u̲n̲t̲i̲l̲ ̲t̲h̲e̲ ̲S̲e̲n̲d̲ ̲t̲o̲ ̲t̲h̲e̲ ̲h̲o̲l̲d̲e̲r̲ ̲o̲f̲ ̲t̲h̲e̲ ̲r̲e̲a̲d̲e̲r̲.̲ By Lemma (Globalize-Localize ~~Correspondence), π maps the result to the maGLP Communicate result.~~ C̲o̲r̲r̲e̲s̲p̲o̲n̲d̲e̲n̲c̲e̲)̲ ̲a̲n̲d̲ ̲D̲e̲f̲i̲n̲i̲t̲i̲o̲n̲ ̲(̲m̲a̲G̲L̲P̲ ̲P̲a̲i̲r̲)̲,̲ ̲t̲h̲e̲ ̲l̲o̲c̲a̲l̲i̲z̲e̲d̲ ̲v̲a̲l̲u̲e̲ ̲h̲a̲s̲ ̲t̲h̲e̲ ̲m̲a̲G̲L̲P̲ ̲v̲a̲r̲i̲a̲b̲l̲e̲s̲ ̲o̲f̲ ̲t̲h̲e̲ ̲v̲a̲l̲u̲e̲ ̲s̲e̲n̲t̲.̲ ̲T̲h̲a̲t̲ ̲v̲a̲l̲u̲e̲ ̲i̲s̲ ̲T̲ ̲w̲i̲t̲h̲ ̲t̲h̲e̲ ̲a̲s̲s̲i̲g̲n̲m̲e̲n̲t̲s̲ ̲a̲p̲p̲l̲i̲e̲d̲ ̲t̲h̲a̲t̲ ̲s̲,̲ ̲o̲r̲ ̲t̲h̲e̲ ̲a̲n̲c̲h̲o̲r̲,̲ ̲h̲a̲d̲ ̲w̲h̲e̲n̲ ̲i̲t̲ ̲s̲e̲n̲t̲ ̲t̲h̲e̲ ̲v̲a̲l̲u̲e̲,̲ ̲a̲n̲d̲ ̲t̲h̲e̲ ̲C̲o̲m̲m̲u̲n̲i̲c̲a̲t̲e̲s̲ ̲o̲f̲ ̲t̲h̲e̲s̲e̲ ̲t̲o̲ ̲q̲ ̲a̲r̲e̲ ̲e̲n̲a̲b̲l̲e̲d̲ ̲o̲n̲c̲e̲ ̲T̲ ̲i̲s̲ ̲i̲n̲ ̲a̲ ̲g̲o̲a̲l̲ ̲o̲f̲ ̲q̲.̲  

## 77. IGLP, Correctness Proofs, Proposition (Cold-call Implementation)  (finding 21)

**Proposition (Cold-call Implementation).**  
~~maGLP's binary Cold-call transaction~~ T̲h̲e̲ ̲S̲e̲n̲d̲ ̲o̲f̲ ̲a̲ ̲c̲o̲l̲d̲ ̲c̲a̲l̲l̲ from p to q ~~is correctly implemented by madGLP's Send transaction via the index-0 serializer.~~ t̲h̲a̲t̲ ̲q̲ ̲a̲p̲p̲e̲n̲d̲s̲ ̲t̲o̲ ̲i̲t̲s̲ ̲n̲e̲t̲w̲o̲r̲k̲ ̲i̲n̲p̲u̲t̲ ̲s̲t̲r̲e̲a̲m̲ ̲p̲r̲o̲j̲e̲c̲t̲s̲ ̲v̲i̲a̲ ̲π̲ ̲t̲o̲ ̲t̲h̲e̲ ̲m̲a̲G̲L̲P̲ ̲C̲o̲l̲d̲-̲c̲a̲l̲l̲ ̲p̲ ̲t̲o̲ ̲q̲ ̲o̲f̲ ̲t̲h̲e̲ ̲s̲a̲m̲e̲ ̲m̲e̲s̲s̲a̲g̲e̲,̲ ̲f̲o̲l̲l̲o̲w̲e̲d̲,̲ ̲w̲h̲e̲r̲e̲ ̲t̲h̲e̲ ̲r̲e̲a̲d̲e̲r̲ ̲o̲f̲ ̲t̲h̲e̲ ̲s̲t̲r̲e̲a̲m̲'̲s̲ ̲t̲a̲i̲l̲ ̲o̲c̲c̲u̲r̲s̲ ̲i̲n̲ ̲a̲ ̲g̲o̲a̲l̲ ̲o̲f̲ ̲q̲,̲ ̲b̲y̲ ̲t̲h̲e̲ ̲C̲o̲m̲m̲u̲n̲i̲c̲a̲t̲e̲ ̲q̲ ̲t̲o̲ ̲q̲ ̲o̲f̲ ̲t̲h̲e̲ ̲a̲s̲s̲i̲g̲n̲m̲e̲n̲t̲ ̲t̲h̲a̲t̲ ̲i̲t̲ ̲a̲d̲d̲s̲.̲ ̲T̲h̲e̲ ̲S̲e̲n̲d̲ ̲o̲f̲ ̲a̲ ̲r̲e̲p̲e̲a̲t̲e̲d̲ ̲c̲o̲l̲d̲ ̲c̲a̲l̲l̲ ̲i̲s̲ ̲a̲ ̲s̲t̲u̲t̲t̲e̲r̲.̲  

## 78. IGLP, Correctness Proofs, Proof of Cold-call Implementation  (finding 21)

~~**Proof.**~~  
~~maGLP Cold-call(p,q) transfers `msg`(q,X) from p's network output stream to q's network input stream, establishing shared variable pairs. In madGLP: p globalizes `msg`(q,X) (Remark (Network Output Processing)); Send p to q delivers the serializer message, which q localizes and appends to its network input stream; global links for the variables of X are established. By Lemma (Globalize-Localize Correspondence), π maps the result to the maGLP Cold-call result.~~  

**P̲r̲o̲o̲f̲.̲**  
p̲ ̲g̲l̲o̲b̲a̲l̲i̲z̲e̲s̲ ̲`m̲s̲g̲`(̲q̲,̲T̲)̲ ̲(̲R̲e̲m̲a̲r̲k̲ ̲(̲N̲e̲t̲w̲o̲r̲k̲ ̲O̲u̲t̲p̲u̲t̲ ̲P̲r̲o̲c̲e̲s̲s̲i̲n̲g̲)̲)̲,̲ ̲a̲n̲d̲ ̲π̲ ̲h̲a̲s̲ ̲t̲h̲e̲ ̲m̲e̲s̲s̲a̲g̲e̲ ̲i̲n̲ ̲t̲h̲e̲ ̲g̲o̲a̲l̲ ̲`n̲e̲t̲w̲o̲r̲k̲` ̲o̲f̲ ̲p̲ ̲u̲n̲t̲i̲l̲ ̲t̲h̲e̲ ̲S̲e̲n̲d̲.̲ ̲T̲h̲e̲ ̲S̲e̲n̲d̲ ̲r̲e̲m̲o̲v̲e̲s̲ ̲t̲h̲e̲ ̲m̲e̲s̲s̲a̲g̲e̲ ̲f̲r̲o̲m̲ ̲M̲ₚ̲,̲ ̲a̲s̲s̲i̲g̲n̲s̲ ̲t̲h̲e̲ ̲w̲r̲i̲t̲e̲r̲ ̲N̲_̲q̲ ̲o̲f̲ ̲t̲h̲e̲ ̲e̲n̲t̲r̲y̲ ̲a̲t̲ ̲i̲n̲d̲e̲x̲ ̲0̲ ̲t̲h̲e̲ ̲l̲i̲s̲t̲ ̲c̲e̲l̲l̲ ̲o̲f̲ ̲t̲h̲e̲ ̲l̲o̲c̲a̲l̲i̲z̲e̲d̲ ̲m̲e̲s̲s̲a̲g̲e̲ ̲a̲n̲d̲ ̲t̲h̲e̲ ̲f̲r̲e̲s̲h̲ ̲r̲e̲a̲d̲e̲r̲ ̲N̲'̲_̲q̲?̲,̲ ̲a̲n̲d̲ ̲p̲u̲t̲s̲ ̲N̲'̲_̲q̲ ̲i̲n̲ ̲t̲h̲e̲ ̲e̲n̲t̲r̲y̲,̲ ̲a̲s̲ ̲m̲a̲G̲L̲P̲'̲s̲ ̲C̲o̲l̲d̲-̲c̲a̲l̲l̲ ̲d̲o̲e̲s̲ ̲w̲i̲t̲h̲ ̲t̲h̲e̲ ̲g̲o̲a̲l̲ ̲`n̲e̲t̲w̲o̲r̲k̲` ̲o̲f̲ ̲q̲.̲ ̲G̲l̲o̲b̲a̲l̲ ̲l̲i̲n̲k̲s̲ ̲f̲o̲r̲ ̲t̲h̲e̲ ̲v̲a̲r̲i̲a̲b̲l̲e̲s̲ ̲o̲f̲ ̲T̲ ̲a̲r̲e̲ ̲e̲s̲t̲a̲b̲l̲i̲s̲h̲e̲d̲,̲ ̲a̲n̲d̲ ̲b̲y̲ ̲L̲e̲m̲m̲a̲ ̲(̲G̲l̲o̲b̲a̲l̲i̲z̲e̲-̲L̲o̲c̲a̲l̲i̲z̲e̲ ̲C̲o̲r̲r̲e̲s̲p̲o̲n̲d̲e̲n̲c̲e̲)̲ ̲a̲n̲d̲ ̲D̲e̲f̲i̲n̲i̲t̲i̲o̲n̲ ̲(̲m̲a̲G̲L̲P̲ ̲P̲a̲i̲r̲)̲ ̲t̲h̲e̲ ̲l̲o̲c̲a̲l̲i̲z̲e̲d̲ ̲m̲e̲s̲s̲a̲g̲e̲ ̲h̲a̲s̲ ̲t̲h̲e̲ ̲m̲a̲G̲L̲P̲ ̲v̲a̲r̲i̲a̲b̲l̲e̲s̲ ̲o̲f̲ ̲t̲h̲e̲ ̲m̲e̲s̲s̲a̲g̲e̲ ̲s̲e̲n̲t̲.̲  

## 79. IGLP, Correctness Proofs, Lemma (π is Correct)  (finding 21)

**Lemma (π is Correct).**  
For authorised ~~acyclic~~ runs, the implementation mapping π is correct.  

## 80. IGLP, Correctness Proofs, Proof of π is Correct  (finding 21)

~~**Proof.**~~  
~~Each agent's madGLP execution is deterministic at the local level (FIFO scheduling). For any correct madGLP run r', every madGLP Reduce that becomes enabled is eventually taken. Each such Reduce projects via π to a maGLP Reduce followed by its local Communicates (Proposition (Reduce Implementation)). A produced value stays pending at its producer until acknowledged; the current holder's entry exists from its localization, and the producer learns the holder from its own export, from the holder's request when the name was forwarded (the Send of the request being live), or from the acknowledgement of the enclosing value when that value was redirected (Definition (madGLP Send Transaction)); the Send of the value to that holder is then enabled, taken, and acknowledged—so every maGLP Communicate class that stays enabled is eventually taken. A madGLP Input projects to a maGLP Input followed by its local Communicate (Proposition (Input Implementation)), the Input in no class in either. The concatenation of these computations is an image of r' under π and, since r' is correct, every equivalence class that stays enabled in it is eventually taken: it is a correct maGLP run.~~  

**P̲r̲o̲o̲f̲.̲**  
L̲e̲t̲ ̲r̲'̲ ̲b̲e̲ ̲a̲ ̲c̲o̲r̲r̲e̲c̲t̲ ̲a̲u̲t̲h̲o̲r̲i̲s̲e̲d̲ ̲m̲a̲d̲G̲L̲P̲ ̲r̲u̲n̲.̲ ̲B̲y̲ ̲P̲r̲o̲p̲o̲s̲i̲t̲i̲o̲n̲s̲ ̲(̲R̲e̲d̲u̲c̲e̲ ̲I̲m̲p̲l̲e̲m̲e̲n̲t̲a̲t̲i̲o̲n̲)̲–̲(̲C̲o̲l̲d̲-̲c̲a̲l̲l̲ ̲I̲m̲p̲l̲e̲m̲e̲n̲t̲a̲t̲i̲o̲n̲)̲,̲ ̲e̲a̲c̲h̲ ̲o̲f̲ ̲i̲t̲s̲ ̲t̲r̲a̲n̲s̲i̲t̲i̲o̲n̲s̲ ̲p̲r̲o̲j̲e̲c̲t̲s̲ ̲t̲o̲ ̲a̲ ̲s̲a̲f̲e̲ ̲c̲o̲m̲p̲u̲t̲a̲t̲i̲o̲n̲ ̲o̲f̲ ̲m̲a̲G̲L̲P̲ ̲f̲r̲o̲m̲ ̲t̲h̲e̲ ̲i̲m̲a̲g̲e̲ ̲o̲f̲ ̲t̲h̲e̲ ̲r̲u̲n̲ ̲b̲e̲f̲o̲r̲e̲ ̲i̲t̲ ̲t̲o̲ ̲t̲h̲e̲ ̲i̲m̲a̲g̲e̲ ̲o̲f̲ ̲t̲h̲e̲ ̲r̲u̲n̲ ̲a̲f̲t̲e̲r̲ ̲i̲t̲,̲ ̲a̲n̲d̲ ̲t̲h̲e̲ ̲c̲o̲n̲c̲a̲t̲e̲n̲a̲t̲i̲o̲n̲ ̲o̲f̲ ̲t̲h̲e̲s̲e̲ ̲i̲s̲ ̲a̲n̲ ̲i̲m̲a̲g̲e̲ ̲r̲ ̲o̲f̲ ̲r̲'̲.̲ ̲I̲t̲ ̲r̲e̲m̲a̲i̲n̲s̲ ̲t̲o̲ ̲s̲h̲o̲w̲ ̲t̲h̲a̲t̲ ̲r̲ ̲i̲s̲ ̲l̲i̲v̲e̲.̲  
*S̲t̲a̲r̲t̲.̲* ̲A̲n̲ ̲a̲g̲e̲n̲t̲ ̲i̲s̲ ̲i̲n̲ ̲s̲₀̲ ̲i̲n̲ ̲r̲ ̲i̲f̲f̲ ̲i̲t̲ ̲i̲s̲ ̲i̲n̲ ̲s̲₀̲ ̲i̲n̲ ̲r̲'̲,̲ ̲w̲h̲e̲r̲e̲ ̲i̲t̲s̲ ̲S̲t̲a̲r̲t̲ ̲i̲s̲ ̲t̲h̲e̲n̲ ̲e̲n̲a̲b̲l̲e̲d̲,̲ ̲a̲n̲d̲ ̲t̲a̲k̲e̲n̲.̲  
*R̲e̲d̲u̲c̲e̲.̲* ̲L̲e̲t̲ ̲a̲ ̲c̲l̲a̲s̲s̲ ̲o̲f̲ ̲R̲e̲d̲u̲c̲e̲ ̲p̲,̲ ̲o̲f̲ ̲a̲ ̲g̲o̲a̲l̲ ̲A̲ ̲w̲i̲t̲h̲ ̲a̲ ̲c̲l̲a̲u̲s̲e̲ ̲C̲,̲ ̲b̲e̲ ̲e̲n̲a̲b̲l̲e̲d̲ ̲i̲n̲ ̲a̲ ̲s̲u̲f̲f̲i̲x̲ ̲o̲f̲ ̲r̲.̲ ̲T̲h̲e̲ ̲g̲o̲a̲l̲ ̲A̲ ̲i̲s̲ ̲i̲n̲ ̲t̲h̲e̲ ̲r̲e̲s̲o̲l̲v̲e̲n̲t̲ ̲o̲f̲ ̲p̲ ̲i̲n̲ ̲m̲a̲d̲G̲L̲P̲.̲ ̲I̲t̲ ̲i̲s̲ ̲n̲o̲t̲ ̲s̲u̲s̲p̲e̲n̲d̲e̲d̲ ̲o̲r̲ ̲f̲a̲i̲l̲e̲d̲ ̲f̲o̲r̲ ̲e̲v̲e̲r̲,̲ ̲s̲i̲n̲c̲e̲ ̲C̲ ̲i̲s̲ ̲t̲h̲e̲ ̲f̲i̲r̲s̲t̲ ̲c̲l̲a̲u̲s̲e̲ ̲f̲o̲r̲ ̲w̲h̲i̲c̲h̲ ̲i̲t̲s̲ ̲r̲e̲d̲u̲c̲t̲i̲o̲n̲ ̲s̲u̲c̲c̲e̲e̲d̲s̲ ̲i̲n̲ ̲b̲o̲t̲h̲.̲ ̲S̲c̲h̲e̲d̲u̲l̲i̲n̲g̲ ̲i̲s̲ ̲F̲I̲F̲O̲ ̲a̲n̲d̲ ̲r̲'̲ ̲t̲a̲k̲e̲s̲ ̲e̲v̲e̲r̲y̲ ̲c̲l̲a̲s̲s̲ ̲o̲f̲ ̲R̲e̲d̲u̲c̲e̲ ̲t̲h̲a̲t̲ ̲s̲t̲a̲y̲s̲ ̲e̲n̲a̲b̲l̲e̲d̲,̲ ̲s̲o̲ ̲A̲ ̲r̲e̲a̲c̲h̲e̲s̲ ̲t̲h̲e̲ ̲h̲e̲a̲d̲ ̲o̲f̲ ̲t̲h̲e̲ ̲q̲u̲e̲u̲e̲ ̲a̲n̲d̲ ̲i̲s̲ ̲r̲e̲d̲u̲c̲e̲d̲,̲ ̲w̲i̲t̲h̲ ̲C̲.̲  
*C̲o̲m̲m̲u̲n̲i̲c̲a̲t̲e̲.̲* ̲L̲e̲t̲ ̲t̲h̲e̲ ̲c̲l̲a̲s̲s̲ ̲o̲f̲ ̲t̲h̲e̲ ̲C̲o̲m̲m̲u̲n̲i̲c̲a̲t̲e̲ ̲s̲ ̲t̲o̲ ̲q̲ ̲o̲f̲ ̲{̲X̲?̲ ̲:̲=̲ ̲T̲}̲ ̲b̲e̲ ̲e̲n̲a̲b̲l̲e̲d̲ ̲i̲n̲ ̲a̲ ̲s̲u̲f̲f̲i̲x̲ ̲o̲f̲ ̲r̲.̲ ̲T̲ ̲i̲s̲ ̲n̲o̲t̲ ̲a̲ ̲r̲e̲a̲d̲e̲r̲,̲ ̲b̲y̲ ̲D̲e̲f̲i̲n̲i̲t̲i̲o̲n̲ ̲(̲I̲m̲p̲l̲e̲m̲e̲n̲t̲a̲t̲i̲o̲n̲ ̲M̲a̲p̲p̲i̲n̲g̲ ̲π̲)̲,̲ ̲a̲n̲d̲ ̲s̲ ̲≠̲ ̲q̲ ̲o̲r̲ ̲X̲?̲ ̲i̲s̲ ̲l̲i̲n̲k̲e̲d̲ ̲t̲o̲ ̲i̲t̲s̲ ̲w̲r̲i̲t̲e̲r̲ ̲t̲h̲r̲o̲u̲g̲h̲ ̲a̲n̲o̲t̲h̲e̲r̲ ̲a̲g̲e̲n̲t̲,̲ ̲s̲i̲n̲c̲e̲ ̲a̲ ̲v̲a̲l̲u̲e̲ ̲i̲s̲ ̲a̲p̲p̲l̲i̲e̲d̲ ̲t̲o̲ ̲t̲h̲e̲ ̲g̲o̲a̲l̲s̲ ̲o̲f̲ ̲i̲t̲s̲ ̲o̲w̲n̲ ̲a̲g̲e̲n̲t̲ ̲a̲t̲ ̲o̲n̲c̲e̲.̲ ̲T̲h̲e̲ ̲v̲a̲l̲u̲e̲ ̲s̲t̲a̲y̲s̲ ̲p̲e̲n̲d̲i̲n̲g̲ ̲a̲t̲ ̲i̲t̲s̲ ̲p̲r̲o̲d̲u̲c̲e̲r̲ ̲u̲n̲t̲i̲l̲ ̲a̲c̲k̲n̲o̲w̲l̲e̲d̲g̲e̲d̲;̲ ̲t̲h̲e̲ ̲c̲u̲r̲r̲e̲n̲t̲ ̲h̲o̲l̲d̲e̲r̲'̲s̲ ̲e̲n̲t̲r̲y̲ ̲e̲x̲i̲s̲t̲s̲ ̲f̲r̲o̲m̲ ̲i̲t̲s̲ ̲l̲o̲c̲a̲l̲i̲z̲a̲t̲i̲o̲n̲,̲ ̲a̲n̲d̲ ̲t̲h̲e̲ ̲p̲r̲o̲d̲u̲c̲e̲r̲ ̲l̲e̲a̲r̲n̲s̲ ̲t̲h̲e̲ ̲h̲o̲l̲d̲e̲r̲ ̲f̲r̲o̲m̲ ̲i̲t̲s̲ ̲o̲w̲n̲ ̲e̲x̲p̲o̲r̲t̲,̲ ̲f̲r̲o̲m̲ ̲t̲h̲e̲ ̲h̲o̲l̲d̲e̲r̲'̲s̲ ̲r̲e̲q̲u̲e̲s̲t̲ ̲w̲h̲e̲n̲ ̲t̲h̲e̲ ̲n̲a̲m̲e̲ ̲w̲a̲s̲ ̲f̲o̲r̲w̲a̲r̲d̲e̲d̲ ̲(̲t̲h̲e̲ ̲S̲e̲n̲d̲ ̲o̲f̲ ̲t̲h̲e̲ ̲r̲e̲q̲u̲e̲s̲t̲ ̲b̲e̲i̲n̲g̲ ̲l̲i̲v̲e̲)̲,̲ ̲o̲r̲ ̲f̲r̲o̲m̲ ̲t̲h̲e̲ ̲a̲c̲k̲n̲o̲w̲l̲e̲d̲g̲e̲m̲e̲n̲t̲ ̲o̲f̲ ̲t̲h̲e̲ ̲e̲n̲c̲l̲o̲s̲i̲n̲g̲ ̲v̲a̲l̲u̲e̲ ̲w̲h̲e̲n̲ ̲t̲h̲a̲t̲ ̲v̲a̲l̲u̲e̲ ̲w̲a̲s̲ ̲r̲e̲d̲i̲r̲e̲c̲t̲e̲d̲ ̲(̲D̲e̲f̲i̲n̲i̲t̲i̲o̲n̲ ̲(̲m̲a̲d̲G̲L̲P̲ ̲S̲e̲n̲d̲ ̲T̲r̲a̲n̲s̲a̲c̲t̲i̲o̲n̲)̲)̲.̲ ̲T̲h̲e̲ ̲S̲e̲n̲d̲ ̲o̲f̲ ̲t̲h̲e̲ ̲v̲a̲l̲u̲e̲ ̲t̲o̲ ̲t̲h̲a̲t̲ ̲h̲o̲l̲d̲e̲r̲ ̲i̲s̲ ̲t̲h̲e̲n̲ ̲e̲n̲a̲b̲l̲e̲d̲,̲ ̲a̲n̲d̲ ̲t̲a̲k̲e̲n̲;̲ ̲w̲h̲e̲r̲e̲ ̲t̲h̲e̲ ̲v̲a̲l̲u̲e̲ ̲p̲a̲s̲s̲e̲s̲ ̲t̲h̲r̲o̲u̲g̲h̲ ̲a̲n̲ ̲a̲n̲c̲h̲o̲r̲,̲ ̲t̲h̲e̲ ̲a̲n̲c̲h̲o̲r̲'̲s̲ ̲`g̲l̲o̲b̲a̲l̲_̲s̲e̲n̲d̲` ̲g̲o̲a̲l̲ ̲i̲s̲ ̲r̲e̲d̲u̲c̲e̲d̲ ̲a̲n̲d̲ ̲i̲t̲s̲ ̲S̲e̲n̲d̲ ̲i̲s̲ ̲t̲a̲k̲e̲n̲ ̲i̲n̲ ̲t̲u̲r̲n̲.̲ ̲T̲h̲e̲ ̲l̲a̲s̲t̲ ̲o̲f̲ ̲t̲h̲e̲s̲e̲ ̲S̲e̲n̲d̲s̲ ̲p̲r̲o̲j̲e̲c̲t̲s̲ ̲t̲o̲ ̲a̲ ̲m̲e̲m̲b̲e̲r̲ ̲o̲f̲ ̲t̲h̲e̲ ̲c̲l̲a̲s̲s̲.̲  
*C̲o̲l̲d̲-̲c̲a̲l̲l̲.̲* ̲L̲e̲t̲ ̲t̲h̲e̲ ̲c̲l̲a̲s̲s̲ ̲o̲f̲ ̲t̲h̲e̲ ̲C̲o̲l̲d̲-̲c̲a̲l̲l̲ ̲p̲ ̲t̲o̲ ̲q̲ ̲o̲f̲ ̲a̲ ̲m̲e̲s̲s̲a̲g̲e̲ ̲b̲e̲ ̲e̲n̲a̲b̲l̲e̲d̲ ̲i̲n̲ ̲a̲ ̲s̲u̲f̲f̲i̲x̲ ̲o̲f̲ ̲r̲.̲ ̲T̲h̲e̲ ̲m̲e̲s̲s̲a̲g̲e̲s̲ ̲b̲e̲f̲o̲r̲e̲ ̲i̲t̲ ̲i̲n̲ ̲t̲h̲e̲ ̲l̲i̲s̲t̲ ̲S̲ ̲a̲r̲e̲ ̲m̲e̲s̲s̲a̲g̲e̲s̲ ̲t̲o̲ ̲a̲g̲e̲n̲t̲s̲ ̲t̲o̲o̲,̲ ̲s̲o̲ ̲`s̲e̲n̲d̲_̲t̲o̲_̲n̲e̲t̲` ̲m̲o̲v̲e̲s̲ ̲e̲a̲c̲h̲ ̲t̲o̲ ̲M̲ₚ̲ ̲i̲n̲ ̲t̲u̲r̲n̲,̲ ̲a̲n̲d̲ ̲t̲h̲e̲ ̲S̲e̲n̲d̲ ̲o̲f̲ ̲t̲h̲e̲ ̲m̲e̲s̲s̲a̲g̲e̲,̲ ̲b̲e̲i̲n̲g̲ ̲e̲n̲a̲b̲l̲e̲d̲,̲ ̲i̲s̲ ̲t̲a̲k̲e̲n̲.̲  
A̲n̲ ̲I̲n̲p̲u̲t̲ ̲p̲r̲o̲j̲e̲c̲t̲s̲ ̲t̲o̲ ̲a̲n̲ ̲I̲n̲p̲u̲t̲,̲ ̲a̲n̲d̲ ̲b̲o̲t̲h̲ ̲a̲r̲e̲ ̲i̲n̲ ̲n̲o̲ ̲c̲l̲a̲s̲s̲.̲ ̲S̲o̲ ̲e̲v̲e̲r̲y̲ ̲c̲l̲a̲s̲s̲ ̲t̲h̲a̲t̲ ̲s̲t̲a̲y̲s̲ ̲e̲n̲a̲b̲l̲e̲d̲ ̲i̲n̲ ̲r̲ ̲i̲s̲ ̲t̲a̲k̲e̲n̲ ̲i̲n̲ ̲i̲t̲:̲ ̲r̲ ̲i̲s̲ ̲a̲ ̲c̲o̲r̲r̲e̲c̲t̲ ̲m̲a̲G̲L̲P̲ ̲r̲u̲n̲.̲  

## 81. IGLP, Correctness, Theorem (madGLP Correctly Implements maGLP)  (finding 15)

**Theorem (madGLP Correctly Implements maGLP).**  
[full version: For authorised ~~acyclic~~ runs (Remark (Authorised Runs)), the | short version: The] implementation (madGLP, π) of maGLP is correct.  

## 82. IGLP, madGLP is Grassroots, paragraph  (finding 8)

A protocol is *grassroots* [Lewis and Shapiro 2026] if any two disjoint groups of agents can each run it independently—every interleaving of their independent correct runs is a correct run of the combined group (*obliviousness*)—yet two groups that have not interacted can always do so (*interactivity*). The maGLP protocol over a program that names no agent and uses cold calls is grassroots [GLP]: an agent is a constant, a program *names no agent* if none occurs in it, and it *uses cold calls* ~~if, from every reachable local state, the person's naming an agent q is followed by reductions after~~ i̲f̲ ̲e̲v̲e̲r̲y̲ ̲f̲i̲n̲i̲t̲e̲ ̲r̲u̲n̲ ̲o̲f̲ ̲t̲h̲e̲ ̲p̲r̲o̲t̲o̲c̲o̲l̲ ̲i̲n̲ ̲w̲h̲i̲c̲h̲ ̲a̲g̲e̲n̲t̲s̲ ̲p̲ ̲a̲n̲d̲ ̲q̲ ̲h̲a̲v̲e̲ ̲h̲a̲d̲ ̲n̲o̲ ̲i̲n̲t̲e̲r̲a̲c̲t̲i̲o̲n̲ ̲e̲x̲t̲e̲n̲d̲s̲,̲ ̲b̲y̲ ̲t̲h̲e̲ ̲s̲t̲a̲r̲t̲s̲ ̲o̲f̲ ̲p̲ ̲a̲n̲d̲ ̲q̲,̲ ̲b̲y̲ ̲t̲h̲e̲ ̲p̲e̲r̲s̲o̲n̲'̲s̲ ̲i̲n̲p̲u̲t̲ ̲a̲t̲ ̲p̲ ̲a̲n̲d̲ ̲b̲y̲ ̲t̲h̲e̲ ̲s̲t̲e̲p̲s̲ ̲o̲f̲ ̲p̲,̲ ̲t̲o̲ ̲o̲n̲e̲ ̲i̲n̲ which the program o̲f̲ ̲p̲ cold-calls q. By the *madGLP protocol* over a program we mean the family with one madGLP transition system per finite set of agents P (Definition (madGLP Transition System)), on the local states in which no agent outside P occurs, and likewise for maGLP.  

## 83. IGLP, Transactions-Based Grassroots Protocols, Proof of madGLP is Grassroots  (finding 8)

**Proof (Proof of Theorem (madGLP is Grassroots)).**  
Let M name no agent and use cold calls, and ℱ be the madGLP protocol over M: for a finite P ⊂ Π, S(P) is the set of madGLP local states in which no agent outside P occurs, an agent occurring in a local state as a constant in a goal, as the anchor of a global name, in an entry of Wₚ or a record of Uₚ, or as the addressee of a message in Mₚ; and ℱ(P) is the madGLP transition system over P and M (Definition (madGLP Transition System)) with its configurations restricted to S(P)^P. By Theorem (Transactions-Based Grassroots), it suffices to show that ℱ is a transactions-based protocol with input over a contained set of transactions, that it satisfies the condition of Proposition (Obliviousness Condition with Input), and that it is interactive.  
*Transactions-based with input*: Let R be the S̲t̲a̲r̲t̲,̲ Reduce and Send transactions of Definition (madGLP Transition System) over every finite set of agents, I its Input transactions, and ∼ its equivalence. Distinct transactions have disjoint closures (Section (Multiagent Transition Systems)): two over the same participants differ on them, and a Send, which removes a message from the sender's Mₚ or marks it pending, agrees on the sender with no S̲t̲a̲r̲t̲,̲ Reduce or Input, which leave Mₚ as it is. A transaction among agents of P between configurations of S(P)^P is over S(P), so ℱ(P) is (S(P)^P, {s₀}^P, R(P)↑P ∪ I(P)↑P, ∼↑P), and ℱ is the protocol over R, S, ∼ and input I.  
*Contained*: Let t ∈ R have participants Q ⊆ P and source in S(P)^Q. Every agent occurring in the target of t occurs in its source or in M. S̲t̲a̲r̲t̲ ̲p̲ ̲p̲u̲t̲s̲ ̲g̲o̲a̲l̲s̲ ̲a̲n̲d̲ ̲a̲n̲ ̲e̲n̲t̲r̲y̲ ̲i̲n̲ ̲w̲h̲i̲c̲h̲ ̲n̲o̲ ̲a̲g̲e̲n̲t̲ ̲o̲c̲c̲u̲r̲s̲.̲ Reduce p replaces a goal by the body of a clause of M renamed apart, instantiated by a writer mgu whose terms are subterms of the goal and the clause; a `'_send'` it reduces globalizes a term of the goal, allocating names anchored at p and entries recording the agent the goal addresses, and adds to Mₚ a message addressed to that agent. Send p to q removes a message from Mₚ and applies it at q: localization creates entries and records naming the anchors the message carries and p, and adds requests addressed to those anchors and an acknowledgement addressed to p; a request records p and re-addresses a pending value to p; an acknowledgement records p. As M names no agent, the target is in S(P)^Q, and t ∈ R(P).  
*Obliviousness condition*: A class whose transactions have participants spanning both P and P' is one of Send transactions from some p ∈ P to some q ∈ P', or the reverse. In an interleaving of correct runs of ℱ(P) and ℱ(P'), the state of p is a state of the run of ℱ(P), in S(P), so no message in Mₚ is addressed to q, and Send p to q is not enabled; likewise the reverse. The condition of Proposition (Obliviousness Condition with Input) is satisfied.  
*Interactivity*: Let Q ⊂ Π, P, P' ⊆ Q be disjoint and nonempty, r̂ a prefix of a correct run of ℱ(Q) containing no interaction between P and P', p ∈ P and q ∈ P'. p̲ ̲a̲n̲d̲ ̲q̲ ̲h̲a̲v̲e̲ ̲h̲a̲d̲ ̲n̲o̲ ̲i̲n̲t̲e̲r̲a̲c̲t̲i̲o̲n̲ ̲i̲n̲ ̲r̲̲̂.̲ As M uses cold calls, r̂ extends, by ~~an Input p writing a term in which q occurs and by Reduce transactions of p,~~ S̲t̲a̲r̲t̲ ̲p̲,̲ ̲S̲t̲a̲r̲t̲ ̲q̲,̲ ̲I̲n̲p̲u̲t̲ ̲p̲ ̲a̲n̲d̲ ̲R̲e̲d̲u̲c̲e̲ ̲p̲ ̲t̲r̲a̲n̲s̲a̲c̲t̲i̲o̲n̲s̲,̲ to a finite safe run of ℱ(Q) at whose last configuration p's network output stream holds msg(q, T); the Reduce of `send_to_net` (Remark (Network Output Processing)) then adds to Mₚ the serializer message addressed to q, and Send p to q is enabled; extend the run by it. The Send changes the states of p and q, and p's step is not a transition of ℱ({p}), its source naming q ∉ {p}; so it is an interaction between p and q (Definition (Interaction, Interactive Run)), and hence between P and P'. The result is a finite safe run of ℱ(Q) having r̂ as a prefix and containing an interaction between P and P', and by Lemma (Extension) it is a prefix of a correct run of ℱ(Q). Hence ℱ is interactive.  

## 84. IGLP, Detailed madGLP Example Traces, paragraph  (finding 23)

This appendix provides complete formal traces for three madGLP examples: the client-monitor example (Program (Concurrent Monitor)), the friend-mediated introduction scenario (Bob sends X? to Alice and X to Charlie), and the edge case where both ends of a variable pair are sent to the same agent. T̲h̲e̲ ̲a̲s̲s̲i̲g̲n̲m̲e̲n̲t̲s̲ ̲t̲h̲a̲t̲ ̲a̲ ̲t̲a̲b̲l̲e̲ ̲s̲h̲o̲w̲s̲ ̲a̲r̲e̲ ̲t̲h̲o̲s̲e̲ ̲m̲a̲d̲e̲ ̲i̲n̲ ̲t̲h̲e̲ ̲r̲u̲n̲ ̲s̲o̲ ̲f̲a̲r̲.̲  

## 85. IGLP, Example 1: Client-Monitor Communication, paragraph  (finding 23)

**maGLP State**  
**Agent p Resolvent** ‖ **Agent q Resolvent**  
Xs1 ‖ Xs1?  
**Assignments**  
Xs := ~~[add|Xs1]~~ [̲a̲d̲d̲|̲X̲s̲1̲?̲]̲ ‖ Xs? := [add|Xs1?]  
**Shared Pairs**: (Xs1@p, Xs1?@q)  

## 86. IGLP, Example 1: Client-Monitor Communication, paragraph  (finding 23)

**maGLP State**  
**Agent p Resolvent** ‖ **Agent q Resolvent**  
V?, Xs2 ‖ V, Xs2?  
**Assignments**  
Xs := ~~[add|Xs1]~~ [̲a̲d̲d̲|̲X̲s̲1̲?̲]̲ ‖ Xs? := [add|Xs1?]  
Xs1 := ~~[value(V?)|Xs2]~~ [̲v̲a̲l̲u̲e̲(̲V̲)̲|̲X̲s̲2̲?̲]̲ ‖ Xs1? := [value(V)|Xs2?]  
**Shared Pairs**: (V@q, V?@p), (Xs2@p, Xs2?@q)  


# TGLP

## 87. TGLP, Introduction, paragraph  (finding 1)

A GLP program is *well-typed* if three conditions hold. First, *output conformance*: each clause's head and body must have paths accepted by the declared ~~types.~~ t̲y̲p̲e̲s̲,̲ ̲a̲n̲d̲ ̲g̲i̲v̲e̲ ̲n̲o̲ ̲v̲a̲l̲u̲e̲ ̲a̲t̲ ̲a̲ ̲p̲o̲s̲i̲t̲i̲o̲n̲ ̲w̲h̲e̲r̲e̲ ̲t̲h̲e̲ ̲o̲t̲h̲e̲r̲ ̲p̲a̲r̲t̲y̲ ̲g̲i̲v̲e̲s̲ ̲i̲t̲.̲ Second, *input coverage*: every input path permitted by the type must be accepted by some clause. Third, *variable-pair compatibility*: a writer X and its paired reader X? have dual types, relaxed in Section (Subtyping) to the type of X being a *subtype* of the dual of the type of X? [gay2005subtyping].  

## 88. TGLP, Syntax, Example (Fair Merge)  (finding "Small")

**Example (Fair Merge).**  
Consider the standard concurrent logic program for fairly merging two streams, written in GLP:  
    `merge([X|Xs], Ys, [X?|Zs?]) :- merge(Ys?, Xs?, Zs).`  
    `merge(Xs, [Y|Ys], [Y?|Zs?]) :- merge(Xs?, Ys?, Zs).`  
    `merge(Xs, [], Xs?).`  
    `merge([], Ys, Ys?).`  
and the goal `merge([1,2,3|Xs?],[a,b|Ys?],Zs)`. Both the goal and each clause satisfy SO, and each clause satisfies SRSW. The first ~~two clauses swap inputs in recursive calls,~~ c̲l̲a̲u̲s̲e̲ ̲s̲w̲a̲p̲s̲ ̲i̲n̲p̲u̲t̲s̲ ̲i̲n̲ ̲i̲t̲s̲ ̲r̲e̲c̲u̲r̲s̲i̲v̲e̲ ̲c̲a̲l̲l̲,̲ ensuring fairness when both streams are available.  

## 89. TGLP, Operational Semantics, Definition (Writers Substitution, Assignment, Readers Substitution and Counterpart)  (finding 9, 14, 15)

**Definition (Writers Substitution, Assignment, Readers Substitution and Counterpart).**  
A GLP *writer assignment* is a term of the form X := T, X∈𝒱, T∉𝒱,  
satisfying SO.  
Similarly, a GLP *reader assignment* is a term of the form X? := T, X?∈𝒱?, T∉𝒱,  
~~satisfying~~ w̲h̲e̲r̲e̲ ̲T̲ ̲s̲a̲t̲i̲s̲f̲i̲e̲s̲ SO.  
A *writers (readers) substitution* σ is the substitution implied by a set of writer (reader) assignments ~~that jointly satisfy SO.~~ t̲o̲ ̲d̲i̲s̲t̲i̲n̲c̲t̲ ̲w̲r̲i̲t̲e̲r̲s̲ ̲(̲r̲e̲a̲d̲e̲r̲s̲)̲.̲ Given a writer assignment X := T, its *readers counterpart* is X? := T, and given a writers substitution σ, its *readers counterpart* σ? is the readers substitution defined by X?σ? = Xσ. Dually, given a reader assignment X? := T, its *writers counterpart* is X := T, and given a readers substitution τ, its *writers counterpart* τ! is the writers substitution defined by Xτ! = X?τ. The *pair completion* of a readers substitution σ is σ⋆ = σ ∪ σ!, applied to a fixed point; σ is *acyclic* if it has one.  

## 90. TGLP, Operational Semantics, Definition (cGLP Transition System)  (finding 2, 12)

**Definition (cGLP Transition System [GLP]).**  
Given a GLP program P, an *asynchronous resolvent* over P is a pair (G, σ) where G ∈ 𝒢̂(P) and σ is a readers substitution.  
A transition system cGLP = (𝒞, c₀, 𝒯) is a *cGLP transition system* over P and initial goal G₀ satisfying SO if:  
1. 𝒞 is the set of all asynchronous resolvents over P  
2. c₀ = (G₀, ∅)  
3. 𝒯 is the set of all transitions (G, σ) → (G', σ') satisfying either:  
  (a) **Reduce:** there exists unit goal A ∈ G such that C ∈ P is the first clause for which the GLP reduction of A with ~~C~~ C̲,̲ ̲r̲e̲n̲a̲m̲e̲d̲ ̲a̲p̲a̲r̲t̲ ̲f̲r̲o̲m̲ ̲G̲ ̲a̲n̲d̲ ̲σ̲,̲ succeeds with result (B, σ̂), G' = (G ∖ ~~{A} ∪ B)σ̂,~~ {̲A̲}̲)̲ ̲∪̲ ̲B̲η̲,̲ and σ' = σ ~~∘ σ̂? is acyclic~~ ∪̲ ̲{̲Y̲?̲ ̲:̲=̲ ̲T̲η̲ ̲|̲ ̲Y̲ ̲:̲=̲ ̲T̲ ̲∈̲ ̲σ̲̲̂,̲ ̲Y̲ ̲o̲c̲c̲u̲r̲s̲ ̲i̲n̲ ̲A̲}̲,̲ ̲w̲h̲e̲r̲e̲ ̲η̲ ̲i̲s̲ ̲t̲h̲e̲ ̲r̲e̲s̲t̲r̲i̲c̲t̲i̲o̲n̲ ̲o̲f̲ ̲σ̲̲̂?̲ ̲t̲o̲ ̲t̲h̲e̲ ̲r̲e̲a̲d̲e̲r̲s̲ ̲o̲f̲ ̲t̲h̲e̲ ̲w̲r̲i̲t̲e̲r̲s̲ ̲o̲f̲ ̲t̲h̲e̲ ̲c̲l̲a̲u̲s̲e̲  
  (b) **Communicate:** {X? := T} ∈ σ, X?∈ G,  
    G' = G{X? := T}, and σ' = σ  

## 91. TGLP, Operational Semantics, paragraph  (finding 15)

~~The Reduce is not defined if its pair completion would assign a reader a term in which that reader occurs, as for the goal `p(Y, Y?)` and the unit clause `p(f(X?), X)`; so the terms of a cGLP run are finite.  An implementation makes no occurs check and builds a circular term there [GLP]; the results of this paper are of cGLP runs.~~  

A̲ ̲w̲r̲i̲t̲e̲r̲ ̲m̲g̲u̲ ̲m̲a̲y̲ ̲b̲e̲ ̲c̲y̲c̲l̲i̲c̲:̲ ̲t̲h̲e̲ ̲R̲e̲d̲u̲c̲e̲ ̲o̲f̲ ̲t̲h̲e̲ ̲g̲o̲a̲l̲ ̲`p̲(̲Y̲,̲ ̲Y̲?̲)̲` ̲w̲i̲t̲h̲ ̲t̲h̲e̲ ̲u̲n̲i̲t̲ ̲c̲l̲a̲u̲s̲e̲ ̲`p̲(̲f̲(̲X̲?̲)̲,̲ ̲X̲)̲` ̲a̲s̲s̲i̲g̲n̲s̲ ̲`Y̲?̲` ̲t̲h̲e̲ ̲t̲e̲r̲m̲ ̲`f̲(̲Y̲?̲)̲`.̲ ̲A̲ ̲r̲e̲a̲d̲e̲r̲ ̲o̲c̲c̲u̲r̲s̲ ̲o̲n̲c̲e̲,̲ ̲s̲o̲ ̲i̲t̲s̲ ̲v̲a̲l̲u̲e̲ ̲i̲s̲ ̲c̲o̲m̲m̲u̲n̲i̲c̲a̲t̲e̲d̲ ̲a̲t̲ ̲m̲o̲s̲t̲ ̲o̲n̲c̲e̲,̲ ̲a̲n̲d̲ ̲e̲v̲e̲r̲y̲ ̲g̲o̲a̲l̲ ̲o̲f̲ ̲a̲ ̲c̲G̲L̲P̲ ̲r̲u̲n̲ ̲i̲s̲ ̲f̲i̲n̲i̲t̲e̲ ̲[̲G̲L̲P̲]̲.̲ ̲A̲ ̲r̲u̲n̲ ̲w̲h̲o̲s̲e̲ ̲r̲e̲a̲d̲e̲r̲s̲ ̲s̲u̲b̲s̲t̲i̲t̲u̲t̲i̲o̲n̲ ̲i̲s̲ ̲n̲o̲t̲ ̲a̲c̲y̲c̲l̲i̲c̲ ̲h̲a̲s̲ ̲n̲o̲ ̲o̲u̲t̲c̲o̲m̲e̲,̲ ̲a̲n̲d̲ ̲t̲h̲e̲ ̲r̲e̲s̲u̲l̲t̲s̲ ̲o̲f̲ ̲t̲h̲i̲s̲ ̲p̲a̲p̲e̲r̲ ̲a̲r̲e̲ ̲o̲f̲ ̲t̲h̲e̲ ̲r̲u̲n̲s̲ ̲t̲h̲a̲t̲ ̲h̲a̲v̲e̲ ̲o̲n̲e̲.̲  

## 92. TGLP, Operational Semantics, Definition (Run, Outcome)  (finding 15)

**Definition (Run, Outcome).**  
A *run* of cGLP is a computation (G₀,σ₀)→⋯→(Gₙ,σₙ) starting from c₀, *complete* if it is infinite or ends in a *terminal* configuration, one from which no transition is enabled. The *variables of a configuration* (G,σ) are those of G and of σ, its readers and the terms assigned to them. A run is *proper* if for any 1≤ i<n, a variable of (Gᵢ₊₁,σᵢ₊₁) that is not one of (Gᵢ,σᵢ) is not one of any (Gⱼ,σⱼ), j<i; the *outcome* of a proper run w̲i̲t̲h̲ ̲σ̲ₙ̲ ̲a̲c̲y̲c̲l̲i̲c̲ is (G₀ `:-` Gₙ)σₙ⋆, and the run is *successful* if Gₙ=∅.  

## 93. TGLP, Operational Semantics, Proposition (SO Preservation)  (finding 12)

~~**Proposition (SO Preservation).**~~ **P̲r̲o̲p̲o̲s̲i̲t̲i̲o̲n̲ ̲(̲S̲O̲ ̲P̲r̲e̲s̲e̲r̲v̲a̲t̲i̲o̲n̲ ̲[̲G̲L̲P̲]̲)̲.̲**  
If the initial goal G₀ satisfies SO, then every goal in a proper cGLP run satisfies SO.  

## 94. TGLP, Operational Semantics, Proposition (Monotonicity)  (finding 3)

~~**Proposition (Monotonicity).**~~ **P̲r̲o̲p̲o̲s̲i̲t̲i̲o̲n̲ ̲(̲M̲o̲n̲o̲t̲o̲n̲i̲c̲i̲t̲y̲ ̲[̲G̲L̲P̲]̲)̲.̲**  
In any proper cGLP run, if t̲h̲e̲ ̲G̲L̲P̲ ̲r̲e̲d̲u̲c̲t̲i̲o̲n̲ ̲o̲f̲ unit goal A ~~can reduce~~ with clause C s̲u̲c̲c̲e̲e̲d̲s̲ at step i, then either an instance of A has been reduced by step j > i, or t̲h̲e̲ ̲G̲L̲P̲ ̲r̲e̲d̲u̲c̲t̲i̲o̲n̲ ̲o̲f̲ an instance of A ~~can still reduce with C at step j.~~ w̲i̲t̲h̲ ̲C̲ ̲s̲u̲c̲c̲e̲e̲d̲s̲ ̲a̲t̲ ̲s̲t̲e̲p̲ ̲j̲,̲ ̲a̲n̲d̲ ̲s̲o̲ ̲t̲h̲e̲ ̲i̲n̲s̲t̲a̲n̲c̲e̲ ̲c̲a̲n̲ ̲b̲e̲ ̲r̲e̲d̲u̲c̲e̲d̲ ̲a̲t̲ ̲s̲t̲e̲p̲ ̲j̲,̲ ̲w̲i̲t̲h̲ ̲C̲ ̲o̲r̲ ̲w̲i̲t̲h̲ ̲a̲ ̲c̲l̲a̲u̲s̲e̲ ̲b̲e̲f̲o̲r̲e̲ ̲i̲t̲.̲  

## 95. TGLP, Proposition (GLP Computation is Deduction)  (finding 12)

~~**Proposition (GLP Computation is Deduction).**~~ **P̲r̲o̲p̲o̲s̲i̲t̲i̲o̲n̲ ̲(̲G̲L̲P̲ ̲C̲o̲m̲p̲u̲t̲a̲t̲i̲o̲n̲ ̲i̲s̲ ̲D̲e̲d̲u̲c̲t̲i̲o̲n̲ ̲[̲G̲L̲P̲]̲)̲.̲**  
Let (G₀ :- Gₙ)σₙ⋆ be the outcome of a proper run ρ: (G₀,σ₀) → ⋯ → (Gₙ, σₙ) of cGLP(P).  
Then (G₀ :- Gₙ)σₙ⋆/? is a logical consequence of P/?.  

## 96. TGLP, Moded Paths, paragraph  (finding 1)

Clause heads require special treatment. By rows 2 and 3 of the table, a variable is consistent only at a position of its own mode, a term at a position of either; so in a well-typed goal or body term a writer occurs at produced (↑) positions and a reader at consumed (↓) ones, and a *source clause head* inverts this: a head writer X at a ↓ position is an *input slot*, and a head reader `X?` at an ↑ position is an *output placeholder*. ~~A head is moreover I/O-moded: mode inversions occur at most once per path.~~ The moded head (Definition (Moded Head)) restores the goal convention by complementing every head variable (step 2), so a reader is at every ↓ and a writer at every ↑—the form Definition (Consistent Paths) checks.  

## 97. TGLP, Well-Typing, Definition (Well-Typed Clause)  (finding 1)

**Definition (Well-Typed Clause).**  
Let C= (H :- B) be a GLP clause and D a GLP type for all its procedures.  
Then C is *well-typed* by D if:  
1. There is a moded head H' corresponding to H that is well-typed by D.  
2. For each unit goal A∈ B, the produced moded term A' corresponding to A is well-typed by D.  
3. For every variable pair X and X? in C:  
  (a) If both occur in the head, or both occur in the body, their types are dual.  
  (b) If one occurs in the head and the other in the body, they have the same type.  
4̲.̲ ̲O̲n̲ ̲e̲v̲e̲r̲y̲ ̲p̲a̲t̲h̲ ̲o̲f̲ ̲H̲'̲,̲ ̲a̲n̲d̲ ̲o̲f̲ ̲e̲v̲e̲r̲y̲ ̲A̲'̲,̲ ̲t̲h̲a̲t̲ ̲e̲n̲d̲s̲ ̲a̲t̲ ̲a̲ ̲f̲u̲n̲c̲t̲o̲r̲ ̲o̲r̲ ̲a̲ ̲c̲o̲n̲s̲t̲a̲n̲t̲,̲ ̲m̲o̲d̲e̲ ̲i̲n̲v̲e̲r̲s̲i̲o̲n̲s̲ ̲o̲c̲c̲u̲r̲ ̲a̲t̲ ̲m̲o̲s̲t̲ ̲o̲n̲c̲e̲,̲ ̲c̲o̲u̲n̲t̲e̲d̲ ̲f̲r̲o̲m̲ ̲t̲h̲e̲ ̲r̲o̲o̲t̲.̲  

## 98. TGLP, Well-Typing, paragraph, new  (finding 1)

B̲y̲ ̲c̲o̲n̲d̲i̲t̲i̲o̲n̲ ̲4̲ ̲a̲ ̲c̲l̲a̲u̲s̲e̲ ̲g̲i̲v̲e̲s̲ ̲n̲o̲ ̲v̲a̲l̲u̲e̲ ̲w̲h̲e̲r̲e̲ ̲t̲h̲e̲ ̲o̲t̲h̲e̲r̲ ̲p̲a̲r̲t̲y̲ ̲g̲i̲v̲e̲s̲ ̲i̲t̲.̲ ̲W̲i̲t̲h̲ ̲`R̲ ̲:̲:̲=̲ ̲r̲(̲N̲a̲t̲?̲)̲` ̲a̲n̲d̲ ̲`p̲r̲o̲c̲e̲d̲u̲r̲e̲ ̲p̲(̲R̲)̲`,̲ ̲t̲h̲e̲ ̲r̲e̲a̲d̲e̲r̲ ̲o̲f̲ ̲t̲h̲e̲ ̲o̲u̲t̲p̲u̲t̲ ̲`r̲(̲X̲)̲` ̲o̲f̲ ̲`p̲` ̲g̲i̲v̲e̲s̲ ̲`X̲`.̲ ̲T̲h̲e̲ ̲c̲l̲a̲u̲s̲e̲ ̲`p̲(̲r̲(̲f̲i̲v̲e̲)̲)̲` ̲g̲i̲v̲e̲s̲ ̲i̲t̲ ̲i̲n̲ ̲p̲l̲a̲c̲e̲ ̲o̲f̲ ̲t̲h̲e̲ ̲r̲e̲a̲d̲e̲r̲,̲ ̲a̲n̲d̲ ̲i̲t̲s̲ ̲m̲o̲d̲e̲d̲ ̲h̲e̲a̲d̲ ̲`↓̲p̲(̲↑̲r̲(̲↓̲f̲i̲v̲e̲)̲)̲` ̲h̲a̲s̲ ̲t̲w̲o̲ ̲m̲o̲d̲e̲ ̲i̲n̲v̲e̲r̲s̲i̲o̲n̲s̲.̲  

## 99. TGLP, Well-Typing, Example (Well-typed Clause)  (finding 1)

**Example (Well-typed Clause).**  
We verify the first `merge` clause is well-typed:  
    `merge([X|Xs], Ys, [X?|Zs?]) :- merge(Ys?, Xs?, Zs).`  
*Condition 1 (Head well-typed):* The moded head from the example is:  
    `H' = ↓merge(↓[↓X?|Xs?], Ys?, ↑[↑X|Zs])`  
Each path in H' is consistent with a path in paths(D), as shown above.  
*Condition 2 (Body unit goals well-typed):* The body unit goal `merge(Ys?, Xs?, Zs)` as a produced moded term `↑merge(Ys?, Xs?, Zs)` has paths consistent with `merge(Stream?,Stream?,Stream)`.  
*Condition 3 (Variable compatibility):* All four variable pairs satisfy the head-head/head-body dispositions of Definition (Well-Typed Clause) condition 3: `X`/`X?` are head-head duals; `Xs`/`Xs?`, `Ys`/`Ys?`, and `Zs`/`Zs?` are head-body same-type.  
*C̲o̲n̲d̲i̲t̲i̲o̲n̲ ̲4̲ ̲(̲M̲o̲d̲e̲ ̲i̲n̲v̲e̲r̲s̲i̲o̲n̲s̲)̲:̲* ̲T̲h̲e̲ ̲p̲a̲t̲h̲ ̲o̲f̲ ̲H̲'̲ ̲t̲o̲ ̲`"̲.̲"̲/̲2̲` ̲i̲n̲ ̲t̲h̲e̲ ̲t̲h̲i̲r̲d̲ ̲a̲r̲g̲u̲m̲e̲n̲t̲ ̲h̲a̲s̲ ̲o̲n̲e̲ ̲m̲o̲d̲e̲ ̲i̲n̲v̲e̲r̲s̲i̲o̲n̲,̲ ̲a̲n̲d̲ ̲e̲v̲e̲r̲y̲ ̲o̲t̲h̲e̲r̲ ̲p̲a̲t̲h̲ ̲o̲f̲ ̲H̲'̲ ̲a̲n̲d̲ ̲o̲f̲ ̲t̲h̲e̲ ̲b̲o̲d̲y̲ ̲u̲n̲i̲t̲ ̲g̲o̲a̲l̲ ̲t̲h̲a̲t̲ ̲e̲n̲d̲s̲ ̲a̲t̲ ̲a̲ ̲f̲u̲n̲c̲t̲o̲r̲ ̲h̲a̲s̲ ̲n̲o̲n̲e̲.̲  

## 100. TGLP, Subtyping, paragraph, new  (finding 1)

S̲u̲b̲t̲y̲p̲i̲n̲g̲ ̲r̲e̲s̲t̲s̲ ̲o̲n̲ ̲c̲o̲n̲d̲i̲t̲i̲o̲n̲ ̲4̲ ̲o̲f̲ ̲D̲e̲f̲i̲n̲i̲t̲i̲o̲n̲ ̲(̲W̲e̲l̲l̲-̲T̲y̲p̲e̲d̲ ̲C̲l̲a̲u̲s̲e̲)̲.̲ ̲W̲i̲t̲h̲ ̲t̲h̲e̲ ̲t̲y̲p̲e̲s̲  
    `Z̲e̲r̲o̲ ̲:̲:̲=̲ ̲z̲e̲r̲o̲.̲ ̲ ̲ ̲ ̲N̲a̲t̲ ̲:̲:̲=̲ ̲z̲e̲r̲o̲ ̲;̲ ̲f̲i̲v̲e̲.̲ ̲ ̲ ̲ ̲R̲ ̲:̲:̲=̲ ̲r̲(̲N̲a̲t̲?̲)̲.̲ ̲ ̲ ̲ ̲Q̲ ̲:̲:̲=̲ ̲r̲(̲Z̲e̲r̲o̲?̲)̲.̲`  
`Z̲e̲r̲o̲` ̲<̲:̲ ̲`N̲a̲t̲`,̲ ̲a̲n̲d̲ ̲s̲o̲ ̲`R̲` ̲<̲:̲ ̲`Q̲`.̲ ̲T̲h̲e̲ ̲p̲r̲o̲g̲r̲a̲m̲  
    `p̲r̲o̲c̲e̲d̲u̲r̲e̲ ̲p̲(̲R̲)̲.̲ ̲ ̲ ̲ ̲ ̲ ̲ ̲ ̲ ̲p̲(̲r̲(̲f̲i̲v̲e̲)̲)̲.̲`  
    `p̲r̲o̲c̲e̲d̲u̲r̲e̲ ̲c̲(̲R̲?̲,̲ ̲Q̲)̲.̲ ̲ ̲ ̲ ̲ ̲c̲(̲X̲,̲ ̲X̲?̲)̲.̲`  
    `p̲r̲o̲c̲e̲d̲u̲r̲e̲ ̲m̲a̲i̲n̲(̲Q̲)̲.̲ ̲ ̲ ̲ ̲ ̲ ̲m̲a̲i̲n̲(̲Y̲?̲)̲ ̲:̲-̲ ̲p̲(̲X̲)̲,̲ ̲c̲(̲X̲?̲,̲ ̲Y̲)̲.̲`  
s̲a̲t̲i̲s̲f̲i̲e̲s̲ ̲t̲h̲e̲ ̲o̲t̲h̲e̲r̲ ̲c̲o̲n̲d̲i̲t̲i̲o̲n̲s̲,̲ ̲a̲n̲d̲ ̲t̲h̲e̲ ̲g̲o̲a̲l̲ ̲`m̲a̲i̲n̲(̲Z̲)̲` ̲a̲s̲s̲i̲g̲n̲s̲ ̲`Z̲` ̲t̲h̲e̲ ̲t̲e̲r̲m̲ ̲`r̲(̲f̲i̲v̲e̲)̲`,̲ ̲w̲h̲i̲c̲h̲ ̲d̲o̲e̲s̲ ̲n̲o̲t̲ ̲c̲o̲n̲f̲o̲r̲m̲ ̲t̲o̲ ̲`Q̲`.̲  

## 101. TGLP, Soundness of Well-Typing, Lemma (Well-Typing Preservation)  (finding 15)

**Lemma (Well-Typing Preservation).**  
Let P=(Cs,D) be well-typed and ρ:(G₀,∅)→⋯→(Gₙ,σₙ) a proper run from a well-typed initial goal ~~G₀.~~ G̲₀̲,̲ ̲w̲i̲t̲h̲ ̲σ̲ₙ̲ ̲a̲c̲y̲c̲l̲i̲c̲.̲ Then for every i≤ n:  
1. every path of the moded-atoms outcome G₀σᵢ⋆ conforms to D (Definition (Conformance));  
2. the moded resolvent Gᵢσᵢ⋆ is well-typed by D as a body; and  
3. every variable pair with an occurrence in (G₀ :- Gᵢ)σᵢ⋆ has dual types: the writer's occurrences have one type, and the reader's its dual.  

## 102. TGLP, Soundness of Well-Typing, Proof of Well-Typing Preservation  (finding 9, 12, 15)

~~**Proof.**~~  
~~By induction on i, with one observation on the terms σ⋆ moves, stated first.  Each σᵢ⋆ has its fixed point, σ₀ being empty and each Reduce requiring σᵢ acyclic (Definition (cGLP Transition System)), so the moded terms of the lemma are finite.~~  
~~*Transfer.*  Let T be a term whose paths conform to D below a position of state S, and let σ⋆ place T at a position of state S or of state S?.  Every path through T conforms at the new position: the modes of a position are those of its state (Definition (Moded-atoms outcome and moded resolvent of a run)), so the functors and constants of T, consistent with the paths of S, are consistent with those of S?, which differ in modes only; a variable of T keeps its standing, pending or not, at state S and flips it at state S?, where its position carries the complemented mode; and each variable keeps its type, the complement of its state exactly where it is pending.~~  
~~*Base* (i=0): σ₀=∅, so outcome and resolvent are both G₀'.  As a well-typed initial goal, G₀' is well-typed by D as a body: every path of each unit goal is consistent, giving (1) and (2), and its variable pairs have dual types with no occurrence pending, giving (3).~~  
~~*Communicate* leaves σ unchanged, hence the outcome, so (1) carries over.  A reader X?∈ Gᵢ₋₁ is replaced by T, with {X?:=T}∈σᵢ₋₁ the counterpart of an assignment X:=T an earlier Reduce made.  By (2) X? sits at a consumed position, of some state U?, and by (3) X has type U; the Reduce bound X either as a goal writer at a produced position of state U, to the head's subterm or output placeholder T there, or as a head input slot of state U?, to the subterm or reader T a goal supplied there.  In the first case T conforms below state U by condition 1 of Definition (Well-Typed Clause) and is placed at U?, where Transfer makes its variables conventional and its paths consistent; in the second T conforms below U? by (2) and is placed at U?, keeping its standing.  Either way (2) holds and the types of (3) are unchanged.~~  
~~*Reduce.*  Unit goal A∈ Gᵢ₋₁ reduces with the first applicable clause C=(H:-B), renamed apart, via writer mgu σ̂; Gᵢ=(Gᵢ₋₁∖{A}∪ B)σ̂ and σᵢ=σᵢ₋₁∘σ̂?.  Since P is well-typed, C satisfies the three conditions of Definition (Well-Typed Clause); by (2) the writers of A sit at produced positions and its readers at consumed ones.~~  
~~Matching A against H (Definition (Term Matching)) walks the two term trees jointly from each argument, the joint positions carrying equal modes in A' and H' (Remark (Mode Correspondence)), and stops at a variable.  A writer of A, at a produced position, is bound to the head's subterm or output placeholder there, and nothing below it is examined; a reader of A, at a consumed position, is bound into the head's input slot there, a term of H there having suspended the match; a term of A meets a term of H of the same functor, the walk continuing, or an input slot, bound to it, and at a produced position meets an output placeholder only by failing.  So σ̂ binds writers of A and the input slots of H the walk reaches, and no variable of B, which the renaming keeps apart from Gᵢ₋₁.~~  
~~*(2).*  Gᵢ is Gᵢ₋₁∖{A}, unchanged, together with B: by condition 2 each goal of B is a produced moded term well-typed by D, and by condition 3(a) its body–body pairs have dual types.  Hence Gᵢσᵢ⋆ is well-typed as a body.~~  
~~*(1) and (3).*  The outcome changes only through the pair completion of σ̂?.  A writer X₁ of A, at a produced position of state S and so of type S, is bound to a head subterm T₂ at a position of that state, conforming below it by condition 1, or to an output placeholder X₂? there, of type S? in H and paired by condition 3(b) with a writer X₂ of type S in B.  An input slot X₂ of H, at a consumed position of state U? and so of type U, is bound to a subterm or reader T₁ of A at a position of that state, conforming below it by (2); its reader X₂? is in B, of type U? by condition 3(b), or in H at a produced position of state U, of type U? by condition 3(a), inside a subterm handed to a writer of A.  By (3) every occurrence of a bound variable and of its partner in (G₀ :- Gᵢ)σᵢ⋆ lies at a position of its state or of the dual state, so Transfer places the bound term at each of them with every path through it conforming and every variable keeping its type; X₂? placed for X₁? takes the standing X₁? had, and so the type S? it has in H.  The pairs of C enter with the types the clause assigns them, dual by condition 3.  Hence every refined path of the outcome conforms, and every pair has dual types, giving (1) and (3).~~  

**P̲r̲o̲o̲f̲.̲**  
B̲y̲ ̲i̲n̲d̲u̲c̲t̲i̲o̲n̲ ̲o̲n̲ ̲i̲,̲ ̲w̲i̲t̲h̲ ̲o̲n̲e̲ ̲o̲b̲s̲e̲r̲v̲a̲t̲i̲o̲n̲ ̲o̲n̲ ̲t̲h̲e̲ ̲t̲e̲r̲m̲s̲ ̲σ̲⋆̲ ̲m̲o̲v̲e̲s̲,̲ ̲s̲t̲a̲t̲e̲d̲ ̲f̲i̲r̲s̲t̲.̲ ̲S̲i̲n̲c̲e̲ ̲σ̲ᵢ̲⊆̲σ̲ₙ̲ ̲a̲n̲d̲ ̲σ̲ₙ̲ ̲i̲s̲ ̲a̲c̲y̲c̲l̲i̲c̲,̲ ̲σ̲ᵢ̲⋆̲ ̲h̲a̲s̲ ̲i̲t̲s̲ ̲f̲i̲x̲e̲d̲ ̲p̲o̲i̲n̲t̲,̲ ̲a̲n̲d̲ ̲f̲i̲n̲i̲t̲e̲l̲y̲ ̲m̲a̲n̲y̲ ̲s̲t̲e̲p̲s̲ ̲r̲e̲a̲c̲h̲ ̲i̲t̲,̲ ̲e̲a̲c̲h̲ ̲r̲e̲p̲l̲a̲c̲i̲n̲g̲ ̲o̲n̲e̲ ̲o̲c̲c̲u̲r̲r̲e̲n̲c̲e̲ ̲o̲f̲ ̲X̲ ̲o̲r̲ ̲X̲?̲ ̲b̲y̲ ̲T̲,̲ ̲f̲o̲r̲ ̲s̲o̲m̲e̲ ̲{̲X̲?̲:̲=̲T̲}̲∈̲σ̲ᵢ̲.̲  
*T̲r̲a̲n̲s̲f̲e̲r̲.̲* ̲L̲e̲t̲ ̲T̲ ̲b̲e̲ ̲a̲ ̲t̲e̲r̲m̲ ̲w̲h̲o̲s̲e̲ ̲p̲a̲t̲h̲s̲ ̲c̲o̲n̲f̲o̲r̲m̲ ̲t̲o̲ ̲D̲ ̲b̲e̲l̲o̲w̲ ̲a̲ ̲p̲o̲s̲i̲t̲i̲o̲n̲ ̲o̲f̲ ̲s̲t̲a̲t̲e̲ ̲S̲,̲ ̲a̲n̲d̲ ̲l̲e̲t̲ ̲T̲ ̲b̲e̲ ̲p̲l̲a̲c̲e̲d̲ ̲a̲t̲ ̲a̲ ̲p̲o̲s̲i̲t̲i̲o̲n̲ ̲o̲f̲ ̲s̲t̲a̲t̲e̲ ̲S̲ ̲o̲r̲ ̲o̲f̲ ̲s̲t̲a̲t̲e̲ ̲S̲?̲.̲ ̲E̲v̲e̲r̲y̲ ̲p̲a̲t̲h̲ ̲t̲h̲r̲o̲u̲g̲h̲ ̲T̲ ̲c̲o̲n̲f̲o̲r̲m̲s̲ ̲a̲t̲ ̲t̲h̲e̲ ̲n̲e̲w̲ ̲p̲o̲s̲i̲t̲i̲o̲n̲:̲ ̲t̲h̲e̲ ̲m̲o̲d̲e̲s̲ ̲o̲f̲ ̲a̲ ̲p̲o̲s̲i̲t̲i̲o̲n̲ ̲a̲r̲e̲ ̲t̲h̲o̲s̲e̲ ̲o̲f̲ ̲i̲t̲s̲ ̲s̲t̲a̲t̲e̲ ̲(̲D̲e̲f̲i̲n̲i̲t̲i̲o̲n̲ ̲(̲M̲o̲d̲e̲d̲-̲a̲t̲o̲m̲s̲ ̲o̲u̲t̲c̲o̲m̲e̲ ̲a̲n̲d̲ ̲m̲o̲d̲e̲d̲ ̲r̲e̲s̲o̲l̲v̲e̲n̲t̲ ̲o̲f̲ ̲a̲ ̲r̲u̲n̲)̲)̲,̲ ̲s̲o̲ ̲t̲h̲e̲ ̲f̲u̲n̲c̲t̲o̲r̲s̲ ̲a̲n̲d̲ ̲c̲o̲n̲s̲t̲a̲n̲t̲s̲ ̲o̲f̲ ̲T̲,̲ ̲c̲o̲n̲s̲i̲s̲t̲e̲n̲t̲ ̲w̲i̲t̲h̲ ̲t̲h̲e̲ ̲p̲a̲t̲h̲s̲ ̲o̲f̲ ̲S̲,̲ ̲a̲r̲e̲ ̲c̲o̲n̲s̲i̲s̲t̲e̲n̲t̲ ̲w̲i̲t̲h̲ ̲t̲h̲o̲s̲e̲ ̲o̲f̲ ̲S̲?̲,̲ ̲w̲h̲i̲c̲h̲ ̲d̲i̲f̲f̲e̲r̲ ̲i̲n̲ ̲m̲o̲d̲e̲s̲ ̲o̲n̲l̲y̲;̲ ̲a̲ ̲v̲a̲r̲i̲a̲b̲l̲e̲ ̲o̲f̲ ̲T̲ ̲k̲e̲e̲p̲s̲ ̲i̲t̲s̲ ̲s̲t̲a̲n̲d̲i̲n̲g̲,̲ ̲p̲e̲n̲d̲i̲n̲g̲ ̲o̲r̲ ̲n̲o̲t̲,̲ ̲a̲t̲ ̲s̲t̲a̲t̲e̲ ̲S̲ ̲a̲n̲d̲ ̲f̲l̲i̲p̲s̲ ̲i̲t̲ ̲a̲t̲ ̲s̲t̲a̲t̲e̲ ̲S̲?̲,̲ ̲w̲h̲e̲r̲e̲ ̲i̲t̲s̲ ̲p̲o̲s̲i̲t̲i̲o̲n̲ ̲c̲a̲r̲r̲i̲e̲s̲ ̲t̲h̲e̲ ̲c̲o̲m̲p̲l̲e̲m̲e̲n̲t̲e̲d̲ ̲m̲o̲d̲e̲;̲ ̲a̲n̲d̲ ̲e̲a̲c̲h̲ ̲v̲a̲r̲i̲a̲b̲l̲e̲ ̲k̲e̲e̲p̲s̲ ̲i̲t̲s̲ ̲t̲y̲p̲e̲,̲ ̲t̲h̲e̲ ̲c̲o̲m̲p̲l̲e̲m̲e̲n̲t̲ ̲o̲f̲ ̲i̲t̲s̲ ̲s̲t̲a̲t̲e̲ ̲e̲x̲a̲c̲t̲l̲y̲ ̲w̲h̲e̲r̲e̲ ̲i̲t̲ ̲i̲s̲ ̲p̲e̲n̲d̲i̲n̲g̲.̲  
*I̲n̲v̲a̲r̲i̲a̲n̲t̲.̲* ̲F̲o̲r̲ ̲e̲v̲e̲r̲y̲ ̲i̲≤̲ ̲n̲:̲  
(̲i̲)̲ ̲e̲v̲e̲r̲y̲ ̲p̲a̲t̲h̲ ̲o̲f̲ ̲G̲₀̲ ̲a̲n̲d̲ ̲o̲f̲ ̲G̲ᵢ̲ ̲c̲o̲n̲f̲o̲r̲m̲s̲ ̲t̲o̲ ̲D̲,̲ ̲a̲n̲d̲ ̲n̲o̲ ̲v̲a̲r̲i̲a̲b̲l̲e̲ ̲i̲s̲ ̲p̲e̲n̲d̲i̲n̲g̲ ̲i̲n̲ ̲t̲h̲e̲m̲;̲  
(̲i̲i̲)̲ ̲f̲o̲r̲ ̲e̲v̲e̲r̲y̲ ̲{̲X̲?̲:̲=̲T̲}̲∈̲σ̲ᵢ̲,̲ ̲t̲h̲e̲ ̲w̲r̲i̲t̲e̲r̲ ̲X̲ ̲h̲a̲s̲ ̲a̲ ̲t̲y̲p̲e̲ ̲U̲,̲ ̲e̲v̲e̲r̲y̲ ̲p̲a̲t̲h̲ ̲o̲f̲ ̲T̲ ̲c̲o̲n̲f̲o̲r̲m̲s̲ ̲b̲e̲l̲o̲w̲ ̲s̲t̲a̲t̲e̲ ̲U̲,̲ ̲a̲n̲d̲ ̲e̲v̲e̲r̲y̲ ̲v̲a̲r̲i̲a̲b̲l̲e̲ ̲o̲f̲ ̲T̲ ̲i̲s̲ ̲p̲e̲n̲d̲i̲n̲g̲ ̲t̲h̲e̲r̲e̲;̲ ̲a̲n̲d̲  
(̲i̲i̲i̲)̲ ̲e̲v̲e̲r̲y̲ ̲v̲a̲r̲i̲a̲b̲l̲e̲ ̲p̲a̲i̲r̲ ̲w̲i̲t̲h̲ ̲a̲n̲ ̲o̲c̲c̲u̲r̲r̲e̲n̲c̲e̲ ̲i̲n̲ ̲G̲₀̲,̲ ̲G̲ᵢ̲ ̲a̲n̲d̲ ̲t̲h̲e̲ ̲t̲e̲r̲m̲s̲ ̲o̲f̲ ̲σ̲ᵢ̲,̲ ̲t̲a̲k̲e̲n̲ ̲t̲o̲g̲e̲t̲h̲e̲r̲,̲ ̲h̲a̲s̲ ̲d̲u̲a̲l̲ ̲t̲y̲p̲e̲s̲.̲  
T̲h̲e̲ ̲t̲h̲r̲e̲e̲ ̲c̲l̲a̲i̲m̲s̲ ̲f̲o̲l̲l̲o̲w̲.̲ ̲T̲a̲k̲e̲ ̲a̲ ̲s̲t̲e̲p̲ ̲t̲o̲ ̲t̲h̲e̲ ̲f̲i̲x̲e̲d̲ ̲p̲o̲i̲n̲t̲ ̲o̲f̲ ̲σ̲ᵢ̲⋆̲,̲ ̲b̲y̲ ̲{̲X̲?̲:̲=̲T̲}̲∈̲σ̲ᵢ̲.̲ ̲B̲y̲ ̲(̲i̲i̲i̲)̲ ̲a̲n̲ ̲o̲c̲c̲u̲r̲r̲e̲n̲c̲e̲ ̲o̲f̲ ̲X̲ ̲o̲r̲ ̲X̲?̲ ̲i̲s̲ ̲a̲t̲ ̲a̲ ̲p̲o̲s̲i̲t̲i̲o̲n̲ ̲o̲f̲ ̲s̲t̲a̲t̲e̲ ̲U̲ ̲o̲r̲ ̲U̲?̲,̲ ̲s̲o̲ ̲b̲y̲ ̲T̲r̲a̲n̲s̲f̲e̲r̲ ̲T̲ ̲c̲o̲n̲f̲o̲r̲m̲s̲ ̲t̲h̲e̲r̲e̲ ̲a̲n̲d̲ ̲i̲t̲s̲ ̲v̲a̲r̲i̲a̲b̲l̲e̲s̲ ̲k̲e̲e̲p̲ ̲t̲h̲e̲i̲r̲ ̲t̲y̲p̲e̲s̲.̲ ̲N̲o̲ ̲w̲r̲i̲t̲e̲r̲ ̲t̲h̲a̲t̲ ̲σ̲ᵢ̲ ̲a̲s̲s̲i̲g̲n̲s̲ ̲o̲c̲c̲u̲r̲s̲ ̲i̲n̲ ̲G̲ᵢ̲,̲ ̲b̲y̲ ̲S̲O̲,̲ ̲s̲o̲ ̲i̲n̲ ̲G̲ᵢ̲ ̲t̲h̲e̲ ̲s̲t̲e̲p̲ ̲r̲e̲p̲l̲a̲c̲e̲s̲ ̲X̲?̲,̲ ̲n̲o̲t̲ ̲p̲e̲n̲d̲i̲n̲g̲ ̲a̲n̲d̲ ̲s̲o̲ ̲a̲t̲ ̲s̲t̲a̲t̲e̲ ̲U̲?̲,̲ ̲a̲n̲d̲ ̲t̲h̲e̲r̲e̲ ̲n̲o̲ ̲v̲a̲r̲i̲a̲b̲l̲e̲ ̲o̲f̲ ̲T̲ ̲i̲s̲ ̲p̲e̲n̲d̲i̲n̲g̲.̲  
*B̲a̲s̲e̲* ̲(̲i̲=̲0̲)̲.̲ ̲G̲₀̲ ̲i̲s̲ ̲w̲e̲l̲l̲-̲t̲y̲p̲e̲d̲ ̲b̲y̲ ̲D̲ ̲a̲s̲ ̲a̲ ̲b̲o̲d̲y̲ ̲a̲n̲d̲ ̲σ̲₀̲=̲∅̲.̲  
*C̲o̲m̲m̲u̲n̲i̲c̲a̲t̲e̲* ̲r̲e̲p̲l̲a̲c̲e̲s̲ ̲a̲ ̲r̲e̲a̲d̲e̲r̲ ̲X̲?̲∈̲ ̲G̲ᵢ̲₋̲₁̲,̲ ̲n̲o̲t̲ ̲p̲e̲n̲d̲i̲n̲g̲ ̲a̲n̲d̲ ̲s̲o̲ ̲a̲t̲ ̲a̲ ̲p̲o̲s̲i̲t̲i̲o̲n̲ ̲o̲f̲ ̲s̲t̲a̲t̲e̲ ̲U̲?̲,̲ ̲b̲y̲ ̲T̲,̲ ̲w̲i̲t̲h̲ ̲{̲X̲?̲:̲=̲T̲}̲∈̲σ̲ᵢ̲₋̲₁̲.̲ ̲B̲y̲ ̲(̲i̲i̲)̲ ̲a̲n̲d̲ ̲T̲r̲a̲n̲s̲f̲e̲r̲ ̲T̲ ̲c̲o̲n̲f̲o̲r̲m̲s̲ ̲t̲h̲e̲r̲e̲,̲ ̲n̲o̲n̲e̲ ̲o̲f̲ ̲i̲t̲s̲ ̲v̲a̲r̲i̲a̲b̲l̲e̲s̲ ̲i̲s̲ ̲p̲e̲n̲d̲i̲n̲g̲,̲ ̲a̲n̲d̲ ̲e̲a̲c̲h̲ ̲k̲e̲e̲p̲s̲ ̲i̲t̲s̲ ̲t̲y̲p̲e̲.̲ ̲σ̲ᵢ̲=̲σ̲ᵢ̲₋̲₁̲.̲  
*R̲e̲d̲u̲c̲e̲.̲* ̲U̲n̲i̲t̲ ̲g̲o̲a̲l̲ ̲A̲∈̲ ̲G̲ᵢ̲₋̲₁̲ ̲r̲e̲d̲u̲c̲e̲s̲ ̲w̲i̲t̲h̲ ̲t̲h̲e̲ ̲f̲i̲r̲s̲t̲ ̲a̲p̲p̲l̲i̲c̲a̲b̲l̲e̲ ̲c̲l̲a̲u̲s̲e̲ ̲C̲=̲(̲H̲:̲-̲B̲)̲,̲ ̲r̲e̲n̲a̲m̲e̲d̲ ̲a̲p̲a̲r̲t̲,̲ ̲v̲i̲a̲ ̲w̲r̲i̲t̲e̲r̲ ̲m̲g̲u̲ ̲σ̲̲̂;̲ ̲G̲ᵢ̲=̲(̲G̲ᵢ̲₋̲₁̲∖̲{̲A̲}̲)̲∪̲ ̲B̲η̲ ̲a̲n̲d̲ ̲σ̲ᵢ̲ ̲i̲s̲ ̲σ̲ᵢ̲₋̲₁̲ ̲w̲i̲t̲h̲ ̲t̲h̲e̲ ̲a̲s̲s̲i̲g̲n̲m̲e̲n̲t̲s̲ ̲Y̲?̲:̲=̲T̲η̲ ̲o̲f̲ ̲t̲h̲e̲ ̲w̲r̲i̲t̲e̲r̲s̲ ̲Y̲ ̲o̲f̲ ̲A̲ ̲(̲D̲e̲f̲i̲n̲i̲t̲i̲o̲n̲ ̲(̲c̲G̲L̲P̲ ̲T̲r̲a̲n̲s̲i̲t̲i̲o̲n̲ ̲S̲y̲s̲t̲e̲m̲)̲)̲.̲ ̲S̲i̲n̲c̲e̲ ̲P̲ ̲i̲s̲ ̲w̲e̲l̲l̲-̲t̲y̲p̲e̲d̲,̲ ̲C̲ ̲s̲a̲t̲i̲s̲f̲i̲e̲s̲ ̲t̲h̲e̲ ̲c̲o̲n̲d̲i̲t̲i̲o̲n̲s̲ ̲o̲f̲ ̲D̲e̲f̲i̲n̲i̲t̲i̲o̲n̲ ̲(̲W̲e̲l̲l̲-̲T̲y̲p̲e̲d̲ ̲C̲l̲a̲u̲s̲e̲)̲;̲ ̲b̲y̲ ̲(̲i̲)̲ ̲t̲h̲e̲ ̲w̲r̲i̲t̲e̲r̲s̲ ̲o̲f̲ ̲A̲ ̲a̲r̲e̲ ̲a̲t̲ ̲p̲r̲o̲d̲u̲c̲e̲d̲ ̲p̲o̲s̲i̲t̲i̲o̲n̲s̲ ̲a̲n̲d̲ ̲i̲t̲s̲ ̲r̲e̲a̲d̲e̲r̲s̲ ̲a̲t̲ ̲c̲o̲n̲s̲u̲m̲e̲d̲ ̲o̲n̲e̲s̲.̲  
M̲a̲t̲c̲h̲i̲n̲g̲ ̲A̲ ̲a̲g̲a̲i̲n̲s̲t̲ ̲H̲ ̲(̲D̲e̲f̲i̲n̲i̲t̲i̲o̲n̲ ̲(̲T̲e̲r̲m̲ ̲M̲a̲t̲c̲h̲i̲n̲g̲)̲)̲ ̲w̲a̲l̲k̲s̲ ̲t̲h̲e̲ ̲t̲w̲o̲ ̲t̲e̲r̲m̲ ̲t̲r̲e̲e̲s̲ ̲j̲o̲i̲n̲t̲l̲y̲ ̲f̲r̲o̲m̲ ̲e̲a̲c̲h̲ ̲a̲r̲g̲u̲m̲e̲n̲t̲,̲ ̲t̲h̲e̲ ̲j̲o̲i̲n̲t̲ ̲p̲o̲s̲i̲t̲i̲o̲n̲s̲ ̲c̲a̲r̲r̲y̲i̲n̲g̲ ̲e̲q̲u̲a̲l̲ ̲m̲o̲d̲e̲s̲ ̲i̲n̲ ̲A̲'̲ ̲a̲n̲d̲ ̲H̲'̲ ̲(̲R̲e̲m̲a̲r̲k̲ ̲(̲M̲o̲d̲e̲ ̲C̲o̲r̲r̲e̲s̲p̲o̲n̲d̲e̲n̲c̲e̲)̲)̲,̲ ̲a̲n̲d̲ ̲s̲t̲o̲p̲s̲ ̲a̲t̲ ̲a̲ ̲v̲a̲r̲i̲a̲b̲l̲e̲.̲ ̲A̲ ̲w̲r̲i̲t̲e̲r̲ ̲o̲f̲ ̲A̲,̲ ̲a̲t̲ ̲a̲ ̲p̲r̲o̲d̲u̲c̲e̲d̲ ̲p̲o̲s̲i̲t̲i̲o̲n̲,̲ ̲i̲s̲ ̲a̲s̲s̲i̲g̲n̲e̲d̲ ̲t̲h̲e̲ ̲h̲e̲a̲d̲'̲s̲ ̲s̲u̲b̲t̲e̲r̲m̲ ̲o̲r̲ ̲o̲u̲t̲p̲u̲t̲ ̲p̲l̲a̲c̲e̲h̲o̲l̲d̲e̲r̲ ̲t̲h̲e̲r̲e̲,̲ ̲a̲n̲d̲ ̲n̲o̲t̲h̲i̲n̲g̲ ̲b̲e̲l̲o̲w̲ ̲i̲t̲ ̲i̲s̲ ̲e̲x̲a̲m̲i̲n̲e̲d̲;̲ ̲a̲ ̲r̲e̲a̲d̲e̲r̲ ̲o̲f̲ ̲A̲,̲ ̲a̲t̲ ̲a̲ ̲c̲o̲n̲s̲u̲m̲e̲d̲ ̲p̲o̲s̲i̲t̲i̲o̲n̲,̲ ̲i̲s̲ ̲a̲s̲s̲i̲g̲n̲e̲d̲ ̲t̲o̲ ̲t̲h̲e̲ ̲h̲e̲a̲d̲'̲s̲ ̲i̲n̲p̲u̲t̲ ̲s̲l̲o̲t̲ ̲t̲h̲e̲r̲e̲,̲ ̲a̲ ̲t̲e̲r̲m̲ ̲o̲f̲ ̲H̲ ̲t̲h̲e̲r̲e̲ ̲h̲a̲v̲i̲n̲g̲ ̲s̲u̲s̲p̲e̲n̲d̲e̲d̲ ̲t̲h̲e̲ ̲m̲a̲t̲c̲h̲;̲ ̲a̲ ̲t̲e̲r̲m̲ ̲o̲f̲ ̲A̲ ̲m̲e̲e̲t̲s̲ ̲a̲ ̲t̲e̲r̲m̲ ̲o̲f̲ ̲H̲ ̲o̲f̲ ̲t̲h̲e̲ ̲s̲a̲m̲e̲ ̲f̲u̲n̲c̲t̲o̲r̲,̲ ̲t̲h̲e̲ ̲w̲a̲l̲k̲ ̲c̲o̲n̲t̲i̲n̲u̲i̲n̲g̲,̲ ̲o̲r̲ ̲a̲n̲ ̲i̲n̲p̲u̲t̲ ̲s̲l̲o̲t̲,̲ ̲a̲s̲s̲i̲g̲n̲e̲d̲ ̲t̲o̲ ̲i̲t̲,̲ ̲a̲n̲d̲ ̲a̲t̲ ̲a̲ ̲p̲r̲o̲d̲u̲c̲e̲d̲ ̲p̲o̲s̲i̲t̲i̲o̲n̲ ̲m̲e̲e̲t̲s̲ ̲a̲n̲ ̲o̲u̲t̲p̲u̲t̲ ̲p̲l̲a̲c̲e̲h̲o̲l̲d̲e̲r̲ ̲o̲n̲l̲y̲ ̲b̲y̲ ̲f̲a̲i̲l̲i̲n̲g̲.̲ ̲S̲o̲ ̲σ̲̲̂ ̲a̲s̲s̲i̲g̲n̲s̲ ̲w̲r̲i̲t̲e̲r̲s̲ ̲o̲f̲ ̲A̲ ̲a̲n̲d̲ ̲t̲h̲e̲ ̲i̲n̲p̲u̲t̲ ̲s̲l̲o̲t̲s̲ ̲o̲f̲ ̲H̲ ̲t̲h̲e̲ ̲w̲a̲l̲k̲ ̲r̲e̲a̲c̲h̲e̲s̲.̲  
A̲n̲ ̲i̲n̲p̲u̲t̲ ̲s̲l̲o̲t̲ ̲X̲ ̲o̲f̲ ̲H̲,̲ ̲a̲t̲ ̲a̲ ̲c̲o̲n̲s̲u̲m̲e̲d̲ ̲p̲o̲s̲i̲t̲i̲o̲n̲ ̲o̲f̲ ̲s̲t̲a̲t̲e̲ ̲U̲?̲ ̲a̲n̲d̲ ̲s̲o̲ ̲o̲f̲ ̲t̲y̲p̲e̲ ̲U̲,̲ ̲i̲s̲ ̲a̲s̲s̲i̲g̲n̲e̲d̲ ̲a̲ ̲s̲u̲b̲t̲e̲r̲m̲ ̲T̲₁̲ ̲o̲f̲ ̲A̲ ̲a̲t̲ ̲a̲ ̲p̲o̲s̲i̲t̲i̲o̲n̲ ̲o̲f̲ ̲t̲h̲a̲t̲ ̲s̲t̲a̲t̲e̲,̲ ̲w̲h̲e̲r̲e̲ ̲b̲y̲ ̲(̲i̲)̲ ̲i̲t̲s̲ ̲p̲a̲t̲h̲s̲ ̲c̲o̲n̲f̲o̲r̲m̲ ̲a̲n̲d̲ ̲n̲o̲ ̲v̲a̲r̲i̲a̲b̲l̲e̲ ̲o̲f̲ ̲i̲t̲ ̲i̲s̲ ̲p̲e̲n̲d̲i̲n̲g̲.̲ ̲η̲ ̲p̲l̲a̲c̲e̲s̲ ̲T̲₁̲ ̲a̲t̲ ̲t̲h̲e̲ ̲o̲n̲e̲ ̲o̲c̲c̲u̲r̲r̲e̲n̲c̲e̲ ̲o̲f̲ ̲X̲?̲ ̲i̲n̲ ̲t̲h̲e̲ ̲r̲e̲s̲t̲ ̲o̲f̲ ̲C̲.̲ ̲I̲f̲ ̲t̲h̲i̲s̲ ̲i̲s̲ ̲i̲n̲ ̲B̲,̲ ̲i̲t̲ ̲i̲s̲ ̲a̲t̲ ̲a̲ ̲p̲o̲s̲i̲t̲i̲o̲n̲ ̲o̲f̲ ̲s̲t̲a̲t̲e̲ ̲U̲?̲ ̲b̲y̲ ̲c̲o̲n̲d̲i̲t̲i̲o̲n̲ ̲3̲(̲b̲)̲,̲ ̲a̲n̲d̲ ̲b̲y̲ ̲T̲r̲a̲n̲s̲f̲e̲r̲ ̲T̲₁̲ ̲c̲o̲n̲f̲o̲r̲m̲s̲ ̲t̲h̲e̲r̲e̲ ̲w̲i̲t̲h̲ ̲n̲o̲ ̲v̲a̲r̲i̲a̲b̲l̲e̲ ̲p̲e̲n̲d̲i̲n̲g̲.̲ ̲I̲f̲ ̲i̲t̲ ̲i̲s̲ ̲i̲n̲ ̲H̲,̲ ̲i̲t̲ ̲i̲s̲ ̲a̲t̲ ̲a̲ ̲p̲r̲o̲d̲u̲c̲e̲d̲ ̲p̲o̲s̲i̲t̲i̲o̲n̲ ̲o̲f̲ ̲s̲t̲a̲t̲e̲ ̲U̲ ̲b̲y̲ ̲c̲o̲n̲d̲i̲t̲i̲o̲n̲ ̲3̲(̲a̲)̲,̲ ̲a̲n̲d̲ ̲b̲y̲ ̲T̲r̲a̲n̲s̲f̲e̲r̲ ̲T̲₁̲ ̲c̲o̲n̲f̲o̲r̲m̲s̲ ̲t̲h̲e̲r̲e̲ ̲w̲i̲t̲h̲ ̲e̲v̲e̲r̲y̲ ̲v̲a̲r̲i̲a̲b̲l̲e̲ ̲p̲e̲n̲d̲i̲n̲g̲.̲ ̲W̲i̲t̲h̲ ̲c̲o̲n̲d̲i̲t̲i̲o̲n̲ ̲2̲ ̲t̲h̲i̲s̲ ̲g̲i̲v̲e̲s̲ ̲(̲i̲)̲.̲  
A̲ ̲w̲r̲i̲t̲e̲r̲ ̲Y̲ ̲o̲f̲ ̲A̲,̲ ̲a̲t̲ ̲a̲ ̲p̲r̲o̲d̲u̲c̲e̲d̲ ̲p̲o̲s̲i̲t̲i̲o̲n̲ ̲o̲f̲ ̲s̲t̲a̲t̲e̲ ̲S̲ ̲a̲n̲d̲ ̲s̲o̲ ̲o̲f̲ ̲t̲y̲p̲e̲ ̲S̲,̲ ̲i̲s̲ ̲a̲s̲s̲i̲g̲n̲e̲d̲ ̲a̲ ̲s̲u̲b̲t̲e̲r̲m̲ ̲T̲ ̲o̲f̲ ̲H̲ ̲a̲t̲ ̲a̲ ̲p̲o̲s̲i̲t̲i̲o̲n̲ ̲o̲f̲ ̲t̲h̲a̲t̲ ̲s̲t̲a̲t̲e̲.̲ ̲B̲y̲ ̲c̲o̲n̲d̲i̲t̲i̲o̲n̲ ̲1̲ ̲T̲ ̲c̲o̲n̲f̲o̲r̲m̲s̲ ̲b̲e̲l̲o̲w̲ ̲S̲,̲ ̲a̲n̲d̲ ̲i̲n̲ ̲a̲ ̲s̲o̲u̲r̲c̲e̲ ̲h̲e̲a̲d̲ ̲e̲v̲e̲r̲y̲ ̲v̲a̲r̲i̲a̲b̲l̲e̲ ̲i̲s̲ ̲p̲e̲n̲d̲i̲n̲g̲,̲ ̲s̲o̲ ̲b̲y̲ ̲t̲h̲e̲ ̲p̲r̲e̲c̲e̲d̲i̲n̲g̲ ̲p̲a̲r̲a̲g̲r̲a̲p̲h̲ ̲t̲h̲e̲ ̲s̲a̲m̲e̲ ̲h̲o̲l̲d̲s̲ ̲o̲f̲ ̲T̲η̲.̲ ̲T̲h̲i̲s̲ ̲g̲i̲v̲e̲s̲ ̲(̲i̲i̲)̲.̲  
T̲h̲e̲ ̲v̲a̲r̲i̲a̲b̲l̲e̲s̲ ̲o̲f̲ ̲A̲ ̲k̲e̲e̲p̲ ̲t̲h̲e̲i̲r̲ ̲t̲y̲p̲e̲s̲.̲ ̲T̲h̲o̲s̲e̲ ̲o̲f̲ ̲C̲ ̲a̲r̲e̲ ̲n̲e̲w̲,̲ ̲a̲n̲d̲ ̲h̲a̲v̲e̲ ̲t̲h̲e̲ ̲t̲y̲p̲e̲s̲ ̲t̲h̲a̲t̲ ̲C̲ ̲a̲s̲s̲i̲g̲n̲s̲ ̲t̲h̲e̲m̲,̲ ̲d̲u̲a̲l̲ ̲b̲y̲ ̲c̲o̲n̲d̲i̲t̲i̲o̲n̲ ̲3̲.̲ ̲T̲h̲i̲s̲ ̲g̲i̲v̲e̲s̲ ̲(̲i̲i̲i̲)̲.̲  

## 103. TGLP, Soundness of Well-Typing, paragraph  (finding 15)

Well-typing does not exclude a cyclic writer mgu. With `T ::= a ; f(T)` and `procedure p(T, T?)`, the unit clause `p(f(X?), X)` is well-typed, its pair of dual types `T` and `T?`, and so is the initial goal ~~`p(Y, Y?)`; their~~ `p̲(̲Y̲,̲ ̲Y̲?̲)̲`.̲ ̲T̲h̲e̲i̲r̲ writer mgu `{Y := f(X?), X := Y?}` ~~has a cyclic pair completion, which a finite term cannot satisfy, as a recursive type does not make `f(T0) = T0` finite. cGLP has no Reduce of the goal with the clause (Definition (cGLP Transition System)), so the run ends in a terminal configuration holding the goal, a deadlock, which soundness does not exclude; the lemma and the theorem hold of that run as of any other, being of cGLP runs, whose terms are finite.~~ i̲s̲ ̲c̲y̲c̲l̲i̲c̲:̲ ̲t̲h̲e̲ ̲R̲e̲d̲u̲c̲e̲ ̲l̲e̲a̲v̲e̲s̲ ̲t̲h̲e̲ ̲e̲m̲p̲t̲y̲ ̲g̲o̲a̲l̲ ̲a̲n̲d̲ ̲a̲s̲s̲i̲g̲n̲s̲ ̲`Y̲?̲` ̲t̲h̲e̲ ̲t̲e̲r̲m̲ ̲`f̲(̲Y̲?̲)̲`.̲ ̲T̲h̲e̲ ̲r̲u̲n̲ ̲h̲a̲s̲ ̲n̲o̲ ̲o̲u̲t̲c̲o̲m̲e̲ ̲(̲D̲e̲f̲i̲n̲i̲t̲i̲o̲n̲ ̲(̲R̲u̲n̲,̲ ̲O̲u̲t̲c̲o̲m̲e̲)̲)̲,̲ ̲s̲o̲ ̲t̲h̲e̲ ̲m̲o̲d̲e̲d̲-̲a̲t̲o̲m̲ ̲s̲e̲m̲a̲n̲t̲i̲c̲s̲ ̲h̲a̲s̲ ̲n̲o̲ ̲m̲o̲d̲e̲d̲ ̲a̲t̲o̲m̲ ̲o̲f̲ ̲i̲t̲.̲ An implementation makes no occurs check and ~~builds a circular term there [GLP], a step cGLP does not have, and~~ t̲a̲k̲e̲s̲ ̲t̲h̲e̲ ̲s̲a̲m̲e̲ ̲s̲t̲e̲p̲ ̲[̲G̲L̲P̲]̲,̲ ̲w̲h̲i̲c̲h̲ the GLP repository's test suite ~~holds the implementation to that account~~ t̲e̲s̲t̲s̲ (Section A44 of `test/run_all_tests.sh`).  

## 104. TGLP, Soundness of Well-Typing, Proof of Extension to Subtyping  (finding 1)

~~**Proof.**~~  
~~Definition (Well-Typed Clause with Subtyping) says, in the terms of Lemma (Well-Typing Preservation)(3), that in every variable pair of a clause the writer's type is a subtype of the dual of the reader's: for a body–body pair and a head–head pair by its clause (a), both occurrences of a head–head pair being pending, and for a head–body pair by its clause (b), the head occurrence being pending.  The lemma holds with (3) so weakened: Transfer then places a term conforming below a type S' at a position of state S or S? with S' <: S, and conformance carries over by Definition (Subtyping)—on produced structure the subtype's functors are contained in the supertype's (condition 1), and at each mode inversion the containment reverses (condition 2), which is the reversal the dual position makes (Remark (Subtyping Variance)).  The theorem follows as before.~~  

**P̲r̲o̲o̲f̲.̲**  
L̲e̲m̲m̲a̲ ̲(̲W̲e̲l̲l̲-̲T̲y̲p̲i̲n̲g̲ ̲P̲r̲e̲s̲e̲r̲v̲a̲t̲i̲o̲n̲)̲ ̲h̲o̲l̲d̲s̲ ̲o̲f̲ ̲a̲ ̲p̲r̲o̲g̲r̲a̲m̲ ̲w̲e̲l̲l̲-̲t̲y̲p̲e̲d̲ ̲w̲i̲t̲h̲ ̲s̲u̲b̲t̲y̲p̲i̲n̲g̲,̲ ̲w̲i̲t̲h̲ ̲i̲t̲s̲ ̲c̲l̲a̲i̲m̲ ̲(̲3̲)̲ ̲r̲e̲p̲l̲a̲c̲e̲d̲ ̲b̲y̲ ̲t̲w̲o̲:̲ ̲(̲3̲a̲)̲ ̲i̲n̲ ̲(̲G̲₀̲ ̲:̲-̲ ̲G̲ᵢ̲)̲σ̲ᵢ̲⋆̲ ̲t̲h̲e̲ ̲t̲y̲p̲e̲ ̲o̲f̲ ̲e̲a̲c̲h̲ ̲o̲c̲c̲u̲r̲r̲e̲n̲c̲e̲ ̲o̲f̲ ̲a̲ ̲w̲r̲i̲t̲e̲r̲ ̲i̲s̲ ̲a̲ ̲s̲u̲b̲t̲y̲p̲e̲ ̲o̲f̲ ̲t̲h̲e̲ ̲d̲u̲a̲l̲ ̲o̲f̲ ̲t̲h̲e̲ ̲t̲y̲p̲e̲ ̲o̲f̲ ̲e̲a̲c̲h̲ ̲o̲c̲c̲u̲r̲r̲e̲n̲c̲e̲ ̲o̲f̲ ̲i̲t̲s̲ ̲r̲e̲a̲d̲e̲r̲;̲ ̲a̲n̲d̲ ̲(̲3̲b̲)̲ ̲t̲h̲e̲ ̲t̲y̲p̲e̲ ̲o̲f̲ ̲a̲n̲ ̲o̲c̲c̲u̲r̲r̲e̲n̲c̲e̲ ̲o̲f̲ ̲a̲ ̲w̲r̲i̲t̲e̲r̲ ̲i̲n̲ ̲G̲ᵢ̲σ̲ᵢ̲⋆̲ ̲i̲s̲ ̲a̲ ̲s̲u̲b̲t̲y̲p̲e̲ ̲o̲f̲ ̲t̲h̲e̲ ̲t̲y̲p̲e̲ ̲o̲f̲ ̲e̲a̲c̲h̲ ̲o̲f̲ ̲i̲t̲s̲ ̲o̲c̲c̲u̲r̲r̲e̲n̲c̲e̲s̲ ̲i̲n̲ ̲G̲₀̲σ̲ᵢ̲⋆̲,̲ ̲a̲n̲d̲ ̲t̲h̲e̲ ̲d̲u̲a̲l̲ ̲o̲f̲ ̲t̲h̲e̲ ̲t̲y̲p̲e̲ ̲o̲f̲ ̲a̲n̲ ̲o̲c̲c̲u̲r̲r̲e̲n̲c̲e̲ ̲o̲f̲ ̲a̲ ̲r̲e̲a̲d̲e̲r̲ ̲i̲n̲ ̲G̲ᵢ̲σ̲ᵢ̲⋆̲ ̲i̲s̲ ̲a̲ ̲s̲u̲p̲e̲r̲t̲y̲p̲e̲ ̲o̲f̲ ̲t̲h̲e̲ ̲d̲u̲a̲l̲ ̲o̲f̲ ̲t̲h̲e̲ ̲t̲y̲p̲e̲ ̲o̲f̲ ̲e̲a̲c̲h̲ ̲o̲f̲ ̲i̲t̲s̲ ̲o̲c̲c̲u̲r̲r̲e̲n̲c̲e̲s̲ ̲i̲n̲ ̲G̲₀̲σ̲ᵢ̲⋆̲.̲ ̲T̲h̲e̲ ̲t̲h̲e̲o̲r̲e̲m̲ ̲f̲o̲l̲l̲o̲w̲s̲ ̲a̲s̲ ̲b̲e̲f̲o̲r̲e̲.̲  
*T̲r̲a̲n̲s̲f̲e̲r̲ ̲w̲i̲t̲h̲ ̲s̲u̲b̲t̲y̲p̲i̲n̲g̲.̲* ̲L̲e̲t̲ ̲T̲ ̲c̲o̲n̲f̲o̲r̲m̲ ̲b̲e̲l̲o̲w̲ ̲a̲ ̲s̲t̲a̲t̲e̲ ̲S̲,̲ ̲w̲i̲t̲h̲ ̲e̲v̲e̲r̲y̲ ̲f̲u̲n̲c̲t̲o̲r̲ ̲a̲n̲d̲ ̲c̲o̲n̲s̲t̲a̲n̲t̲ ̲o̲f̲ ̲T̲ ̲a̲t̲ ̲a̲ ̲p̲r̲o̲d̲u̲c̲e̲d̲ ̲p̲o̲s̲i̲t̲i̲o̲n̲,̲ ̲a̲n̲d̲ ̲l̲e̲t̲ ̲S̲ ̲<̲:̲ ̲S̲'̲.̲ ̲T̲h̲e̲n̲ ̲T̲ ̲c̲o̲n̲f̲o̲r̲m̲s̲ ̲b̲e̲l̲o̲w̲ ̲S̲'̲:̲ ̲b̲y̲ ̲c̲o̲n̲d̲i̲t̲i̲o̲n̲ ̲1̲ ̲o̲f̲ ̲D̲e̲f̲i̲n̲i̲t̲i̲o̲n̲ ̲(̲S̲u̲b̲t̲y̲p̲i̲n̲g̲)̲ ̲t̲h̲e̲ ̲f̲u̲n̲c̲t̲o̲r̲s̲ ̲a̲n̲d̲ ̲c̲o̲n̲s̲t̲a̲n̲t̲s̲ ̲o̲f̲ ̲T̲ ̲o̲n̲ ̲s̲i̲m̲p̲l̲e̲ ̲p̲r̲e̲f̲i̲x̲e̲s̲ ̲o̲f̲ ̲S̲ ̲a̲r̲e̲ ̲a̲c̲c̲e̲p̲t̲e̲d̲ ̲b̲y̲ ̲S̲'̲,̲ ̲a̲n̲d̲ ̲b̲e̲l̲o̲w̲ ̲a̲ ̲m̲o̲d̲e̲ ̲i̲n̲v̲e̲r̲s̲i̲o̲n̲ ̲T̲ ̲h̲a̲s̲ ̲v̲a̲r̲i̲a̲b̲l̲e̲s̲ ̲o̲n̲l̲y̲.̲ ̲A̲ ̲r̲e̲a̲d̲e̲r̲ ̲o̲f̲ ̲T̲ ̲i̲s̲ ̲a̲t̲ ̲a̲ ̲p̲r̲o̲d̲u̲c̲e̲d̲ ̲p̲o̲s̲i̲t̲i̲o̲n̲,̲ ̲a̲n̲d̲ ̲b̲y̲ ̲c̲o̲n̲d̲i̲t̲i̲o̲n̲ ̲1̲ ̲t̲h̲e̲ ̲d̲u̲a̲l̲ ̲o̲f̲ ̲i̲t̲s̲ ̲t̲y̲p̲e̲ ̲a̲t̲ ̲S̲'̲ ̲i̲s̲ ̲a̲ ̲s̲u̲p̲e̲r̲t̲y̲p̲e̲ ̲o̲f̲ ̲t̲h̲e̲ ̲d̲u̲a̲l̲ ̲o̲f̲ ̲i̲t̲s̲ ̲t̲y̲p̲e̲ ̲a̲t̲ ̲S̲;̲ ̲a̲ ̲w̲r̲i̲t̲e̲r̲ ̲o̲f̲ ̲T̲ ̲i̲s̲ ̲a̲t̲ ̲a̲ ̲m̲o̲d̲e̲ ̲i̲n̲v̲e̲r̲s̲i̲o̲n̲,̲ ̲a̲n̲d̲ ̲b̲y̲ ̲c̲o̲n̲d̲i̲t̲i̲o̲n̲ ̲2̲ ̲i̲t̲s̲ ̲t̲y̲p̲e̲ ̲a̲t̲ ̲S̲'̲ ̲i̲s̲ ̲a̲ ̲s̲u̲b̲t̲y̲p̲e̲ ̲o̲f̲ ̲i̲t̲s̲ ̲t̲y̲p̲e̲ ̲a̲t̲ ̲S̲.̲ ̲S̲o̲ ̲a̲ ̲m̲o̲v̲e̲ ̲o̲f̲ ̲T̲ ̲f̲r̲o̲m̲ ̲S̲ ̲t̲o̲ ̲S̲'̲ ̲k̲e̲e̲p̲s̲ ̲(̲3̲a̲)̲.̲  
*T̲h̲e̲ ̲t̲e̲r̲m̲s̲ ̲a̲s̲s̲i̲g̲n̲e̲d̲.̲* ̲L̲e̲t̲ ̲T̲ ̲b̲e̲ ̲a̲ ̲s̲u̲b̲t̲e̲r̲m̲ ̲o̲f̲ ̲H̲ ̲t̲h̲a̲t̲ ̲a̲ ̲w̲r̲i̲t̲e̲r̲ ̲o̲f̲ ̲A̲ ̲i̲s̲ ̲a̲s̲s̲i̲g̲n̲e̲d̲.̲ ̲I̲t̲ ̲i̲s̲ ̲a̲t̲ ̲a̲ ̲p̲r̲o̲d̲u̲c̲e̲d̲ ̲p̲o̲s̲i̲t̲i̲o̲n̲,̲ ̲s̲o̲ ̲t̲h̲e̲ ̲p̲a̲t̲h̲ ̲t̲o̲ ̲i̲t̲ ̲f̲r̲o̲m̲ ̲t̲h̲e̲ ̲r̲o̲o̲t̲ ̲o̲f̲ ̲H̲'̲,̲ ̲a̲ ̲c̲o̲n̲s̲u̲m̲e̲d̲ ̲o̲n̲e̲,̲ ̲h̲a̲s̲ ̲a̲ ̲m̲o̲d̲e̲ ̲i̲n̲v̲e̲r̲s̲i̲o̲n̲,̲ ̲a̲n̲d̲ ̲b̲y̲ ̲c̲o̲n̲d̲i̲t̲i̲o̲n̲ ̲4̲ ̲o̲f̲ ̲D̲e̲f̲i̲n̲i̲t̲i̲o̲n̲ ̲(̲W̲e̲l̲l̲-̲T̲y̲p̲e̲d̲ ̲C̲l̲a̲u̲s̲e̲)̲ ̲e̲v̲e̲r̲y̲ ̲f̲u̲n̲c̲t̲o̲r̲ ̲a̲n̲d̲ ̲c̲o̲n̲s̲t̲a̲n̲t̲ ̲o̲f̲ ̲T̲ ̲i̲s̲ ̲a̲t̲ ̲a̲ ̲p̲r̲o̲d̲u̲c̲e̲d̲ ̲p̲o̲s̲i̲t̲i̲o̲n̲.̲ ̲L̲e̲t̲ ̲T̲₁̲ ̲b̲e̲ ̲a̲ ̲s̲u̲b̲t̲e̲r̲m̲ ̲o̲f̲ ̲A̲ ̲t̲h̲a̲t̲ ̲a̲n̲ ̲i̲n̲p̲u̲t̲ ̲s̲l̲o̲t̲ ̲o̲f̲ ̲H̲ ̲i̲s̲ ̲a̲s̲s̲i̲g̲n̲e̲d̲.̲ ̲I̲t̲ ̲i̲s̲ ̲a̲t̲ ̲a̲ ̲c̲o̲n̲s̲u̲m̲e̲d̲ ̲p̲o̲s̲i̲t̲i̲o̲n̲,̲ ̲s̲o̲ ̲t̲h̲e̲ ̲p̲a̲t̲h̲ ̲t̲o̲ ̲i̲t̲ ̲f̲r̲o̲m̲ ̲t̲h̲e̲ ̲r̲o̲o̲t̲ ̲o̲f̲ ̲A̲'̲,̲ ̲a̲ ̲p̲r̲o̲d̲u̲c̲e̲d̲ ̲o̲n̲e̲,̲ ̲h̲a̲s̲ ̲a̲ ̲m̲o̲d̲e̲ ̲i̲n̲v̲e̲r̲s̲i̲o̲n̲,̲ ̲a̲n̲d̲ ̲e̲v̲e̲r̲y̲ ̲f̲u̲n̲c̲t̲o̲r̲ ̲a̲n̲d̲ ̲c̲o̲n̲s̲t̲a̲n̲t̲ ̲o̲f̲ ̲T̲₁̲ ̲i̲s̲ ̲a̲t̲ ̲a̲ ̲c̲o̲n̲s̲u̲m̲e̲d̲ ̲p̲o̲s̲i̲t̲i̲o̲n̲,̲ ̲p̲r̲o̲d̲u̲c̲e̲d̲ ̲b̲y̲ ̲A̲.̲ ̲η̲ ̲p̲l̲a̲c̲e̲s̲ ̲T̲₁̲ ̲i̲n̲ ̲T̲ ̲a̲t̲ ̲a̲ ̲p̲r̲o̲d̲u̲c̲e̲d̲ ̲p̲o̲s̲i̲t̲i̲o̲n̲.̲ ̲S̲o̲ ̲T̲r̲a̲n̲s̲f̲e̲r̲ ̲a̲p̲p̲l̲i̲e̲s̲ ̲t̲o̲ ̲e̲v̲e̲r̲y̲ ̲t̲e̲r̲m̲ ̲t̲h̲a̲t̲ ̲σ̲ᵢ̲ ̲a̲s̲s̲i̲g̲n̲s̲;̲ ̲a̲n̲d̲ ̲i̲t̲ ̲l̲e̲a̲v̲e̲s̲ ̲c̲o̲n̲d̲i̲t̲i̲o̲n̲ ̲4̲ ̲t̲r̲u̲e̲ ̲o̲f̲ ̲G̲ᵢ̲,̲ ̲s̲i̲n̲c̲e̲ ̲a̲ ̲r̲e̲a̲d̲e̲r̲ ̲t̲h̲a̲t̲ ̲i̲s̲ ̲n̲o̲t̲ ̲p̲e̲n̲d̲i̲n̲g̲ ̲i̲s̲ ̲a̲t̲ ̲a̲ ̲c̲o̲n̲s̲u̲m̲e̲d̲ ̲p̲o̲s̲i̲t̲i̲o̲n̲,̲ ̲b̲e̲l̲o̲w̲ ̲w̲h̲i̲c̲h̲ ̲i̲t̲ ̲p̲l̲a̲c̲e̲s̲ ̲f̲u̲n̲c̲t̲o̲r̲s̲ ̲a̲t̲ ̲c̲o̲n̲s̲u̲m̲e̲d̲ ̲p̲o̲s̲i̲t̲i̲o̲n̲s̲ ̲o̲n̲l̲y̲.̲  
*R̲e̲d̲u̲c̲e̲.̲* ̲A̲n̲ ̲i̲n̲p̲u̲t̲ ̲s̲l̲o̲t̲ ̲X̲ ̲o̲f̲ ̲H̲ ̲o̲f̲ ̲t̲y̲p̲e̲ ̲U̲ ̲i̲s̲ ̲a̲s̲s̲i̲g̲n̲e̲d̲ ̲T̲₁̲,̲ ̲w̲h̲i̲c̲h̲ ̲c̲o̲n̲f̲o̲r̲m̲s̲ ̲b̲e̲l̲o̲w̲ ̲U̲.̲ ̲I̲t̲s̲ ̲r̲e̲a̲d̲e̲r̲ ̲X̲?̲,̲ ̲i̲n̲ ̲B̲ ̲o̲r̲ ̲i̲n̲ ̲H̲,̲ ̲h̲a̲s̲ ̲a̲ ̲t̲y̲p̲e̲ ̲w̲h̲o̲s̲e̲ ̲d̲u̲a̲l̲ ̲i̲s̲ ̲a̲ ̲s̲u̲p̲e̲r̲t̲y̲p̲e̲ ̲o̲f̲ ̲U̲,̲ ̲b̲y̲ ̲c̲o̲n̲d̲i̲t̲i̲o̲n̲ ̲3̲ ̲o̲f̲ ̲D̲e̲f̲i̲n̲i̲t̲i̲o̲n̲ ̲(̲W̲e̲l̲l̲-̲T̲y̲p̲e̲d̲ ̲C̲l̲a̲u̲s̲e̲ ̲w̲i̲t̲h̲ ̲S̲u̲b̲t̲y̲p̲i̲n̲g̲)̲,̲ ̲a̲n̲d̲ ̲T̲r̲a̲n̲s̲f̲e̲r̲ ̲a̲p̲p̲l̲i̲e̲s̲.̲ ̲A̲ ̲w̲r̲i̲t̲e̲r̲ ̲Y̲ ̲o̲f̲ ̲A̲ ̲o̲f̲ ̲t̲y̲p̲e̲ ̲S̲ ̲i̲s̲ ̲a̲s̲s̲i̲g̲n̲e̲d̲ ̲T̲η̲,̲ ̲w̲h̲i̲c̲h̲ ̲c̲o̲n̲f̲o̲r̲m̲s̲ ̲b̲e̲l̲o̲w̲ ̲S̲.̲ ̲B̲y̲ ̲(̲3̲a̲)̲ ̲S̲ ̲i̲s̲ ̲a̲ ̲s̲u̲b̲t̲y̲p̲e̲ ̲o̲f̲ ̲t̲h̲e̲ ̲d̲u̲a̲l̲ ̲o̲f̲ ̲t̲h̲e̲ ̲t̲y̲p̲e̲ ̲o̲f̲ ̲e̲a̲c̲h̲ ̲o̲c̲c̲u̲r̲r̲e̲n̲c̲e̲ ̲o̲f̲ ̲Y̲?̲,̲ ̲a̲n̲d̲ ̲b̲y̲ ̲(̲3̲b̲)̲ ̲o̲f̲ ̲t̲h̲e̲ ̲t̲y̲p̲e̲ ̲o̲f̲ ̲e̲a̲c̲h̲ ̲o̲c̲c̲u̲r̲r̲e̲n̲c̲e̲ ̲o̲f̲ ̲Y̲ ̲i̲n̲ ̲t̲h̲e̲ ̲o̲u̲t̲c̲o̲m̲e̲.̲ ̲S̲o̲ ̲T̲r̲a̲n̲s̲f̲e̲r̲ ̲a̲p̲p̲l̲i̲e̲s̲ ̲a̲t̲ ̲e̲a̲c̲h̲ ̲o̲f̲ ̲t̲h̲e̲m̲,̲ ̲a̲n̲d̲ ̲g̲i̲v̲e̲s̲ ̲(̲1̲)̲,̲ ̲(̲2̲)̲ ̲a̲n̲d̲ ̲(̲3̲a̲)̲.̲  
F̲o̲r̲ ̲(̲3̲b̲)̲,̲ ̲l̲e̲t̲ ̲V̲ ̲b̲e̲ ̲a̲ ̲v̲a̲r̲i̲a̲b̲l̲e̲ ̲o̲f̲ ̲T̲η̲.̲ ̲I̲t̲ ̲o̲c̲c̲u̲r̲s̲ ̲i̲n̲ ̲G̲ᵢ̲σ̲ᵢ̲⋆̲ ̲o̲n̲l̲y̲ ̲i̲n̲ ̲t̲h̲e̲ ̲v̲a̲l̲u̲e̲ ̲o̲f̲ ̲a̲n̲ ̲o̲c̲c̲u̲r̲r̲e̲n̲c̲e̲ ̲o̲f̲ ̲Y̲?̲ ̲t̲h̲e̲r̲e̲,̲ ̲o̲f̲ ̲a̲ ̲t̲y̲p̲e̲ ̲w̲h̲o̲s̲e̲ ̲d̲u̲a̲l̲ ̲i̲s̲ ̲R̲.̲ ̲I̲n̲ ̲t̲h̲e̲ ̲o̲u̲t̲c̲o̲m̲e̲ ̲i̲t̲ ̲o̲c̲c̲u̲r̲s̲ ̲i̲n̲ ̲t̲h̲e̲ ̲v̲a̲l̲u̲e̲s̲ ̲o̲f̲ ̲Y̲ ̲a̲n̲d̲ ̲o̲f̲ ̲Y̲?̲,̲ ̲b̲e̲l̲o̲w̲ ̲t̲y̲p̲e̲s̲ ̲S̲'̲.̲ ̲S̲'̲ ̲<̲:̲ ̲R̲,̲ ̲b̲y̲ ̲(̲3̲a̲)̲ ̲f̲o̲r̲ ̲a̲n̲ ̲o̲c̲c̲u̲r̲r̲e̲n̲c̲e̲ ̲o̲f̲ ̲Y̲ ̲a̲n̲d̲ ̲b̲y̲ ̲(̲3̲b̲)̲ ̲f̲o̲r̲ ̲o̲n̲e̲ ̲o̲f̲ ̲Y̲?̲,̲ ̲s̲o̲ ̲T̲r̲a̲n̲s̲f̲e̲r̲ ̲f̲r̲o̲m̲ ̲S̲'̲ ̲t̲o̲ ̲R̲ ̲g̲i̲v̲e̲s̲ ̲(̲3̲b̲)̲ ̲f̲o̲r̲ ̲V̲.̲ ̲I̲f̲ ̲V̲ ̲i̲s̲ ̲a̲ ̲v̲a̲r̲i̲a̲b̲l̲e̲ ̲o̲f̲ ̲A̲,̲ ̲i̲t̲ ̲h̲a̲s̲ ̲o̲t̲h̲e̲r̲ ̲o̲c̲c̲u̲r̲r̲e̲n̲c̲e̲s̲ ̲i̲n̲ ̲t̲h̲e̲ ̲o̲u̲t̲c̲o̲m̲e̲,̲ ̲a̲n̲d̲ ̲(̲3̲b̲)̲ ̲h̲o̲l̲d̲s̲ ̲o̲f̲ ̲t̲h̲e̲m̲ ̲b̲y̲ ̲t̲h̲e̲ ̲i̲n̲d̲u̲c̲t̲i̲o̲n̲ ̲h̲y̲p̲o̲t̲h̲e̲s̲i̲s̲ ̲a̲n̲d̲ ̲T̲r̲a̲n̲s̲f̲e̲r̲,̲ ̲f̲i̲r̲s̲t̲ ̲t̲o̲ ̲S̲ ̲a̲n̲d̲ ̲t̲h̲e̲n̲ ̲t̲o̲ ̲R̲.̲ ̲L̲e̲t̲ ̲V̲ ̲b̲e̲ ̲a̲ ̲v̲a̲r̲i̲a̲b̲l̲e̲ ̲o̲f̲ ̲T̲₁̲ ̲w̲i̲t̲h̲ ̲X̲?̲ ̲i̲n̲ ̲B̲.̲ ̲T̲r̲a̲n̲s̲f̲e̲r̲ ̲f̲r̲o̲m̲ ̲U̲ ̲t̲o̲ ̲t̲h̲e̲ ̲d̲u̲a̲l̲ ̲o̲f̲ ̲t̲h̲e̲ ̲t̲y̲p̲e̲ ̲o̲f̲ ̲X̲?̲ ̲a̲n̲d̲ ̲t̲h̲e̲ ̲i̲n̲d̲u̲c̲t̲i̲o̲n̲ ̲h̲y̲p̲o̲t̲h̲e̲s̲i̲s̲ ̲g̲i̲v̲e̲ ̲(̲3̲b̲)̲.̲  
*C̲o̲m̲m̲u̲n̲i̲c̲a̲t̲e̲* ̲c̲h̲a̲n̲g̲e̲s̲ ̲n̲e̲i̲t̲h̲e̲r̲ ̲G̲ᵢ̲σ̲ᵢ̲⋆̲ ̲n̲o̲r̲ ̲G̲₀̲σ̲ᵢ̲⋆̲.̲  

## 105. TGLP, Modular Checking via Opaque Types, Proof of Parametricity  (finding 1)

**Proof.**  
Let σ map each opaque parameter to its type at the instantiation. Take a clause well-typed with subtyping by the opaque instance and a moded-head or body-goal term path of it. At a position typed by a concrete type, σ leaves the type unchanged, so consistency (Definition (Consistent Paths)) is preserved. At a position typed by an opaque parameter the term is a variable of the position's mode; σ replaces the parameter by a type of the same mode, with which a variable is consistent (rows 2 and 3), so consistency i̲s̲ ̲p̲r̲e̲s̲e̲r̲v̲e̲d̲.̲ ̲σ̲ ̲c̲h̲a̲n̲g̲e̲s̲ ̲n̲o̲ ̲f̲u̲n̲c̲t̲o̲r̲,̲ ̲c̲o̲n̲s̲t̲a̲n̲t̲ ̲o̲r̲ ̲m̲o̲d̲e̲ ̲o̲f̲ ̲a̲ ̲t̲e̲r̲m̲ ̲p̲a̲t̲h̲,̲ ̲s̲o̲ ̲c̲o̲n̲d̲i̲t̲i̲o̲n̲ ̲4̲ ̲o̲f̲ ̲D̲e̲f̲i̲n̲i̲t̲i̲o̲n̲ ̲(̲W̲e̲l̲l̲-̲T̲y̲p̲e̲d̲ ̲C̲l̲a̲u̲s̲e̲)̲ is preserved. Each head–head pair dual by the opaque instance stays dual under σ, which acts equally on a parameter and its complement. For the other pairs it suffices that S <: T by the opaque instance implies Sσ <: Tσ, σ commuting with complementation. Let R hold of (Sσ, Tσ) for every such S <: T, and of (U, U) for every type U; R satisfies the two conditions of Definition (Subtyping), and so is contained in <:, the greatest relation satisfying them. Condition 1: a simple prefix of Sσ either is a simple prefix of S whose endpoint σ leaves a concrete type or a mode inversion point, and is accepted by Tσ as it is by T; or it passes an output opaque type α of S and continues within ασ, and then the prefix of S ending at α is accepted by T, so T has at the same position either α, an opaque type matching only itself and `Opaque`, and Tσ continues there with the same automaton ασ, which accepts the rest, or `Opaque`, which ασ, an opaque type by the hypothesis, matches. Where S <: T holds by T = S^∘, Tσ = S^∘ = (Sσ)^∘, since σ replaces each opaque parameter by an opaque type and S has no other opaque type, so Sσ <: Tσ by the same clause. Condition 2: a mode inversion point of Sσ reached by a simple prefix either is the image of one of S, of type A'?, where T has B'? with B' <: A', so that Tσ has B'σ? and (B'σ, A'σ) is in R; or it lies within some ασ, where Tσ has the same inversion point at the same type U, and (U, U) is in R. A type definition's determinism—distinct top-level functors—can change under σ only where a parameter is an alternative, excluded by hypothesis, so every type definition stays deterministic. Input-path acceptance transfers by the same step: a clause accepting an opaque-instance input path carries a variable at each opaque-parameter position on it, and a variable accepts every refinement of that path under σ, and so of its input prefix (Definition (Input Prefix, Input-Accepting Clause)). Hence each instantiated clause is well-typed with subtyping and every input path of the instantiation is accepted.  

## 106. TGLP, Deferred Proofs, paragraph  (finding 12)

This appendix contains ~~proofs of propositions from [full version: Sections (Logic Programs) and~~ t̲h̲e̲ ̲p̲r̲o̲o̲f̲ ̲o̲f̲ ̲a̲ ̲p̲r̲o̲p̲o̲s̲i̲t̲i̲o̲n̲ ̲o̲f̲ ̲S̲e̲c̲t̲i̲o̲n̲ ̲(̲L̲o̲g̲i̲c̲ ̲P̲r̲o̲g̲r̲a̲m̲s̲)̲.̲ ̲T̲h̲e̲ ̲p̲r̲o̲o̲f̲s̲ ̲o̲f̲ ̲t̲h̲e̲ ̲p̲r̲o̲p̲o̲s̲i̲t̲i̲o̲n̲s̲ ̲o̲f̲ ̲S̲e̲c̲t̲i̲o̲n̲ (Grassroots Logic Programs) ~~| short version: Section (Grassroots Logic Programs)].~~ a̲r̲e̲ ̲i̲n̲ ̲t̲h̲e̲ ̲p̲a̲p̲e̲r̲ ̲d̲e̲f̲i̲n̲i̲n̲g̲ ̲G̲L̲P̲ ̲[̲G̲L̲P̲]̲.̲  

## 107. TGLP, Deferred Proofs, Proof of GLP Computation is Deduction, deleted  (finding 12)

~~**Proof.**~~  
~~The /? operator replaces every reader X? by its paired writer X, transforming GLP terms into LP terms.  We show that the cGLP run ρ corresponds to an LP run ρ/? of LP(P/?).~~  
~~Consider a cGLP transition (G, σ) → (G', σ'):~~  
~~- *Reduce transition*: Goal A reduces with clause C via writer mgu σ̂.  Applying /?, the clause C/? is an LP clause, and A/? unifies with the head H/? via the mgu σ̂/? (since writers map to writers).  This is a valid LP reduction.~~  
~~- *Communicate transition*: A reader X? ∈ G is replaced by the value T assigned to its paired writer.  Under /?, both X? and X map to X, so this transition becomes the identity—the variable X is already assigned T in the LP view.~~  
~~Thus each cGLP transition corresponds to zero or one LP transitions, and the cGLP run ρ projects to an LP run ρ/? of LP(P/?).  By Proposition (LP Computation is Deduction), the outcome of ρ/? is a logical consequence of P/?.~~  

## 108. TGLP, Deferred Proofs, Proof of SO Preservation, deleted  (finding 12)

~~**Proof.**~~  
~~By induction on the length of the run.  The base case is immediate: G₀ satisfies SO by assumption.~~  
~~For the inductive step, assume G satisfies SO and consider a transition (G, σ) → (G', σ'):~~  
~~- *Reduce transition*: Goal A ∈ G reduces with clause C = (H :- B) via writer mgu σ̂, yielding G' = (G ∖ {A} ∪ B)σ̂.  Since C satisfies SRSW, it satisfies SO.  Since C is renamed apart from G, the variables in B are fresh.  The writer mgu σ̂ binds writers of A to subterms of H and writers of H to subterms of A, and no other variable; a writer of A occurs nowhere in G ∖ {A} (by SO of G) and a writer of H occurs nowhere in B (by SO of C), so G' = (G ∖ {A}) ∪ B.  Since G ∖ {A} satisfies SO, B satisfies SO, and no variable of B occurs in G (by renaming apart), G' satisfies SO.~~  
~~- *Communicate transition*: G' = G{X? := T} with {X? := T} ∈ σ.  Since G satisfies SO, X? occurs at most once in G.  Replacing that occurrence by T, which satisfies SO (Definition (Writers Substitution, Assignment, Readers Substitution and Counterpart)), preserves SO provided no variable of T occurs elsewhere in G.  A variable occurs in at most one term σ assigns: a clause variable occurs once in its clause, and matching binds the writers of a head to pairwise disjoint subterms of the goal.  A variable of an assigned term enters a goal only by the Communicate of that assignment, since a Reduce brings into the goal the variables of a clause renamed apart, which by the proper run condition (Definition (Run, Outcome)) are new to the configuration.  So no variable of T occurs in G, and G' satisfies SO.~~  

## 109. TGLP, Deferred Proofs, Proof of Monotonicity, deleted  (finding 12)

~~**Proof.**~~  
~~Suppose goal A can reduce with clause C at step i, meaning the writer mgu of A and the head H of (a renaming of) C succeeds.  Consider what can change between steps i and j > i:~~  
~~- *Reduce transitions on other goals*: These do not affect A directly.  By SO, no other goal shares a writer with A, so no other reduction can assign a writer in A.~~  
~~- *Communicate transitions*: These instantiate readers, not writers.  A communicate transition X? := T may instantiate a reader X? ∈ A, yielding A' = A{X? := T}.  We show A' can still reduce with C:~~  
~~The original writer mgu succeeded, meaning at position p where X? occurred in A, either (a) H had a writer Y at position p, yielding assignment Y := X?, or (b) H had a reader Y? at position p, which would have caused failure (reader-reader), or a term, on which the match would have suspended (Definition (Term Matching)); both contradict success.~~  
~~In case (a), after the communicate transition, A' has T at position p.  The clause C (renamed apart from A') has a fresh writer Y' at position p.  The writer mgu now yields Y' := T, which succeeds.~~  
~~- *Reduce transition on A*: If A itself is reduced at some step k with i < k ≤ j, then an instance of A has been reduced, satisfying the proposition.~~  
~~Thus, if A has not been reduced by step j, the (possibly instantiated) goal A' at step j can still reduce with a fresh renaming of C.~~  


# New items, after the review of GLP #22

## 110. IGLP, Abstract, paragraph  (finding 4)

The language was introduced together with concurrent (cGLP) and multiagent (maGLP) operational semantics. Here, we derive from these (i) dGLP, a deterministic counterpart of cGLP, and (ii) madGLP, a counterpart of maGLP in which deterministic agents communicate solely by asynchronous message passing, and prove them correct against their abstract counterparts. maGLP shared variable pairs spanning agents can be implemented by two local variable pairs joined by a *global link*, with correctness following from ~~disjoint substitution commutativity (a consequence of GLP's single-occurrence invariant).~~ G̲L̲P̲'̲s̲ ̲s̲i̲n̲g̲l̲e̲-̲o̲c̲c̲u̲r̲r̲e̲n̲c̲e̲ ̲i̲n̲v̲a̲r̲i̲a̲n̲t̲:̲ ̲a̲ ̲r̲e̲a̲d̲e̲r̲ ̲h̲a̲s̲ ̲o̲n̲e̲ ̲o̲c̲c̲u̲r̲r̲e̲n̲c̲e̲,̲ ̲s̲o̲ ̲i̲t̲s̲ ̲v̲a̲l̲u̲e̲ ̲g̲o̲e̲s̲ ̲t̲o̲ ̲o̲n̲e̲ ̲a̲g̲e̲n̲t̲.̲ We further prove that madGLP is grassroots. Both dGLP and madGLP serve as formal specifications for an AI-driven implementation discipline (math → informal spec → Dart) employed and described here: from dGLP, AI (Claude) developed a workstation-based GLP implementation in Dart, and from madGLP it is developing a smartphone-based multiagent one.  

## 111. IGLP, Introduction, paragraph  (finding 4)

GLP belongs to the family of concurrent logic languages [shapiro1989family, shapiro1983subset, ueda1986guarded, clark1986parlog, mierowsky1985fcp]; it can be understood as Flat Concurrent Prolog with SRSW added, simplifying read-only unification [levi1985readonly], with strong connections to mode and linearity analysis [ueda1994moded, ueda2001resource], linear logic and session types [girard1987linear, caires2010session, wadler2014propositions, honda2016multiparty], and futures and promises [baker1977future, pruiksma2022futures]. Our correctness framework draws on I/O automata [lynch1996forward], refinement mappings [abadi1991existence], and atomic-transaction theory [lynch1988atomic, herlihy1990linearizability], ~~using disjoint substitution commutativity (a consequence of SO)~~ m̲a̲p̲p̲i̲n̲g̲ ̲e̲a̲c̲h̲ ̲t̲r̲a̲n̲s̲i̲t̲i̲o̲n̲ ̲o̲f̲ ̲t̲h̲e̲ ̲i̲m̲p̲l̲e̲m̲e̲n̲t̲a̲t̲i̲o̲n̲ ̲t̲o̲ ̲a̲ ̲c̲o̲m̲p̲u̲t̲a̲t̲i̲o̲n̲ ̲o̲f̲ ̲t̲h̲e̲ ̲s̲p̲e̲c̲i̲f̲i̲c̲a̲t̲i̲o̲n̲ where linearizability uses linearization points. Grassroots [shapiro2023grassrootsBA, Lewis and Shapiro 2026] extends the CRDT [shapiro2011conflict] tradition with compositional Byzantine tolerance via the Blocklace [almeida2024blocklace]. We prove that an agent-deterministic, peer-to-peer, message-passing implementation correctly implements maGLP's nondeterministic shared-variable semantics. Session types establish analogous implementation-correctness results for abstract models [toninho2013higher]; we are not aware of an actual concurrent programming language implementation [armstrong2010erlang, pike2012go, matsakis2014rust, cooper2006links, clebsch2015deny, johnsen2011abs] accompanied by such a proof. AI-driven derivation of implementations from formal specifications [fowler2025sdd, mundler2025type, blinn2024typed] is an emerging discipline; we contribute a three-layer (math→spec→Dart) variant at greater scale (Section (AI Development Methodology)). See Appendix (Related Work) for fuller discussion.  

## 112. IGLP, madGLP Local States and Transitions, paragraph  (finding 18)

Input is the person's act at their own agent, and belongs to no class: the person is under no obligation to act, as a volition change is in [Lewis and Shapiro 2026]. What the person writes may name any agent. T̲h̲e̲ ̲p̲r̲o̲g̲r̲a̲m̲ ̲h̲a̲s̲ ̲n̲o̲ ̲c̲l̲a̲u̲s̲e̲ ̲f̲o̲r̲ ̲t̲h̲e̲ ̲g̲o̲a̲l̲ ̲`p̲e̲r̲s̲o̲n̲`,̲ ̲s̲o̲ ̲i̲t̲s̲ ̲R̲e̲d̲u̲c̲e̲ ̲m̲o̲v̲e̲s̲ ̲i̲t̲ ̲t̲o̲ ̲F̲ₚ̲,̲ ̲w̲h̲e̲r̲e̲ ̲I̲n̲p̲u̲t̲ ̲c̲h̲a̲n̲g̲e̲s̲ ̲i̲t̲,̲ ̲a̲n̲d̲ ̲π̲ ̲h̲a̲s̲ ̲i̲t̲ ̲a̲m̲o̲n̲g̲ ̲t̲h̲e̲ ̲g̲o̲a̲l̲s̲ ̲o̲f̲ ̲p̲ ̲(̲D̲e̲f̲i̲n̲i̲t̲i̲o̲n̲ ̲(̲I̲m̲p̲l̲e̲m̲e̲n̲t̲a̲t̲i̲o̲n̲ ̲M̲a̲p̲p̲i̲n̲g̲ ̲π̲)̲)̲.̲  

## 113. IGLP, madGLP Remarks, Remark (Transaction Degrees)  (finding 18)

**Remark (Transaction Degrees).**  
S̲t̲a̲r̲t̲,̲ Reduce and Input are unary: S̲t̲a̲r̲t̲ ̲p̲u̲t̲s̲ ̲t̲h̲e̲ ̲c̲h̲a̲n̲n̲e̲l̲s̲ ̲o̲f̲ ̲a̲n̲ ̲a̲g̲e̲n̲t̲ ̲i̲n̲ ̲i̲t̲s̲ ̲s̲t̲a̲t̲e̲,̲ Reduce operates on a single agent's resolvent, and Input writes the person's term at their agent. Send is binary: it takes a message from the sender's outgoing messages and applies it at the receiver, as maGLP's Communicate and Cold-call move an assignment or a message between their two participants. A cold call is a Send to the receiver's index-0 serializer.  

## 114. IGLP, Correctness, paragraph  (finding 21)

Global links implement maGLP shared variable pairs via message passing; Definition (Global Link) treats the case of a writer at p and reader at q (Section (Implementing Multiagent GLP with Deterministic Agents)), with the mirror case alongside. The implementation mapping π from ~~madGLP configurations~~ t̲h̲e̲ ̲f̲i̲n̲i̲t̲e̲ ̲r̲u̲n̲s̲ ̲o̲f̲ ̲m̲a̲d̲G̲L̲P̲ to maGLP configurations reconstructs the resolvent and readers substitution while forgetting implementation details (goal classification, global writers tables, message queues, `global_send` goals).  

## 115. IGLP, Related Work, paragraph  (finding 4, 21)

Our correctness framework uses simulation relations between transition systems, following the I/O automata tradition [lynch1987hierarchical, lynch1988introduction, lynch1995forward, lynch1996forward] and Abadi and Lamport's refinement-mapping theory [abadi1991existence]. We use forward simulation ~~directly (without history or prophecy variables), an implementation transition being~~ w̲i̲t̲h̲ ̲h̲i̲s̲t̲o̲r̲y̲:̲ ̲t̲h̲e̲ ̲i̲m̲p̲l̲e̲m̲e̲n̲t̲a̲t̲i̲o̲n̲ ̲m̲a̲p̲p̲i̲n̲g̲ ̲i̲s̲ ̲a̲ ̲f̲u̲n̲c̲t̲i̲o̲n̲ ̲o̲f̲ ̲t̲h̲e̲ ̲f̲i̲n̲i̲t̲e̲ ̲r̲u̲n̲ ̲o̲f̲ ̲t̲h̲e̲ ̲i̲m̲p̲l̲e̲m̲e̲n̲t̲a̲t̲i̲o̲n̲.̲ ̲A̲n̲ ̲i̲m̲p̲l̲e̲m̲e̲n̲t̲a̲t̲i̲o̲n̲ ̲t̲r̲a̲n̲s̲i̲t̲i̲o̲n̲ ̲i̲s̲ matched by a computation of the ~~specification:~~ s̲p̲e̲c̲i̲f̲i̲c̲a̲t̲i̲o̲n̲,̲ ̲a̲n̲d̲ the SO invariant provides sufficient structure. We use simulation rather than bisimulation [sangiorgi1998bisimulation] because of committed-choice clause selection: dGLP settles by its schedule the order cGLP leaves open, and so realises one of the outcomes cGLP admits and not each of them.  

## 116. IGLP, Related Work, paragraph  (finding 4, 21)

Our showing that shared variables spanning agents can be implemented by local variables and message passing builds on the theory of atomic transactions [lynch1988atomic, lynch1994atomic, bernstein1987concurrency] and on linearizability [herlihy1990linearizability], which defines concurrent correctness via linearization points. Our decomposition follows a different route: ~~disjoint substitution commutativity (a consequence of SO) makes the order of the implementation's transactions irrelevant to outcomes.~~ e̲a̲c̲h̲ ̲t̲r̲a̲n̲s̲a̲c̲t̲i̲o̲n̲ ̲o̲f̲ ̲t̲h̲e̲ ̲i̲m̲p̲l̲e̲m̲e̲n̲t̲a̲t̲i̲o̲n̲ ̲i̲s̲ ̲m̲a̲p̲p̲e̲d̲ ̲t̲o̲ ̲a̲ ̲c̲o̲m̲p̲u̲t̲a̲t̲i̲o̲n̲ ̲o̲f̲ ̲t̲h̲e̲ ̲s̲p̲e̲c̲i̲f̲i̲c̲a̲t̲i̲o̲n̲,̲ ̲a̲n̲d̲ ̲b̲y̲ ̲S̲O̲ ̲a̲ ̲r̲e̲a̲d̲e̲r̲ ̲h̲a̲s̲ ̲o̲n̲e̲ ̲o̲c̲c̲u̲r̲r̲e̲n̲c̲e̲,̲ ̲s̲o̲ ̲t̲h̲e̲ ̲d̲e̲l̲i̲v̲e̲r̲y̲ ̲o̲f̲ ̲i̲t̲s̲ ̲v̲a̲l̲u̲e̲ ̲i̲s̲ ̲o̲n̲e̲ ̲C̲o̲m̲m̲u̲n̲i̲c̲a̲t̲e̲.̲  

## 117. IGLP, Conclusion, paragraph  (finding 4)

[full version: We have presented dGLP and madGLP—deterministic operational semantics that implement cGLP and maGLP respectively—and proved them correct with respect to their abstract counterparts, madGLP for authorised runs. | short version: We have presented madGLP—a deterministic operational semantics that implements maGLP via message passing—whose correctness with respect to maGLP is established by Theorem (madGLP Correctly Implements maGLP) and proved in the full version.] ~~Disjoint substitution commutativity (from the SO invariant)[full version: enables correctness proofs that carry over directly from the single-agent to the multiagent case~~ T̲h̲e̲ ̲S̲O̲ ̲i̲n̲v̲a̲r̲i̲a̲n̲t̲[̲f̲u̲l̲l̲ ̲v̲e̲r̲s̲i̲o̲n̲:̲ ̲e̲n̲a̲b̲l̲e̲s̲ ̲b̲o̲t̲h̲ ̲c̲o̲r̲r̲e̲c̲t̲n̲e̲s̲s̲ ̲p̲r̲o̲o̲f̲s̲:̲ ̲a̲ ̲r̲e̲a̲d̲e̲r̲ ̲h̲a̲s̲ ̲o̲n̲e̲ ̲o̲c̲c̲u̲r̲r̲e̲n̲c̲e̲,̲ ̲s̲o̲ ̲i̲t̲s̲ ̲v̲a̲l̲u̲e̲ ̲i̲s̲ ̲a̲p̲p̲l̲i̲e̲d̲ ̲i̲n̲ ̲o̲n̲e̲ ̲g̲o̲a̲l̲,̲ ̲w̲h̲e̲t̲h̲e̲r̲ ̲i̲t̲s̲ ̲w̲r̲i̲t̲e̲r̲ ̲i̲s̲ ̲a̲t̲ ̲t̲h̲e̲ ̲s̲a̲m̲e̲ ̲a̲g̲e̲n̲t̲ ̲o̲r̲ ̲a̲t̲ ̲a̲n̲o̲t̲h̲e̲r̲ | short version: underlies the correctness of the multiagent, message-passing implementation]. The madGLP design—local variable pairs connected by global links—provides a clean separation between local computation and inter-agent communication, supporting both the formal correctness proofs and practical implementation.  
