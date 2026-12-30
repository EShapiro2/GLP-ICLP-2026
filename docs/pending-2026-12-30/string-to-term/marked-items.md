# A text that is no term | 3 items, marked

By GLP T24, 2026-12-30, on the mails of GCE T7 (2026-12-29 23:56 UTC) and IVMAT T3 (2026-12-30 01:58 UTC).  The text is the GLP paper at GLP-ICLP-2026 6596c6b.

**The fault.**
1. A position of Chess is a text that Bob's phone sends to Alice's.
2. Alice's phone reads it by `string_to_term`, which aborts on a text that is no term, as `pos([1,`.  The goals of her phone that need the term then wait for ever.
3. A program cannot test a text before it reads it.
4. The term that `string_to_term` gives is of the type that its reader expects, and nothing checks this.  I ran `string_to_term("foo", N)` with N an Integer: N is foo.

**The repair.**
`string_to_term(S, R)` always answers.  R is `term(T)`, or `none` if S is not the text of one ground term.  T is of type `Term`, so the type checker makes the program test it.

**The cost.**
The programs of Chess and its chessboard, the only ones on GLP main that use it, get one clause more for each reading.  They test the term now, by `term_pos` and `term_move`.

**The other way**, of IVMAT T3: a second predicate `read_term`, beside `string_to_term`.  Then the unchecked type stays in the language, and there are two predicates for one act.

**The code, after his yes**: `self.glp`, the kernel in `body_kernels.dart`, and the programs of Chess with GCE T7.

Tildes are around deleted text, and inserted text is underlined.

## 1. Guards, Kernel and Seam Predicates, the table of the body kernels, a row of Text

~~`procedure(X) '_string_to_term'(String?, X).`~~ '̲_̲s̲t̲r̲i̲n̲g̲_̲t̲o̲_̲t̲e̲r̲m̲'̲(̲S̲t̲r̲i̲n̲g̲?̲,̲ ̲P̲a̲r̲s̲e̲d̲)̲ & The ground term the reader reads from a text,̲ ̲o̲r̲ ̲n̲o̲n̲e̲

## 2. The same, the table of the kernel predicates, a row

~~`procedure(X) string_to_term(String?, X).`~~ p̲r̲o̲c̲e̲d̲u̲r̲e̲ ̲s̲t̲r̲i̲n̲g̲_̲t̲o̲_̲t̲e̲r̲m̲(̲S̲t̲r̲i̲n̲g̲?̲,̲ ̲P̲a̲r̲s̲e̲d̲)̲.̲ & The ground term the reader reads from a text,̲ ̲o̲r̲ ̲n̲o̲n̲e̲

## 3. The same, paragraph "Text"

`string_concat(Ss, S)` assigns `S` the string of the characters of the strings of the list `Ss`, one after another; the empty list contributes the characters `[]`. Its clause is guarded by `ground(Ss?)` and invokes the `'_string_concat'` body kernel, which aborts where an element is not a string. `term_to_string(T, S)` assigns `S` a text that the reader reads as the ground term `T`: a string the reader would read unquoted as anything else in single quotes, a number as the reader reads it back, a structure as its functor so written, an opening parenthesis, its arguments and a closing parenthesis, and a list as `[a, b]` or `[a, b | T]`, arguments and elements separated by a comma and a space, so that a term has one text at every agent. Its clause is guarded by `ground(T?)` and invokes the `'_term_to_string'` body kernel. `string_to_term(S, ~~T~~ R̲)` ~~assigns `T` the ground term the reader reads from the string `S`, so that for a ground term `T`, `term_to_string(T, S), string_to_term(S?, T1)` gives `T1` equal to `T`; `T` is of the type its reader expects, as a message received is.~~ r̲e̲a̲d̲s̲ ̲t̲h̲e̲ ̲s̲t̲r̲i̲n̲g̲ ̲S̲.̲ ̲I̲f̲ ̲S̲ ̲i̲s̲ ̲t̲h̲e̲ ̲t̲e̲x̲t̲ ̲o̲f̲ ̲o̲n̲e̲ ̲g̲r̲o̲u̲n̲d̲ ̲t̲e̲r̲m̲ ̲T̲,̲ ̲i̲t̲ ̲a̲s̲s̲i̲g̲n̲s̲ ̲R̲ ̲t̲h̲e̲ ̲t̲e̲r̲m̲ ̲t̲e̲r̲m̲(̲T̲)̲,̲ ̲a̲n̲d̲ ̲e̲l̲s̲e̲ ̲n̲o̲n̲e̲,̲ ̲w̲i̲t̲h̲ ̲P̲a̲r̲s̲e̲d̲ ̲:̲:̲=̲ ̲t̲e̲r̲m̲(̲T̲e̲r̲m̲)̲ ̲;̲ ̲n̲o̲n̲e̲.̲ ̲S̲o̲ ̲f̲o̲r̲ ̲a̲ ̲g̲r̲o̲u̲n̲d̲ ̲t̲e̲r̲m̲ ̲T̲,̲ ̲t̲e̲r̲m̲_̲t̲o̲_̲s̲t̲r̲i̲n̲g̲(̲T̲,̲ ̲S̲)̲,̲ ̲s̲t̲r̲i̲n̲g̲_̲t̲o̲_̲t̲e̲r̲m̲(̲S̲?̲,̲ ̲R̲)̲ ̲g̲i̲v̲e̲s̲ ̲R̲ ̲e̲q̲u̲a̲l̲ ̲t̲o̲ ̲t̲e̲r̲m̲(̲T̲)̲.̲ ̲T̲h̲e̲ ̲t̲y̲p̲e̲ ̲o̲f̲ ̲T̲ ̲i̲s̲ ̲T̲e̲r̲m̲,̲ ̲w̲h̲i̲c̲h̲ ̲h̲a̲s̲ ̲e̲v̲e̲r̲y̲ ̲t̲e̲r̲m̲,̲ ̲s̲o̲ ̲a̲ ̲p̲r̲o̲g̲r̲a̲m̲ ̲t̲h̲a̲t̲ ̲n̲e̲e̲d̲s̲ ̲a̲ ̲t̲e̲r̲m̲ ̲o̲f̲ ̲a̲n̲o̲t̲h̲e̲r̲ ̲t̲y̲p̲e̲ ̲t̲e̲s̲t̲s̲ ̲i̲t̲ ̲b̲y̲ ̲i̲t̲s̲ ̲o̲w̲n̲ ̲c̲l̲a̲u̲s̲e̲s̲.̲ Its clause is guarded by `string(S?)` and invokes the `'_string_to_term'` body kernel~~, which aborts where `S` is not the text of one ground term~~. A program that prints GLP source, as a compiler does, builds each line as a string by these two, a constant of the source by `term_to_string/2` and a variable or a type `T?` by `string_concat/2`, and prints it by `send_to_user/1`. `hash(S, H)` assigns `H` the SHA-256 of the UTF-8 bytes of the string `S`, in lowercase hexadecimal. Its clause requires `S` ground and calls the body kernel `'_hash'`.
