# The constants 1 and 1.0

By GLP #24, 2026-12-31, on GLP T25's question of 08:52 UTC (inbox GLP).  Not approved, and not asked yet.

Issue: in the code the constant 1 in the head of a clause matches the value 1.0.  The paper does not say whether they are one constant.  The types take them apart: 1 is an Integer and 1.0 a Real, and a message has a different code for each.

Solution: they are different constants.  Appendix, Guards, "The standard order of constants", marked:

numbers compare by value, i̲n̲t̲e̲g̲e̲r̲s̲ ̲a̲f̲t̲e̲r̲ ̲r̲e̲a̲l̲s̲ ̲o̲f̲ ̲t̲h̲e̲ ̲s̲a̲m̲e̲ ̲v̲a̲l̲u̲e̲,̲ and strings by the codes of their characters, lexicographically; the empty list orders as the string `[]`. T̲h̲e̲ ̲i̲n̲t̲e̲g̲e̲r̲ ̲1̲ ̲a̲n̲d̲ ̲t̲h̲e̲ ̲r̲e̲a̲l̲ ̲1̲.̲0̲ ̲a̲r̲e̲ ̲d̲i̲f̲f̲e̲r̲e̲n̲t̲ ̲c̲o̲n̲s̲t̲a̲n̲t̲s̲,̲ ̲a̲n̲d̲ ̲`̲=̲:̲=̲`̲ ̲t̲a̲k̲e̲s̲ ̲t̲h̲e̲m̲ ̲a̲s̲ ̲e̲q̲u̲a̲l̲.̲

So 1 in a head does not match 1.0, `1 =?= 1.0` fails, `1 =:= 1.0` succeeds, and `1.0 @< 1` succeeds.
