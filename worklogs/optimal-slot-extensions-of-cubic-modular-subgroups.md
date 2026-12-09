# Which cubic modular subgroups attain the minimum slot budget?

For a trivalent orientable one-face map H of genus g on m=12g-6 darts,
L(pi)=2m+2g if and only if H has a spanning tree whose 2g complementary
edges can be partitioned between two banks so that each bank is
noncrossing in the boundary order of its unique face. L is measured
in identity slots; a slot consists of two tetrahedra.

At most exp(O(g)) subgroup conjugacy classes attain this minimum,
out of exp(2g log g+O(g)). Thus the fraction that attains it is at
most exp(-2g log g+O(g)). The estimate concerns this exact budget.

## Why equality forces triangular cuts for arbitrary extensions

Peel the auxiliary slots in any order, taking separate first returns
of the three rows. The retained mod-two first Betti number is 2g and
the final sphere has zero. In the [one-slot Tietze calculation](normal-generators-lost-on-deleting-auxiliary-slots.md)
a deletion can increase that dimension by at most one. In the only
case allowing an increase the old group is the reduced group modulo
one relator. In all other cases the reduced group is a quotient of
the old group. A fixed slot of D, A or B cannot give the increase.
Thus at equality each step read as an insertion must insert into
existing cycles in A,B,D and split both u=A^-1 D and v=B^-1 D.

The (0,A,B) anchor is initially connected and each insertion
subdivides one edge of each chosen cycle through the new slot,
preserving connectivity. Its ribbon graph at every stage is a
subgraph of the final planar anchor obtained by erasing unused
slot edges from the cyclic orders. The numbers of individual A
and B cycles are fixed and the slot count rises by one, so the
delta=B^-1 A cycle count rises by one also. These three splits are
precisely the cofacial conditions for a triangular compression.
The initial (A,B,D) links are two genus-g surfaces. To end with
spherical links in 2g cuts every cut must be nonseparating, g
on each bank. [Triangle surgery lemma](one-slot-insertion-as-a-boundary-compression.md)

## Necessary condition at the endpoint

By the [two-refinement lemma](triangular-insertions-as-two-refinements-of-a-one-face-map.md)
the two shores refine the original cyclic vertex lists of H and
share one variable per original edge. Each refined ribbon graph
is planar at the endpoint. Its cycle rank is g: before pruning
the midpoint leaves each nonseparating surgery adds two vertices
and one edge to the bipartite graph, dropping cycle rank by one.
Each shore began with rank 2g and required g such cuts.

Work in V=Z_1(H;F_2), of dimension 2g. On each bank let S be the
edges incident to singleton parts of its final vertex partition.
In a partition of a trivalent vertex at most one part has more
than one element. The old vertex equation, together with vanishing
of the coordinates of S, is equivalent to all the new vertex
equations. Hence the refined flow space is exactly Z_1(H minus S)
inside V. The full mod-two character space is the intersection
of the two flow spaces by the common edge presentation. That space
vanishes at a sphere. The two g-dimensional annihilators in V*
are therefore complementary. On each bank choose g coordinates
P from S forming a basis of its annihilator. The two P's are
disjoint. Deleting both sets leaves a forest since the common
kernel is zero. Its edge count equals the vertex count minus one,
so it is a spanning tree.

H minus S is planar in its inherited rotations. Delete all S
edges from the planar refined map: when the partitioned vertices
are reunited at most one nonisolated part remains at each old
vertex. Further, H minus P and H minus S have the same cycle
space. Every edge of S minus P is a bridge in H minus P. Restoring
these bridges joins different components at their prescribed
corners and preserves ribbon planarity. The spanning tree above
makes H minus P connected. Delete the g edges of P in any order.
Every intermediate graph is connected and the genus drops from
g to zero. Each deletion must split one face, since it can lower
genus by at most one. If any two pairs of P alternated on the
original face, deleting those two first would violate this
condition. Thus P is noncrossing. This proof uses the endpoint
and avoids projecting paths through previous caps.

## Sufficiency and count

Given a cotree with two noncrossing banks, select one of the two
halves of each cotree edge in the subdivided bipartite map. On
the assigned bank make the singleton insertion a=d, b=v(d) on
that half. Its two flags occur on the two original sides of the
H edge. Midpoint subdivision repeats each old side consecutively,
so the choice of half for each edge preserves all alternation
tests between distinct edges. The other bank has the same order
up to reversal and the known D-mate relabelling.

Each such insertion splits the current face along the two flags
of that half, by the [explicit singleton calculation](adaptive-singleton-marks-on-the-factorial-ribbon-source.md).
For every unchosen H edge the midpoint pair is untouched and the
two side positions keep their order in the resulting subdisks.
Thus all same-bank noncrossing pairs can be installed successively.
Each kills its original edge generator. After the 2g cuts the
remaining vertex words are those of the spanning tree; leaf removal
kills all its generators. The connected planar anchor and trivial
full group certify a sphere. The lower bound gives equality.

For counting, contract the witnessing spanning tree in H. The
resulting bouquet has 2g edges and its face word erases the tree
darts from the original face word. Specify one of the two banks
at each of the 4g positions, and a noncrossing perfect matching
on each bank's subsequence. This costs exp(O(g)). The plane tree
and its ordered dart attachments reconstruct H at exp(O(g)) further
cost. Forgetting the root changes at most a polynomial factor.
[Total subgroup count](trivalent-one-face-universality-and-modular-subgroup-classes.md)

## Explicit obstructions in every genus at least three

Start with a bouquet whose polygon has 4g side positions modulo 4g.
Pair each position to its antipode, i→i+2g. This is a one-vertex
bouquet: the vertex rotation is addition by 2g+1, coprime to 4g.
All 2g edge pairs alternate in the polygon. In the cyclic *vertex*
order the antipode is again a half-turn, since 2g(2g+1)=2g modulo
4g. Expand the vertex to a plane tree with 2g leaves, with every
internal vertex of degree three. Put two consecutive external dart
attachments at each leaf, in the old order. The resulting H is a
trivalent one-face map. Each leaf and its antipodal leaf are joined
by two parallel old edges, giving g edge-disjoint two-edge cycles.
Contracting the inserted tree recovers the original polygon order
on the old darts, so all 2g of these edges still alternate pairwise
in the face of H. Any spanning tree must omit at least one edge
from each parallel pair. At least g pairwise alternating edges
therefore enter the cotree. Two noncrossing banks can contain at
most two of them. This proves strict inequality L(pi)>2m+2g for
this explicit family at every g>=3.

At genus three one resulting edge involution on positions 0 through 29
has image list

    3,15,16,0,7,20,21,4,29,12,24,25,9,28,17,1,2,14,27,22,5,6,19,26,10,11,23,18,13,8.

The six old edge pairs are (1,15),(2,16),(5,20),(6,21),(10,24),
(11,25). Enumeration of all 623 spanning trees found zero whose
cotree intersection graph is bipartite.

## An exponential supply at the optimum

For g>=3 take any plane tree with g leaves and all internal vertices
trivalent. At each leaf attach a genus-one theta graph (three parallel
edges with the same cyclic order at their two ends), using a subdivision
point on one theta edge as the attachment vertex. Identify this point
with the leaf of the tree. The resulting map is trivalent; every tree
edge is a bridge. The theta graphs each have one face, and joining their
ribbon neighbourhoods along the plane tree joins their faces into one
boundary while summing their genera. The result belongs to the
one-cusp modular class of genus g.

Choose a spanning tree containing all bridges and a spanning tree of
each theta block. Two cotree edges remain per block. Assign one to
each bank. The face walk through a leaf block is one excursion
between the two traversals of its attaching bridge, so distinct
blocks have disjoint face intervals. Each bank is noncrossing and
the extension attains the minimum. The bridges and bridge-free blocks
recover the original plane tree with its rotations. Rooted plane
trivalent trees with g leaves grow exponentially (by the Catalan
count after rooting at a leaf), and unrooting loses only O(g).
The number of optimal conjugacy classes is therefore exp(Theta(g)).
