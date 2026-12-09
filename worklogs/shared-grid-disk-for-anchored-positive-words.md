# A shared grid disk for anchored positive words

This gives an actual geometric reduction of the fixed-scaffold word
source to relative strip tangles. It does not supply a sublogarithmic
strip-tangle mesh. The chronological coordinate below is a geometric
construction parameter, not extra combinatorial data which an
unmarked triangulation is assumed to retain.

## An anchor removes the cyclic wrap at every large handle

Fix g ordinary generators x_1,...,x_g and one extra generator z. For
each word u of length m in the ordinary generators, use the positive
cyclic word z u in the fixed marked genus-(g+1) handlebody of the
[word source](../fixed-scaffold-word-enrichment.md).

The unique z fixes a cyclic starting point. Two such positive words
are conjugate in the marked free group only if their ordinary words
u are identical: cyclically reduced conjugates are cyclic rotations,
and the rotation carrying z to z is unique. None is a proper power.
Allowing an unoriented marked knot does not identify two distinct
positive words, since the inverse of one has only negative letters.
Consequently this is a source of g^m marked conjugacy classes. The
extra handle and its basis mark are part of the fixed setup for g.

Write a_0=z, a_1,...,a_m for its letters, with subscripts cyclic
modulo m+1, and identify the letters with 0,...,g. Choose

    0 < epsilon_0 < ... < epsilon_m < 1.

Event t will be a point whose row is a_t and whose column is
a_(t+1). The ordinary handle j pairs event t with event t+1 whenever
a_(t+1)=j. Here t<m, so both endpoint lists are increasing in the
same chronological order. The only wrap m -> 0 occurs in the z
handle, which has only one strand.

## The common disk and its actual linear mesh

Put q=g+1 and L=3q. In a disk presented as [0,L]^2, take disjoint
vertical rectangular ports

    C_j = [3j+1,3j+2] x [1/4,L-1/4]

on its front copy, and disjoint horizontal rectangular ports

    R_i = [1/4,L-1/4] x [3i+1,3i+2]

on its back copy. These closed ports are mutually disjoint within
each face, including their boundaries. Choose the event point

    p_t = (3a_(t+1)+1+epsilon_t,
           3a_t+1+epsilon_t).

It lies in the interior of C_(a_(t+1)) intersect R_(a_t).
Inside each such unit square all its event points lie on the same
diagonal and are distinct. Subdivide that diagonal at the points,
and triangulate the two resulting polygons by fans from the other
two square corners. If the square has r event points this uses
O(r+1) triangles. The fixed port boundaries and the grid corridors
outside these unit squares have O(q^2) triangles. This constructs
one triangulated disk D with O(q^2+m) triangles, containing every
event point as a vertex and every port as a subcomplex.

The chart outside the C_j ports, and separately the chart outside
the R_i ports, is independent of the word: all variable vertices
are in the interiors of the unit-square intersections. Port rim
charts are also fixed for q.

Triangulate the product D x [-1,1] using the usual three-tetrahedron
subdivision of each triangle prism with a common vertex order.
This is an actual three-ball with O(q^2+m) tetrahedra, containing
all vertical arcs p_t x [-1,1] as edges. Thus the registration of
the row and column event sites already has a joint linear mesh;
it is not a collection of separately supplied coordinate lists.

## The only remaining geometric pieces

For each j attach a one-handle from C_j on the front face to R_j
on the back face. A useful orientable handle chart is

    (s,r,v) in [0,1] x [1/4,L-1/4] x [0,1].

At v=0 use the map (s,r) -> (3j+1+s,r) to C_j. At v=1 use
(s,r) -> (L-r,3j+1+s) to R_j. The latter is a quarter-turn, not
the reflection (s,r) -> (r,3j+1+s). Both have positive determinant
in the displayed coordinates on D, and the opposite front/back
boundary orientations make these the orientable one-handle
attachments. This longitudinal reversal matters to the topology;
it does not reverse the transverse s coordinate.

For a visit t with a_(t+1)=j, its required endpoints in this chart
are

    (epsilon_t,     3a_t+1+epsilon_t,             0),
    (epsilon_(t+1), L-(3a_(t+2)+1+epsilon_(t+1)), 1).

Join them by the straight segment in the rectangular handle.
For two ordinary visits t<t', at every v their transverse
coordinates satisfy

    (1-v) epsilon_t + v epsilon_(t+1)
      < (1-v) epsilon_t' + v epsilon_(t'+1).

Their segments are therefore disjoint. They have interiors in the
interior of the handle and meet its boundary only at the prescribed
ends. The one z segment has no other strand in its handle. This
proves existence of the proper tangles without a planar matching
or an unspecified perturbation.

There is a stronger separation property: strand t lies entirely
in the transverse slab epsilon_t <= s <= epsilon_(t+1). These
slabs have disjoint interiors even before restricting to visits of
one handle. Two ordinary visits of one handle can share a slab
boundary only if their times are consecutive, hence their common
letter repeats. At that shared value of s the earlier strand has
its endpoint on v=1 and the later strand has its endpoint on v=0;
the endpoints remain distinct. Thus this is a sparse sequence of
one-strand slice changes. Making the slabs explicit in a mesh by
copying all g row cells into every slice would still cost order
g per visit and is not part of a claimed compression.

Together with the vertical event edges in the central ball, these
segments form one embedded circle. Following it crosses the handles
in the cyclic order z u, all positively. The one-handles attached
to the fixed central ball give a standard abstract genus-q
handlebody. Identify it with the fixed unknotted marked H_q in
S^3. Its complementary handlebody and boundary rose are fixed for
q. Arbitrary replacement of the displayed handle tangles by other
proper tangles with the same endpoint pairings keeps the free word;
neither their framing nor their internal knotting is constrained.

What remains is a relative triangulation estimate for these
strip-to-strip tangles. The two end charts are the ACTUAL induced
charts of D. Their total size over all handles is O(q^2+m), and
their rims are fixed for q. A suitable replacement must include
those end charts and fixed lateral charts, or explicitly pay for
the collars matching its lateral charts to the fixed exterior.
The exterior can then be completed at a cost depending only on q.

If the sum of ordinary-handle costs is

    a_g m + B_g,

with an absolute central-ball coefficient and a_g=o(log g) along
an unbounded sequence of g, the word source gives the desired
superexponential lower bound after forgetting its fixed-palette
marks. Arbitrarily large finite B_g are harmless in this criterion:
fix g first and let m grow. No such estimate is asserted here.

## Why ordered sheets alone are not the missing estimate

The ordered segments can be included in a single piecewise linear
sheet in each handle. Project them to the (s,v) rectangle. Their
projections are disjoint straight segments between its opposite
sides and partition it into O(k+1) quadrilaterals. At the two
outer sides s=0 and s=1 prescribe any fixed interior r value;
at every strand endpoint prescribe its actual r value. Triangulate
the quadrilaterals and extend r affinely on their triangles. The
graph of this function contains all the original straight strands
and has O(k+1) triangles. It cuts the rectangular handle into two
balls.

Its trace on either end disk is a chronological zigzag through the
visit points. A jump between two distant row cells crosses every
intermediate fixed port-grid separator. Thus using this sheet to
cone the complementary balls first requires a common refinement
with the prescribed end charts. The refinement can have order
sum |i_(r+1)-i_r| grid crossings, which is not O(k) uniformly in g.

There is an additional joint-chart issue if one tries to change
the disk D instead. The column zigzags on the front and the row
zigzags on the back need not admit a linear common refinement in D.
Their physical crossing registration must be paid somewhere; a
free change of the end charts is not justified by the existence of
the disjoint three-dimensional strands. The shared interval-library
ball is potentially relevant to replacing these long traces, but
its query banks still have to be installed with the displayed
relative end maps.

The anchor, orientable quarter-turn attachments, shared disk mesh,
proper-tangle existence, one-component word readout, and relative
cost criterion above are proved. The sublogarithmic relative mesh
is the remaining problem.

## A full-entropy subfamily with one common disk chart

The variable cell occupancies can also be removed without losing
the entropy rate. Fix r>=1 and put m=g^2 r. At each ordinary
letter i prescribe an ordered list of gr outgoing targets, with
exactly r copies of each ordinary letter, and require the last
target in every list to be 1. There are

    M = (gr-1)! / ((r-1)! (r!)^(g-1))
      = (1/g) (gr)! / (r!)^g

possible lists at each vertex, chosen independently.

Starting at vertex 1, repeatedly take the next unused target in
the current vertex's list. The walk uses every prescribed step
and then stops at 1. Here is the direct last-exit argument. It
cannot stop at a vertex other than 1: at such a vertex arrivals
exceed departures by one, while its total available indegree and
outdegree agree. If it stops at 1 while some edge is unused, a
vertex with unused outgoing edges has its last edge to 1 unused.
For a closed partial walk the residual indegree equals residual
outdegree at every vertex. The unused last edge therefore forces
unused incoming, hence unused outgoing, at 1, contradicting the
stopping rule. This also covers loops. The final step is the
reserved last self-loop at 1, since taking it leaves the walk at 1
with no outgoing step remaining.

Let u be the m successive departure vertices of this walk. Its
first and last letters are both 1, and each ordered pair (i,j)
occurs exactly r times as a cyclic transition. The word u recovers
all outgoing lists by reading their targets in the order in which
the walk leaves each vertex. Thus the independent choices give
exactly M^g distinct such rooted words, and hence M^g distinct
anchored classes z u.

The elementary factorial estimate gives

    log(M^g) = m log g - O_g(log(r+1)).

An explicit lower bound is

    M^g >= g^(m-g) / (gr+1)^(g(g-1)).

Indeed the balanced multinomial coefficient (gr)!/(r!)^g is
maximal among the count vectors, of which there are at most
(gr+1)^(g-1); all their coefficients sum to g^(gr). Divide by g
for each prescribed last target and raise to the gth power.

In particular, at every fixed g the loss is sublinear in m. In
the anchored grid, every ordinary cell contains r event points
except cell (1,1), which contains r-1. There is one point in each
of the two anchor cells (z,1) and (1,z), and no other anchor-cell
points. The event total is g^2 r+1, as required.

Consequently the disk D, all port end triangulations, their point
counts, and the entire exterior chart can be chosen COMBINATORIALLY
IDENTICAL for this whole family at fixed (g,r). Each cell's diagonal
chain identifies its local occurrence order. Different numerical
epsilon positions are related by a piecewise linear disk map
fixing the cell rim and preserving this chain; its product extends
over the central ball. The varying data are solely the proper
strand pairings in the ordinary handles. No arbitrary inter-cell
chronological ordering is added as a free mark.

This uniform version is useful for attempting shared strip
libraries or packet constructions: even prescribing all transition
multiplicities and all end meshes still leaves entropy rate log g.
It does not itself improve the relative tangle cost.

## Concentrating all variable routing in one hub handle

There is a further useful reduction. Add one hub generator h as
well as the anchor z, and use words

    z h x_(b_1) h x_(b_2) h ... x_(b_k) h,

where each b_i is in {1,...,g}. This has length 2k+2 and retains
g^k distinct anchored conjugacy classes. Use the same grid model
with q=g+2. The hub handle has k+1 strands. All its strands are
ordinary chronological visits: their transverse slabs are
[epsilon_(2i),epsilon_(2i+1)] for i=0,...,k. The one wrap is
still confined to the one-strand z handle.

In a leaf handle x_j every input event lies in the single cell
(h,x_j), and every output event lies in the single cell (x_j,h).
The matching between these cells is increasing in their diagonal
point orders. It is a standard parallel packet, irrespective of
how different leaf letters were interleaved in the word.

For completeness, this parallel-packet assertion includes relative
meshing. Start with one fixed proper unknotted arc in this handle,
and a product tube about it whose end disks are the two occupied
unit cells. Choose its end map to carry the input diagonal to the
output diagonal in the required order. The quarter-turn in the
handle chart is orientation preserving on these cells. A fixed
disk isotopy extends this inner-cell correspondence to the fixed
outer strip rims. The complement of the chosen tube and its
outside lateral chart are fixed for g. Replace the tube by the
product of the unit square with its n_j-point diagonal mesh and
an interval. It has O(n_j+1) tetrahedra; its lateral chart is
unchanged, since adding diagonal points does not subdivide the
square rim. The product meshes agree with the actual two cell
meshes, after the fixed end correspondence. Thus the whole leaf
handle costs C n_j+B_g with an absolute C and fixed outer chart.
The anchor handle is the corresponding one-strand fixed piece.

The central ball, all leaf packets, the anchor piece, and the
complementary handlebody consequently cost O(k)+B_g. ONLY THE
HUB HANDLE has an unproved routing cost. Its end strips have one
anchor cell and g ordinary occupied cells, all with their actual
fan-and-diagonal charts, and have fixed lateral boundary charts.
Any proper tangle with the required hub pairing suffices.

One can additionally require that every leaf letter occur exactly
r times, so k=gr. The number of words is

    k!/(r!)^g >= g^k/(k+1)^(g-1).

Indeed the balanced multinomial coefficient is a maximum, and
there are at most (k+1)^(g-1) possible count vectors whose
coefficients sum to g^k. Therefore this restriction retains
entropy rate log g at every fixed g.

For this balanced family, the central disk, all leaf and anchor
packets, the exterior, and both hub end meshes are combinatorially
identical at fixed (g,r). A leaf packet always pairs its t-th
diagonal point to its t-th diagonal point. All varying data are
concentrated in the single hub pairing. The source's anchored
word is read from that pairing together with the fixed outside
connections. Its endpoints have a separated-slab realization,
but a sublogarithmic relative mesh of that realization is still
required. In particular, numerical epsilon positions are never
used by the decoder.

Root independently audited the central prism mesh, both orientable
handle attachments, disjoint chronological slabs, and fixed exterior
pricing. The outgoing-stack proof cannot stop away from 1 by degree
balance; an unused last exit to 1 excludes a premature closed tour.
Its final reserved self-loop gives exactly the claimed anchor-cell
occupancies. The balanced multinomial estimate needs no uniform
Stirling remainder. Root also checked the hub reduction: the two
occupied leaf cells have a fixed orientation-preserving correspondence,
their diagonal chains are matched in order, and the product tube has
unchanged lateral rims. Consequently the O(k) coefficient outside the
hub is absolute. None of these checks supplies a sublogarithmic hub
mesh.

The [parallel-copy quotient](parallel-transition-relabeling-for-the-word-source.md#the-one-hub-specialization-has-an-exact-orbit-count)
gives additional freedom in selecting that hub matching. Its single
(k+1)-cycles, modulo simultaneous permutations of the r occurrences
of each leaf, have exactly k!/(r!)^g orbits. One may select a cheap
representative of each orbit before construction; a physical
permutation of an already meshed end disk is not free.
