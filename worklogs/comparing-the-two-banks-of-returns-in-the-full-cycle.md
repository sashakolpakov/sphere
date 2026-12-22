# Comparing the two banks of returns in the full cycle

Use the [block version of the two-list mother](crossing-components-of-the-full-positive-cycle.md).
Write $4m=2d$ for the number of slots. The graph $G$ has $b$
vertices (the $R$ cycles), $m$ edges (the four-sets of $E,M$)
and $u$ connected components. Write
$$
           S=RM,\qquad r=m-b+u .
$$
We assume only that the binary rows of the $S$ cycles span the
cycle space of $G$. This is necessary both for the based group
test and for the original positive group after joining the blocks.
Split the rows between the $P$ bank and the $H$ bank as in the
block comparison, with ranks $r_P,r_H$ respectively.

**Bound.** Put $\ell=r-\max(r_P,r_H)$. The number of systems
up to names, and also the number of numerical solutions in the
full-cycle comparison with these parameters, is at most
$$
                              C^d \ell! .                        \tag{1}
$$
One may replace $\ell$ by any upper bound on it. In particular
$\ell\le\lfloor r/2\rfloor$. The stronger version takes the better
bank **separately in each connected component** and uses the
product of the resulting factorials.

For an upper bound on $\ell$ take any bijection $F:P\to H$
taking each slot to a slot of the same edge. With transposition
length on the $P$ bank,
$$
        \ell\ \le\ | S_P (F^{-1} S_H F) | .                      \tag{2}
$$
Indeed $F^{-1} S_H^{-1}F$ gives exactly the other bank's binary
rows. Changing a permutation by a transposition splits one cycle
or joins two. The new row space gains at most one dimension
modulo the old one, since the split rows sum to the joined
row. The sum of both bank spaces has dimension $r$.
The choice of $F$ in (2) need never be transmitted.

## A criterion on the fixed permutations

Take any involution $J$ made from a subset of the $E$ chords
that is closed under $M$. Then $J$ commutes with $M$ and
$F=JM$ from $P$ to $H$ is allowed. The distance in (2) becomes
$$
          |(R J R J)|_P ,
$$
where the restriction to $P$ is taken before measuring length.
Indeed $(JM)S^{-1}(JM)=J R^{-1}J M$. Either fixed page of $E$
is an allowed choice of $J$, independent of the unknown solution.

In particular the entire count is **exponential** if every
chord of page one crosses exactly one chord of page zero. The
same holds with the pages exchanged. There is no bound on the
degrees on the other side. Every chord has an odd number of
crossings, since it joins two slots of the same bank on the
alternating cycle. So the crossing components are stars. Take
these components as blocks and $J$ equal to page one. In each
block the order has the form
$$
       a,\ z_1,\ldots,z_s,\ a',\ z'_s,\ldots,z'_1 .
$$
Here $a,a'$ form the central chord. Each other chord meets both
intervals, and the reverse order follows from noncrossing within
page one. Hence $J$ fixes $a,a'$ and reverses the rotation
$R$ by exchanging $z_i,z'_i$. Thus $RJRJ=1$.
More generally (1) is exponential if in some allowed partition
the total defect in (2) is $O(d/\log(2d))$.

## The cost of a single bank

We prove (1) in one connected component, so $u=1$ in this
calculation. Use $P$ as the bank to be counted, interchanging
the names of the banks if needed. Form a matching $T$ of the
slots by matching each $H$ slot $i$ with $Ri$ on $P$. We will
first encode only $E,T,M$.

Make a graph $G'$ by splitting each vertex into the alternating
cycles of $E,T$ it contains. Each such cycle orders the $E$
chords on it as a cyclic list of incidences. The two slots of
each incidence are marked as its ends, with $T$ pairing
neighbouring ends in the list. Two incidences paired by $M$ give
an edge, with a bit specifying which ends are matched. Call
the new number of vertices $v$ and the component count $z$.
The alternating circuits of $T,M$ correspond to the $S_P$
cycles, since a step by $M$ from $P$ followed by $T$ is
exactly $S_P$. Write $f$ for their number.

On these $f$ circuits take one dual edge per edge of $G'$,
joining the circuits of its two $M$ pairs. The binary rows of
this incidence matrix are precisely the rows of $S_P$, including
zero contributions from loops. The dual graph also has $z$
components, since adding $E$ to the $T,M$ circuits connects
precisely across these dual edges. Thus $r_P=f-z$. Write
$$
             \delta=m-v+2z-f,\qquad t=v-b-z+1 .
$$
The key identity is
$$
                          \delta+t=r-r_P .                       \tag{3}
$$

### Recording each component of the split graph

For a connected component with $m_i,v_i,f_i$ edges, vertices
and circuits, respectively, take a spanning tree. After its
edges are excluded the dual still has a spanning tree. In fact
a nonempty dual cut supported on the first tree would be the
binary sum of some closed walks of $G'$, hence even at every
vertex, impossible on a tree. Take such a disjoint dual tree.
This leaves
$$
                  \delta_i=m_i-v_i+2-f_i\ge0
$$
edges outside the two trees.

For clarity the coding can be performed solely on paired slots.
Give the vertex lists with the edges of the first tree by an
ordered rooted tree, with the counts of further incidences in
its corners in unary. For a single vertex use one corner. The
choices of list directions, bank marks, tree alignments, and
which remaining incidences belong to the dual tree all cost
linear bits. This specifies $E,T$ and the matching $M$ for the
tree edges. Pair the $2\delta_i$ exceptional incidences explicitly,
with alignments, at cost at most $4^{\delta_i}\delta_i!$.

The remaining matching is noncrossing in one known cycle of
open ends. To see this, start from the complete $T,M$ circuits.
Erase the $M$ pairs of one dual tree edge, reconnecting the two
ends within each freed incidence by $E$. This joins two circuits.
Repeating on the dual tree gives a single circuit. Its order is
known to the decoder because every remaining free incidence
is joined within itself. Reversing the operations always splits,
and one may restore the edges in any order by using the reverse
deletion order. Two interlacing pairs of free incidences could
not both split when taken first. Thus parentheses on these
incidences and one alignment bit per edge suffice.

The cost for all split components in a given order, including a
root for each, is at most $C_1^m\prod_i\delta_i!\le C_1^m\delta!$.
This argument permits both alignments across every edge.

### Relinking the vertex lists

Make a bipartite graph on the $z$ split components and the $b$
original blocks. Its $v$ edges are the split vertices, each
attached to its original block. It is connected by connectedness
of $G$, so $t$ is its number of edges outside a spanning tree.
At a split component order the split vertices by a deterministic
traversal from its root. At an original block supply the cyclic
list of slots $R$, with bank flags, page flags and the two
noncrossing $E$ matchings by parentheses. This uses linear
total bits, and gives all the local $T$ pairs. It also gives
an order on the local $E,T$ cycles by first appearance.

Record the bipartite graph with these orders up to names by a
rooted ordered spanning tree and counts in its corners, and
pair the remaining incidences at cost at most $2^t t!$. Attach
all component and block descriptions in tree order. Marking
the first incidence in each cyclic list costs only linear bits.
The graph now identifies each split vertex with a particular
local $E,T$ cycle. An isomorphism of alternating cycles requires
only one slot image, so all these identifications together also
cost linear bits. This recovers $R,E,M$ completely up to names.
The two factorials cost at most $(r-r_P)!$ by (3).

Use this proof independently on connected components, then the
[incidence tree and numerical reconstruction](crossing-components-of-the-full-positive-cycle.md#the-count-from-two-families-of-components).
The bank choices, sizes, roots and shifts together have linear
bit cost as there. This proves (1). In particular a putative
superexponential family needs many independent rows contributed
by **each** bank beyond the other, even after taking the better
choice separately on components. Rank of the combined system
alone does not estimate these two contributions.

[Checks of reversal, ranks, splitting and the two trees](verify_positive_cycle_reflection.py)
