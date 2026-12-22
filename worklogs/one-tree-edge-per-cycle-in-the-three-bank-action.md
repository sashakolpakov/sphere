# One tree edge per cycle in the three-bank action

Use the [three-bank reduction](three-banks-of-the-twisted-square-from-one-positive-conjugator.md).
Fix $P,Q$ on $n$ names, with products acting rightmost first. Put
$v=c(P)+c(Q)$ and take $E$ with $c(E)=v-1$. Require

1. $P,E Q E^{-1}$ are plane in the difference convention,
2. the positive $P,Q$ cycle sums in one variable per $E$ cycle
   have trivial kernel in a field.

These hold at a pass. The first condition includes connectedness,
which also follows below. Unless stated otherwise it suffices to
use the binary field. No assumption about the lengths of the cycles
is needed.

**The number of orders within a given partition into $E$ cycles
is at most $4^n 4^{n-v+1}$.** This bound is simultaneous across
all blocks, even if all grow with $n$. Thus in the three-bank
test one can equivalently count just the partitions with at least
one successful ordering. In particular the superexponential
lower-bound question amounts to finding superexponentially many
different partitions along a sequence of fixed pairs $P,Q$.

There are three checks on the unordered partition and an explicit
search of at most $16^n$ candidates per partition.

* It must have $v-1$ blocks.
* Its incidence graph with the cycles of $Q^{-1}P$, one edge per
  site, must be a tree. This is precisely fullness of $P E Q^{-1}$,
  since its cycle count is that of $Q^{-1}P E$ and the two
  lengths sum to $n-1$ at connected plane $P,Q$.
* The positive words of $P,Q$ on the blocks must give the
  trivial group. Their order comes solely from $P,Q$.

For the remaining permutation test generate the candidates below
and check the partition and the first condition. This gives an
inverse without having to test the group for different orders.
It also bounds the number of $E$ at fixed $P,Q$ with at most $s$
nonsingleton cycles by $16^n s!$, even when the partition varies.

## Selecting the tree and recovering the orders

Make two graphs on the same set of $v$ vertices, the cycles of $P$
and the cycles of $Q$. Use an outgoing slot $i$ at its $Q$ vertex
and an incoming slot $i$ at its $P$ vertex. The first graph joins
$i$ to $i$. The second joins $i$ to $E i$. Rotate the incident
slots by $Q^{-1}$ and $P$ respectively. The second graph is
precisely the ordered pair of condition 1 in incoming names.

Give every slot the colour of its partition block. In either graph
the sum of the signed incidence columns of edges of one colour has
entries the multiplicities of the colour at the $P$ vertices and
their negatives at the $Q$ vertices. Thus **the matrix of these
sums is identical in the two graphs**. It has rank $v-1$ by
condition 2. Delete one vertex row and expand the resulting
determinant multilinearly. There is a nonsingular term using one
edge of each colour, hence a spanning tree. This works on each
graph separately, with possibly different choices. In particular
both graphs are connected.

Mark the $v-1$ outgoing and $v-1$ incoming slots of the tree of
the second graph in the fixed names. The two subsets cost at most
$4^n$ choices. The colour at a marked outgoing slot determines the
unique marked incoming slot of that colour. Thus the tree is
already paired. Successively joining its vertex lists by tree
transpositions gives one cyclic list. Every remaining transposition
must split a cycle, by the plane equality. The remaining matching
is therefore noncrossing and costs at most $4^{n-v+1}$ choices.
The complete matching is $E$.

If the partition is unspecified but at most $s$ blocks are
nonsingletons, all other colours contribute the identity on
their tree edge. Mark these separately, or observe that they
are exactly the names marked on **both** sides. Indeed if both
ends at name $i$ are marked, there is only one tree edge of
that colour, so it must be $i\mapsto i$. This leaves at most
$s!$ pairings, as asserted.

## A different recovery using the short vertices

Assume here that the rank condition holds modulo two and three.
This is automatic for the trivial group. Put $h$ equal to the
number of cycles of length at least four in $P,Q$ together,
and let $b$ and $e$ be the numbers of cycles of length three
and at most two, respectively. Put
$$
        k_*=h+\min\left(b,\left\lfloor(b+e)/2\right\rfloor\right).
$$
There are at most $C^n k_*!$ possibilities even without knowing the partition. More generally
one may initially give any $k\ge1$ vertex images for which the
following removal procedure finishes, at cost $C^n k!$.

Store the second graph as an anonymous bipartite rotation and
edge pairing. This costs $O(n)$ bits by the spanning tree and
noncrossing record, using rooted ordered trees to give the
vertex lists with their free slots. The missing data are the
registration of its vertices with the first graph, including
one cyclic shift at each vertex. A single slot correspondence
at a vertex fixes this entire local registration.

Look at the two graphs on disjoint names. Keep the two perfect
matchings of outgoing with incoming slots, and add the edges
of the registration at the known vertices. Before hiding any
registrations the alternating circuits of local registrations and
graph edges correspond to the cycles of $E$. Each visit of a
circuit to a vertex counts one slot correspondence there.
After hiding some registrations, all remaining open paths have
ends at the slots of the unknown vertices. Whenever a circuit
has exactly one unknown visit, the corresponding open path
identifies two slots that must register. This recovers that
vertex and all its visits. Continue to closure.

One can specify the entire sequence in linear space. Maintain
the pairing of the free ends by open paths. Initially put every
pair in a queue. Query whether it is a true slot correspondence,
skipping stale pairs. At a yes, add the full local registration,
splicing each of its edges into the paths. A splice either closes
a circuit or creates one new path, whose ends are enqueued.
The total number of questions is at most $4n$. Eligible vertices
remain eligible until registered, since a circuit with one unknown
visit keeps it until that vertex is read. For the initially
specified vertices mark the two subsets, give their pairing, and
supply one origin choice per vertex at exponential total cost.

To see when this finishes, the rows of the incidence matrix on
**any proper subset** of the vertices are independent over each
of the two fields. Indeed the only dependency is the signed sum
of all rows. Thus if $l>0$ vertices remain unknown, at least $l$
circuits meet them. If each unknown vertex has degree at most
two and no circuit has just one unknown visit, every meeting
circuit has exactly two such visits. This contradicts independence
over the binary field by summing the unknown rows.

For the first bound select all vertices of degree at least three.
If necessary select one vertex just to start, costing a polynomial.

For the second bound start with all vertices of degree at least
four, again giving one initial image if necessary. Suppose the
procedure stalls with $l>0$ unknown vertices. Some circuit has
exactly two unknown visits **at distinct vertices**. Indeed if
there is no such circuit, every two-visit column restricted to
these rows is zero modulo two. Hence at least $l$ circuits have
three or more unknown visits. There are at most $3l$ visits in
total, so all these counts are exactly three and there are no
other visits. But then summing the unknown rows gives zero
modulo three, again impossible.

Select one of the two distinct vertices. Its registration leaves
a single unknown visit in that circuit and gives the other
registration for free. Run to closure and repeat. Every selection
after the initial ones accounts for at least two vertices.
One can give all the selected images together in advance, since
the same forced steps still work. The extra initial image costs
at most one additional factorial factor $k_*+1$, absorbed into
the exponential. This proves the stated bound.

[Checks of tree recovery, open paths and rank](verify_three_bank_tree.py).
