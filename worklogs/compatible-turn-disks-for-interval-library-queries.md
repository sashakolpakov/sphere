# Linear attachment with compatible turn disks

This sufficient geometric condition prices parallel query copies and
their interfaces in the actual interval-library ball. It does not
assert that arbitrary chronological queries satisfy the condition.

## A relative gluing lemma

Suppose an embedded graph in a triangulated ball has disjoint vertex
balls and edge cylinders outside them. Boundary vertices may use
half-balls with exposed terminal ports. Let S price the old exterior,
all outside frames, and the actual disk charts described next.

At vertex v supply a proper disk D_v whose rim meets every used port
in a prescribed diameter interval. Include the rim and the two
boundary disks it cuts off in the supplied coarse chart. For a
half-ball, exposed terminal intervals are ports as well. This is
marked physical geometry: port permutations are not free.

Give the traversals of each edge a linear order agreeing at its two
ends under the prescribed product map. A physical reversal can be
included in that map. Give terminal ends their prescribed orders.
Each requested walk pairs two ends at each vertex visit. Require
these pairs to be noncrossing on the rim of D_v, so disjoint proper
arcs in D_v realize them.

For L total edge traversals and R terminal ends, these data give an
actual simultaneous strand realization of size O(S+L+R), with an
absolute constant, preserving the old ambient ball and outside map.

At a vertex with r lane ends and coarse chart size s, insert those
ends on its port diameters and the noncrossing matching in D_v.
Cut along the matching arcs. The resulting polygons have combined
boundary length O(r+s), counting each arc twice, so triangulate them
at that cost. Fan the two halves of each port disk from its rim to
the subdivided diameter. Extend new boundary flags locally through
the supplied boundary chart. There is no need to subdivide unrelated
ports. Cone the two balls cut off by D_v from separate interior
vertices. Their common disk contains the requested strands as edges.

An edge cylinder with n traversals has n parallel strands on one
product diameter. Mesh that rectangle and the two cylinder halves
at cost O(n+s_e), where s_e prices its original frames. Different
extra subdivisions at the ends are joined by a monotone strip of
size linear in both lists. The orders supply literal matching end
meshes. Restore the old exterior along its retained frames. Every
piece replacement is homeomorphic relative to its outside frame.
Since the sum of r is 2L+R and all coarse chart sizes sum to S, the
claimed bound follows. A fixed derived neighbourhood exposes strand
tubes and actual longitudinal marks at another absolute linear factor.

For q intervals on a K-edge path, the existing library ball has
O(K) initial stock and query walks of combined length
O(q log log(K+4)). A fixed regular neighbourhood of its shortcut
graph has total size O(K), even at high-valence vertices, because
the total original tetrahedron inventory has that size. Thus actual
compatible turn-disk charts of total size O(K) would give attachment
cost O(K+q log log(K+4)). The individual interval comparison disks
do not automatically supply these simultaneous turn disks or orders.

## A common chronological order still contains arbitrary grouping

Take an incoming rim interval I and successive outgoing intervals
J_1,...,J_g. Put m incoming ends in order 1,...,m. For an arbitrary
word w in {1,...,g}^m send end i to J_(w_i), using restricted
chronological order within every outgoing bundle, with the physical
reading reversal when required. All bundles agree with one common
time order, but the vertex problem is exactly stable g-way grouping.

Disjoint arcs in a disk from one rim interval to its complementary
rim reverse their total endpoint order. This is the alternating-end
criterion for two chords. Consequently incoming ends for each J_j
must be consecutive, with those blocks in the order forced by the
outgoing intervals. The pattern 1,2,1 already fails regardless of
the order of the two ends inside J_1. For fixed port order this
particular disk model admits only weak compositions of m into g
block sizes, not arbitrary interleaved words.

The hierarchy contains exactly this star. Choose an internal child
B with at least two children of its own, and put all sources in its
first subchild. Their suffixes to the right boundary r of B then
include the same final shortcut, supplying a literal common incoming
edge bundle. Choose g later
destination children, each with sufficiently many target positions.
The middle shortcut of source i leaves r through (r,s_j), with j
its assigned destination class. Under the common chronological
invariant the suffix bundle has source order i and each outgoing
shortcut has the corresponding restricted order. A local node of
arity at least g+2 realizes the arbitrary word-to-turn reduction.

Root independently audited the relative attachment argument and
supplied the nested-source refinement ensuring a literal common
incoming edge in this reduction.

This tests one proposed geometric invariant; it is not an upper
bound for sphere triangulations. The crossing turns can be separated
in three dimensions, and the fixed-handlebody word source permits
their internal knotting. The unresolved constructive question is a
sublogarithmic-cost three-dimensional resolution or a coordinated
change of banks. The gluing lemma ensures that compatible traffic
would introduce no further hidden edge-load or degree multiplier.

Root independently checked the relative meshing statement. The
supplied proper disk cuts a vertex ball into two balls; triangulating
its noncrossing arcs and coning those two sides costs only its actual
chart size plus the number of ends. The port rims remain fixed, so
unrelated incident ports need no propagated subdivisions. The edge
products then glue using the supplied orders. The disk charts and
their noncrossing condition are genuine hypotheses, not consequences
of the individual interval comparison disks.
