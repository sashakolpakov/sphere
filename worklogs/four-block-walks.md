# Registering the two kinds of alternating walks in the four-block square

Use the [four-block comparison](four-block-commutator-cube.md)
with $R,H,K$ all involutions, allowing fixed points. Thus on $m$
names the three permutations generate transitively and
$$
              |HK|+|R|+|K|+|HR|=2m-2 .                              \tag{1}
$$
Take an unknown involution $V$ satisfying the two **numerical**
conditions
$$
                     (VH)^3=RH,\qquad (VK)^4=1.                     \tag{2}
$$
These imply the numerical square comparison
$$
                    (VK)^2 V (VK)^{-2}=H^{-1} V R V H.               \tag{3}
$$
Indeed each side then equals $V$. Require only the binary test
of (3), with one value on each $V$ pair and zero at fixed points.
The number of such $V$ for the fixed coefficients is at most $C^m$.
No lifted version of (2) is assumed.

The issue is that the first equality of (2) alone can group
three equal return cycles at a time. The proof recovers those
registrations using short walks from the second equality and
possibly long walks from the known coefficients.

## Two graphs on the same edges

Let $q=o(R,H)$ count joint orbits. For two involutions $D,E$
one has
$$
             |D|+|E|+|DE|=2(m-o(D,E)).
$$
Indeed their alternating components are paths, including isolated
points, or even cycles, including doubled edges. The product has
one cycle per path and two per even cycle. Applying this twice
to (1) gives
$$
                    o(H,K)=c(H)-q+1 .
$$

Make a connected graph $G$ with the $q$ orbits of $R,H$ as
vertices and the $|K|$ transpositions of $K$ as edges. Its slots
are the sites moved by $K$. The alternating cycles of $H,K$
project to closed walks in this graph. Their edge sets are
disjoint. Their number is
$$
        |H|+|K|-m+o(H,K)=|K|-q+1 ,
$$
so these walks give a basis of the binary cycle space.

Identify vertices now to form a connected graph $B$ on the
joint orbits of $R,H,V$, keeping all the same edges and slots.
Retain the preceding walks and add every alternating eight-cycle
of $V,K$, read as another closed walk on the $K$ edges. Each
edge belongs to at most one walk of each type.

**These walks span the binary cycle space of $B$.** To prove
this take values on the edges with zero sum on all these walks.
By the first basis they are differences of vertex values $f$ on
$G$, also viewed as a function of sites constant under $R,H$.
Give $V$ the labels $f(i)+f(Vi)$. Then $(VH)^3=RH$ holds with
labels, by telescoping and invariance of $f$ under $H,R$.

The second power in (2) also holds with these labels. In an
alternating path the product cycle visits both ends of each
$V$ pair. In an alternating cycle of size $2j$ the two product
cycles have length $j$ dividing four. When $j<4$ the fourth
power reads each cycle an even number of times. For $j=4$
the label sum along either product cycle is the sum on the
four $V$ pairs. This is the sum of $f$ on the eight sites,
hence also the sum of the four given edge values on the
$K$ pairs. This vanishes by construction.

Thus (3) holds with labels, so the binary test implies $f$
is invariant under $V$. The edge values are differences on
$B$. This proves the spanning assertion by taking orthogonal
complements.

## The local orders through a split vertex

At a vertex of $B$ join two incident slots whenever one of the
specified walks passes between them there. Each slot has at
most two such links, one from $H$ and one from $V$. The local
components are paths, including single slots, or cycles,
including doubled links. Split each vertex into these components.
Call the resulting graph $B'$. All the walks still close.
The cycle space of $B'$ is contained in that of $B$ and still
contains the spanning walks. The two dimensions are equal.

If there are no edges then $B$ is a single vertex. Otherwise
there are no isolated vertices before or after splitting. Make
a bipartite graph on the vertices of $B$ and the connected
components of $B'$, with one edge for each vertex of $B'$.
This graph is connected since $B$ is. Equality of cycle ranks
gives
$$
                       v(B')=v(B)+c_{\rm comp}(B')-1 ,
$$
so the bipartite graph is a tree.

Each split component with $e$ edges has an $O(e)$-bit description
including the cyclic orders coming from its local paths and
cycles. Here are the details, to retain the particular orders
needed for the registration. At each split vertex close a path
of links to a circle with one extra link. A single slot then has
two ends linked to each other. Thus each slot has two link ends.
Across every edge pair the corresponding link ends so as to
respect all walks already specified. This is possible because
an edge is used at most once by each of the two walk types.
Pair any remaining ends arbitrarily. Following the links and
these pairings gives boundary circuits, including all specified
walks as separate circuits.

In a connected split component with $v$ vertices put
$r=e-v+1$. At least $r$ of the specified walks are present by
the spanning property. There are at least $r+1$ boundary circuits.
Indeed if all are specified they sum to zero over the binary
field, since each edge is used twice in total, and at least
one circuit exists.

Conversely in any such connected system there are at most
$r+1$ circuits. Join the circles along a spanning tree using
the chosen pairings, splicing at the slots of each tree edge.
This gives one circle. Each remaining edge changes the circuit
count by at most one when its two slots are joined, connecting
the adjacent ends in their prescribed pairing. Hence equality
holds and all $r$ edges split in every processing order. The
two slots of each residual edge must use the unique pairing
that would split the initial circle. The slot pairs are
noncrossing, since otherwise processing two interlaced pairs
first would require a merge.

A rooted ordered spanning tree, the residual slot counts in its
corners and the noncrossing pairs in the joined circle therefore
suffice. One can orient each successive vertex circle to agree
with the splice to its parent, with a bit per vertex if required.
All these data use $O(e)$ bits and retain the cyclic orders
up to reversal. Marks for the extra links and the two types
of actual links also cost $O(e)$ bits.

## Reassembling the named action

At each vertex of $B$ supply the local $H,V$ action anonymously.
It is a single alternating path or cycle, since $R=(VH)^3H$.
Thus its size in bits is linear in its number of sites. Mark
the sites moved by $K$, the links supplied by $H$ on alternating
$H,K$ cycles, and those supplied by $V$ on alternating $V,K$
eight-cycles. Each list of links costs one bit per possible
pair as the local involutions are known. These marks give the
local split vertices in a deterministic order, with their
individual paths or cycles.

Root the bipartite tree above at any vertex of $B$. Send its
local action and the incident split components in order of
the local split vertices. In a split component distinguish the
parent vertex, then take the remaining vertices in an order
computed from its code. These in turn specify the order of
child vertices of $B$. In a nonroot local action distinguish
the split vertex used for attachment. This needs only one
mark there. In this way arbitrary permutations of the branches
at a high-degree vertex require no separate registration.

At each split vertex of degree $t$ align the two slot lists
by a cyclic offset and orientation, at most $2t$ choices.
Their product over all vertices is at most exponential. The
data now give $K$ by the actual edges of the split components,
with fixed points already marked by their absence. They also
give $R,H,V$. The edgeless case needs only one local action.
Naming the coefficient tuple costs at most $m$ because
$R,H,K$ are transitive. This proves the bound.

[Checks of the walk bases, splitting and reconstruction inputs](verify_four_block_walks.py)
