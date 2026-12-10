# Sphere-producing subgroup extensions of a fixed planar hypermap

Let \(A,B\) be permutations of a set \(X\) of \(n=3p>0\) points. Write
\(c\) for number of cycles, including fixed points, and compose from right
to left. Assume \(\langle A,B\rangle\) is transitive and
\[
                     c(A)+c(B)+c(A^{-1}B)=n+2.                    \tag{1}
\]
There is a positive finite count using just these two permutations. Put
\(P=BA\). Pair its cycles in distinct pairs of equal length, and on each
pair choose a bijection reversing the cyclic orders. Use its inverse
in the other direction. This gives an involution \(I\) of \(X\).
Set \(\theta=B^{-1}I\). Keep \(I\) if every cycle of \(\theta\) has length
three. Give each pair of \(P\)-cycles one generator and label its two
cycles by that generator and its inverse, respectively. Let \(g_x\)
denote the resulting label at \(x\). Form the presentation
\[
       \Pi_I=\langle\text{one generator per cycle pair}\mid
                 g_xg_yg_z=1 \text{ for each }(x\,y\,z)
                                   \text{ of }\theta\rangle .     \tag{2}
\]
Let \(W(A,B)\) count the retained involutions with \(\Pi_I=1\).
Then the number \(S_N\) of unlabelled generalized sphere triangulations
with exactly \(N\) tetrahedra satisfies
\[
                        S_{48p}\ \ge\ \frac{W(A,B)}{192n}.         \tag{3}
\]
One may replace the group test by any *sufficient* triviality certificate
and still obtain a lower bound. The construction fixes the entire plane
diagram before making the choices in this sum. All successful inputs
already have a sphere ambient manifold. No sphere exterior or permutation
tangle has to be supplied afterwards.

## The plane diagram and its sister maps

Make two passages \(x,vx\) at each crossing \(x\), where \(v\) exchanges
them. Give the crossing the positive cyclic order
\((x_{\rm out},(vx)_{\rm out},x_{\rm in},(vx)_{\rm in})\).
Set the successor along each oriented parameter curve to be
\[
                      R(x)=vAx,\qquad R(vx)=Bx .
\]
This is a ribbon graph with \(n\) vertices and \(2n\) edges. Following
its face boundaries gives \(A\)-cycles, \(B^{-1}\)-cycles and alternating
boundary walks with two-step permutation \(A^{-1}B\). For example, a
positive outgoing halfedge arrives at a negative incoming halfedge at
\(Ax\) and turns to the positive outgoing one. Connectivity is
transitivity in (1); the Euler formula (1) makes its capped surface
\(S^2\). The \(R\)-cycles are its immersed parameter circles. Their
positive passages are the \(P\)-cycles since \(R^2|_X=BA\).
Self-crossings and repeated boundary incidences are allowed.

A sister map identifies two parameter curves pointwise. For the
candidate above its action on passages is
\[
                   s(x)=v\theta x,\qquad s(vx)=\theta^{-1}x .
\]
The preimages of a triple point are three distinct crossings precisely
when the \(\theta\)-orbits have size three. At a crossing one switches
between its two passages by \(v\); following \(vs\) on positive passages
visits the three sheets in cyclic order.

Here are the full registration conditions. The equation
\(sRs=R^{-1}\) is equivalent to both \(B\theta\) and
\(A\theta^{-1}\) being involutions. Both are fixed-point-free exactly
when \(s\) exchanges distinct \(R\)-cycles. Indeed a self-sister cycle
would be reversed, with its positive and negative passages exchanged.
This is a reflection of an even polygon through two edge midpoints.
It fixes an edge, equivalently \(sR\) fixes a passage. The restrictions
of \(sR\) to the two passage types are conjugate to the two stated
involutions. This also works for a two-passage circle when its two
intervals are treated as distinct. For another description,
\(B\theta=I\), while \(A\theta^{-1}=A I B\) is conjugate to \(I P\).
Both \(I\) and \(IP\) are fixed-point-free involutions exactly when
\(I\) reverses and exchanges distinct \(P\)-cycles: a reflection of
one cycle fixes a vertex or the midpoint of an edge. These are exactly
the choices in the sum. Advancing once from \(s(x)\) returns to
\(B\theta x=Ix\) on the positive half, so its generator label is the
inverse of the label at \(x\).

Orientable geometric realization is automatic for this construction.
Coorient every parameter curve to its left in the oriented plane
diagram. In a coherent parametrization of sisters their tangent
directions correspond; reaching that convention reverses one
parametrization in each pair since \(sR=R^{-1}s\). The two left/right
coorientation signs in the new convention are then opposite. At a
triple label the three sheets cyclically. On each sheet order the
traces of the next and previous sheets in that order. These are the
positive and negative passages at the corresponding crossing. Hence
the three oriented intersection signs are equal.

For clarity, these two checks give a global side assignment in
Johansson's realization criterion. Give each neighbouring push-off the
sign of its side under the specified coorientation. For the two
sheets \(U,V\) along a sister identification, opposite signs relative
to their coherently parametrized tangents are exactly the signs
induced by each other's sheet normals. At the endpoint of a double
arc at a triple, compare on \(U\) the transverse normals of \(V,W\)
and on \(V\) those of \(W,U\). Equal ordered intersection signs,
together with the opposite sister signs, identify the same side of
\(W\) along the corresponding arcs. This verifies the neighbouring
point identifications at all three crossings. Consequently all
generating identifications of neighbouring sides preserve the sign;
opposite sides of a curve cannot belong to one class. The orientable
thickening exists by the realization theorem.
[Vigara, §12, especially Theorem 38](https://arxiv.org/pdf/math/0407392#page=31)

## Sphere certification and the cost of forgetting labels

The thickening retracts onto the immersed sphere. Its diagram group
is (2): crossing a sister identification in one direction gives its
generator, the reverse direction gives its inverse, and going round
the three sheets at a triple gives the cyclic relator. The parameter
sphere contributes no fundamental group. If the presentation is
trivial the compact connected orientable thickening \(M\) has
\(H^1(M)=0=H_1(M)\). By duality and the exact sequence of
\((M,\partial M)\), \(H_1(\partial M)=0\), so every boundary component
is a sphere. Capping preserves the trivial group and gives \(S^3\)
by Poincaré. The plane diagram is connected and its faces are disks.
The triple orbits, double arcs, faces and capped complementary balls
give a filling Dehn sphere. This uses the *whole* group; vanishing
first homology alone proves the boundary assertion.
[Vigara, §§14.2–14.3](https://arxiv.org/pdf/math/0407392#page=39) ·
[Lozano and Vigara, §4, triple relators](https://arxiv.org/pdf/1404.1657#page=8)

Take the dual cubulation, one cube per triple, gluing its squares along
the double arcs by their four incident sectors. Its three mid-squares
at each cube give back the original immersed diagram after
normalization. Subdivide each cube by its complete flags into 48
tetrahedra. In the resulting generalized triangulation the vertices
have ranks zero through three and every tetrahedron has four distinct
ranks. An assignment of ranks in one tetrahedron forces it in all
others by face adjacency. At most 24 assignments exist. Given the
ranks, the face tables assemble all flags terminating at the same
cube and identify their boundary flags. In particular the square
maps, including repeated incidences, are recovered. Normalization
of the cube mid-squares then recovers the unlabelled plane diagram
and its full sister registration. For a fixed plane diagram the
choice of image of one directed edge and one side determines an
isomorphism: following its rotations visits the connected graph.
There are at most \(8n\) such images. Any two inputs counted for the
same cube diagram give such an identification on the fixed domain,
and \(vs\) then determines \(\theta\). This proves (3). Fixed derived
subdivision gives an ordinary simplicial version after an absolute
size rescaling, with at most 24 choices of ranks at each further step.
[Cubulations and filling Dehn surfaces](https://arxiv.org/abs/0707.3226)

Concretely, (2) permits free and cyclic reduction and elimination of a
generator occurring just once in a relator. Substitute its solved
word in every remaining relator. If one generator survives, the order
of the group is the gcd of the remaining integer exponents, with
zero meaning infinite cyclic. These are exact operations on the
presentation. Other residual presentations may still be trivial.
In particular a relator \(u g u^{-1}\) kills \(g\) regardless of what
other choices were made in \(u\). Identical signed relators at distinct
triple points supply just one group constraint.

## The subgroup count

The three permutations \(I,\ J=A\theta^{-1},\ \theta\) give the
two involutions and the order-three generator of \(C_2*C_2*C_3\).
They recover \(A=J\theta,\ B=I\theta^{-1}\). Thus these are transitive
actions with prescribed action of two *words* on the fixed diagram.
All three factors act freely, so the point stabilizer is a torsion-free
index-\(n\) subgroup. Its free rank is \(1+2n/3\) by the Euler
characteristic. The stabilizer is distinct from the group (2), which
tests the topology after filling. Isomorphic actions on this fixed
labelled pair differ by its simultaneous centralizer; a commuting
permutation is determined by the image of one point by transitivity.

If \(m_\ell\) is the number of \(\ell\)-cycles of \(P\), there are no
candidate involutions when some \(m_\ell\) is odd. Otherwise the
number before the triangle and group tests is exactly
\[
          K(P)=\prod_{\ell:m_\ell>0}
                (m_\ell-1)!!\,\ell^{\,m_\ell/2}.
\]
In particular, with \(I\) uniform on these choices, (3) has numerator
\(K(P)\Pr(\theta\text{ has type }3^p,\ \Pi_I=1)\), taking the group test
only on the indicated cycle type. No signed terms cancel. The target
is a sequence of planar pairs on which the *surviving* log count
divided by \(n\) is unbounded.

## Six tetrahedra per triple and two small Heegaard genera

For the alternating diagrams above one can strengthen (3) to
\[
                          S_{2n}\ge W(A,B)/(192n).                \tag{4}
\]
Label the three coordinates of the cube for a triple \((x,y,z)\) by
the corresponding three sheets. Set each coordinate sign by its sheet
normal. Along a double arc the two continuing normals agree at the two
ends. For the two endpoint cubes to have the same rank on an entire
glued face, the sign of the omitted third sheet on that face must also
agree. Along one directed parameter curve the sign of crossing the
third-sheet trace at successive crossings alternates, since \(R\)
exchanges the two passage types. At the far end of the arc one must
look *backwards* into the same arc. The two sign reversals give the
same sign. Thus the cube-vertex rank, the number of positive coordinates,
agrees across all faces. Triangulate each cube by its six monotone
coordinate chains. Each square receives its diagonal from minimum to
maximum, compatibly on the two sides. This proves the size in (4).
For the inverse, a rank assignment to the vertices is still determined
by one tetrahedron. The \(03\) edges are exactly the interior long
diagonals of the original cubes. Their six tetrahedral occurrences and
the gluings across faces containing the diagonal recover each cube prior
to gluing its boundary. Face self-adjacencies do not interfere. The
same \(24\cdot8n\) bound applies.

Here is a concrete face table, including its bits. At \(x\) write the
coordinates in order \(x,\theta x,\theta^{-1}x\). For the face
perpendicular to the third coordinate take \(d=Ax\) on bit zero and
\(d=B^{-1}x\) on bit one. Glue to the cube containing \(d\), sending
the three coordinates in that order to \(d,\theta^{-1}d,\theta d\),
respectively, preserving coordinate bits. The outgoing positive
passage at \(x\) continues as a negative passage at \(Ax\); the
backward positive passage reaches the negative one at \(B^{-1}x\).
The other continuing sheet comes from its sister. These two continuing
coordinates and the common omitted sign specify the table. In reverse
the new face is indexed by \(\theta^{-1}d\); the two face mate maps
\(\theta^{-1}A,\theta^{-1}B^{-1}\) are fixed-point-free involutions.
This builds a cubical pseudomanifold before the group test, and makes
every vertex link an explicit closed orientable surface. Edges cannot
be reversed because their endpoint ranks differ.

There is a smaller topological certificate for low values of
\(c(A^{-1}B)\). Suppose all true cube vertices have sphere links, so
that the closed complex is a three-manifold. Let \(V_i\) be the number
of vertices of rank \(i\). The link triangles at rank zero and rank
three form two systems of closed triangulated surfaces, with \(p\)
triangles in each system. Their vertices correspond to the \(A\)-faces
and \(B\)-faces of the plane diagram: at the negative extreme the
sector uses a negative incoming and a positive outgoing halfedge, and
at the positive extreme it uses a negative outgoing and a positive
incoming halfedge. Equivalently, the face table glues the extreme
triangles by the involutions above. Therefore
\[
          2V_0=c(A)-p/2,\qquad 2V_3=c(B)-p/2 .
\]
There are \(p+2\) cube vertices in all: the graph on the normalization
has \(n\) crossings, \(2n\) edges and \(n+2\) disk faces; the dual
cubulation has \(n+2\) edges, \(3p\) squares and \(p\) cubes.
Euler characteristic zero gives the claim.

In the six-tetrahedron subdivision, regular neighbourhoods of the two
complementary two-colour graphs form a Heegaard splitting. Indeed the
linear function zero on one pair of ranks and one on the other
has a quadrilateral middle section in each tetrahedron. Its sublevel
and superlevel retract as regular neighbourhoods onto the respective
graphs. Each graph is connected: any path across adjacent tetrahedra
encounters a vertex of the chosen colour pair in each common face.
The genera for the pair \(01\mid23\) and the pair \(03\mid12\) are,
respectively,
\[
         g_{01}=V_0+V_3=\frac{c(A)+c(B)-p}{2},\qquad
         g_{03}=1+p-(V_0+V_3)=\frac{c(A^{-1}B)}2 .               \tag{5}
\]
For the first equality of genera the two graphs have \(c(A)\) and
\(c(B)\) edges (the extreme edges of the cubulation), and their vertex
counts sum to \(p+2\). For the second use the \(p\) long diagonals
and (1).

In particular if \(c(A^{-1}B)=2\), then **a legal pairing produces
\(S^3\) if and only if the integer abelianization of (2) vanishes**.
For the forward implication use sphere homology. Conversely, vanishing
homology forces the boundary of the orientable thickening to consist
of spheres by the same duality argument as above. Since the diagram
is connected its disk regions give the completed manifold. By (5)
it has a genus-one splitting and its group is cyclic, so trivial
abelianization kills the entire group. At general \(c(A^{-1}B)\),
(5) bounds the required number of generators of the filled manifold.
Neither low genus nor the count before the group test is an abundance
estimate for spheres.

## An explicit graph subgroup that certifies the sphere

A second test keeps the geometry of two free groups visible. Construct
the bipartite plane graph \(\Gamma\) with a vertex for each \(A\)- and
each \(B\)-cycle, and an edge \(x\) between the cycles containing \(x\).
Its rotations at the two parts are opposite in convention, so its faces
are the \(A^{-1}B\)-cycles. Construct another bipartite graph \(G\):
on the two sides take the orbits of \(\langle A,\theta\rangle\) and
\(\langle B,\theta\rangle\), and put one edge between the containing
orbits for each \(\theta\)-triple. There is a graph map
\[
                  \Phi:\Gamma\longrightarrow G,\qquad
                          x\longmapsto [x]_\theta
\]
sending exactly three edges onto each edge. Direct all edges from the
\(A\)-side to the \(B\)-side. Check the rank-0 and rank-3 links, one
per vertex of \(G\). On an \(A\)-side orbit \(O\) the link is a closed
orientable connected surface of Euler characteristic
\(c(A|_O)-|O|/6\); use \(B\) on a \(B\)-side orbit. This follows by
counting its \(|O|/3\) triangles and \(|O|/2\) edges in the face table.

**If all these extreme links are spheres**, a legal extension gives
\(S^3\) if and only if
\[
             \langle\!\langle
             \Phi_*\pi_1(\Gamma)\rangle\!\rangle_{\pi_1(G)}
                         =\pi_1(G).                               \tag{6}
\]
Ordinary surjectivity is a sufficient subgroup test; it can be checked
by folding a labelled graph. Infinite-index subgroups can still satisfy
the normal-generation test in (6).

To prove this, the graph of the long diagonals in the actual complex
is \(G\). After capping its spherical links, its regular neighbourhood
is a handlebody with group \(\pi_1G\). On the other side, truncate the
rank-1 and rank-2 vertices before filling them. Each truncated vertex
contributes its link times an interval, and the \(12\) edges supply
1-handles. This is a compression body; cutting the 1-handles across
their meridian disks recovers the products (and balls for sphere ends
already filled). In reverse, from its positive boundary the disk
boundaries give all the 2-handle relations, up to spherical caps.
This computes the group of the compact thickening even when some
middle links have positive genus.

The \(12\) edges correspond to the faces of \(\Gamma\). For such a
face \(f\), its meridian visits the quadrilaterals of the Heegaard
surface in the cyclic order of the sides of \(f\). A side \(x\)
visits the monotone tetrahedron with the corresponding mixed edge
and the long diagonal of cube \([x]_\theta\). The corner between
successive sides turns at their common \(A\)- or \(B\)-vertex.
Thus its word in \(G\) is exactly \(\Phi(\partial f)\), up to basepath
and orientation, also when a face visits the two sides of a bridge.
Since \(\Gamma\) is cellular in a sphere these face words normally
generate \(\pi_1\Gamma\). Van Kampen gives the quotient in (6).
If it is trivial the remaining boundary links are spheres by duality,
so capping gives the claimed \(S^3\). This proof never cones a
positive-genus link to compute the group.

The group test has a short presentation. For
\(g=b_1(G)=c(A^{-1}B)/2\) (use the extreme sphere Euler formulas),
choose a spanning tree of \(G\). In all face words together each of
its \(g\) non-tree edges occurs six times, three lifts with two sides
each. The full set of relations therefore has \(6g\) letter occurrences
after contraction and before free reduction, independently of \(p\).
Also \(\chi(\Gamma)=2\chi(G)\), so \(b_1(\Gamma)=2g-1\).

For \(g=1\) both graphs are unicyclic and (6) just asks for the winding
of the unique \(\Gamma\)-cycle on the unique \(G\)-cycle to be \(+1\)
or \(-1\). Its absolute value is at most three: orient a cycle edge
of \(G\) and count its three preimage edges with signs on the simple
source cycle. Consequently in the class \(c(A^{-1}B)=2\) the test on
(2) can even be made using just \(H_1(-;\mathbb F_2)\) and
\(H_1(-;\mathbb F_3)\). If both vanish, mod-two duality first makes
all boundary components spheres. Then (6) gives a cyclic group whose
order is the absolute winding, with zero denoting infinite cyclic.
Among zero through three only one survives both field tests.

There is also a local sufficient criterion at arbitrarily large \(g\).
Take \(G\) to be a dipole with two vertices and \(p\) parallel edges.
Equivalently both extreme triangle surfaces are connected spheres.
Index the \(p\) edges by the triples. Form an auxiliary graph on these
indices, joining \(i,j\) if some lift of \(i\) and some lift of \(j\)
are parallel between the same two vertices of \(\Gamma\). The resulting
two-edge cycle projects to \(e_i e_j^{-1}\). If the auxiliary graph is
connected, these relations normally kill all \(p-1\) generators of
\(\pi_1G\), giving a sphere with no further group test. Each edge label
has only three lifts. A high-degree vertex of this auxiliary graph can
therefore share at most three actual pairs of endpoints with its
neighbours, a constraint relevant when arranging the lifts in the plane.

One can start this construction from the links. Choose two oriented
sphere triangulations with \(p\) triangles each, identify their triangle
index sets by a chosen bijection, and register the three corners of each
pair with opposite face rotations. Take their vertex rotations as \(A,B\)
in the conventions above, on the resulting \(3p\) names, and their face
rotations as \(\theta^{-1},\theta\) respectively. In the permutation
convention a vertex rotation \(D\) and a face rotation \(T\) describe
side pairings by the involution \(DT\). Thus both required involutions
are supplied by the sphere links themselves. Construct \(\Gamma\)
with its specified rotations and test (1) and transitivity. If its
parallel lifts connect the labels, this is a sphere-producing family
of **bijections between triangular face sets**. The plane condition
uses \(A^{-1}B\); reversing a single local rotation in that test can
change the genus.

The dipole is a way to check the group mechanism. Its \(01\mid23\)
splitting has genus two for every size by (5), which limits its use
for abundance. In fact both colour splittings must have growing
complexity in an unbounded-rate construction. The quadrilateral
Heegaard surface meets every tetrahedron in one quadrilateral and
every triangular face in one arc. Its quadrangulation, together with
the ranks in each square, recovers the tetrahedra and their face
pairings. A genus-\(h\) surface map with \(O(n)\) edges can be
encoded in \(O(n+h\log(h+1))\) bits by contracting a primal spanning
tree and deleting a dual spanning tree; the remaining \(2h\) edges
hold the unmatched endpoint permutation. Thus a fixed-genus source
cannot supply the desired growth. In particular (5) directs the
search **within the connected planar normalization class** to growing
numbers of extreme components and growing cycle rank in \(G\). At
positive normalization genus the facial words give a different
criterion, and both splittings can grow with just two extreme vertices.
[Surface-map count](../surface-map-heegaard-embedding-cost.md) ·
[Sphere dipoles with growing genus](high-genus-normalizations-in-sphere-dipoles.md)

Here is a positive criterion that works on arbitrary connected
bipartite incidence graphs \(G\), allowing both of those quantities
to grow. Supply a triangulated sphere for each vertex, one distinct
triangle slot per incident edge. Give matched corners of a shared
slot three names, using opposite face rotations on the two parts.
These supply \(A,B,\theta\) as above. In the graph \(\Gamma\) start
with the actual vertices of each supplied sphere. Whenever two of
the three lifts of an edge share an endpoint (possibly after earlier
identifications), identify their other endpoints. If all local
vertices at each vertex of \(G\) merge by these folds, the folded
graph is \(G\). Thus once the connected plane condition (1) holds,
the output is \(S^3\). This does not require a single triangle class
to have a name in the final triangulation.

For instance, suppose at each of the two ends of an edge its slot
triangle has a repeated vertex. If the two corresponding pairs of
equal corners are *different* pairs among the three names, then two
folds identify all three lifts of that edge. If this holds at every
edge, the three vertices of each slot triangle merge, hence all
vertices in each connected sphere link merge. Such local data exist
at every positive even vertex degree: start with two disks, each a
triangle \((a,a,b)\) with its two \(ab\) sides identified, and join
their boundary loops by a cylinder of any number of layers. Split
each layer between one-edge boundary circles by one diagonal into
two triangles. Each added layer gives two triangles and all slots
have a repeated vertex. Across two slots there are opposite-order
registrations matching different repeated pairs. This supplies the
group certificate independently of the cycle rank of the incidence
graph; the cyclic orders still have to make \(\Gamma\) planar. In
particular arbitrary high-degree subgroups passing the local fold
test do not yet give a sphere count.

A partial registration may already suffice: if the pasted slots of
a partial bijection force all vertices in each local sphere to merge,
these identifications persist under every completion. Any completion
with connected plane \(\Gamma\) therefore produces a sphere. This
separates an actual reusable group certificate from the remaining
problem of counting planar registrations and erasing names.

## What happens for an original vertex link

Take an oriented one-vertex \(t\)-tetrahedron manifold triangulation.
Subdivide each tetrahedron into its four barycentric corner cubes.
In the cube at corner \(i\), label its three mid-squares by the other
three vertices. The square labelled \(w\) is the corner \(i\) of
the quadrangulated triangle of the vertex link at \(w\). These squares
glue to exactly the vertex-link sphere. Within each link triangle the
plane diagram is the two midlines in each of the three corner squares.
It therefore depends on the unlabelled oriented link alone. The
parameter circles correspond to directed edge germs; the two sisters
at an original edge of degree \(d\) have \(2d\) passages apiece.
Generalized link triangles can have repeated vertices; the corresponding
circles can self-intersect. There are \(p=4t\) triples. The triple in
corner cube \(i\) reads the face opposite \(i\); the two tetrahedral
sides give copies of the same relator up to cyclic order and inversion.

More precisely, coorient each curve toward its link vertex. A positive
crossing in an oriented link triangle has label \((i,j,k)\), where it
runs from the curve at \(i\) to the curve at \(j\). \(B\) rotates
\((i,j,k)\) to \((j,k,i)\), and \(A\) crosses the side \(ik\) to
\((l,i,k)\). Put \(E=B^{-1}A\), a fixed-point-free side involution.
For *any* legal extension of this oriented diagram, \(B^3=\theta^3=
(B\theta)^2=1\). These are the \((3,3,2)\) rotation-triangle relations
of \(A_4\). The action is free on each orbit: every element of order
two is conjugate to the fixed-point-free \(B\theta\), and every subgroup
of order three is conjugate to \(\langle B\rangle\). Thus its orbits
are twelve-dart tetrahedra. The involution \(F=B^{-1}EB\) crosses
\(ij\) to \((j,i,l)\). It satisfies \(F\theta F=\theta^{-1}\):
substitute \(A=BE\) in \((A\theta^{-1})^2=1\) and use
\(\theta^{-1}B=B\theta B^{-1}\).
It pairs distinct \(\theta\)-triples since a reversing involution of a
single triple would fix a dart. The triples are the tetrahedron faces;
\(F\) pairs their three corners in opposite cyclic order. The induced
link side pairings recover precisely the prescribed \(E\). This
recovers the one-vertex tetrahedral face table. Conversely any oriented
one-vertex manifold table with that registered link gives these
permutations by the corner cubes. In particular the alternating family
already includes the full one-vertex sphere growth question. The
freedom to choose a general planar hypermap allows other local surfaces
besides these tetrahedral orbits.
[One-vertex reduction and fixed-link counts](../sphere-filling-growth.md) ·
[Corner, edge-germ and relator verifier](verify_vertex_link_johansson_darts.py)

## Finite checks and the remaining count

The small census below allows every planar pair and divides by
isomorphisms of the entire unoriented plane diagram, including its
sister maps. Its size parameter \(n\) counts diagram crossings.
These figures count immersed diagrams; distinct diagrams need not
always give distinct unmarked monotone triangulations.

| \(n\) | Distinct alternating diagrams with a legal extension, counting the extension | Certified sphere | Remaining |
|---:|---:|---:|---:|
| 6 | 5 | 3 | 2 |
| 12 | 257 | 181 | 76 |

At \(n=12\), 179 underlying plane diagrams have one sphere completion
and one has two. Both completions of that diagram survive forgetting
every marking: the degree-12 fixture in the native verifier gives two
distinct Regina isomorphism signatures, each a closed 24-tetrahedron
\(S^3\). All 76 other extension classes have a nonzero homomorphism of
(2) to a cyclic group of order 2, 3 or 5. At \(n=6\) native reconstruction
also checks the distinction between a closed nonsphere and a thickening
with nonspherical boundary. Independently assembling every degree-12
typed action in Regina gives 181 sphere diagrams, 26 closed nonsphere
diagrams and 50 diagrams with nonspherical boundary, up to full
unoriented diagram isomorphism. Across all typed actions the sphere
outputs have 173 distinct unmarked triangulation signatures. Of the
181 sphere diagrams, ordinary subgroup surjectivity in (6) holds in
177. The remaining four have a proper subgroup with full normal
closure. Thus replacing normal generation by ordinary surjectivity
already loses sphere inputs at this size.
[Permutation census and isomorphism tests](verify_alternating_johansson_pairs.py) ·
[Independent cubical construction and sphere recognition](verify_johansson_cube_fillings.py)

The asymptotic issue is the multiplicity on a *single* fixed plane
diagram. Formula (6) permits searching for it by grouping the edges
of a plane graph in threes and requiring normal generation, with the
two explicit extreme-link sphere tests. The finite census establishes
genuine multiplicity on one diagram. It does not bound this multiplicity
from below as \(n\) tends to infinity.

The slot experiment on many copies of each extreme sphere prices the
component symmetries explicitly. It gives an integer potential for
folding and an unsigned sum over registrations that remain planar at
every step. [Fold potential and positive count](fold-potential-and-positive-count-for-sphere-link-slots.md)
