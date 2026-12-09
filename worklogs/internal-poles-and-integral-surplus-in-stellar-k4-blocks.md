# Internal poles and the integral surplus of altered K4 blocks

Let G be a connected quartic facet-pairing graph on N vertices. Replace
each vertex by K4, assigning its four external incidences to four
different K4 vertices. Call the resulting graph G*. Consider an arbitrary
valid closed orientable face table T on G*, with 4N tetrahedra. The
internal affine face maps are not assumed to be stellar maps.

At each tetrahedron in a block, call the corner opposite its external
facet its pole. A vertex of the block is *internal* if none of its corner
occurrences lies in one of the four external facets.

**Pole dichotomy.** A block has an internal vertex precisely when all six
internal face maps identify their two respective pole corners. In a valid
manifold this block is the canonical stellar subdivision of a parameter
tetrahedron. In particular every genuinely altered block has no internal
vertex: each of its four poles is identified to an external-facet corner.

To prove this, any internal vertex can contain only pole corners. A pole
lies in all three internal faces of its tetrahedron. Every adjacent face
map must therefore take it to the adjacent pole. Connectedness of K4
forces all four poles into this one vertex and forces all six maps to
preserve poles. Conversely these conditions isolate that vertex from
every external facet.

Its link consists of four triangles with dual K4. It must be S2, since
the vertex has no external occurrence through which a later gluing could
repair its link. This spherical link has four vertices by Euler
characteristic. No link vertex can have degree one or two: its dual
boundary walk would give a loop or a parallel pair in K4. Thus all four
link vertices have degree three. The four triangular dual face walks
are exactly the four triangles of K4, each once, so the link is the
tetrahedral boundary. Coning it recovers precisely the four tetrahedra
of the block, with their internal face maps. This proves the assertion
relative to the four external facets.

The last statement uses a parameter tetrahedron. Its boundary vertices
or edges may acquire identifications in the full table; they need not be
globally distinct. Replacing its stellar subdivision by the parameter
tetrahedron is still a homeomorphism relative to the parameter boundary,
so it passes through all those outside identifications.

**Exact contraction.** If k blocks are altered, all other blocks can be
contracted simultaneously. This gives a triangulation of the same
manifold with N+3k tetrahedra. At k=0 the result is a face table on the
original graph G. Hence a sphere completion of G* with an internal pole
in every block is exactly a stellar encoding of a sphere completion of
G. Alternative sphere hosts on G* must use blocks with no internal pole.

**Simplicial rigidity.** If T is an honest abstract simplicial
3-manifold, every K4 block is canonical. Consequently an honest
simplicial S3 completion on this exact graph already contracts to a
generalized S3 face table on G. It cannot newly realize a guest graph
which has no sphere face table.

Here is an elementary proof. The four block tetrahedra give four
distinct 4-element vertex sets, pairwise intersecting in exactly three
vertices. Write the first two as S union {a} and S union {b}, where
|S|=3. No third tetrahedron can contain S: in an abstract simplicial
manifold, the face S already has its two incident tetrahedra. A third
4-set meeting each of the first two in three vertices must consequently
be (S minus {s}) union {a,b}, for some s in S. The fourth has the same
form with a different omitted element t. Thus all four tetrahedra are
four distinct facets of the same 5-set S union {a,b}. Their common
intersection is a single vertex c. Each of the six internal faces
contains c, and the remaining face of every block tetrahedron is
opposite c. The four link triangles at c form a closed tetrahedral
sphere. Since a manifold vertex link is connected, there are no other
tetrahedra at c. The block is its complete stellar star.

This argument needs the honest simplicial intersection property.
Generalized tables can have different physical faces or tetrahedra
with the same global vertex sets, so the 4-set argument does not apply
to them. Such identifications are therefore necessary for a genuinely
noncanonical repair on the exact graph G*. The contracted guest table
need not itself be an abstract simplicial complex.

There is also an integral refinement of the projected short-cycle test.

**Integral surplus.** Suppose T is an integral homology sphere and has
k altered blocks. Then G has an integral cycle-lattice spanning family
of at most N+1+3k closed walks whose total length is at most 6N. Each
guest edge occurs at most three times across this entire family. At k=0
the family is an integral basis. For k>0 no claim is made that some
N+1 of these walks form an integral basis.

Choose one radial edge at each canonical block. Its internal centre is
private, so these chosen edges form a forest. They extend to a primal
spanning tree in which each centre is a leaf: deleting the other radial
edges does not disconnect the primal graph, since the tetrahedral
boundary supplies paths between all four outer corners. The meridians
of edges outside this tree form an integral basis of the cycle lattice
of G*, as in [the native integral-basis proof](../three-occurrence-integral-bases.md).
There are 4N+1 such meridians.

For each canonical block, exactly three radial meridians remain in this
basis. They are three triangular cycles of its K4, an integral basis of
that block's internal cycle lattice. Project G* to G by contracting each
K4. These 3(N-k) meridians project to zero. The remaining N+1+3k
meridians still span the integral cycle lattice of G, since graph
contraction is surjective on integral first homology. Discard zero
projections if necessary.

Only external seams contribute to a projected walk's length. G has 2N
edges, and each corresponding triangle seam has three physical edge
occurrences. Each such occurrence belongs to at most one meridian in
the selected family. Thus the total projected length is at most 6N and
the occurrence bound at each guest edge is three, including repeated
edge names and self-pairings.

Over F2, projecting all meridians and decomposing their closed walks into
simple circuits yields a cycle basis of total length at most 6N. The
integral conclusion above retains more information: only the 3k
noncanonical surplus is left after the canonical local cycles have been
removed. Independence of a selected subset over F2 does not upgrade it
to a unimodular subset over Z.

This is a local reconstruction restriction, not a lower-bound family or
a bound on all sphere tables. It identifies where a positive alteration
must act: every new block must transfer all of its pole incidences to
the seam boundary, and its remaining contribution is charged in the
integral spanning family. No small census is used.
