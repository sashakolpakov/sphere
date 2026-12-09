# Three return trees bound every terminal cut in rooted dipole enrichment

Grow the [paired-letter dipole](paired-block-dipoles-with-one-explicit-handlebody-bank.md)
by adjoining the next maximum in its prescribed first rotation and
choosing ANY gap in the second packet order. Lift the entire preceding
successful schedule, then perform an ARBITRARY cofacial terminal cut
that completes the new input to a sphere. From genus zero there are
at most C^g histories at genus g, for an absolute C, even counting
all choices of triangle corners and auxiliaries. Only exponentially
many of the g! rooted orders can be obtained this way. Earlier cuts
are retained with their old corners when each new pair is introduced;
the theorem does not assume that a general second-bank schedule has
this property.

## Three globally encoded trees

Write U,V for the current endpoint returns and Q=V U^{-1}. Name gaps
by their predecessors. Add x,y after p in U and y,x after r in V.
The U gap p is prescribed by transporting the source root through
the old schedule. The V gap r is unknown. The gap transport through
a cut W'=(s z)W(d z) is h -> h if h!=d and d -> z; inserting a
prospective block before performing the transpositions proves this
directly. Thus an endpoint gap has at most one original source gap.

Put q=U(p), t=U(r). In Q insert x just after q to get the *known*
Q0. Then insert y after t in Q0 if t!=q, or after x if t=q. This
gives the augmented Q by direct calculation of V U^{-1}. Locating
the Q0 gap of y recovers t and hence r=U^{-1}(t).

A cut (a,b,d) makes an inclusive first daughter [a,d] in U, [b,d]
in V, and [b,a] in Q. The second daughter contains the auxiliary z.
Store the ordered binary genealogy for each of these three returns.
All three start with one cycle. Each ends with g+1 cycles of total
degree 1+3g. Record at every split its increment, one plus the
number of fresh pair letters placed at the splitting vertex in that
step. This belongs to {1,2,3}. At each node record the total number
of additions during its lifetime in steps when that node did not
split. These counts sum to at most 2g per tree. Finally record the
positive degrees of the leaves in their tree order. Three Catalan
trees and compositions of O(g) on O(g) nodes cost exp(O(g)) choices.

Compute birth degrees bottom-up. For a leaf subtract its off-split
additions from its final degree. For an internal node subtract its
split increment and its off-split additions from the sum of its two
children's birth degrees. Thus knowing the current splitting node
gives the precise inclusive interval length; there are no supplied
chronological labels on the nodes.

## Recovering an arbitrary triangle

All old slot words in the lifted endpoint are 1. The two fresh words
are inverse generators of a free group of rank one. To complete the
sphere the new interval quotient must be a generator or its inverse.
Store whether each corner is old, x, or y.

In a known cyclic list an inclusive interval's length and either
endpoint determine the other. If at most two letters have been
inserted at an unknown position and both endpoints are old, the
other old endpoint has at most three candidates: subtract 0, 1 or 2
from the interval length and read in the old cycle. In Q0 the sole
unknown insertion is y. An interval with one known Q0 endpoint and
other endpoint y fixes the gap of y exactly by its distance. In V
an interval from a known old endpoint to a specified member of the
packet y,x, or conversely, determines its gap: the orientation fixes
whether one or both packet letters occur. Record any bounded choice
of an old endpoint with a constant number of bits.

The augmented U is fully known before r has been recovered.

1. If d is fresh, its U vertex and [a,d] give a exactly. If b is old
   then a is old or x: a=y,b old gives equal products for either fresh
   d. The Q vertex of a is known in Q0, and [b,a] gives the old b up
   to bounded choice. Its V vertex and [b,d] determine r. If b=y,
   success requires a old or x. From the known Q vertex of a and
   [y,a] locate the gap of y. If b=x, success requires a=y; take
   [x,y] in the known Q vertex containing x. This includes t=q.
2. If d is old and a=y, its U node and [y,d] give d. Success requires
   b old or y: b=x contributes the opposite single letter, giving a
   square. If b is old, in the known V node of d the interval [b,d]
   gives b up to bounded choice. Its Q node and [b,y] locate y. If
   b=y, its V interval [y,d] fixes the packet gap directly.
3. If d is old and a!=y, the U interval includes both fresh letters
   or neither. Success forces b=x, and a is old or x. The Q vertex
   of x is the known q face. From [x,a] recover old a up to bounded
   choice, or a=x is already given. The augmented U and [a,d] give
   d. Its V node and [x,d] locate the gap r.

For fresh d these cases follow by reading the two opposite packet
orders; for old d an old-to-old interval contains both fresh letters
or neither. Every node queried is known: old slots name their
current vertices, the Q vertex of x is the old vertex of q, and both
fresh slots in U belong to the old vertex of p. No reading uses the
V node of an unlocated fresh letter. Incompatible candidate gaps or
corners are rejected. Once r,a,b,d have been recovered, install the
two ordered children at each of the three actual splits and continue.
A bounded choice per step and the three global tree codes prove the
claim. This removes the exceptional-step restriction of the
[earlier two-tree count](exceptional-cuts-in-rooted-paired-dipole-enrichments.md).

## Independent decoder and counting audit

The three cases cover exactly fourteen old/x/y corner-class patterns.
For either fresh pivot, the successful starts are a old or x with b old
or y, together with a=y,b=x. For an old pivot they are a=y with b old
or y, or b=x with a old or x. These statements follow from the actual
interval exponents, not merely from incidence. In particular a=y,b=x
with an old pivot imposes a square and does not complete the sphere.

Every bounded old-corner choice in the decoder has at most TWO
candidates. The unknown y contributes zero or one letter in Q0. The
unknown adjacent packet y,x contributes zero or two letters to a V
interval with old endpoints. The injection from the Q0 predecessor
of y back to t is x->q and h->h for old h!=q; the old predecessor q
is unavailable. This explicitly includes coincident original gaps.
Singleton daughters, a=d, b=d, and d=p require no additional case.

For each return tree, the number of possible codes is at most

    Catalan(g) * 3^g * binomial(3g,g) * binomial(4g+1,2g+1).

The last factor distributes at most 2g off-split additions among the
2g+1 tree nodes. The precise chronology of those additions is not
encoded: the already decoded actual permutations and gaps determine
it. The total number of histories is therefore bounded by 28^g times
the cube of the displayed expression, which is exp(O(g)). During
decoding a guessed wrong node or an inconsistent recorded degree is
rejected; there is no extra choice of an unlabelled genealogy node.

The independent verifier
[verify_all_rooted_terminal_cut_decoder.py](verify_all_rooted_terminal_cut_decoder.py)
exhausts every pair U,V of permutations on one through four old slots,
every pair of gaps, and every cofacial terminal cut. It checks the
word-phase classification, the literal Q insertion formula, and the
bounded-candidate decoder. All 258,538 successful local cuts pass,
covering all fourteen corner-class patterns, including 73,422 cuts
with equal gaps and 36,774 with d=p. This is a local recurrence check;
the all-size counting argument is the tree code above.

## Allowing arbitrary nested packet substitution

The same exponential count holds for all permutations obtained by
inflating chronological order words by other such words, to any depth.
One may include inverse, reversal and complement at each node and direct
or skew sums. In an inflation, each letter becomes a consecutive interval
in both orders, with an independently chosen child order inside it.

Use an ordered tree with g leaves and suppress unary nodes, absorbing
finite coordinate symmetries at incident nodes. An internal node of
arity s>=2 is decorated by a chronological word of length s or one of
its finitely many symmetries; the two binary sum choices may be included.
The sum of all internal arities equals the number of tree edges, at
most 2g-2. Thus the decorations together have at most C_1^(2g) choices.
The number of ordered tree shapes on at most 2g-1 vertices is also
exponential. This gives C_2^g for the full substitution closure,
allowing unbounded block sizes, depth and reuse. Independent relative
orders on interleaved packets lie outside this substitution rule.
