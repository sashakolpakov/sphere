# A sphere cannot realize all block permutations with narrow blocks

Fix a connected planar three-colour anchor on q slots. Choose d=mt
slots I in the domain of its fourth matching D0. Divide I into m
blocks of size t. Outside I keep the matching fixed. Allow D0 tau
where tau permutes the m blocks, with arbitrary bijections inside
its blocks. The internal bijections can depend on the desired block
permutation. Write P for the set of block permutations that admit
at least one such spherical completion. The same estimates hold
when the test is mod-two homology rank on the return presentation.

Let mu be uniform on S_m or A_m, with m>=5. Then

    mu(P) <= 54 t^4/(m-2).

Thus m>54 t^4+2 rules out full coverage even of the even block
permutations. For t labelled copies of the natural action with the
same permutation in every copy and preserved copy labels, the bound
improves to 54t/(m-2). This applies directly to a spherical coset
containing a simultaneous natural alternating action supported on
these copies. The block conclusion applies even without a subgroup.

## Proof

For each fixed colour c take the first return sigma_c of c^(-1)D0
to I. The first return after modifying D0 is sigma_c tau, since tau
fixes all the deleted slots. Killing the other generators in the
dual presentation leaves one cycle indicator per return cycle.
Each of the three families sums to the same all-ones vector.
The [return-rank test](one-colour-sphere-switch-action.md) therefore
requires at least d+2 cycles across the three permutations.

Call a slot short in a permutation if its cycle has length at most
three. A permutation of d slots with s short slots has at most
d/4+3s/4 cycles. Hence a successful lift requires at least
d/3+8/3 short slot occurrences summed over the three colours.

For any fixed permutation sigma on I and starting slot x, test
whether x can return in at most three steps of sigma tau for some
lift tau of a uniform block permutation pi. At each step there are t
possible positions in the image block of the current slot. Fix a
list of three such positions before exposing pi. Until the first
repeat of a source block, the next image block is uniform among
at least m-2 unused image blocks. The same holds for even pi:
conditional on at most two previous pairs, a remaining alternating
coset on at least three letters is transitive. Applying sigma to
the chosen position in each possible image block gives distinct
slots. At step j, at most jt of them are in one of the j previously
visited blocks. The probability that a repeat occurs by step three
is at most 6t/(m-2). Returning to x requires such a repeat.

There are t^3 lists, allowing positions inconsistent even with one
global lift. The probability of a potential short slot is thus at
most 6t^4/(m-2). Summing over d slots and three colours gives
expected potential short-slot count at most 18dt^4/(m-2). Every
successful pi must reach the threshold above, so Markov's inequality
gives the stated bound. For identical actions on t labelled copies,
the within-block position is prescribed by the current copy. There
is only one determined trajectory, and the same conditional exposure
proof omits the factor t^3.

Full coverage of A_m therefore bounds log(m!)/(mt) by an absolute
constant, with this ratio tending to zero as t tends to infinity.
A thin subset of block permutations may still have superexponential
cardinality. The argument assumes the fourth matching is fixed
outside I.
