# Collapsible spines and the cost of registering their ports

Suppose a bounded-degree graph is to be exhibited as a marked subcomplex
of a triangulated $S^3$. A collapsible two-complex in a four-ball offers
a way to certify the sphere topology. The combinatorics of its collapse and
the geometry of its boundary impose two different costs.

## A port encoding for bounded-valence collapsible two-complexes

For fixed $D$, the number of unlabelled collapsible simplicial complexes of
dimension at most two with at most $s$ nonempty simplices and one-skeleton
of maximum degree $D$ is at most $\exp(O_D(s))$. More generally the bit
bound is $O(s\log(2+D))$ with an absolute implied constant. A fixed finite
palette on their simplices only contributes $O(s)$ extra bits.

The repository previously proved this bound for general regular polygonal
complexes by encoding boundary walks. The triangular port rule below is a
special case. The separate compatible three-dimensional thickening theorem
replaces the degree cost by recording the order of the sheets around every
edge. [Polygonal carrier encoding](bounded-degree-collapsible-expander-carriers.md).
[Compatible three-dimensional charts](relative-collapse-entropy-for-three-dimensional-spines.md).

Choose an elementary collapse to a vertex. Reverse it into expansions.
Every vertex except the initial vertex is born with one edge to an older
vertex. All those edges form a spanning tree $T$. The other expansions
each add an edge $ij$ and its triangle $ikj$ to the already present edges
$ik$ and $kj$. Assign the incidences of the full one-skeleton at each vertex
distinct integers in $[D]$, called its ports.

Encode a rooted plane copy of $T$ with both endpoint ports on every
edge. At each vertex $k$ store a list of four-port records. For a triangle
introduced opposite $k$, record the two ports of $ki,kj$ at $k$ and the
two ports to be occupied by $ij$ at $i,j$, respectively. Give list lengths
in unary. The tree code, tree-edge pairs and triangle records fit the
claimed bound.

Decode starting with the entire rooted tree, including the port labels
at both ends of its edges. When both input ports of an unprocessed record
are occupied, their neighbours identify $i$ and $j$. Install the specified
edge and triangle. For a valid input code, induction on the number of
records already processed shows every installed incidence agrees with the
original full complex. No two records can produce the same edge because
the collapse paired each nontree edge with a unique triangle. Thus any
order of ready records is valid. If a record remains, the first remaining
one in the original expansion chronology is ready. This proves recovery
without storing a collapse chronology. This argument uses an abstract
simplicial complex, in which each edge has two distinct endpoints and
there is at most one edge on each vertex pair.

In particular, if a factorial family of graphs can be recovered from finite
marks on such complexes, one must spend $\Omega(n\log n)$ simplices at fixed
maximum degree. High-valence vertices allow the port records themselves to
store more data.

## An explicit small high-valence spine

Let $G$ be a simple bipartite graph of fixed maximum degree $\Delta$ with
$n$ vertices on either side. Give each side a rooted tree with its $n$
vertices as leaves, at most $b$ children per node, $O(n)$ total vertices,
and height at most $\lceil\log_b n\rceil$ for $2\le b\le n$. One can
take the first $n$ leaves of a full tree and suppress unary nodes. Join
the roots by an edge, producing a tree $T$. For every edge $e=uv$ of $G$
form the polygon whose sides are $e$ and the $T$-path from $u$ to $v$.
Cone this cycle to its own new vertex. The resulting simplicial two-complex
$K$ contains the marked graph $G$ and has
$$
 O_\Delta\!\big(n(1+\lceil\log_b n\rceil)\big)
$$
simplices. For each cone, remove its triangle on the free side $e$,
then peel the remaining fan from one side along successive free spokes.
Delete the final spoke with the private cone vertex. The cones may be
processed in any order. The remaining tree collapses.

At an internal tree vertex, each incident polygon passes between one child
direction and the parent direction. At a root, the connecting edge is its
parent direction. The link consists of these directions and a distinct
bivalent vertex for each passing polygon, subdividing the corresponding
parallel edge of a multistar. At a graph leaf the link has an analogous
bounded number of branches; at each private cone vertex it is a cycle.
These link graphs admit planar embeddings with linear total combinatorial
size when considered separately. For example, at $b=n$ the whole
abstract complex is linear in $n$. The link of the central tree edge
has one point for every edge of $G$. The two end links put precisely the
same labelled points into two usually different groups, by their incident
vertex on the corresponding side of $G$.

## A relative handle construction

The following specifies sufficient geometric data for transferring this
last example to actual sphere triangulations. Make the vertices, tree
edges and graph edges into the $0$- and $1$-handles of an orientable
four-dimensional handlebody. At each $0$-handle choose disjoint $3$-ball
feet for its $1$-handles in its boundary $S^3$. On the complement of the
feet choose pairwise disjoint arcs, one for each polygon corner, between
the appropriate foot spheres. In the side $S^2\times I$ of each $1$-handle
join the two slots belonging to each passing polygon with disjoint tracks.
The slot correspondence is specified by the individual polygon, even when
many polygons follow that same tree edge. The result is a disjoint framed
attaching link in the boundary of the $0$/$1$-handlebody. Such choices
exist topologically because arcs in these three-dimensional pieces can be
put in general position. In each graph-edge handle reserve a further
parallel arc, and near each graph leaf join those extra arcs at one vertex.
These form a parallel marked copy of $G$ disjoint from the attaching link.

Attach a $2$-handle to each polygon component with any chosen framing.
For each $e\in E(G)$, its component meets the belt sphere of the graph-edge
$1$-handle once transversely, and every other component misses that sphere.
Cancel these pairs. The other attaching circles bypass all the attaching
feet of the cancelled graph-edge handles, so the disjoint cancellations
leave just the tree of $0$/$1$-handles. Its regular neighbourhood is a
PL four-ball. The outgoing boundary is $S^3$, and the marked graph,
disjoint from every attaching neighbourhood, survives in it.

One precise complexity convention is to give the triangulations of the
three-dimensional pieces with agreeing marked foot spheres. Include
embedded solid-torus tubes of the attaching link in product form around
the polygon components. Use a bounded-size meridian polygon and a
specified product longitude around each tube, shared by all its product
charts. Charge the size $F$ of all pieces, tubes and marked paths.
With these hypotheses the outgoing boundary costs $O(F)$ tetrahedra.
Delete the interiors of the tubes and use the indicated longitude as the
meridian of the replacement solid torus. For a tube of length $q$ its
boundary is a product of cycles of lengths $O(1)$ and $q$. The new solid
torus is the product of the short cycle with a disk fanned on the
$q$-cycle. A compatible subdivision of each triangular prism takes a
bounded number of tetrahedra. Barycentric subdivision resolves any
different choices of square diagonals at constant factor by first using
the product squares as a common cellulation. Charge $O(q)$ to the tube.
A bounded subdivision also suffices to separate parallel representatives
from the surgery neighbourhood provided in the input. An arbitrary torus
triangulation with an unspecified filling slope has no such stipulated price.

This gives a concrete sufficient condition. A family of bipartite graphs
with logarithmic count $H$ and compatible marked handle pieces of total
size $o(H)$ would give superexponentially many sphere triangulations.
Already at tree height one every polygon length is four. The geometric
condition at its central edge asks for one compatible labelled slot system
on $S^2\times I$, with the two end groupings and the disjoint vertex
chambers on both sides. Unrestricted planar drawings of the individual
multistars specify neither that system nor its triangulation cost.

The graph crossing budgets available for this purpose are quantified in
[crossing-budget-entropy-of-bounded-degree-graphs.md](crossing-budget-entropy-of-bounded-degree-graphs.md).
A complementary disk criterion that acts directly in a three-dimensional
Heegaard splitting is in
[compatible-complementary-disks-for-a-private-cubic-spine.md](compatible-complementary-disks-for-a-private-cubic-spine.md).
