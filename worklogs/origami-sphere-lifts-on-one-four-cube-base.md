# Sphere lifts on one four-cube base from arbitrary square-tiled surfaces

Let \(p,q\) be transitive as a pair of permutations on \(d\) sheets. One
fixed four-cube base gives a face table with exactly \(24d\) tetrahedra.
It gives \(S^3\) precisely when the returns of \(p,q,[p,q]\) normally
generate the sheet stabilizer in the free group of rank two. Thus every
positive origami that passes this test gives an actual sphere triangulation
at the same linear cost, including origamis whose underlying surface has
positive genus. At most 576 simultaneous-conjugacy classes of inputs give
one unmarked triangulation. This constant applies to arbitrarily sparse
subsets of the successful pairs.

## The six faces

Use the third base in the [degree-twelve graph-word census](verify_proper_johansson_cover_bases.py).
Its permutations on the twelve cube corners have the following image
tables, and its triples are consecutive blocks of three in cyclic order.

| Table | Zero-based images |
| --- | --- |
| \(A\) | \(6,11,5,7,0,10,4,9,1,3,2,8\) |
| \(B\) | \(6,3,5,1,0,9,10,2,11,7,4,8\) |

In the graph free group \(F(a,b,c)\), give the generators sheet actions
\((p,1,q)\). One base face reads \(b^{-1}\). All \(d\) lifts of that
face kill the \(b\)-steps in the covering graph, leaving the stabilizer
of the transitive \(F(a,c)\)-action. After this deletion the six local
words, up to conjugacy and inversion, consist of the identity, two copies
each of \(a,c\), and one copy of their commutator. The computation uses
the actual square rotations and has no assumption on the permutations.
Conjugating or inverting a base word preserves the normal closure of all
its first returns, by transporting the initial sheet and reversing the
path when necessary. This gives exactly the claimed group.

Every extreme vertex link is a lifted copy of a base sphere. The face
quotient is the fundamental group of the compact manifold obtained by
truncating the other vertices. If it is trivial, its boundary consists
of spheres by duality and capping gives \(S^3\). Conversely deleting
balls from an \(S^3\) filling preserves simple connectivity. This test
uses all facial returns even when the lifted cube mid-surface has genus.
The underlying square-tiled surface, formed by gluing squares to their
\(p\)- and \(q\)-successors, gives the same test by compressing its
horizontal and vertical curves. [Face quotient in arbitrary genus](high-genus-normalizations-in-sphere-dipoles.md#which-group-to-count-in-positive-genus) ·
[Compression on a square-tiled surface](../positive-origami-sphere-transfer.md)

To forget the map, fix one source tetrahedron. Its target has 24
possibilities and the vertex bijection has 24. Each choice propagates
across the connected face table. Restriction to the graph of long
diagonals recovers the covering of the base graph, hence \(p,q\) up to
simultaneous conjugacy. The explicit lifting procedure uses all \(24d\)
original tetrahedra. [Face-table construction and checks](verify_origami_johansson_lifts.py)

## Directed polygons and the first singular edges

Take one oriented polygon for each cycle of \(q\). Give side \(j\)
the direction from corner \(j\) to corner \(qj\). For each cycle of
\(p\), identify all of its sides in the direction of their arrows. Call
the resulting two-complex \(X\). The corners that become one vertex
are precisely an orbit of \(p\) and \(h=qpq^{-1}\), since a side
identification joins its tails by \(p\) and its heads by \(h\). At such
a vertex the link has a vertex per incident incoming or outgoing edge
germ and an arc per corner. It is the bipartite graph of the cycles of
\(p,h\) on that orbit. The two endpoint rotations along an identified
edge use the order prescribed by \(p\) with opposite signs at its ends.

If all these vertex links are planar **with their prescribed rotations**,
the sphere test becomes \(\pi_1(X)=1\). To see this, cut the punctured
torus along the \(p\)-direction. Each component of the lifted three-holed
sphere has cuffs given by the cycles of \(p,h^{-1}\), and their product
on one orbit. Capping its cuffs gives exactly the closed ribbon surface
of that link. Gluing back the cut direction after killing the \(p\)- and
commutator returns gives a graph of these capped surfaces with trivial
edge groups, with one edge per \(p\)-cycle. For planar links the vertex
groups are trivial. A \(q\)-return crosses the edges in exactly the order
of the corresponding polygon boundary. Attaching these last disks
therefore presents \(\pi_1(X)\). This also describes a direct sufficient
construction by specifying directed polygon sides and their cyclic
orders, then checking local planarity and simple connectivity.

For \(p^2=1\) each link graph is a path or an even cycle. Its prescribed
rotations give a sphere after capping, and \(X\) is itself a compact
connected surface. The links are intervals or circles because side
orbits of sizes one and two give boundary and interior edges.
Consequently the three-dimensional output is \(S^3\) exactly when
\(X\) is a disk or a sphere. At a length-three orbit of \(p\), three
polygon sides meet along the same edge. The polygon criterion continues
to apply when the local ribbon surfaces are spheres.

Here is an exact positive count. Suppose \(p\) consists of \(m\)
transpositions, so \(d=2m\) and \(X\) is closed. Mark one sheet. On a
spherical \(X\), orient the surface to agree with the root polygon.
Colour each face according to whether its assigned boundary orientation
agrees with that surface orientation. Across every edge the two faces
have opposite colours since their assigned arrows agree along the edge.
The dual is a bipartite planar map rooted at the directed edge from
the root face through the marked side. Conversely its root fixes the
bipartition. On the dual polygons orient the two classes oppositely,
take the oriented face successors as \(q\), and exchange the two sides
of each edge by \(p\). These operations are inverse up to rooted
isomorphism, including repeated vertices on a face.

The number of sheet-rooted sphere actions in this sector is therefore
\[
             R_m=\frac{3\cdot 2^{m-1}}{(m+1)(m+2)}\binom{2m}{m}.
\]
At least \(R_m/(1152m)\) distinct unmarked sphere triangulations result
on \(48m\) tetrahedra. The checker recovers \(1,3,12,56\) rooted sphere
actions for \(m=1,2,3,4\). The map count has exponential rate eight per
edge. [Bernardi, Collet and Fusy, rooted bipartite map series, p. 2](https://monge.univ-eiffel.fr/~fusy/Articles/bijplanegraphs.pdf) ·
[Independent polygon and native checks](verify_origami_johansson_lifts.py)
