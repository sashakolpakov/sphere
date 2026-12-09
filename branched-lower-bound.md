# Triangulated three-manifolds from a three-tetrahedron branched cover

There are at least $d!/(72d)$ combinatorial isomorphism classes of connected closed orientable manifold triangulations with $3d$ tetrahedra. The construction uses a triangulation $T$ of a closed orientable manifold with an embedded two-component link $L$ in its edges and $\pi_1(T\setminus L)=F_2$.

Label the positively oriented tetrahedra $A,B,C$ and number their vertices from 0 to 3. Each row specifies two faces by their opposite vertices. Read the last column as the images of the four vertices of the first tetrahedron, including its vertex opposite the face.

| Source | Target | Permutation |
|---|---|---|
| $A0$ | $A1$ | 1023 |
| $A2$ | $B0$ | 1302 |
| $A3$ | $B1$ | 0321 |
| $B2$ | $C0$ | 3201 |
| $B3$ | $C1$ | 3201 |
| $C2$ | $C3$ | 0132 |

These permutations are odd. The corner partition reads 0011 on $A$, 0010 on $B$, 1000 on $C$. The links of vertices 0 and 1 have $(V,E,F)=(6,12,8)$ and $(4,6,4)$ respectively. They are connected orientable surfaces of Euler characteristic two. An oriented gluing has no reversed edges. Let $L$ consist of the loop edges $A23$ and $B01$. Their vertices are 1 and 0 respectively, so the two circles are embedded and disjoint.

Collapse the dual spanning tree consisting of rows 2 and 4. Give the oriented dual arcs in rows 1, 3, 5 and 6 the names $a,b,c,d$. The dual relators, up to choice of starting corner and direction, are

| Primal edge representative | Dual attaching word |
|---|---|
| $A01$ | $d^{-1}b^{-1}$ |
| $A02$ | $a^{-1}ba c d^{-1}c^{-1}b^{-1}$ |
| $A23$ | $a$ |
| $B01$ | $c^{-1}$ |
| $C01$ | $d$ |

The dual spine for the complement of a regular neighbourhood of $L$ omits the two relators indexed by $A23,B01$. Equivalently, puncturing at all primal vertices and deleting the dual meridian disks across edges of $L$ builds a spine for the complement. Here every primal vertex lies on $L$. The first and last surviving relators set $b=d=1$, and the other relator freely cancels. Thus $\pi_1(T\setminus L)$ is free on $a,c$. The same computation with all relators gives $\pi_1(T)=1$.

A connected degree-$d$ covering of the complement extends over the solid tori about $L$ as a branched covering. On each boundary torus of the covering manifold, perform Dehn filling along the primitive lift of the corresponding meridian slope. Equivalently, pull back the tetrahedra and face pairings. Around a preimage of an edge of $L$ the normal disks are cyclic branched covers of disks. At a vertex of $L$ the cover of the link is a cover of a sphere branched at two points, and each component compactifies to a sphere. All preimage vertex links are spherical, so every one of the resulting $3d$-tetrahedron triangulations represents a manifold.

On a labelled fibre choose a $d$-cycle as the image of $a$ and any permutation as the image of $c$. These actions are transitive. Dividing by $d!$ for relabelling leaves at least $d!/d$ different covering maps. For any fixed connected source triangulation a simplicial projection to $T$ is determined by the image of one complete flag, since its face maps determine the adjacent tetrahedron charts. $T$ has 72 flags. Forgetting the projection therefore gives at least $d!/(72d)$ triangulations.

To reach every sufficiently large total $N$, choose $d$ so $16 \le N-3d \le18$. Make four successive stellar subdivisions in the interior of a lifted tetrahedron, each time passing to a child obtained by dropping a different original vertex. This costs twelve tetrahedra and leaves a child all of whose vertices are interior to the original tetrahedron, so its closure is embedded. The remaining four, five or six tetrahedra can be added by two moves of increments two or three, using the embedded region. A stellar subdivision adds three. For an increment of two cut along an embedded triangular face and insert a two-tetrahedron ball: glue three corresponding faces of the two tetrahedra, leaving two copies of the fourth on its boundary. Each move leaves embedded triangular faces available in the region. Each inverse has polynomially many choices for its support, and the number of moves is bounded. This proves $U_N\ge e^{-O(N)}N^{N/3}$ for all sufficiently large $N$.

The topology and exact counts of the covers, including the sphere subfamily, are determined in [the free-group enumeration](cover-enumeration.md). The [certificate verifier](verify_branched_base.py) traces the edge words directly and checks the local covering data.

## Checking smaller bases

The program [two_tet_check.py](two_tet_check.py) enumerates all gluings with one or two tetrahedra, all vertex and edge identifications and all subsets of primal edges whose vertex degrees are zero or two. Faces are allowed to glue with either orientation. It requires spherical vertex links and rules out reversed edges. For each valid link it obtains a presentation of the fundamental group of the link complement by omitting the corresponding meridian relators, eliminates generators occurring once in a relator, and computes the rational rank of the abelianization. In the following counts the triangulations are taken up to combinatorial isomorphism. The link subsets on each representative are counted separately.

| Tetrahedra | Orientability | Manifold triangulations | Edge sublinks | Complements with $b_1\ge 2$ |
|---:|---|---:|---:|---:|
| 1 | Orientable | 4 | 13 | 1 |
| 1 | Nonorientable | 0 | 0 | 0 |
| 2 | Orientable | 16 | 73 | 2 |
| 2 | Nonorientable | 1 | 4 | 1 |

Each complement with $b_1\ge 2$ has two generators and one commutator relator after the elementary eliminations, hence group $\mathbb Z^2$. Thus three tetrahedra is the minimum for a closed manifold triangulation with an embedded edge sublink whose complement surjects onto $F_2$.
