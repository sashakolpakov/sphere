# Bypassing unknown pairs at disjoint cuts in the modular mother

In $M=C_2*C_3=\langle b,z\rangle$ put $w=(bz)^3z$ and $k=r+1$.
Count conjugacy classes $V_r$ of torsion-free index $6r$ subgroups
with $r+2$ cycles of $w$ and normal generation by its first returns
inside the subgroup. The following upper bound again needs only
generation in binary abelianization.
$$
                  V_r\le C^r \lfloor 7k/10\rfloor! .             \tag{1}
$$
This includes the subclass in which $bz$ is a single cycle.
It also applies to the six occurrences per omitted pair in the
[index-six action](six-occurrences-in-the-index-six-cubic-subgroup.md),
with the exponential factor taken in the size of that action.

The [three-crossing proof](three-crossings-of-each-missing-pair-in-the-modular-mother.md)
gave the $2s$ estimate by first supplying extra blocks in
addition to a maximal deletion of $s$ blocks. We can now read
every untouched block before supplying any extra block.
After [contracting a forest of unknown pairs](contracting-unpaired-slots-in-the-modular-mother.md)
only the blocks shortened to exactly two edges can cost a further
factorial. Write $u$ for their number. At fixed $s,u$ the estimate is
$$
              C_0^r s!\lfloor 2u/5\rfloor!,\qquad
                       u\le\min(s,2k-3s).                       \tag{2}
$$
The input can use any choice of the initial tree, maximal deletion
and forest contraction. These choices need only exist.

## A lemma on the cycles of two permutations

Suppose $A$ is known on slots, $J$ pairs slots between unknown
paired ends, and the graph on cycles of $V=AJ$ has $m+1$ vertices
and $m$ blocks. Each block is all the matched slot pairs between
two paired ends. Write $a_e$ for binary incidence of an edge and
assume the $m$ sums $h_B=\sum_{e\in B}a_e$ are independent.
Assume a bounded number of slots per end. Local correspondences
of the slots at paired ends can be recorded by bounded marks,
so that one matched edge specifies the entire block.

**Lemma.** All blocks $B$ containing a nonempty edge cut $D_B$
can be read at once in $O(m)$ bits, with all other blocks unknown.

Choose one such cut in each of these blocks. Every selected cut
is odd. Indeed its vertex indicator pairs to zero with every other
$h_C$, and if it paired to zero with $h_B$ as well it would be
constant since the $h_C$ span the even vectors. By multilinearity
of an incidence minor there is a spanning tree $T$ using one edge
from each block. For each chosen cut its unique tree edge lies
in its block, and it is the fundamental cut of that edge.

Contract all other tree edges, obtaining one tree edge per selected
cut. Each edge of $D_B$ runs between the two classes at the ends
of its tree edge. Its tree path used that edge and no other
selected edge, by the cut tests. **Every edge outside the union
of the cuts has its two endpoints in the same class.** This holds
even for edges of the other, still unknown blocks.

Mark the slots of the cuts. Use the first return of $A$ itself
to the marked slots, with no other matching information. Starting
at a marked slot, the first step of $A=VJ$ enters the opposite
class of the tree edge. Every intervening unmarked step stays
in that class. Thus the permutation on marks carries the mates
of the slots at any class bijectively to the slots at that class.

At a leaf with $d$ incident slots there are only the two ends
of one block present. If $a$ of these slots lie at its first end,
$d-a$ of their mates lie at that end. Since $d$ is odd there must
be an arrow on marks between different ends of this block. It
determines the pair. Even if we use such an arrow away from a
leaf, we can contract its tree edge and erase its marks. The same
first-return property persists since the erased crossings now
stay within one class. The queue of the
[three-slot reconstruction](three-crossings-of-each-missing-pair-in-the-modular-mother.md#recovering-the-unsupplied-blocks)
therefore works, with the change that erasing marks here takes
first returns of the known permutation without applying any
matching. The number of changed arrows is at most the number
of erased slots. One bit per inspected arrow suffices. No tree
or class names are transmitted.

## The price of the other blocks

Start with the $k$ triples. Supply a maximal deletion of $s$ triples
preserving connectivity, then contract the $s$ forest edges of
the complement construction. The graph now has $m=k-s$ blocks
and $m+1$ vertices with independent sums. Every block untouched
by the contraction contained a nonempty cut after the deletion,
by maximality. No contracted edge crosses that cut. Thus each
such block still contains a cut, and the lemma recovers them all.

Return to the known permutation just after the forest contraction.
Remove the newly read blocks using their known matching, by
the usual deletion rule. This keeps the remaining columns
independent, merely dropping zero rows. Each remaining block
has one or two slot pairs. Any chosen $u'$ blocks of width two
and any number of width one, with no other remaining blocks,
have at most $C_1^m\lfloor 2u'/5\rfloor!$ possibilities by the
[doubled ports and excess calculation](contracting-unpaired-slots-in-the-modular-mother.md#counting-after-contraction).
Indeed a width-one block has two visits and contributes zero
to the excess estimate, a width-two block at most two.
Here $u'\le u$. This proves (2).

Write $v$ for the number shortened to width one. Then
$u+2v=s$ and $u+v\le k-s$, giving both bounds on $u$. For
$s\le k/2$ we have $s+2u/5\le 7s/5$. For $s\ge k/2$ we have
$s+2u/5\le (4k-s)/5$. Multiplying the factorials and absorbing
the choices of parameters gives (1).

## A version using arbitrary groups of return rows

There is a variant for the
[general pairing problem](binary-components-of-ternary-returns-in-the-flag-mother.md#the-pairing-problem)
at bounded degree. Group the binary return rows arbitrarily, adding
within each class. Suppose every resulting column is zero or has
exactly two ones, and the nonzero columns form a forest when
viewed as edges on the classes. Then all their unknown pairs can
be recovered in linear bits even with the zero columns unknown.

For the proof, colour each port by the class of its circuit.
The given turns preserve colour. At each pole pair off ports
of the same colour locally as far as possible. Record these
local pairings, omitting the colours. A pole has zero or two
unpaired ports, one of each odd colour, since the multiplicity
at **either** pole is the number of visits. The given turns and
local pairs form paths pairing these free ports, with closed
circuits ignored. The decoder knows the paths and each connects
equal colours.

At a leaf the two ports of that colour are on the two poles
of one true pair. Thus some path gives the pair. Whenever a
path connects two actual mates, recover the pair and connect
the two free ports locally at each of those poles, corresponding
to contracting the forest edge. The shortened paths still join
equal new colours. A queue of paths with one decision bit per
inspection costs linear bits since each local join creates at
most one new path. This proves the variant. In particular no
names of the groups of return rows or their membership lists
are needed. The condition concerns the parities of whole classes,
so it allows other occurrences of a column to cancel inside
each class.

[Checks of both reconstructions](verify_bypassing_unknown_pairs.py)
