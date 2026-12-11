# Graphs that a crossing budget can distinguish

Let $A_\Delta(n,C)$ count unlabelled connected simple graphs on exactly
$n$ vertices, with maximum degree at most a fixed $\Delta\ge3$, admitting
a plane drawing with at most $C$ crossings. Uniformly for $C\ge0$ and
all sufficiently large $n$,
$$
 \log A_\Delta(n,C)=
 \Theta_\Delta\!\left(n\log(2+\min\{C/n,n\})\right).
$$
The same estimate holds when $C$ counts distinct pairs of crossing edges.

This identifies a threshold for using such graphs as marked subcomplexes in
triangulations of the 3-sphere. For example, at $C=n\log n$ the graph
stock contains precisely $\exp(\Theta(n\log\log n))$ types on the
logarithmic scale. A uniform construction with $o(n\log\log n)$
tetrahedra on this whole stock would prove a superexponential sphere lower
bound. The same holds for a subfamily of that logarithmic size. A bound of
$O(n\log\log n)$ alone leaves the desired strict gain unresolved.

## Proof of the upper bound

A graph on $v$ vertices of maximum degree $\Delta$ drawn with $c$
crossing edge pairs has a vertex bipartition into parts of sizes between
$v/3$ and $2v/3$, with $O_\Delta(\sqrt{v+c})$ edges across it. For
ordinary crossings one can use Pach–Shahrokhi–Szegedy. Gordon gave the
particularly sharp encoding $(n/2)\log_2(1+\mathrm{cr}(G)/n)+O(n)$ for
cubic graphs equipped with a fixed Hamiltonian cycle. The following
decomposition permits arbitrary bounded-degree graphs and uses the same
original drawing at every node.
[Ordinary crossing separator](https://doi.org/10.1007/BF02086610).
[Pair-crossing separator](https://doi.org/10.1007/s00454-024-00708-z).
[Gordon, Lemma 11](https://arxiv.org/pdf/1206.0514).

Fix a drawing with budget $C$. Let
$t=\min\{n,\max\{2,\lceil 1+C/n\rceil\}\}$. Recurse on induced
subgraphs, splitting by the preceding bisection until each part has at most
$t$ vertices. At a node $H$, let $v_H$ be its size and $c_H$ the
number of crossings (or crossed pairs) between its own edges in the original
drawing. On each antichain of nodes the vertex sets are disjoint, so
$\sum v_H\le n$ and $\sum c_H\le C$.

Order the two children at each split. Encode the tree shape and the sizes of
its leaves in $O(n)$ bits. In each leaf choose any ordering of its vertices
and encode the at most $\Delta$ neighbours of each by their local indices.
The leaf cost is $O_\Delta(n\log(2t))$. Concatenation gives a vertex order
at every parent. Record its across edges by their two endpoint indices, with
a count or terminator. This costs $O_\Delta(\sqrt{v_H+c_H}\log(2v_H))$
bits. The decoder needs none of the original vertex labels.

In the bucket $k\le v_H<2k$, a root-to-leaf path visits at most two
nodes, since $(2/3)^2<1/2$. The bucket is a union of two antichains.
It contains at most $2n/k$ nodes and its $v_H+c_H$ sum is at most
$2(n+C)$. Cauchy–Schwarz bounds the total across-edge cost here by
$$
 O_\Delta\!\left(\sqrt{n(n+C)/k}\,\log(2k)\right).
$$
For $t<n$, sum the bound at $k=2^jt$, $j\ge0$. The sum is
$O_\Delta(n\log(2t))$ since $t\ge1+C/n$ and
$\sum_{j\ge0}(1+j)2^{-j/2}<\infty$. With $t=n$, leaf encoding
alone suffices. The same decoder allows disconnected induced subgraphs.

## Proof of sharpness at every budget

For a linear baseline take a chain of four-vertex blocks, each independently
a square or a diamond (the complete graph on four vertices with one edge
removed). Give a square two opposite ports and a diamond its two degree-two
ports. Join consecutive blocks by single bridges at the ports. After
deleting bridges the ordered sequence is recoverable up to reversal. A
terminal path of at most three extra vertices adjusts $n$ and preserves the
maximum degree three. All graphs in this family are planar.

For even $b\ge8$ fix a labelled Hamiltonian cycle of length $b$. Add
a perfect matching from its first half onto its second, excluding the two
cycle edges between the halves. There are at least
$(1-4/b)(b/2)!$ choices. There are at most $3^b$ ways to choose the
two cycle edges at each vertex of any resulting cubic graph, and $2b$
ways to mark the start and orientation of a recovered cycle. Thus the
unlabelled bridgeless blocks have $\exp(\Omega(b\log b))$ types for
large $b$.

For each type choose one cycle and subdivide two distinct cycle edges,
once each, to make two ports. Choose these edges to be the closing edge
and its opposite. Draw the Hamiltonian cycle as a convex polygon with the
matching inside, so both ports lie on the exterior. The two extra vertices
do not hide the type, since suppressing them recovers the cubic block.
Chain $p=\lfloor n/(b+2)\rfloor$ independently chosen blocks with bridges,
adding a terminal path for any spare vertices. Each port participates in at
most one bridge, including the first edge of the terminal path. Every bridge
may be drawn outside the blocks without crossings. The resulting drawing
has at most $p\binom{b/2}{2}\le nb$ crossings. The nontrivial components
after bridge deletion give the ordered block sequence up to reversal.

If $\min(C/n,n)$ exceeds an absolute constant, choose $b$ as the
largest even integer at most $\min(C/n,n/8)$. Then $pb=\Theta(n)$
and the graph count is at least
$\exp(\Omega(n\log(2+\min(C/n,n))))$. For the remaining budgets the
planar baseline suffices. This construction also proves the pair-crossing
lower bound.

## What the mark costs

In a triangulation of $S^3$ with $N$ tetrahedra there are at most
$6N$ edges. A finite palette on vertices, edges and other faces costs
$\exp(O(N))$ choices, including designating edges forming a subdivision
of the source graph and marking its original vertices. Extract that graph
and suppress its unmarked subdivision vertices. A family with log size
$H$ and sphere size at most $N=o(H)$ therefore supplies at least
$\exp(H-O(N))/(N+1)$ unmarked spheres at some exact size at most $N$.
Graphs counted only via their aggregate crossing number are subject to the
sharp stock estimate above. It places no lower bound on the size of an
individual PL filling.

## A sphere realization at the same order

Every graph counted above embeds as a marked subdivision in a triangulated
$S^3$ with
$$
                 O_\Delta\!\left(n\log(2+\min(C/n,n))\right)
$$
tetrahedra. The marks use a fixed finite palette. In particular the full
$n\log n$ pair-crossing stock has a sphere realization costing
$O_\Delta(n\log\log n)$. This is a size bound for each graph and supplies no
assertion that the resulting unmarked spheres are all different.

Take the balanced binary partition tree from the proof, extending each
stopped leaf by a balanced binary tree on its at most $t$ vertices. It
now has one leaf per vertex. Write $B$ for this tree and
$L=\sum_{uv\in E(G)} d_B(u,v)$. For an edge first separated at a node
of size $v$, its tree path has length $O(\log(2v))$. This follows by
the constant-factor size decrease at each split, including below a stopped
leaf. Charge each such edge once, to its first separating node. Edges internal
to a stopped part contribute $O_\Delta(n\log(2t))$ in total. All other
charges are bounded by exactly the Cauchy–Schwarz bucket sum above. Hence
$$
                         n+L=O_\Delta(n\log(2t)).
$$

For a direct topological transfer use a graph with one class the vertices
of $G$ and the other class its edges, each incident to its two endpoints.
Give its right-vertex names (the original vertices) the leaves of $B$.
The hull of the neighbours of each left name (an original edge $uv$) is
exactly the path from $u$ to $v$. Apply the existing bounded-valence
triangulated tree-fibre carrier construction to these paths. It works for
a trivalent tree $B$ of arbitrary shape. At a node $x$ the set $A_x$ of
names active there consists of the paths containing $x$. Hence
$\sum_x(1+|A_x|)=O_\Delta(n+L)$. Each fibre is trivalent and has
$O(1+|A_x|)$ edges after suppressing unlabelled bivalent vertices.
The variable-fibre rectangle triangulation, its simplicial collapse and its
four-dimensional handle thickening have total size $O_\Delta(n+L)$.
This produces a true sphere with a recoverable marked minor already.
[Variable-fibre carrier and cancellation](bounded-degree-collapsible-expander-carriers.md).

One can retain a literal subdivision of $G$ on the boundary of the
four-dimensional handles. In the carrier one-skeleton an original edge
$uv$ has its own simple track above the single path from $u$ to $v$.
Different such tracks have disjoint vertex sets. At a leaf $y$ of $B$,
the fibre tree has at most $\deg_G(y)+1$ named leaves, including the
fixed extra name. It has $O_\Delta(1)$ cells. The terminal point of each
incoming track has a pendant edge to the corresponding connected central
part of the fibre tree, and the leaf fibres at different $y$ are disjoint.

In the $0$/$1$-handlebody boundary reserve a separate copy of these
tracks beside the polygon attaching curves. Over each old carrier vertex
the new arcs lie in its $S^3$ vertex chamber, with its ball feet removed.
Over an old edge they use a private parallel longitudinal strand in its
$S^2\times I$ cylinder. All intersections to avoid are with finitely many
arcs in dimension three. The original carrier has bounded valences,
triangle incidences and face lengths, so there are only finitely many
such local marked templates. Choose them before installing disjoint
tubes for the attaching curves. At a leaf $y$ the vertex chambers and
edge cylinders above the connected central part of its fibre give a
connected three-dimensional region joining its at most $\Delta$ terminal
strands. Draw an embedded star from one new interior vertex to their
ends inside this region, avoiding all polygon curves and every other
reserved strand. Path connectedness follows by passing along the fibre-tree
edge cylinders. General position for finitely many arcs yields the star
with the prescribed ends. Each region consists of $O_\Delta(1)$ bounded
templates, and different leaf regions are disjoint. There are therefore
only finitely many choices of local combinatorial type to triangulate
relative to their incident feet, with a uniform size bound. Product
attaching tubes disjoint from these graphs leave every track and star
intact under the polygon surgeries. Their union is the asserted marked
subdivision in the outgoing $S^3$.
