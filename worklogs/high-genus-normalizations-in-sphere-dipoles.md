# Sphere dipoles with connected normalization of growing genus

For every \(r\ge1\), at least \(6^{r-1}/4\) unlabelled generalized
triangulations of \(S^3\) with \(24r+12\) tetrahedra have the following
description. Their cubes all have the same two extreme vertices. The
three mid-squares in each cube continue across its faces to form one
immersed orientable surface of genus \(2r-2\). The triangulations have
just eight true vertices. This genus is the largest possible at this
cube count for a connected normalization in a cubulation containing an
embedded cube. Together the two extreme vertex links recover all six
possible axis identifications at each splice. A two-cube increase extends the
exponential count to every even cube count at least six.

## Which group to count in positive genus

Use the square pairings of the [permutation construction](planar-permutation-extensions-for-johansson-spheres.md#an-explicit-graph-subgroup-that-certifies-the-sphere).
Start with oriented triangulated sphere links at the vertices of a
connected bipartite graph \(G\), one triangle per incident edge. Register
opposite triangle rotations across each of its \(p\) edges. There are
\(3p\) corner names. Let \(A,B\) be the resulting vertex rotations, and
let \(\Gamma\) have a vertex for each cycle of \(A\) or \(B\) and one edge
per matched corner. Its ribbon faces are the cycles of \(A^{-1}B\).
The map \(\Phi:\Gamma\to G\) sends each corner edge to its triangle
slot. The capped ribbon surface is the normalization of the cube
mid-squares. It can have \(k\) components and total genus \(h\).

For every such registration the precise sphere test is
\[
  \pi_1G\big/
  \langle\!\langle\,\Phi(\partial f):
              f\text{ a ribbon face of }\Gamma\,\rangle\!\rangle=1.       \tag{1}
\]
Connect the boundary words to one basepoint of \(G\) by any paths.
To see (1), subdivide the \(p\) cubes into \(6p\) monotone tetrahedra.
The long diagonals give the graph on ranks 0 and 3. Its neighbourhood
is a handlebody since the extreme links are spheres. Truncate the
rank-1 and rank-2 vertices on the complementary side. Their link
surfaces times intervals are joined by one-handles along the edges of
ranks 1 and 2. Viewed from the common splitting surface, the meridians
of these handles give the two-handle attaching curves. Following a
meridian goes around one actual ribbon face and reads its corner
labels in \(G\), also across repeat visits. Van Kampen now gives the
left side of (1) as the group of the compact truncated manifold.
If this group is trivial, duality and the homology sequence of the
boundary give zero first homology on every boundary surface. These
surfaces are orientable and hence spherical. Capping gives \(S^3\)
by the Poincaré theorem. Conversely truncating vertex balls in
\(S^3\) preserves its trivial group.

In a positive-genus component the face boundaries leave the surface
group when imposed on its ribbon graph. Consequently (1) must retain
the facial words. Normal generation by the images of *all* graph
loops alone no longer certifies the sphere. In particular a set of
already registered **faces** whose images normally generate \(\pi_1G\)
certifies every completion that preserves those very boundary walks
and the extreme sphere links. Other corners may create handles.

Write \(g=p-|V(G)|+1\) and let \(f\) count the ribbon faces. Link Euler
characteristic gives \(|V(\Gamma)|=p+2|V(G)|\) and
\(|E(\Gamma)|=3p\). Thus
\[
                f=2g-2+2k-2h.
\]
The signed sum of the face boundaries of each component is zero
in graph homology. Hence triviality in (1) needs \(g\le f-k\).
There is a separate exact count once (1) holds. The true cubical edges
correspond to vertices of the normalized square surfaces, one for each
cycle of \(A,B,A^{-1}B\). With \(3p\) paired square faces and \(p\)
cubes, Euler characteristic of the closed ambient manifold gives
\[
   V=p+2k-2h,\qquad g_{03}=g,\qquad g_{01}=|V(G)|+h-k+1.          \tag{2}
\]
Here \(g_{ij}\) is the genus of the regular neighbourhood of the graph
on ranks \(i,j\). To obtain the last equality, the 01 and 23 graphs
have \(c(A)+c(B)=p+2|V(G)|\) edges between them. They give the two
sides of one Heegaard splitting, and their vertex counts sum to \(V\).
In a dipole \(|V(G)|=2\) even as \(p\) grows.

## A six-cube building block

Take the triangular bipyramid at either pole, with its oriented
facets in this order:
\[
 (3,0,1),\ (4,1,0),\ (3,1,2),\ (4,2,1),\ (3,2,0),\ (4,0,2).
\]
Number the facets from zero. Match left facet \(i\) to right facet
\((0,1,4,5,2,3)_i\), sending its corner \(j\) to \(s_i-j\bmod 3\)
with \(s=(1,2,2,1,2,1)\). The vertex rotations on the 18 darts have
five cycles each and \(A^{-1}B\) has ten. The ribbon graph is connected,
so its normalization is a sphere. One can check its ambient group by
numbering the darts consecutively within each displayed facet. Contract
edge zero of the dipole, and name the five surviving edges
\(a,b,c,d,e\) in order. Among the ten facial words, up to conjugation,
are \(a,b,d,ac^{-1},ae^{-1}\). These kill all five generators in
(1). Counting the vertices by rank gives \((1,3,3,1)\). Cubes 0 and
1 each have eight distinct true corners and hence are embedded. Indeed
any identification of distinct cube faces or edges would identify
corners, and face maps are affine. The verifier checks the corner
classes in the actual six-tetrahedron subdivision. [Cube table,
normalization and recognition](verify_embedded_dipole_cube.py)

Excise one open embedded cube from each of two such sphere
cubulations and identify their boundary squares by a permutation
of the three axes preserving the bits. This is the usual connected
sum along balls and the new ambient space is \(S^3\). The
rank-0 links undergo triangular connected sum at the two chosen
facets, as do the rank-3 links. The two remaining marked cubes stay
embedded since each punctured summand injects into the result. They
can meet the seam or share true vertices.

The normalization loses three open disks from each summand, one
per mid-square in the removed cube. Their three boundary circles
are then paired. For connected normalizations of genera \(h_1,h_2\)
this produces one surface of genus \(h_1+h_2+2\). The three disks in
each normalized surface have disjoint closures because the port cube
is embedded and the three sheets are distinct in the normalization.
The new surface is orientable since the positive coordinate sides
give its coorientation in an orientable ambient manifold.

Join \(r\) copies in a chain, using the outgoing cube 1 and incoming
cube 0 at each interface. There are \(p=4r+2\) cubes. Every seam
identifies all eight true vertices in its two summands, giving the
same eight in the result. The normalization has genus \(2r-2\), and
(2) gives splitting genera \(2r\) and \(4r+1\). With one normalized
component and an embedded cube, (2) implies \(h\le(p-6)/2\), attained
here. In particular both splittings can grow at fixed extreme vertex
count in genuine spheres.

## How many unmarked triangulations the chain gives

In either extreme link the four-cliques form a path of length \(2r-1\).
Each bipyramid contributes two adjacent cliques. Identifying the port
triangles joins two path ends, since vertices on opposite sides outside
the triangle have no edges between them. Alternate separators of the
path are the equators of the original bipyramids. Choose a starting port
and propagate a four-colouring along the cliques at each pole. At the
incoming port the missing equator vertex colour identifies axis 0 at
the lower pole and axis 1 at the upper pole. Thus the two links read
off the preimages of *two distinct axes* under the next unknown splice.
These determine the whole permutation. The two distinct directions of
the initial embedded cube can be identified by the very same apex test,
so no colours need to remain on the unmarked output.

The cube decomposition itself is recovered by ranking one tetrahedron
and taking the six tetrahedra around each 03 edge. The only admissible
rankings are the original and its reversal. Exactly two cubes stay
embedded, since every splice bijects all eight vertices of its two
summands. Thus there are at most four combinations of rank order and
initial port, giving at least \(6^{r-1}/4\) unmarked outputs. The four
interpretations are realized by explicit seed symmetries. For \(n=r-1\)
the exact number in this family is
\[
  \frac{6^n+2^n+2\,6^{\lfloor n/2\rfloor}c_n}{4},\qquad
  c_n=\begin{cases}1& n\text{ even},\\4& n\text{ odd}.\end{cases}
\]
For \(r=4\) the full orbit partition of the 216 inputs agrees with the
partition by Regina's unmarked isomorphism signatures, giving 68
classes. [Decoder, rank uniqueness and exact count](exact-six-cube-chain-count.md) ·
[Native checks](verify_embedded_dipole_cube.py)

## Filling the intervening even cube counts

The following four-cube sphere permits a two-cube increment. Take
\(\theta=(0\ 1\ 2)(3\ 4\ 5)(6\ 7\ 8)(9\ 10\ 11)\), and in image-list
notation take
\[
\begin{split}
 A&=(3,6,4,0,11,1,10,9,2,7,5,8),\\
 B&=(3,1,0,9,2,6,10,4,11,7,5,8).
\end{split}
\]
The face-table check gives rank vertex counts \((1,3,3,1)\), two
normalized spheres, and embedded cubes 2 and 3, each meeting both
surface components. Contracting edge zero of the dipole, the facial
words include \(a^{-1},ab^{-1},bc^{-1}\), which kill all three
generators. Regina independently recognizes the closed triangulation
as \(S^3\). Splice one such port to the end of a connected example.
The three boundary identifications join both punctured sphere
components to the old punctured normalization. Its Euler
characteristic drops by two, since the four-cube normalization has
Euler characteristic four and the splice removes six disks. The new
normalization is connected, its genus increases by one and its eight
true vertices persist. Iteration realizes \(h=(p-6)/2\) at every even
\(p\ge6\). [Four-cube face table and both ports](verify_embedded_dipole_cube.py)

For the count at \(p=4r+4\) a single insertion suffices. On an unmarked
triangulation specify a rank assignment and the ordered images and
axis charts of the three surviving cubes of this last block. There
are at most \(4(48p)^3\) possibilities by the same rank counts. The fixed four-cube table
locates its six boundary squares. Replacing the three cubes by the
excised cube recovers the preceding ranked cubulation. Applying the
two-link decoder, with at most two choices of initial port, gives at least
\(6^{r-1}/[8(48p)^3]\) unmarked outcomes at this intervening size.
The logarithm of both counts is linear in the number of original
tetrahedra. A superexponential construction still needs an unbounded
average logarithmic choice per tetrahedron.

## A success fraction sufficient for superexponential growth

All \(\binom p2\) pairs of long diagonals in each six-cube chain are
unknotted. Cut along a connected-sum seam. A pair crossing it represents
the connected sum of the two constituent knots closed with their
respective deleted port diagonals. At the base, every pair bounds an
explicit disk from a shared three-edge cubical path. Moreover there
is a different way to attach the six-cube block that spends just four
new cubes while choosing the attachment triangles *independently* at the
two poles. One instance is certified by nine facial words killing nine
generators. [Knot disks and the two-triangle attachment](unknotted-constituents-of-sphere-dipoles.md)

For that attachment, the following count identifies exactly how much
loss the lower-bound argument can afford. Start with the six-cube seed
with a fixed root flag in cube 2. Keep the ranks and orientations of the extreme
links as part of the input. Let \(\mathcal T_p\) be the isomorphism
classes of rooted sphere dipoles reached in this construction, keeping
only sphere outputs at each stage. For a host with \(p\) triangles at
each pole, label an edge of the dipole by its two registered facets.
Choose two *different* edges \(i,j\), neither the root cube. Delete the
lower facet of \(i\) and the upper facet of \(j\) in the host. Delete
the lower facet of 0 and the upper facet of 1 in the seed. At each pole
take the triangular connected sum. Cross-register the surviving lower
facet of \(j\) with the upper seed facet 0, and the lower seed facet 1
with the surviving upper facet of \(i\). The other registrations persist.
There are three choices of cyclic phase on each of the two hole
boundaries and at the two new registrations. Thus there are exactly
\(81(p-1)(p-2)\) trials per rooted host. The root survives. The new
extreme links are simplicial spheres and the size is always \(p+4\).

**Each rooted output has at most \(C(p+4)\) incoming trials**, where
\(C\) is absolute. Indeed mark the cubes containing any of the five
remaining seed facets at either pole. On each side these five facets
form a connected triangulated disk. Adjacency across a link edge is
adjacency across a native cube square. Four paired facets are common
to the two lists, so their union consists of **six** cubes connected
by square adjacencies. In the degree-six dual graph there are only
\(O(p+4)\) connected six-cube sets. Root a spanning tree of such a set
and traverse it in ten steps to see this directly. Within the set,
record its seed labels, axis charts and the roles of the two mixed
cubes in a bounded number of ways. In the two extreme links replace
the marked five-facet disks by their missing triangles. Reconnect the
two surviving host facets to these triangles with one of a bounded
number of corner maps. This recovers the old register, the ordered
slots, and the choices up to bounded multiplicity. The two chosen
host slots could have been far apart. The connected six-cube record
in the *output* still gives this linear inverse bound.

Let \(q_p\) be the fraction of these trials that give a sphere, averaged
uniformly on the rooted classes in \(\mathcal T_p\) and on trials in
each class. The face quotient (1) gives its precise event. Double
counting successful trials, using the root to remove automorphisms, gives
\[
   |\mathcal T_{p+4}|\ \ge+    \frac{81(p-1)(p-2)}{C(p+4)}\,q_p\,|\mathcal T_p|.
\]
Forgetting the root, ranks and the orientations loses only \(O(p)\)
possibilities on each unmarked \(6p\)-tetrahedron output. For example
one can choose the image of a root tetrahedral flag, one of at most
24 rank assignments, and one of two orientations per extreme link.
Consequently \(p q_p\to\infty\) on the progression gives a
superexponential lower bound by multiplication. More generally it
suffices that the averages of \(\log(p q_p)\) along an unbounded
subsequence of prefixes tend to infinity. Even \(q_p\ge\log^*(p)/p\)
eventually would suffice. Here the native volume increment and linear
inverse loss are proved. The frequency of successful moves in the
recursively reached family remains unknown. The unknot test for an
individual pair and the phase count for the seed do not establish it.

A separate cycle of \(p\) cubes has \(p(p-4)/4\) unordered pairs
certified in every even size, establishing a quadratic supply for one
step. At two shared middle edges the move separates the two intervals
between the chosen cubes. This changes which pairs qualify on the
next step. [Quadratic supply and what survives](quadratically-many-sphere-preserving-triangle-pairs.md)
