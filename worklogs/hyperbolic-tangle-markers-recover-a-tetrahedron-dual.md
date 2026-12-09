# Hyperbolic tangle markers recover a tetrahedron dual

The proposed one-knot inverse works under the stated branched-complement
hypothesis. It does not require the complementary piece to be hyperbolic,
nor does it require the chosen marker to occur nowhere else.

Let an embedded connected four-valent graph \(G\subset S^3\) have \(n\)
vertex balls. In each ball replace the two Euler-tour passages by a fixed
two-string tangle \(\tau\), with the prescribed endpoint pairing. Suppose
the resulting link is one knot \(K\), and:

1. the double cover \(E=\Sigma_2(B^3,\tau)\) has one torus boundary and
   finite-volume hyperbolic interior;
2. the double cover \(C\) of the outside tangle is connected, irreducible,
   and has incompressible boundary;
3. the pair \((S^3,K)\) has an actual triangulation of size \(N=O(n)\).

Then \(K\) determines a list of at most \(\exp(O(N))\) embedded
four-valent graphs, up to homeomorphism of \(S^3\), containing \(G\).
In particular the same knot arises from at most \(\exp(O(n))\)
tetrahedron face-pairing types of size \(n\), if \(G\) was their dual.
All constants may depend on the fixed tangle and the mesh constant.

This is a conditional inverse theorem, not a construction of condition 2.
Ordinary simplicity of a tangle does not imply condition 1.

## The inserted covers survive as geometric pieces

Write
\[
 M=\Sigma_2(S^3,K)=C\cup_{\partial C}\coprod_{i=1}^n E_i,
 \qquad E_i\cong E.
\]
Every gluing torus is incompressible: its fundamental group injects
into both incident pieces and therefore into the amalgamated group.
Gluing irreducible pieces along incompressible boundaries gives an
irreducible \(M\).

Each \(E_i\) is an actual hyperbolic JSJ piece, up to an outer torus
collar. One way to check this is to start with the gluing tori and the
relative JSJ family of \(C\). Their complementary pieces are geometric.
The \(E_i\) side is hyperbolic, so its boundary cannot disappear by
amalgamating matching Seifert fibrations. It cannot disappear inside
an atoroidal piece either: that would leave an incompressible,
non-boundary-parallel torus inside that piece. Removing redundant
product collars therefore preserves the hyperbolic side.

The same conclusion follows from minimal intersection with the JSJ
family: hyperbolic atoroidality and acylindricity isotope every cutting
torus out of \(E_i\), and any remaining region between its boundary and
the adjacent JSJ torus is a product collar.

There is one harmless parallel-interface case. Two inserted boundaries
could cobound a whole \(T^2\times I\) component of \(C\). With \(C\)
connected this is only the \(n=2,\ C=T^2\times I\) case. The two
hyperbolic pieces remain, but one JSJ torus represents their two
parallel interfaces. Restore two parallel copies before taking the
quotient; this affects only a bounded-size case. For \(n\ge3\) the
inserted interfaces are mutually nonparallel.

## The quotient family is intrinsic

The relevant theorem is the characteristic toric orbifold splitting,
not an arbitrary maximal collection of Conway spheres. For a prime
knot it is unique up to orbifold isotopy. It is obtained from an
invariant JSJ family of the branched cover, replacing a torus by two
parallel copies if the involution exchanges its sides, and then taking
the quotient. Its components are tori and Conway spheres.
See [Gordon--Luecke, Section 2, p. 2060](https://msp.org/agt/2006/6-5/agt-v6-n5-p02-s.pdf#page=10),
which states the construction and cites Bonahon--Siebenmann,
Boileau--Zimmermann, and Meeks--Scott.

Here \(K\) is prime: a nontrivial connected-sum decomposition would
give a nontrivial connected-sum decomposition of \(M\). The usual
double-branched-cover primeness criterion, including the fact that
only the unknot has double cover \(S^3\), rules this out.

At an inserted interface the actual deck involution preserves both
sides: the ball cover \(E_i\) is invariant, as is the outside.
Its action on the boundary torus has four fixed points, so the
quotient is precisely a Conway sphere. Thus the target vertex spheres
are members of the canonical orbifold family, after the bounded
parallel-interface convention above. An unrelated symmetry of \(K\)
may permute equal marker pieces or exchange indistinguishable sides;
we allow these choices rather than assuming they are labelled.

## Only exponentially many marker selections

Let \(q\) be the number of hyperbolic JSJ pieces of \(M\) homeomorphic
to \(E\). Its hyperbolic volume \(v_E\) is a fixed positive constant.
The branched cover has at most \(cN\) tetrahedra: make the branch
subcomplex locally standard by a bounded subdivision and use its two
sheets away from the branch edges. Hence
\[
 qv_E
 \ \le\ \operatorname{Vol}_{\mathrm{JSJ}}(M)
 \ =\ v_3\|M\|
 \ \le\ v_3cN.
\]
The last inequality also follows directly because the triangulation
is a real fundamental cycle of norm at most \(cN\). Additivity of
simplicial volume over the JSJ pieces and its comparison with
triangulation complexity are recalled in
[Francaviglia--Frigerio--Martelli, Proposition 0.1 and the discussion after Theorem 0.9](https://arxiv.org/pdf/1201.0660).

Consequently \(q=O(N)\). Choose any subset of the candidate pieces
whose quotients are the required pairwise disjoint marker balls;
there are at most \(2^q\) subsets. Allowing a side choice or a fixed
finite marker palette multiplies this by at most another constant
to the power \(q\). No \(q!\) is needed: the vertices of the decoded
graph are the selected balls themselves, not arbitrarily labelled
copies of them. Additional Conway spheres elsewhere are irrelevant.

This count uses the actual knot \(K\), and therefore its actual deck
involution. It is not a count based on the unmarked manifold \(M\)
alone; distinct branch involutions are not silently identified.

## Recovering the graph does not require port registration

For each valid selected collection, discard the two-string tangles
inside its balls and replace each by the cone on its four boundary
points. The knot outside the balls is already a collection of actual
embedded arcs. These arcs, with the four-legged cones, give one
embedded four-valent graph. A cone on four fixed boundary points is
unique up to a homeomorphism of the ball fixed on its boundary.
Thus the local tangle's internal pairing and its parametrization are
not extra inverse data.

For the original selected collection this graph is exactly \(G\).
Canonical orbifold isotopy gives an ambient isotopy of the pair, so
changing a representative of the canonical family does not create
unrecorded graph choices. In particular, no Euler-tour ordering,
Conway mutation, boundary slope, or arbitrary matching is guessed
after the knot has been supplied.

If \(G\) is the dual of \(n\) tetrahedra, a deliberately loose bound
on the number of face-pairing types with that unlabelled dual is
\[
                       (4!)^n\,6^{2n}.
\]
Choose the correspondence of the four incident halfedges with the
four faces at each vertex, then one of six simplicial bijections on
each of its \(2n\) graph edges. This also covers dual loops and
multiple edges, and overcounts isomorphic triangulations. The
exponential marker-selection loss therefore remains exponential
after recovering tetrahedra.

## Scope and independent audit

The unresolved construction input is the irreducibility and boundary
incompressibility of \(C\), together with the linear mesh. A strong
inversion of a hyperbolic knot supplies a ball quotient with a
hyperbolic cover, but this by itself proves nothing about the outside
tangle after many substitutions. Conversely, a theorem making the
ordinary tangle exterior simple does not automatically make its
branched cover hyperbolic.

Words independently checked the JSJ-piece step using hyperbolic
acylindricity and the possible product collar. The proof permits
additional marker copies in \(C\), so no uniqueness-of-occurrence
claim is needed.

## Corollary: an all-hyperbolic pillowcase star gives a hyperbolic knot

Suppose, in addition, that the central cover \(C\) itself has
finite-volume hyperbolic interior. Its boundary tori are then the
entire JSJ family of \(M\), separating \(C\) from the one-cusped
hyperbolic leaves \(E_i\). The deck involution fixes every piece and
every interface, preserves its sides, and has four fixed points on
each interface. The quotient of the central piece is the original
\(S^3\) minus the vertex-ball interiors; each leaf quotient is a ball.

**Then \(K\) is a hyperbolic knot**, not merely a prime knot with
detectable Conway spheres.

This follows directly from
[Paoluzzi, *On Hyperbolic Type Involutions*, Proposition 2.1, pp. 224--225](https://www.i2m.univ-amu.fr/perso/luisa.paoluzzi/rimut-solo.pdf#page=4).
The criterion requires each JSJ-piece quotient to be a sphere with
one open ball removed for each boundary component. The remark
immediately following its proof explicitly removes any apparent
circularity: one only needs \(M\) to be the double cover of some knot,
not of an already known hyperbolic knot. Its mod-two homology ensures
the quotient branch locus is connected. The criterion is also
restated by
[Baker--Buck, p. 1445](https://msp.org/agt/2013/13-3/agt-v13-n3-p05-p.pdf#page=33).

In the present application all pieces are hyperbolic, so the
criterion's discussion of possible tori inside Seifert quotient
pieces is unnecessary. It rules out a satellite companion torus;
the quotient is not a torus knot because its double cover has
nontrivial hyperbolic JSJ pieces, whereas a torus knot's double cover
is Seifert fibred.

The all-hyperbolic central-cover premise is separate from the
conditional inverse above. The proposed angle construction for
flag triangulations must supply that premise independently; this
corollary does not verify its angle inequalities or its cell
identifications. Nor is it enough simply to choose hyperbolic leaf
tags while allowing arbitrary extra JSJ pieces in the centre.

## Exact injection with a fixed palette

Under the all-hyperbolic central-cover premise, the exponential
ambiguity can be removed completely. There is a fixed finite family
of hyperbolic two-string tangles and a constant \(A\) such that every
generalized \(N\)-tetrahedron sphere table can be encoded by one
unoriented hyperbolic knot in an actual sphere-pair mesh of at most
\(AN\) tetrahedra, and the knot recovers the original face table up
to combinatorial isomorphism. Here and below a generalized table is
a valid closed-manifold face pairing; its local face occurrences
are retained, even when vertices or lower-dimensional faces are
identified.

### A bounded flag subdivision with retained occurrences

Set
\[
                 L=\operatorname{sd}T,\qquad
                 K=\operatorname{sd}L.
\]
Each simplex of \(L\) has vertices of different original dimension
ranks. No nontrivial identification can occur inside its closure:
an identification preserves those ranks and the affine coordinates
on every face, and a given simplex has only one face with any given
rank set. Thus \(L\) is a regular simplicial cell complex. Distinct
cells may still have the same vertex set, so it must not yet be
treated as an abstract simplicial complex.

The second subdivision is the honest order complex of the face
poset of this regular complex. It is a simplicial flag complex and
has exactly \(24^2N=576N\) tetrahedra. Every vertex of \(K\) has its
natural second rank \(j\in\{0,1,2,3\}\), the dimension of the cell
of \(L\) that it represents. Every tetrahedron has one vertex of
each second rank. The original rank of each vertex of \(L\) is
also retained as one of four finite roles.

### Encode dual-edge ranks entirely by vertex tags

Let \(D\) be the dual graph of \(K\). It is simple and four-regular:
two distinct tetrahedra of an honest simplicial closed manifold
cannot share two facets, and no tetrahedron is paired with itself.
The square graph \(D^2\) has maximum degree at most \(16\), so choose
a proper colouring \(\chi:V(D)\to\{1,\ldots,17\}\).

At a dual vertex \(v\), its four neighbours have distinct
\(\chi\)-colours. Sort them by those colours and record the
permutation \(\eta_v\in S_4\) assigning to each neighbour the
second rank missing from their shared facet. Also record
\(a_v\in\{0,1,2,3\}\), the original rank of the \(L\)-vertex
represented by the second-rank-zero corner of this \(K\)-tetrahedron.
Give \(v\) the single palette label
\[
                       (\chi(v),\eta_v,a_v).
\]
There are at most
\[
                         17\cdot24\cdot4=1632
\]
labels. No growing vertex name is present.

From the vertex-labelled abstract graph, read the neighbouring
\(\chi\)-values, sort them, and use \(\eta_v\) to recover every dual
edge's missing rank. Assign the local vertices \(0,1,2,3\) to each
tetrahedron and glue across each edge by matching the three retained
ranks. This recovers the exact face table of \(K\). The value \(a_v\)
consistently labels each second-rank-zero vertex with its original
rank, independently of the incident chamber chosen to read it.

### Decode the original generalized table, including self-gluings

Recover \(L\) from \(K\): a second-rank-\(j\) vertex is one actual
\(j\)-cell of \(L\), and comparability edges give its face incidences.
Crucially, distinct cells with the same endpoints are still
distinct vertices of \(K\). Thus this reconstructs the regular cell
complex \(L\), not just its underlying simplicial incidence support.
The roles \(a_v\) supply the first ranks of its vertices.

Now use the following physical cells of \(L\).

* An original tetrahedron is a first-rank-three vertex \(\tau\).
  Its four local corner occurrences are the four distinct
  \(L\)-edges from \(\tau\) to first-rank-zero vertices.
* An original paired face is a first-rank-two vertex \(\sigma\).
  Its three local face corners are the three distinct \(L\)-edges
  from \(\sigma\) to first-rank-zero vertices.
* The two tetrahedron-face incidences at \(\sigma\) are its two
  physical \(L\)-edges to first-rank-three vertices. These edges
  remain distinct if both ends lie in the same original tetrahedron.
* For a chosen incidence edge \(\sigma\tau\), the three
  \(L\)-triangles of first ranks \(0,2,3\) containing it identify
  the three local tetrahedron corners on that face with the three
  face corners at \(\sigma\).

Compose the two resulting corner bijections across each \(\sigma\).
This is exactly its original affine face pairing. Equal global
vertex names never replace physical corner edges in this procedure.
It therefore recovers loops, repeated vertices and edges, two
different faces paired inside one tetrahedron, and multiple
tetrahedron adjacencies. The earlier exponential
\((4!)^N6^{2N}\) ambiguity is absent.

### Unoriented-distinct hyperbolic tags

Fix one tag for each of the 1632 labels. A concrete supply is the
two-bridge twist-knot family
\[
                        J_a=K(4a+1,2),\qquad a\ge1,
\]
where the first parameter is the odd lens-space order. These knots
are strongly invertible and hyperbolic: they are non-torus
two-bridge knots. Strong inversions of the family can be taken
from the standard symmetric two-bridge diagrams.
[Sakuma, Proposition 3.6](https://math.cs.kitami-it.ac.jp/~kouno/paper/Sakuma1985.pdf#page=12)
describes these inversions; hyperbolicity of the non-torus
two-bridge knots is also recalled by
[Hatcher--Thurston](https://pi.math.cornell.edu/~hatcher/Papers/2-bridgeKnots.pdf#page=7).

In the standard twist convention a genus-one Seifert matrix is
\[
                         V_a=\begin{pmatrix}1&1\\0&-a\end{pmatrix},
\]
so
\[
 \det(V_a-tV_a^{\mathsf T})
          =-at^2+(2a+1)t-a,\qquad
                    |\Delta_{J_a}(-1)|=4a+1.
\]
The Alexander module is determined by the exterior's infinite
cyclic cover; a homeomorphism can only invert the generator of its
abelianization. Thus these different determinant values distinguish
the exteriors \(E_a\) even under orientation-reversing
homeomorphisms. No orientation of the output knot or ambient sphere
is required to recognize a tag label.

Quotient a knot exterior by one fixed strong inversion. The
quotient is a ball with two proper branch arcs, and its branched
double cover is \(E_a\). This supplies the required tag tangle.
Any required permutation of its four boundary endpoints has an
orientation-preserving sphere homeomorphism extending over the
ball; only finitely many port templates are needed. In particular,
the two internal arc pairings can follow any chosen Euler tour of
\(D\), so the resulting branch locus is one knot.

### Why the knot has a unique decoder

Apply the central-cover construction to the honest flag
triangulation \(K\), and use the palette tag at each vertex of
\(D\). Its cover has the exact JSJ star: one central piece with
\(576N\) boundary tori, and \(576N\) one-cusped hyperbolic leaves.
The central vertex is intrinsic because it has degree \(576N>1\).
All the leaves, not a chosen subset of extra marker candidates,
are therefore intrinsic. Their unoriented homeomorphism types
recover their palette labels.

Taking quotient balls and coning their four endpoints recovers the
vertex-labelled embedded graph \(D\). Its adjacency, \(\chi\),
\(\eta\) and \(a\) recover \(K,L,T\) by the preceding steps.
Consequently homeomorphic unoriented output knot pairs have
isomorphic original generalized triangulations. Choices of
square colouring, Euler tour, or endpoint template do not impair
this conclusion. Choose one output for each input isomorphism
class to obtain an injection; there is no need to assert that all
choices for one input give the same knot.

### Linear geometric cost and the remaining premise

There are \(576N\) vertex balls and \(1152N\) dual corridors.
The palette and all port permutations are fixed once and for all.
Choose an actual relative triangulation for each of their finitely
many tangle templates, matching a common four-port boundary
chart. The largest of these finite sizes is an absolute constant.
Bounded local refinements of the dual neighbourhoods and their
complement then give a sphere-pair mesh of at most \(AN\)
tetrahedra. Large numerical constants in this explicit palette
do not depend on \(N\).

The exact injection uses the proved decoder and the explicit
all-hyperbolic JSJ-star premise. The [angled dual-cell construction](flag-dual-angled-cores-and-hyperbolic-knot-encodings.md) proves the required central-piece premise for every flag sphere.
