# A universal first-return permutation family for sphere triangulations

Let S_N count unlabelled generalized triangulations of S³ on N tetrahedra.
Put R(i)=i+1 on Z/n. Specify three involutions on 2n slots by

    A(O_i)=E_i,    B(E_i)=O_(i+1),    D_pi(O_i)=E_pi(i).

The fourth named matching, colour zero, is the identity. An extension
is a bipartite four-coloured sphere triangulation with marked identity
edges on which the *separate* first returns of the three other full
matchings are A,B,D_pi. Each acts on slots by going from black to
white across its edge and back to black via zero. Require the full
(0,A,B) residue to be connected. Write L(pi) for the smallest total
number of identity edges, including the 2n retained ones. Forming
products with the fourth matching before restriction gives a different
first-return problem.

There are absolute constants C,K with the following properties.

1. Every pi in S_n has an extension, with
   2n+2h <= L(pi) <= C(n+h log(h+1)), where 2h=n+1-c(pi)-c(R pi).
2. For g=N+1 and n=6g+2, let U_N consist of the fixed-point-free
   involutions pi in S_n with c(R pi)=g+2 and L(pi)<=KN.
   Then S_N <= C^N |U_N|.
3. For any n,m the number of pi in S_n with L(pi)<=m is at most
   C^m times the sum of S_j for j<=2m. Exponential boundedness of
   |U_N| is therefore equivalent to exponential boundedness of the
   unrestricted sphere count. Unbounded log-count per tetrahedron
   transfers in both directions as a limsup statement.

## Surface and group

Take a triangle per slot and glue across its edges opposite A,B,D by
the three involutions. The A,B circuit connects all triangles and the
O/E bipartition orients this closed surface F_pi. There is one vertex
opposite D, c(pi) opposite B, and c(R pi) opposite A, because AD acts
as pi and BD as R pi on O. The 2n triangles and 3n edges give genus h.
The full retained table is its suspension. Black O and white E are
one copy of the surface in the residue omitting zero; black E and
white O form the other. The identity glues the two cone bases triangle
for triangle. At h=0 this is already S³.

Truncation leaves a surface product with extra regular vertex balls
removed. Its group is the surface group of genus h. The retained
(0,A,B) anchor is connected and planar. The group has normal weight
2h, by abelianization and the standard generating set. The [single-slot
deletion theorem](normal-generators-lost-on-deleting-auxiliary-slots.md)
therefore proves the lower bound on L. For uniform pi the expectation
of 2h is n+1-2H_n, since pi and R pi are uniform individually. Except
for O(log n/n) of these permutations, 2h>=n/2 by Markov's inequality.

## Equivalent geometric cost

An ambient generalized triangulation of S³ with t tetrahedra containing
the embedded unsubdivided F_pi gives an extension at O(t) cost.
Extend the three vertex colours arbitrarily to every other vertex,
using the same three colours. Split every monochromatic edge once
with a different colour. A face then has properly coloured boundary
of length at most six in its characteristic disk. Keep the surface
triangles. Fill each other polygon with three-coloured triangles:
clip an ear whose neighbours have different colours when possible.
If no such ear exists, a polygon of length greater than three
alternates between two colours and a centre of the third colour
fills it. A final triangle already uses all three colours. Choose
once per face. Cone each tetrahedral boundary to a private vertex
of colour zero. Orientability gives the bipartition of the dual.
Mark the zero edges dual to the surface triangles. Around each
surface edge the alternating zero/other-colour circuit meets
exactly two marked faces, so its first return exchanges them.

Conversely the union of the marked zero-opposite faces of an
extension is an embedded surface off the ambient vertices. Indeed
each used ambient edge belongs to just two marked triangles, since
the corresponding separate return has only transpositions. The
pairings are exactly those of F_pi. On an ambient vertex link the
trace is a disjoint union of polygonal circles, as each used link
vertex has degree two. Split the link on the circles and cap each
boundary of each complementary region by a fan disk. Cone the
resulting spheres to private centres. Gluing the cone balls across
matching fan disks gives a ball since the region incidence graph
is a tree. It contains one disjoint spanning disk for each circle
and has the original link as outside boundary. An empty trace uses
one cone. Truncate the old vertices and replace their missing stars
by these balls. Triangulate the bounded-size remainder of each
characteristic tetrahedron compatibly. All link sizes sum to O(t).
The resulting separated surface is the normalization F_pi. Each
old triangle has a central polygon and three corner sectors supplied
by the fans. Regular derived subdivisions can handle repeated
incidences before these operations, at a constant size factor.

An embedded refinement of F_pi of total size s can be replaced by
the coarse chart at O(s) cost. Cut on the surface and insert a
product at each bank. Over each original triangle cone the boundary
of its prism between the two charts. Vertical edge rectangles are
triangulated once per edge. This also works for two triangulations
of one disk face with the same underlying boundary sides. If the
edge subdivisions differ, bridge them by triangulating the vertical
polygonal rectangles at cost linear in their lengths. All cones
are taken in characteristic disks or balls before identifying sides.

The [surface-map Heegaard construction](../surface-map-heegaard-embedding-cost.md)
applied to the cellular one-skeleton gives cost O(n+h log(h+1))
including both fillings. Its input chart can refine the original
triangles and has O(n) faces even after matching the vertex counts.
The chart change above and relative colouring give the upper bound
on L once the anchor is connected. The converse argument allows
either complementary 3-manifold to have arbitrary topology.

## Connecting the full anchor with the marks intact

All marks lie in one (0,A,B) component by transitivity of the
retained A,B together. Choose a D-edge between distinct full
anchor components whenever more than one exists. It is a proper
colour-D 1-dipole: both complementary residues are spheres.
Cancellation preserves the manifold and joins the two components.
[Casali et al., §2](https://arxiv.org/pdf/1704.02800#page=6)

Write the removed edge as black i to white j=D(i). Its two old
zero slots fuse to one. Transfer the mark from i or j if either
was marked. In D, consecutive entries i,j merge to one. In A and
in B the cycles through i and j belonged to different components.
Their reconnection concatenates the based cyclic lists at the
fused slot, preserving each list's cyclic order after erasing the
other. At most one component contains marks. The three separate
marked returns therefore survive, even when a mark moves. Repeating
gives a connected full anchor while decreasing the cost.

## A fixed stratum captures the unrestricted count

Choose a spanning tree of the tetrahedral dual graph of a sphere T.
The native Heegaard diagram on the boundary of a regular neighbourhood
of that graph has genus g=N+1. Its four-valent map M with marked curve
families has 3g vertices, 6g edges, and g+2 disk faces. The meridian of
each of the g non-tree faces meets three tracks, one per side. Cutting
on these meridians and shrinking their boundary circles recovers the
paired boundary dual of the stacked ball, including its halfedge
identifications. This determines T. [Native construction and inverse](../sphere-surface-map-encoding.md)

The embedded diagram has a linear-size ambient mesh. Take one dual
vertex ball per tetrahedron and one face tube per glued face. The four
attaching disks and six connecting tracks on each vertex ball have a
fixed tetrahedral template. Run the three side tracks through each tube
and add a middle meridian on the non-tree tubes. The remaining primal
edge handles and vertex balls have linear total boundary complexity,
by the six edge occurrences and four vertex occurrences per tetrahedron.
Use product subdivisions on the edge handles and cones on the final
spheres. This gives a surface mesh refining M of total size O(N).
One can replace this by the usual flag triangulation of M by bridging
each of its disk faces between the two charts as described above.

Choose a spanning tree of the 3g vertices of M. In the dual map retain
all vertices and just the edges not dual to the tree. The resulting H
has one disk face: the characteristic dual faces indexed by primal
vertices joined across the tree sides form a disk. Its boundary walk
sees all of H, which is therefore connected. Indeed no vertex of H
can be isolated, since the entire boundary of a primal disk face
cannot consist of tree edges unless that face has a spur; here M is
four-valent and its face walks turn between distinct darts. More
generally a tree cannot contain a nonempty closed reduced walk.
The retained map has e=6g-(3g-1)=3g+1 edges and g+2 vertices.
It is present in the flag mesh with O(N) total size.

Subdivide each H edge once. Call its new midpoints type B and the
old vertices type A. Put a type-D vertex in the unique open disk
face and cone its boundary to that vertex. This gives 2n triangles
for n=2e=6g+2. The dual edges opposite A and B form a single
alternating circuit around D. Orient and root the circuit to give
the numbering O_i,E_i above. The other matching pairs opposite
orientations and yields D_pi. Every type-B vertex has bipartite-map
degree two, so every cycle of pi has length two. The g+2 type-A
vertices give c(R pi)=g+2.

This precise chart embeds at cost O(N). Cut the old surface mesh
along the subdivided H. Its remaining chart is a disk of total
size O(N), with the new fan another disk chart on the same sides.
Bridge the charts by a disk prism on each side of the Heegaard
surface and reidentify vertical sides by their original gluing
times the interval. This gives the two surface products with
linear total complexity. Relative colouring and anchor connection
now give L(pi)<=KN for an absolute K.

To count fibres, pi recovers the bipartite one-face map; suppress
its type-B midpoints to get H. The omitted 3g-1 dual edges form
disjoint arcs in its cut disk. Distribute their 2(3g-1) ends over
the 2e boundary corners in cyclic order by a weak composition,
then pair them by a noncrossing matching. Splitting each corner
to a short interval accommodates arbitrarily many ends there.
Both choices together cost exp(O(N)). Reinsertion recovers the
embedded dual and hence M. Mark its two curve families, orientation
and any root at total exponential cost. The native inverse yields
at most one T per record. This proves S_N <= C^N |U_N|.

In the opposite direction a sphere with 2d tetrahedra allows at most
24 proper global colour assignments, by propagation from a single
tetrahedron, two shore choices, and 2^d subsets of its identity slots.
Once the slots are marked, picking one starting triangle numbers the
entire retained A,B circuit. Summing over d<=m gives the claimed
bound in terms of sphere counts. In particular, factorial entropy
from a family with total cost o(n log n) would force superexponential
sphere growth. The general construction reaches O(n log n) on typical
inputs. The required saving, or an upper bound on how many inputs
admit that saving, remains open.

A spanning-tree replacement can enforce trivalence as well. This gives
an equivalent test on conjugacy classes of one-cusp torsion-free
subgroups of the modular group. [Trivalent theorem](trivalent-one-face-universality-and-modular-subgroup-classes.md).
The [independent audit](audit-of-native-surfaces-and-separate-first-return-completions.md)
checks the native diagram and the marked dipole cancellation.

## From an unbounded subsequence to all sufficiently large sizes

For this sphere count an unbounded limsup of log(S_N)/N in fact
implies that log(S_N)/N tends to infinity. Here is a padding
argument independent of exact-size asymptotic enumeration. In one
chosen tetrahedron of any source replace its characteristic interior
by the same fixed relative triangulation with two disjoint closed
tetrahedra strictly inside as ports. Such a ball mesh can be made
once by refining a smaller interior tetrahedron and triangulating
the shell to the original four boundary triangles. This adds the
same absolute number b of tetrahedra to every source. An ordered
chain of r independently chosen j-tetrahedron spheres is assembled
by removing port interiors and gluing their spherical boundaries,
using disjoint ports at every interior piece. It triangulates S³
and has r(j+b-2)+2 tetrahedra.

To reach N use the last free port to take a connected sum with a
fixed padding sphere of size 5+3a+7c. Construct it by starting
with the boundary of a 4-simplex, then taking a connected sum with
a 5-tetrahedron sphere a times and a 9-tetrahedron sphere c times.
The join of two triangle boundaries is the latter sphere. The padding
increases the chain size by 3+3a+7c. Since every integer >=12 is
a sum 3a+7c, one can choose r=N/(j+b-2)+O(1) for fixed j and
all sufficiently large N.

Mark the connected-sum seams, the start and padding side, and the
constant-size relative template in each original piece with a
fixed alphabet. Cutting on the disjoint marked sphere boundaries
and replacing the template by its original tetrahedron recovers
the ordered list; attachment-face occurrences may be marked in
the template even if they were identified in the original table.
The number of possible marks on any N-tetrahedron output is
at most C^N for an absolute C independent of j. Hence
S_N C^N >= S_j^r. Taking liminf in N bounds log(S_N)/N from below
by log(S_j)/(j+b-2)-log C for every j. Taking j along an unbounded
logarithmic-rate subsequence proves the assertion. Thus a successful
thin superexponential construction along a subsequence in our
reduction would also give all-size superexponential sphere growth.
