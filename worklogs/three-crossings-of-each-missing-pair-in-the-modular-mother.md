# Three crossings of each missing pair in the modular mother

Work in $M=C_2*C_3=\langle b,z\rangle$, with $t=bz$ and
$w=t^3z$. Let $V_r$ count conjugacy classes of torsion-free
index $6r$ subgroups normally generated in themselves by the
first returns of $w$, with $r+2$ return cycles. Put $k=r+1$.
Then
$$
                 V_r \le C^r\lfloor 4k/5\rfloor! .               \tag{1}
$$
This needs only generation in binary abelianization. It includes
the [full-cycle count](one-full-cycle-and-only-triples-in-the-modular-mother.md)
up to the $6r$ choices of origin, without requiring $t$ to be full.
By the [one-word reduction](one-return-in-the-modular-mother.md)
an exponential upper bound on $V_r$ would suffice for the unrestricted
question. The same improvement from $k!$ to $\lfloor 4k/5\rfloor!$
applies to $N(q,k)$ in the
[six-occurrence calculation](six-occurrences-in-the-index-six-cubic-subgroup.md),
with a factor exponential in $q$.

There are $k$ blocks of three edges each in the return graph below.
Delete whole blocks, keeping the graph connected on **all** its
vertices, until no further such deletion is possible. If this can
be done in $s$ deletions then the factorial in (1) can be replaced by
$$
                     \min\{2s,\ k-\lceil s/2\rceil\}! .          \tag{2}
$$
In particular a maximal deletion of size $O(k/\log(2k))$ suffices
for exponential counting. The decoder never needs a list of deletion
times.

## The fixed permutation on the ends

Take the Schreier action on the cosets. Each $z$ cycle is a triple
and $b$ is a perfect matching. Join the $2r$ triples by the $3r$
pairs of $b$, retaining the cyclic orders of their ends. The graph
is connected. Choose a spanning tree and leave the other $k$ pairs
unmatched. The tree with its $2k$ free ends and cyclic orders has
an exponential inventory up to naming, by rooting it and reading
an ordered tree with marked leaves. The subgroup has a free basis
given by the omitted pairs. Indeed one can eliminate the $z$ cycles
using $z^3=1$, use a single undirected edge for each pair by $b^2=1$,
and contract the tree.

Read $w$ periodically with three $b$ crossings separated by the
turns $z,z,z^{-1}$ in cyclic order. Give each free end three slots,
one for each phase of crossing. Write $J$ for the missing pairing
of ends applied in each phase. From an arrival slot follow the turns
and tree edges to the next departure slot. This gives a known
permutation $F$ of the $6k$ slots by reversibility. A closed orbit
missing all free ends would give a zero exponent row. The other
rows sum to zero over the binary field, since each omitted pair
is crossed six times altogether. With $k+1$ rows this would
contradict rank $k$.

Thus the cycles of $V=FJ$ are precisely the return words with the
tree steps omitted. Make a graph $G$ with one vertex per cycle
of $V$ and one edge per pair of slots of $J$, joining their cycles.
The three edges corresponding to a matched pair of free ends form
a block. Let $a_e$ be the binary incidence column of edge $e$, zero
for a loop. The columns
$$
                      h_B=\sum_{e\in B}a_e
$$
are the exponent columns, hence independent. The graph is connected
since there are $k+1$ vertices. The argument below works for any
fixed $F$ in this setup, even with one of six phase matchings
specified by a small mark per end.

## Disjoint cuts after the first deletions

Remove $s$ blocks as in (2), leaving a connected graph $G_0$ on
the original $k+1$ vertices. For each remaining block $B$ choose
a nonempty edge cut $D_B\subseteq B$ in $G_0$. Such a cut exists
because deleting that block disconnects $G_0$. Fix one edge $e_B$
in each cut. Call the cut even if it has size two.

There is a spanning tree $T$ of $G_0$ using $e_B$ for each block
and at least one **additional** edge of every even block.
To prove this, take the columns $a_{e_B}$ and the columns $h_B$
for the even blocks only. Evaluating on indicators of the cut
sides gives the identity matrix on the former and zero on the latter,
since the cuts are disjoint and each lies inside its own block.
The latter columns are independent. Expand a nonzero maximal minor
multilinearly in the sums $h_B$. Some choice gives independent
edge columns, hence a forest, which extends to a spanning tree.

The tree has $k$ edges and already needs $k-s$ representatives.
At most $s$ blocks have multiple tree edges. Supply these blocks
and the original $s$ blocks. The cost of specifying up to $2s$
matched pairs of ends among $2k$ ends is $C_0^k(2s)!$, by marking
the two sets of ends and specifying a bijection. Each unsupplied
cut now has size one or three. In $G_0$ it is the fundamental cut
of its representative in $T$, since it meets the tree just there.

## Recovering the unsupplied blocks

When $J_0$ is supplied on some slots and fixes all others, take
the first return of $FJ_0$ on the remaining slots. Write $J_1$
for the remaining matching and $V'$ for the first return of $V$.
The known permutation is
$$
                          F'=V'J_1 .                            \tag{3}
$$
Indeed $FJ_0=VJ_1$ before taking first returns. This removes
the known edges from the graph and shortens each vertex order,
discarding vertices with no remaining slots.

Each chosen singleton cut is a bridge and stays one after the
supplied edges are removed. All these bridge pairs can be recorded
at once with $O(k)$ bits. In (3) a walk across a bridge must
return by the same edge. The two slots lie in the same cycle of
$F'$ and the intervening walk stays on one side. Thus the bridge
pairs are noncrossing in each cycle. Mark their slots and use
parentheses starting from a prescribed origin of each cycle.
One edge determines its whole block. Remove these blocks as well.

For the remaining blocks all three edges belong to their cut.
In $T$ contract all edges except the representatives of these
remaining blocks. In the resulting tree each block consists of
three parallel links across its representative. Indeed their path
in $T$ uses this representative and no other retained one, by the
fundamental cuts. The contraction is only for the proof. The
decoder continues using (3) on the original slots.

At a leaf there are exactly three incident slots in the entire
class of original vertices, all from one block. Their permutation
under $V'$ preserves this set. If its two ends are $A,B$, let $a$
of the three slots belong to $A$. The three mates have $3-a$
slots belonging to $A$. Since $a\ne 3-a$, at least one arrow of
$F'=V'J_1$ goes **between the two different ends of this very
block**. That arrow gives the pair. Remove its three edges and
contract its tree edge, and the argument repeats.

Here is an order-free implementation. Queue the arrows of (3)
in a prescribed order. On examining a still present arrow, read
one bit telling whether to use it to pair its two ends. Skip stale
arrows. After a pairing append all new arrows, in fixed order.
At most six surviving sources change, since only sources whose
current targets are removed can change. For existence, use every
arrow between actual partners when encountered, even away from
a leaf. Contracting any such tree edge preserves the parallel-link
property for all remaining edges. While a block remains the leaf
argument supplies a usable arrow, which must still be queued since
a usable arrow is never rejected. There are at most $12k$ queue
entries. This proves the $2s$ option of (2).

## The other bound

After the $s$ deletions the binary flow dimension is
$3(k-s)-k=2k-3s$. A flow constant within each remaining block
extends by zero to the original graph and vanishes by independence
of the $h_B$. Apply the
[two rounds of bridge recovery](deleting-whole-cycles-of-the-cubic-conjugator.md#two-sets-of-noncrossing-pairs)
to the residual blocks. Each further supplied block costs at least
two flow dimensions. When all restrictions have rank at most one,
first read all blocks containing a bridge. A remaining block with
no bridge has equal flow coordinates on all three edges. Thus
after reading the first set the residual graph has no nonzero
flow and all its edges are bridges. The number of supplied blocks
in both stages is at most
$$
               s+\lfloor(2k-3s)/2\rfloor=k-\lceil s/2\rceil .
$$
This proves (2). Use the first option for $s\le 2k/5$ and the
second thereafter to get (1).

[Checks of the Schreier turns, cuts, tree, and decoding](verify_three_crossings.py)
