# A walk code for bounded-degree cycle spaces and its packet version

The [subcubic walk lemma](a-short-walk-and-the-binary-cycle-space-of-the-coset-graph.md)
extends to any fixed maximum degree. We include loops and parallel
edges. This lets us use the cycle space on the original $2N$ edges of
the packet graph in the flag mother.

## Reconstruction theorem

Fix the binary cycle space $Z$ on $m>0$ named edges and a linear order
of these names. Up to vertex renaming there are at most
$$
                         2^{O(m+\Delta L)}                     \tag{1}
$$
connected multigraphs with that space, maximum degree at most $\Delta$,
and a closed walk of length at most $L$ crossing the edges in the
specified order as a subsequence. Only the existence of the walk is
assumed. A loop counts twice in the degree.

We prove the decomposition facts needed for the code below. The
generalized polygon step is the one underlying Whitney's
[2-isomorphism theorem](https://doi.org/10.2307/2371127).
See also [Oxley, *Matroid Theory*, §5.3, especially Lemmas 5.3.2–5.3.5](https://www.math.ens.psl.eu/~benoist/refs/Oxley.pdf#page=159).

### Decomposing a block

The edge sets of the blocks are known from $Z$. A bridge or loop
is a singleton block. Otherwise two edges belong to the same block
precisely when a simple circuit contains both. Indeed circuits cannot
cross a cut vertex, and in a two-connected block one can subdivide
the two edges and find a circuit through the new vertices by two
internally disjoint paths. The circuits are the minimal nonempty
supports in $Z$. The rank on an edge set is its size less the dimension
of cycles supported in it, equivalently the number of incident vertices
less the number of components on those vertices.

Handle a block on two or more edges. We give a tree of smaller graphs
with real and auxiliary edges. For each tree edge there is a shared
auxiliary edge, one copy in each incident graph. Gluing identifies their
endpoints in one of two ways and deletes the two copies. In such a
tree each constituent embeds on its vertex set and the constituent
copies of a single final vertex form a subtree. Both statements follow
by gluing one leaf at a time, since the two ends of an auxiliary edge
are distinct.

The following construction fixes the tree and the edge names of every
constituent **from the cycle space**. Only polygon orders, gluing flips,
and constant-sized decisions remain. For choosing a split one can
always take an agreed graph realizing the current cycle data. For
example take the first realization in a finite enumeration. We show
that each chosen split works in every realization.

* A block with two edges is just a digon, treated separately. On
  three edges we have a triangle or a parallel bundle. A simple
  three-connected block with at least four vertices has unique
  realization. Indeed its vertex stars are minimal cuts whose
  deletion leaves the remaining edges in one block. These cuts
  are recognized from the space by orthogonality and the circuit
  test. In any realization such a cut must be a vertex star,
  since otherwise both connected shores have edges. There are
  as many distinct recognized stars as vertices, the latter
  number fixed by rank, so they determine all incidences.
* Otherwise, for a block with at least four edges choose a split
  into two connected parts with exactly two common vertices $u,v$,
  both parts having at least two edges and containing a $u,v$
  path. For parallel edges use two of them as one part. The
  remainder is connected and contains such a path since either
  another parallel edge remains or the block connects $u$ to $v$
  through other vertices. In the simple case use a separating
  vertex pair and distribute the components of its complement
  into two nonempty groups, putting a possible $uv$ edge on
  either side. Every component meets both contacts through its
  incident edges by two-connectivity.
* Within either part the blocks form a chain from $u$ to $v$.
  Otherwise a branch off the chain would give a cut vertex of
  the original block. Thus we have $k\ge2$ pieces $H_i$, each a
  block or a single edge, arranged on a polygon with contact
  vertices between consecutive pieces. If $k=2$, neither piece
  is a single edge.

To see this same partition in any realization, note that each piece
is still connected, and the complement of each is connected as well.
Indeed a circuit using edges of two pieces traverses all pieces, a
property preserved by the given circuit supports. We justify connectivity
before using contiguity of pieces in such a circuit. Each nonsingleton
piece stays connected since its own circuit supports still tie all
its edges into one block.

For a fixed piece $H_i$, every other piece is connected and therefore
each component left after deleting exactly $E(H_i)$ consists of
whole other pieces, ignoring isolated vertices. Each component
meets $H_i$ in at least two vertices by two-connectivity of the full
block. If there were two or more components, a path with two distinct
ends in $H_i$, internal vertices outside $H_i$, and edges in only
one component would give a circuit with a path in $H_i$. This misses
a piece, a contradiction. Now
$$
        r(H_i)+r(E\setminus E(H_i))-r(E)=1
$$
because it holds in the chosen realization. Connectivity implies
that this piece has exactly two contact vertices. A circuit through
two pieces consequently traverses each of them, and each other piece,
between its two contacts. This orders the pieces around a polygon.

For $k\ge3$ make a polygon constituent. A single-edge piece
contributes its existing edge there, and each larger piece supplies
an auxiliary edge.
Recurse on each larger piece with one auxiliary edge added between
its contacts. For $k=2$ recurse on both augmented pieces and glue
their auxiliary edges directly. The cycle data of each augmented
piece are fixed. Use its own circuits and, for circuits of the
current graph meeting both sides, their restrictions to the piece
completed by the auxiliary edge. These include every contact-to-contact
simple path because the complement is connected.

Here a single edge of the current graph may itself be an auxiliary
edge inherited from an earlier step. The sizes decrease in every
recursive call. For an original block
on $m_0\ge3$ edges, each final constituent has size at least three,
and the sum over constituents of size minus two is $m_0-2$.
Thus all sizes together are linear. A triangle counts as a polygon.
No two polygon constituents are adjacent. On each edge of the
decomposition tree, the side coming from a recursively augmented
piece is a block after deleting its added edge. If its constituent
containing the added edge were a polygon, deleting that edge would
leave a chain of at least two nonempty pieces, with a cut vertex.
Every nonpolygon constituent has minimum degree at least three.

### Recording all polygon orders

At a fixed polygon of size $k$, its $k$ positions correspond to
known nonempty sets of original block edges. These are single real
edges and the branches at auxiliary edges. Choose a representative
original edge from each set by a deterministic rule.

Project the closed walk onto the block, dropping external excursions,
which return to the same cut vertex. The result is a walk of length
$L_0$ in the block and the sum of these lengths is at most $L$.
At this polygon replace each step by the position of its edge set.
Consecutive positions stay equal or are adjacent in the polygon.
Let $L_S$ count the changes including the return to the start. The
representatives occur in a known subsequence order. Record signed
displacements in polygon positions between successive such occurrences,
using one orientation and the first occurrence as origin. Their
absolute sum is at most $L_S$. This gives the whole cyclic order
in $O(k+L_S)$ bits by unary coding.

For a transition between consecutive block steps through a vertex
$x$, every polygon that charges it is on the path between the
constituents containing the two actual edges. All constituents on
that path contain $x$. On the subtree of copies $x_H$ of $x$,
$$
       \sum_H(\deg_H x_H-2)=\deg_{\text{block}}x-2 .
$$
This is just the subtraction of two incident auxiliary ends per glue.
Every nonpolygon contributes at least one, and there are no adjacent
polygons. So the path charges at most $\deg_{\text{block}}x-1$
polygons. In particular $\sum_S L_S\le\Delta L_0$. With a bit
per gluing, this bounds the cost of the individual blocks as in (1).
It also covers blocks with arbitrary many attached subgraphs at
different cut vertices.

### Reattaching the blocks

Root the tree of blocks and cut vertices at the block of the first
marked step, starting the walk there. Attach each child block to
its parent at their shared vertex. All blocks at a given cut vertex
other than the one nearest the root are children of that one.
Insert down/up steps for block changes. Each change of original
edges takes at most two such steps, since both edges use the same
vertex. A descent begins an excursion ending at its matching ascent.

Record the types of steps, the subsequence marks on real steps, a
local incident-edge ordinal for each real step, and a child ordinal
among the children attached at the current vertex for each descent.
All ordinals are bounded by $\Delta$. Prescribe internal orders of
the reconstructed blocks, and specify a starting or entry vertex
for each block. The latter choices together cost $O(m)$ bits.

Decode the root walk with excursions skipped. This identifies all
the parent vertices of the child excursions. Group the excursions
there by child ordinal. For each group, skip its own nested excursions.
At least one real step remaining is marked, since every block edge
was marked and all visits to the child are in the group. The prescribed
name at that mark identifies the child block. Its entry vertex is
therefore known and can be identified with the current parent vertex.
Replaying these intervals recovers its children inductively. This
costs $O(m+L\log(2+\Delta))$ bits and proves (1).


## A projection onto the packet graph

Take the [original flag action](counting-the-slots-of-independent-flag-packet-relations.md#permutations-at-the-original-index)
of $\Gamma=A_4*_{C_3}S_3$ on $12N$ flags. Use
$$
              A=a,\quad B=u,\quad C=v,\qquad
              P=AC,\quad Q=BC,\quad F=P Q^{-1}=AB.
$$
Here $C$ and $P$ are perfect matchings, $A,F$ have only triples,
$B$ is a perfect matching and $CAC=A^{-1}$. We assume full
binary rank of the signed row-by-letter matrix. The original
comparison supplies $P,Q$ and the $C$ arrows of a tree of letters
joining their orbits, at exponential total cost.

The known cubic multigraph $G$ has the $4N$ cycles of $F$ as vertices
and the $6N$ pairs of $P$ as edges. Its components are the joint
orbits of $P,Q$. The unknown packet graph $D$ has $N$ vertices
given by the orbits of $A,B$. Each row, a pair of $A$ triples
exchanged by $C$, supplies one edge of $D$, with one end per
triple at the corresponding packet. The graph is connected of
degree four with $2N$ edges. A flag belongs to a packet and a
row. Multiple edges and loops are allowed in both graphs.

There is an edge map $\pi:E(G)\to E(D)$ taking each $P$ pair
to its row. Each row contains three such pairs. Every $G$ vertex
lies in one packet, and incidence is respected because $P=AC$
crosses the same row as $C$. This defines the projection
$\pi_\#$ of binary edge vectors by summing the coordinates
in each fibre. With $Z$ denoting binary cycle space,
$$
                    \boxed{\quad \pi_\# Z(G)=Z(D).\quad}         \tag{2}
$$
In fact, for a cycle $O$ of $Q$ take the vector of its $P$-edge
visits, counting repeated visits modulo two. This belongs to $Z(G)$
by $Q=F^{-1}P$. The cycles $O,CO$ are distinct and form the two
poles of one alternating $B,C$ circuit. In each row, $C$ exchanges
the two $A$ triples. Thus the number of flags of $O$ in the row is
the number of visits of its letter on either triple. The projected
vectors are exactly the binary letter columns. By rank these span
the whole cycle space of $D$, of dimension $N+1$. The other
inclusion in (2) follows by incidence.

Use a fixed closed walk in the known chart traversing all $P$ edges
in length $O(N)$. If the chart is disconnected, augment it first by
an edge between the $F$ vertices of $i$ and $C i$ for one known
$C$ pair on each tree letter. These edges join the components and
also project to packet edges. One may traverse all edges twice.
Order the $P$ edges by first use, ignoring the extra steps for this
ordering. Name the $2N$ rows in order of first occurrence in this
list. The whole walk projects to a closed walk on $D$ whose crossings
include these names in their numerical order.

**Multiplicity at the original size.** At fixed supplied data at most
$2^{O(N)}$ passing $C$ give the same subspace in (2) with these
row names. Indeed (1) with $\Delta=4$ bounds the choices of $D$.
For each $D$ put one regular packet on each vertex, permute its
four triples onto the four incident ends, and choose a reversed
matching of the two triples along each edge. Each choice costs
only constantly many bits per packet or edge. This gives the whole
flag action up to naming. To put it on the supplied chart with
the tree arrows, choose one flag image. It propagates on $P,Q$
and on the specified tree links, which form a connected graph.
For this last step the choices of the links in the reconstructed
action cost at most another exponential factor by marking the
subset of $C$ pairs. The original permutations can also be read
directly from $P,Q,C$.

Consequently an exponential bound on just the different binary
spaces in (2) suffices for an exponential upper at the original
size. One can also name $D$ edges by first occurrences on its
own doubled-edge tour for the unmarked count. The projected order
above has the advantage that it starts from the fixed $P,Q$ data.
In either case all eligible names obtained by walks of length
$O(N)$ on a fixed $D$ cost at most $2^{O(N)}$ choices by the
degree bound.
