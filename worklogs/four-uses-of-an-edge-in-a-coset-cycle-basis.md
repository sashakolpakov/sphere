# Four uses of an edge in a coset cycle basis

Use the [free mother with three first returns](cutting-opposite-arrows-of-a-free-mother-return.md)
on $n$ cosets. Suppose $p,q$ have cycle lengths at most three.
In their incidence graph $D$, edges are cosets and nodes are
generator cycles. The commutator uses each edge exactly four
times over all its first returns. If the returns span the
abelianization of the point stabilizer modulo two, the binary
cycle space of $D$ therefore has a basis of simple cycles using
each edge at most four times. Indeed decompose each binary
return into edge-disjoint simple cycles, and extract a basis
from the union. Digons are allowed.

The following bound permits **any** such basis, including
cycles unrelated to the original return words. In particular
the [flag action](pure-triple-origamis-encode-sphere-triangulations.md)
of degree $36N$ lies in its scope. We only count graphs and
cyclic orders. No change to a subgroup or to its return test
is required.

## Statement

Let $D$ be any connected loopless multigraph of maximum degree
three with $n$ edges. Take a linearly independent list of simple
binary cycles, of size $\beta(D)-b$, using each edge at most
four times. Call the number of cycles through an edge its load.
Track the following choices only on edges of load four.

A state of such an edge is a partition of its four occurrences
into two pairs. There are three states. Use the following rules
at the ends of edges, padding a missing incident edge by load
zero. The triples of loads are unordered.

* At $(4,3,3)$ or $(4,4,4)$ prescribe at each four the pairing
  according to which other edge the cycle uses here. Both
  groups have size two. These are separate prescriptions.
* At $(4,4,2)$ transport the state from one four to the other.
  Three cycles use both, and the fourth occurrence on one side
  corresponds to the fourth on the other. This bijection induces
  a permutation on states. At $(4,4,0)$ use the actual shared
  occurrences for all four.
* At $(4,3,1)$ and $(4,2,2)$ leave the state free.

There are no other cases with a four. At a vertex with incident
loads $a,b',c$ the number of turns between the first two edges
is $(a+b'-c)/2$, since each cycle uses zero or two incident edges.
These numbers are nonnegative integers.

Make a graph on the edges of load four, joining two at each
transport. It consists of paths, isolated vertices and cycles.
On a path, including an isolated vertex, count one conflict
if both ends have prescriptions and the transport does not take
one to the other. On a cycle count one if the product of the
transports fixes no state. Let $k$ be the total.

**Bound.** The number of isomorphism classes of graphs admitting
such a list with $b+k\le d$ is at most
$$
                            \exp(O(n))\,d! .                       \tag{1}
$$
The same bound holds for simultaneous conjugacy classes of $p,q$
as above. Choices of the list can depend on the input.
In particular a 3-basis, meaning a basis in which each edge
has load at most three, gives an exponential bound. So do
4-bases with $O(n/\log(2n))$ conflicting paths and cycles,
even when linearly many edges have load four.

## Turning a basis into registrations

Use a site for each end of each edge of $D$, owned by the node
there. Register the two ends of each edge. Give each site one
port per cycle using the edge. The fixed links are the turns
at nodes. At the registration join corresponding occurrences.
The circuits are precisely the chosen cycles. The binary
pair-by-circuit matrix has rank $\beta(D)-b$.

Choose a state at every four. Split its site at each end of
the edge into two trivalent sites by the indicated pairing,
with a new link between the halves. Register corresponding
halves, including matching their new ports. This replaces one
row by two and adds a circuit on the two new links, with column
one in both rows and zero elsewhere. Adding the two coordinates
projects the old columns to the original matrix and kills the
new column, which spans the kernel of the projection. Thus each
split raises the rank by one.

Each original node is one owner, including if its fixed graph
has several components. Every owner has at most six sites and a
bounded number of local choices. Include its original edge ends
and split marks. The owner graph is connected since each original
edge survives once or twice. Thus the number of rows beyond
the rank is $|V(D)|-1+b$. The
[seed forest](the-seed-forest-on-disconnected-return-graphs.md)
absorbs $|V(D)|-1$ of these. As in the
[opposite-arrow proof](cutting-opposite-arrows-of-a-free-mother-return.md#splitting-the-remaining-four-ports),
using owners coarser than the fixed components is valid because
all fixed links and local bypasses stay inside their owner.
The registered pairs with the local split marks recover $D$.
For an incidence graph a choice of shores and rotations at the
nodes also recovers $p,q$ on its edges, at exponential cost.

## Local minor check

Choose states by propagation along each path or cycle. One
failed transport or prescription suffices in each conflict,
and all rules elsewhere hold. We check that at most one fixed
link deletion per failure suffices for the registration bound.

* With no four the fixed graph has at most three vertices.
  At a free end it has at most three trivalent vertices. Neither
  can have a $K_4$ minor, since a subcubic graph containing such
  a minor has four distinct trivalent branch vertices.
* At a transport suppress the bivalent site if present. There are
  four corresponding links between the two split pairs. With
  matching states they form two parallel pairs. Together with
  the two split links this is a square with two sides doubled.
  A mismatch gives $K_4$ and deleting one split link suffices.
* At $(4,3,3)$ the two threes have one link between them and
  two each towards the four. Grouping those two links together
  at each half gives the doubled square again. A mismatch gives
  $K_4$, repaired by deleting the split link.
* At $(4,4,4)$ the three original sites form a triangle with
  each side doubled. At each failure delete the corresponding
  split link. Suppressing the two resulting bivalent vertices
  passes the two strands straight through, possibly exchanging
  them. At every remaining split the two strands from each
  neighbour meet the same half. The result is a cyclic chain
  of single and doubled links, or disjoint circuits if all three
  splits failed. Neither has a $K_4$ minor.

At $(4,4,4)$ with all three states failing the original
split graph may even be $K_{3,3}$. Planarity
is unnecessary in (1) because each owner has a bounded local
description. In the seed forest proof planarity was used only
to bound that description. The fixed graph after the deletions
does exclude $K_4$ minors. Applying the bound with at most
$k$ deletions proves (1).

In particular, if a superexponential sequence of sphere counts
exists, some of its flag graphs must require
$(b+k)\log(2n)/n$ unbounded even after minimizing over **all**
these lists. Conversely a uniform $O(n/\log(2n))$ bound for
the minimum on the flag graphs would suffice for exponential
growth from above. The argument does not give this uniform
estimate.

[Local state and transport checks](verify_four_use_paths.py)
