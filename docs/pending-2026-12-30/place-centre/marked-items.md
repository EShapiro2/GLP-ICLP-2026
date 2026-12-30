# The centre of a place | 4 items, marked

By GLP T24, 2026-12-30.  Udi has not seen it.  It goes to him after the four papers, together with the text of GNA by GSA T15: `docs/pending-2026-12-29/gna-place-centre.md` of GSG-Grassroots-Social-Graph.

**The fault.**
A program declares a place only about the location of its phone.
In Digital Place a phone finds the place of a party by its position.
Alice states the destination of her ride before she is there, so her phone needs a place at a position that she gives.

**The repair.**
1. The declaration of a place has its centre: `at(Latitude, Longitude)`, or `here(Position)` for the location of the phone.
2. The runtime assigns `Position` the location that it took, so that the program can send it to another agent.

**The cost.**
Each program that declares a place gets `here(_)` in the declaration.

**What stays.**
The runtime keeps the centre of a place now, and declares the place about it again at a restart.  The function of the networking layer takes a centre now.

The texts are the GLP paper at GLP-ICLP-2026 6596c6b and IGLP at CGLP e48554c.  Tildes are around deleted text, and inserted text is underlined.

**The code, after his yes**: `declare/1` and its types in `programs/self.glp`, `_declare` in `body_kernels.dart`, `declarePlace` in `mad_context.dart`, and the programs that declare a place.

## 1. The GLP paper, Guards, Kernel and Seam Predicates, "Networking seam", its first paragraph from the declarations on

… `declare(D)` makes the declaration `D` to the networking layer or the platform, and `remove(R)` ends one: `Declaration ::= peer(Key) ; address(Key, String) ; rendezvous(Key, String) ; trust(ProximityUnderlay, TrustLevel) ; place(Constant, C̲e̲n̲t̲r̲e̲,̲ Number, Stream(PlaceEvent)?) ; nearby(ProximityUnderlay, Stream(Presence)?) ; reachable(Stream(Reach)?) ; public_address(Stream(PeerAddress)?) ; network(Stream(Network)?)` and `Removal ::= rendezvous(Key) ; place(Constant) ; nearby(ProximityUnderlay) ; reachable ; public_address ; network`, with `ProximityUnderlay ::= pan ; lan`, `Network ::= attached(String) ; none`, `TrustLevel ::= open ; closed`, `PlaceEvent ::= entered ; exited ; observable ; unobservable`,̲ ̲C̲e̲n̲t̲r̲e̲ ̲:̲:̲=̲ ̲a̲t̲(̲N̲u̲m̲b̲e̲r̲,̲ ̲N̲u̲m̲b̲e̲r̲)̲ ̲;̲ ̲h̲e̲r̲e̲(̲P̲o̲s̲i̲t̲i̲o̲n̲?̲)̲,̲ ̲P̲o̲s̲i̲t̲i̲o̲n̲ ̲:̲:̲=̲ ̲a̲t̲(̲N̲u̲m̲b̲e̲r̲,̲ ̲N̲u̲m̲b̲e̲r̲)̲ ̲;̲ ̲n̲o̲n̲e̲,̲ `Presence ::= seen(Key) ; gone(Key)` and `Reach ::= connected(Key) ; lost(Key)`. Each clause is guarded by `ground` on what it consumes, and the clauses themselves are in `programs/self.glp`.

## 2. The GLP paper, "Networking seam", the paragraph on a place

`place(P, C̲,̲ R, E)` declares a place `P` of radius `R` metres, centred ~~on the declaring agent's location at the declaration, which centre the runtime keeps and declares the place about~~ a̲t̲ ̲C̲.̲ ̲T̲h̲e̲ ̲c̲e̲n̲t̲r̲e̲ ̲i̲s̲ ̲a̲t̲(̲A̲,̲ ̲O̲)̲,̲ ̲t̲h̲e̲ ̲p̲o̲s̲i̲t̲i̲o̲n̲ ̲o̲f̲ ̲l̲a̲t̲i̲t̲u̲d̲e̲ ̲A̲ ̲a̲n̲d̲ ̲l̲o̲n̲g̲i̲t̲u̲d̲e̲ ̲O̲ ̲i̲n̲ ̲d̲e̲g̲r̲e̲e̲s̲,̲ ̲o̲r̲ ̲h̲e̲r̲e̲(̲Q̲)̲,̲ ̲t̲h̲e̲ ̲d̲e̲c̲l̲a̲r̲i̲n̲g̲ ̲a̲g̲e̲n̲t̲'̲s̲ ̲l̲o̲c̲a̲t̲i̲o̲n̲ ̲a̲t̲ ̲t̲h̲e̲ ̲d̲e̲c̲l̲a̲r̲a̲t̲i̲o̲n̲,̲ ̲w̲h̲i̲c̲h̲ ̲t̲h̲e̲ ̲r̲u̲n̲t̲i̲m̲e̲ ̲a̲s̲s̲i̲g̲n̲s̲ ̲t̲o̲ ̲Q̲ ̲a̲s̲ ̲a̲t̲(̲A̲,̲ ̲O̲)̲,̲ ̲o̲r̲ ̲a̲s̲ ̲n̲o̲n̲e̲ ̲w̲h̲e̲r̲e̲ ̲t̲h̲e̲ ̲l̲a̲y̲e̲r̲ ̲h̲a̲s̲ ̲n̲o̲ ̲l̲o̲c̲a̲t̲i̲o̲n̲.̲ ̲T̲h̲e̲ ̲r̲u̲n̲t̲i̲m̲e̲ ̲k̲e̲e̲p̲s̲ ̲t̲h̲e̲ ̲c̲e̲n̲t̲r̲e̲ ̲a̲n̲d̲ ̲d̲e̲c̲l̲a̲r̲e̲s̲ ̲t̲h̲e̲ ̲p̲l̲a̲c̲e̲ ̲a̲b̲o̲u̲t̲ ̲i̲t̲ again at a restart [shapiro2026implementing]~~, and~~ .̲ ̲I̲t̲ assigns `E` a stream of that agent's own `entered` and `exited` events for the place, interleaved with `unobservable` where the layer has stopped reporting crossings and `observable` where it resumes; between the two no crossing is seen and none is delivered late, ~~and~~ a place declared while reporting is stopped begins with `unobservable`,̲ ̲a̲n̲d̲ ̲o̲n̲e̲ ̲t̲h̲a̲t̲ ̲t̲h̲e̲ ̲a̲g̲e̲n̲t̲ ̲i̲s̲ ̲i̲n̲ ̲a̲t̲ ̲t̲h̲e̲ ̲d̲e̲c̲l̲a̲r̲a̲t̲i̲o̲n̲ ̲h̲a̲s̲ ̲e̲n̲t̲e̲r̲e̲d̲ ̲a̲t̲ ̲o̲n̲c̲e̲.  A place the layer cannot register --- a radius that is not a positive number, a̲ ̲c̲e̲n̲t̲r̲e̲ ̲t̲h̲a̲t̲ ̲i̲s̲ ̲n̲o̲ ̲p̲o̲s̲i̲t̲i̲o̲n̲,̲ ̲h̲e̲r̲e̲(̲Q̲)̲ ̲w̲i̲t̲h̲ ̲Q̲ ̲n̲o̲n̲e̲,̲ a place the platform refuses, any place on a headless server, which has no location service --- stands declared, its stream beginning with `unobservable` [bachar2026networking, shapiro2026implementing]. A further declaration of the same place supersedes the earlier one and closes its stream. `remove(place(P))` ends the declaration of `P`, and does nothing where `P` is not declared.

## 3. IGLP, Networking Seam Predicates, Definition (Seam Predicates): the clause of a place, and the types

~~`declare(place(P, R, E?)) :-`~~  
~~`    ground(P?), ground(R?) | '_declare'(place(P?, R?, E)).`~~  
d̲e̲c̲l̲a̲r̲e̲(̲p̲l̲a̲c̲e̲(̲P̲,̲ ̲a̲t̲(̲A̲,̲ ̲O̲)̲,̲ ̲R̲,̲ ̲E̲?̲)̲)̲ ̲:̲-̲  
 ̲ ̲ ̲ ̲g̲r̲o̲u̲n̲d̲(̲P̲?̲)̲,̲ ̲g̲r̲o̲u̲n̲d̲(̲A̲?̲)̲,̲ ̲g̲r̲o̲u̲n̲d̲(̲O̲?̲)̲,̲ ̲g̲r̲o̲u̲n̲d̲(̲R̲?̲)̲ ̲|̲  
 ̲ ̲ ̲ ̲'̲\̲_̲d̲e̲c̲l̲a̲r̲e̲'̲(̲p̲l̲a̲c̲e̲(̲P̲?̲,̲ ̲a̲t̲(̲A̲?̲,̲ ̲O̲?̲)̲,̲ ̲R̲?̲,̲ ̲E̲)̲)̲.̲  
d̲e̲c̲l̲a̲r̲e̲(̲p̲l̲a̲c̲e̲(̲P̲,̲ ̲h̲e̲r̲e̲(̲Q̲?̲)̲,̲ ̲R̲,̲ ̲E̲?̲)̲)̲ ̲:̲-̲  
 ̲ ̲ ̲ ̲g̲r̲o̲u̲n̲d̲(̲P̲?̲)̲,̲ ̲g̲r̲o̲u̲n̲d̲(̲R̲?̲)̲ ̲|̲ ̲'̲\̲_̲d̲e̲c̲l̲a̲r̲e̲'̲(̲p̲l̲a̲c̲e̲(̲P̲?̲,̲ ̲h̲e̲r̲e̲(̲Q̲)̲,̲ ̲R̲?̲,̲ ̲E̲)̲)̲.̲

with `App ::= app(String, String, Integer) ; unattested ; none`, `PeerAddress ::= address(String) ; none`, `Declaration ::= peer(Key) ; address(Key, String) ; rendezvous(Key, String) ; trust(ProximityUnderlay, TrustLevel) ; place(Constant, C̲e̲n̲t̲r̲e̲,̲ Number, Stream(PlaceEvent)?) ; nearby(ProximityUnderlay, Stream(Presence)?) ; reachable(Stream(Reach)?) ; public_address(Stream(PeerAddress)?) ; network(Stream(Network)?)`, `Removal ::= rendezvous(Key) ; place(Constant) ; nearby(ProximityUnderlay) ; reachable ; public_address ; network`, C̲e̲n̲t̲r̲e̲ ̲:̲:̲=̲ ̲a̲t̲(̲N̲u̲m̲b̲e̲r̲,̲ ̲N̲u̲m̲b̲e̲r̲)̲ ̲;̲ ̲h̲e̲r̲e̲(̲P̲o̲s̲i̲t̲i̲o̲n̲?̲)̲,̲ ̲P̲o̲s̲i̲t̲i̲o̲n̲ ̲:̲:̲=̲ ̲a̲t̲(̲N̲u̲m̲b̲e̲r̲,̲ ̲N̲u̲m̲b̲e̲r̲)̲ ̲;̲ ̲n̲o̲n̲e̲,̲ `Presence ::= seen(Key) ; gone(Key)`, `Reach ::= connected(Key) ; lost(Key)` and `Network ::= attached(String) ; none` [shapiro2025glp].

## 4. IGLP, Networking Seam Predicates, the paragraph after the definition, its sentence on a place

… `declare(place(P, C̲,̲ R, E))` declares a place *P* --- the region of radius *R* about the ~~declaring agent's location at the time of the call~~ c̲e̲n̲t̲r̲e̲ ̲C̲,̲ ̲a̲ ̲p̲o̲s̲i̲t̲i̲o̲n̲ ̲a̲t̲(̲A̲,̲ ̲O̲)̲ ̲o̲f̲ ̲l̲a̲t̲i̲t̲u̲d̲e̲ ̲A̲ ̲a̲n̲d̲ ̲l̲o̲n̲g̲i̲t̲u̲d̲e̲ ̲O̲,̲ ̲o̲r̲ ̲h̲e̲r̲e̲(̲Q̲)̲,̲ ̲t̲h̲e̲ ̲d̲e̲c̲l̲a̲r̲i̲n̲g̲ ̲a̲g̲e̲n̲t̲'̲s̲ ̲l̲o̲c̲a̲t̲i̲o̲n̲ ̲a̲t̲ ̲t̲h̲e̲ ̲t̲i̲m̲e̲ ̲o̲f̲ ̲t̲h̲e̲ ̲c̲a̲l̲l̲,̲ ̲w̲h̲i̲c̲h̲ ̲t̲h̲e̲ ̲r̲u̲n̲t̲i̲m̲e̲ ̲a̲s̲s̲i̲g̲n̲s̲ ̲t̲o̲ ̲Q̲,̲ ̲o̲r̲ ̲n̲o̲n̲e̲ ̲w̲h̲e̲r̲e̲ ̲t̲h̲e̲ ̲l̲a̲y̲e̲r̲ ̲h̲a̲s̲ ̲n̲o̲ ̲l̲o̲c̲a̲t̲i̲o̲n̲ --- and assigns *E* a stream of that agent's own `entered` and `exited` events for *P*, carrying also `unobservable` where the layer stops reporting crossings and `observable` where it resumes, between the two seeing no crossing and delivering none late; `remove(place(P))` ends the declaration of *P*, and does nothing where *P* is not declared. …
