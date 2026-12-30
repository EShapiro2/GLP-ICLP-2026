# A text that is not a term | 4 items, marked

REJECTED by Udi, 2026-12-30 12:16 UTC.  The design that takes its place is in `docs/decisions.md`, "Six solutions that go through the cycle".

By GLP T24, 2026-12-30.
It follows the mails of GCE T7 (2026-12-29 23:56 UTC) and IVMAT T3 (2026-12-30 01:58 UTC).
The text is the GLP paper at GLP-ICLP-2026 6596c6b.

**The fault.**

1. A position of Chess is a text that Bob's phone sends to Alice's.
2. Alice's phone reads it by `string_to_term`, which aborts on a text that is not a term, as `pos([1,`.
3. The goals of her phone that need the term then wait for ever.
4. A program cannot test a text before it reads it.
5. The type of the term is not checked: I ran `string_to_term("foo", N)` with the variable N of type Integer, and N is foo.

**The repair.**

1. `string_to_term(S, R)` assigns R `term(T)`, or `none` if S is not the text of one ground term.
2. T is of type `Term`, so a program has to test it.

**The cost.**

The programs of Chess and of its chessboard need one more clause for each reading.
They are the only programs on GLP main that use it.

**Another way**, of IVMAT T3: a second predicate, `read_term`.
Then `string_to_term` keeps its fault, and the language has two predicates for one act.

**The code, after his yes**: `self.glp`, the kernel in `body_kernels.dart`, and the programs of Chess with GCE T7.

The tildes enclose deleted text, and the underline has inserted text.

Item 4 is of GLP #23: `Parsed` is a predefined type, so the list of these types has it.
The heading of the paragraph "Text" names `string_to_term/2` too, which is a factual correction, in the diff.
The diff applies with or without the items of Files 1 and 2 and of the wildcard.

## 1. Guards, Kernel and Seam Predicates, the table of the body kernels, a row of Text

~~`procedure(X) '_string_to_term'(String?, X).`~~ '̲_̲s̲t̲r̲i̲n̲g̲_̲t̲o̲_̲t̲e̲r̲m̲'̲(̲S̲t̲r̲i̲n̲g̲?̲,̲ ̲P̲a̲r̲s̲e̲d̲)̲ & The ground term the reader reads from a text,̲ ̲o̲r̲ ̲n̲o̲n̲e̲

## 2. The same, the table of the kernel predicates, a row

~~`procedure(X) string_to_term(String?, X).`~~ p̲r̲o̲c̲e̲d̲u̲r̲e̲ ̲s̲t̲r̲i̲n̲g̲_̲t̲o̲_̲t̲e̲r̲m̲(̲S̲t̲r̲i̲n̲g̲?̲,̲ ̲P̲a̲r̲s̲e̲d̲)̲.̲ & The ground term the reader reads from a text,̲ ̲o̲r̲ ̲n̲o̲n̲e̲

## 3. The same, paragraph "Text"

`string_concat(Ss, S)` assigns `S` the string of the characters of the strings of the list `Ss`, one after another; the empty list contributes the characters `[]`. Its clause is guarded by `ground(Ss?)` and invokes the `'_string_concat'` body kernel, which aborts where an element is not a string. `term_to_string(T, S)` assigns `S` a text that the reader reads as the ground term `T`: a string the reader would read unquoted as anything else in single quotes, a number as the reader reads it back, a structure as its functor so written, an opening parenthesis, its arguments and a closing parenthesis, and a list as `[a, b]` or `[a, b | T]`, arguments and elements separated by a comma and a space, so that a term has one text at every agent. Its clause is guarded by `ground(T?)` and invokes the `'_term_to_string'` body kernel. `string_to_term(S, ~~T~~ R̲)` ~~assigns `T` the ground term the reader reads from the string `S`, so that for a ground term `T`, `term_to_string(T, S), string_to_term(S?, T1)` gives `T1` equal to `T`; `T` is of the type its reader expects, as a message received is.~~ r̲e̲a̲d̲s̲ ̲t̲h̲e̲ ̲s̲t̲r̲i̲n̲g̲ ̲S̲.̲ ̲I̲f̲ ̲S̲ ̲i̲s̲ ̲t̲h̲e̲ ̲t̲e̲x̲t̲ ̲o̲f̲ ̲o̲n̲e̲ ̲g̲r̲o̲u̲n̲d̲ ̲t̲e̲r̲m̲ ̲T̲,̲ ̲i̲t̲ ̲a̲s̲s̲i̲g̲n̲s̲ ̲R̲ ̲t̲h̲e̲ ̲t̲e̲r̲m̲ ̲t̲e̲r̲m̲(̲T̲)̲,̲ ̲a̲n̲d̲ ̲e̲l̲s̲e̲ ̲n̲o̲n̲e̲,̲ ̲w̲i̲t̲h̲ ̲P̲a̲r̲s̲e̲d̲ ̲:̲:̲=̲ ̲t̲e̲r̲m̲(̲T̲e̲r̲m̲)̲ ̲;̲ ̲n̲o̲n̲e̲.̲ ̲S̲o̲ ̲f̲o̲r̲ ̲a̲ ̲g̲r̲o̲u̲n̲d̲ ̲t̲e̲r̲m̲ ̲T̲,̲ ̲t̲e̲r̲m̲_̲t̲o̲_̲s̲t̲r̲i̲n̲g̲(̲T̲,̲ ̲S̲)̲,̲ ̲s̲t̲r̲i̲n̲g̲_̲t̲o̲_̲t̲e̲r̲m̲(̲S̲?̲,̲ ̲R̲)̲ ̲g̲i̲v̲e̲s̲ ̲R̲ ̲e̲q̲u̲a̲l̲ ̲t̲o̲ ̲t̲e̲r̲m̲(̲T̲)̲.̲ ̲T̲h̲e̲ ̲t̲y̲p̲e̲ ̲o̲f̲ ̲T̲ ̲i̲s̲ ̲T̲e̲r̲m̲,̲ ̲w̲h̲i̲c̲h̲ ̲h̲a̲s̲ ̲e̲v̲e̲r̲y̲ ̲t̲e̲r̲m̲,̲ ̲s̲o̲ ̲a̲ ̲p̲r̲o̲g̲r̲a̲m̲ ̲t̲h̲a̲t̲ ̲n̲e̲e̲d̲s̲ ̲a̲ ̲t̲e̲r̲m̲ ̲o̲f̲ ̲a̲n̲o̲t̲h̲e̲r̲ ̲t̲y̲p̲e̲ ̲t̲e̲s̲t̲s̲ ̲i̲t̲ ̲b̲y̲ ̲i̲t̲s̲ ̲o̲w̲n̲ ̲c̲l̲a̲u̲s̲e̲s̲.̲ Its clause is guarded by `string(S?)` and invokes the `'_string_to_term'` body kernel~~, which aborts where `S` is not the text of one ground term~~. A program that prints GLP source, as a compiler does, builds each line as a string by these two, a constant of the source by `term_to_string/2` and a variable or a type `T?` by `string_concat/2`, and prints it by `send_to_user/1`. `hash(S, H)` assigns `H` the SHA-256 of the UTF-8 bytes of the string `S`, in lowercase hexadecimal. Its clause requires `S` ground and calls the body kernel `'_hash'`.

## 4. Guards, Kernel and Seam Predicates, the paragraph of the predefined types

The predefined types, available in every GLP program, are `Stream(X)`, `List(X)`, `OpenStream(X)`, `DiffList(X)`, `Channel(In, Out)`, `Closed`, `MwmInput(X)`, `Number`, `Constant`, `Key`, `SignedTerm`, `Hash`, `Signature`, P̲a̲r̲s̲e̲d̲,̲ ̲`GlobalName`, `NetMsg(X)`, `Answer`, `PeerAddress`, `App`, `Declaration`, `Removal`, `Retirement`, `ProximityUnderlay`, `Network`, `TrustLevel`, `PlaceEvent`, `Presence`, `Reach`, `Token`, `ClockStep`, `Compiled`, `Content`, `Path`, `Input(T)`, `Widget`, `Draw(T)`, `PersonChannel(T)`, `RootChannel(T)`, `Conversation(T)`, `SgToApp(T)`, `AppToSg`, `SgChannel(T)`, and the arithmetic-expression type `Exp`; their definitions are in `programs/self.glp` of the public GLP repository, which also declares the entry templates `miniapp/3` and `miniapp_person/5` that a host's guests instantiate (Typed GLP companion paper [shapiro2026types]), and defines `SSchema`, `SContract` and `SDeclared` and the types they are built of, the term form of a contract in the clause syntax of [shapiro2026formalising], which the contracts of every platform share, the root being the one directory above them all (Typed GLP companion paper, Module System). `Integer`, `Real`, `String`, `Module` and `MutualRef` are primitive types built into the runtime.  An `Integer` is a 64-bit two's-complement integer and a `Real` an IEEE 754 binary64 number, and integer arithmetic wraps on overflow, as Dart's does: GLP is implemented in Dart, and its integers are Dart's.  A number is written as its digits, with an optional minus directly before them; a minus after an operand is subtraction. An integer and a real are distinct constants, as `Number` is the union of the two: `1` and `1.0` do not match.  A functor and its opening parenthesis, and a type or a variable and its `?`, are written with nothing between them, and the reader refuses a program that puts white space or a line break there.  `Opaque`, the union of all opaque types, is built into the type checker: a program can only pass a term of it on (Typed GLP companion paper [shapiro2026types]).  `Term`, the type of every term, is built into the type checker likewise (Typed GLP companion paper).
