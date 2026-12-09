# Problem 6. How one-vertex counting relates to the exponential bound

Let $s_t$ count isomorphism classes of simplicial triangulations of $S^3$ with $t$ tetrahedra, and $g_n$ the one-vertex generalized triangulations of $S^3$ with $n$ tetrahedra. In a generalized triangulation several corners of a tetrahedron can represent the same vertex. Both counts forget labels and orientation. Problem 6 asks whether $s_t\le C^t$ for some constant $C$. An exponential lower bound is known. [Adiprasito–Lackenby–Souto–Yashfe, Remark 2](https://arxiv.org/html/2509.06275v1#S1.SS1)

The construction takes a complete triangulation as input. Its output is a complete one-vertex triangulation of the same manifold. The planar link is read from that output. Passing from counts of complete one-vertex triangulations to counts with a prescribed link uses the separate planar-map estimate below.

## The reduction with size control

Start with a simplicial sphere having $t$ tetrahedra and $v$ vertices. Each vertex link has at least four triangles, so counting corners gives $v\le t$. Choose a spanning tree of the edges. Each tree edge belongs to at least three triangular faces, and a triangular face contains at most two tree edges. Hall's marriage theorem therefore assigns a different incident face to each tree edge.

Here is the local face pairing for merging the endpoints $x,y$ of a tree edge. Write $xyz$ on each side of its assigned face, using the old gluing to match the labels. Undo just that face pairing. Insert a tetrahedron $0123$ with the following three pairings.

| Face of the new tetrahedron | Paired face | Map in the displayed order |
|---|---|---|
| $023$ | First copy of $xyz$ | $0\mapsto z,\ 2\mapsto x,\ 3\mapsto y$ |
| $123$ | Second copy of $xyz$ | $1\mapsto z,\ 2\mapsto x,\ 3\mapsto y$ |
| $012$ | $013$ of the same tetrahedron | $0\mapsto0,\ 1\mapsto1,\ 2\mapsto3$ |

The exterior faces share $23$, so the two old copies of $x$ stay identified, as do the two old copies of $y$. The fold then identifies $2$ with $3$ and merges $x$ and $y$. The vertices at $0$ and $1$ attach to the two occurrences of $z$. When $z$ is a third global vertex, the two triangles across the cut side in its link remain connected around either endpoint of that side. Those endpoints are distinct edge germs because $x$ and $y$ are distinct. If $z$ equals $x$ or $y$ globally, go around the germ at $z$ of the loop edge joining the two occurrences of that vertex. The opposite end of that loop is a different germ, because there is no edge reversal in a manifold triangulation. The cut at the other occurrence of the vertex therefore leaves this route available.

Preservation of the manifold comes from Matveev's arch move. In the dual spine, each old vertex is represented by an open $3$-ball in the complement. The balls for $x$ and $y$ are adjacent to the dual edge of $xyz$. The local modification joins the two balls through a tube, giving a single ball in the same ambient manifold. The new tetrahedron is dual to the one new spine vertex. Proposition 5.1 and Figure 27 give the move, including the case where the two sides of $xyz$ belong to one tetrahedron. Lemma 6 states the conclusion for generalized triangulations of closed manifolds. [Rubinstein–Segerman–Tillmann, §5.1 and Figures 26–27](https://arxiv.org/pdf/1812.02806#page=24) · [Durhuus–Pavelka, Lemma 6](https://arxiv.org/html/2611.16518v1#S3.SS1)

A still-unprocessed tree edge has distinct endpoints, because the other tree edges contain no path between them. The assigned faces are distinct, so every insertion is available. The final triangulation has one vertex and $m=t+v-1\le 2t-1$ tetrahedra.

Recoverability matters for counting. In an output of this construction, the tetrahedra having two faces paired to each other are precisely the inserted ones. Each can be removed independently because the insertion sites were distinct original faces. In the table, the map between the exposed sides is obtained by $0\mapsto1$ and fixing $2,3$ at the inserted tetrahedron, which pairs the old $x,y,z$ labels as before the insertion. Intrinsically, the map fixes the shared edge of the two exterior faces pointwise and matches their opposite corners. This gives a unique original up to isomorphism and proves the first inequality below. For the reverse inequality, two barycentric subdivisions give a simplicial sphere of size $576n$. The types of barycentres recover the original identifications. On a connected subdivision the dimension labels are determined by their assignment on one tetrahedron, at most $24$ possibilities at each of the two stages. The same reverse estimate applies to generalized sphere triangulations with arbitrary vertex count.
$$
 s_t\le\sum_{m=t}^{2t-1}g_m,\qquad g_n\le576\,s_{576n}.
$$
The counts can differ at equal size. These inequalities prove equivalence of the exponential-upper-bound questions. [Durhuus–Pavelka, Lemma 6 and Theorems 7–8](https://arxiv.org/html/2611.16518v1#S3)

For a concrete example, take the boundary of the $4$-simplex on $0,1,2,3,4$. Use the tree with edges $01,02,03,04$, assigned to faces $012,023,034,014$ respectively. Regina confirms $S^3$ at each of the four stages, which have $6,7,8,9$ tetrahedra and $4,3,2,1$ vertices. The final signature is `jLvLMQQafgfhehgiiblofgfnfiv`. Stripping the four folds recovers the original face-pairing table exactly, with signature `fvPQccdedeegovcfb`.

An independent check ran the face-pairing move at every eligible face and vertex pair in one representative of each closed orientable triangulation through four tetrahedra. All 1,616 cases reduced the vertex count by one and recovered the original table exactly under the inverse. Among them were 448 supported on two faces of the same tetrahedron and 1,358 with a repeated global vertex on the supporting triangle. Regina's sphere recognition agreed before and after each move, including 948 moves on sphere inputs.

## Starting from generalized face pairings

There is also a direct reduction if the input is already generalized. Let $G_t$ count all generalized sphere triangulations with $t$ tetrahedra. Choose a spanning tree of the input vertices and an incident triangular face for each tree edge. A face may be chosen repeatedly. After the first insertion at a face, insert further arches between the same original tetrahedron and the closest inserted tetrahedron on that side. Each exterior attachment retains the three old corner labels on that side, so the next pair of distinct endpoints is still available. The insertions subdivide each corresponding dual edge into a chain, with one fold on every inserted tetrahedron. A dual spanning tree of the input bounds the number of vertices by $t+3$, since each tetrahedron after the first is attached along at least one triangle and adds at most one vertex.

For a full output with $m$ tetrahedra, mark the $m-t$ inserted tetrahedra. The marks distinguish them from folds that were already present in the input. In the dual graph each marked tetrahedron has a self-loop from its fold and two remaining face occurrences. Ignoring the folds leaves paths between unmarked face occurrences, with both endpoints allowed to belong to the same tetrahedron. A cycle of marked tetrahedra would be a component disjoint from the original tetrahedra, contrary to connectedness. Remove each path by composing its exterior face maps with the inverse arch maps above. Consequently a fixed subset of marked tetrahedra has at most one input, up to isomorphism, and
$$
 g_t\le G_t\le\sum_{m=t}^{2t+2}\binom{m}{m-t}g_m.
$$
The bound gives the exponential-counting equivalence directly for generalized inputs. The marked subsets in this inequality are subsets of the full tetrahedral gluing. The marking is needed for unique recovery in this construction. For example, the four-tetrahedron one-vertex sphere `eLAkabcddbcgaf` has three different two-vertex, three-tetrahedron sphere inputs. Using Regina's tetrahedron numbering from the signature, removing tetrahedra 0, 1, or 3 gives `dLQbcbcaafo`, `dLQbcbcaefv`, and `dLQabccbcgo` respectively. Regina recognizes all three as spheres.

## Fixing the link is a second step

Choose an orientation. A small sphere about the sole vertex meets each tetrahedron in four corner triangles. Their edge identifications give an oriented planar map $L$ with $4n$ triangular faces and $6n$ edges. Record its full cyclic orders and adjacencies. In subgroup language it is the transitive restriction to the modular group $P$ of the degree-$12n$ coset action of $H\le\Gamma$. Define $F_n(L)$ as the number of oriented isomorphism classes of one-vertex sphere triangulations with that link. Several different tetrahedral gluings can have the same $L$.

Write $g_n^+$ for the oriented count. Every triangulation has exactly one oriented link, so $g_n^+=\sum_L F_n(L)$ and $g_n\le g_n^+\le 2g_n$. The dual of $L$ is a connected planar cubic map, allowing loops and repeated edges. Rooting such maps can only increase the number. Tutte's count of all rooted planar maps with $6n$ edges bounds the number of link types by $2\cdot12^{6n}$. Thus, with $B_n=\max_L F_n(L)$ (zero for an empty census),
$$
 B_n\le g_n^+\le 2\cdot12^{6n} B_n .
$$
An exponential upper bound on $B_n$ is equivalent to Problem 6. The arch map starts with a complete triangulation and leaves $L$ as an output. The estimate needed for Problem 6 starts with an arbitrary admissible $L$ and must bound its $S^3$ completions uniformly in $L$. The displayed inequalities give that equivalence, with the actual upper bound on $B_n$ still open. The [exact census](sphere-fibres.md) has a three-tetrahedron example where identical oriented links occur in a sphere and in a manifold with first homology $\mathbb Z/2$. [Tutte's planar map formula](https://www.normalesup.org/~bouttier/ipht_pisp_files/2017-07-11-Tutte100.pdf#page=54)

## Why the global sphere test matters even for one fixed link

For $N=3d+1$, there exists an oriented planar link with at least $e^{-O(N)}N^{N/3}$ distinct one-vertex manifold completions. All the completions used for this lower bound at a fixed $d$ have underlying space $\#^{d-1}(S^2\times S^1)$. The topology varies with $d$, and for $d\ge2$ none is a sphere.

The [two-meridian construction](cover-enumeration.md) gives at least $d!/(72d^2)$ distinct unlabelled two-vertex triangulations of that manifold with $3d$ tetrahedra by taking both meridians to be $d$-cycles. The connected 1-skeleton has an edge between the two vertices. Choose an incident triangle and use Lemma 6 to insert one arch, obtaining a one-vertex triangulation with $N$ tetrahedra. On any output there are at most $N$ choices for the inserted tetrahedron, six choices for its pair of internally identified face occurrences and six affine gluings of the two exposed faces after removal. Thus an unlabelled output has at most $36N$ possible inputs. This argument allows other self-glued tetrahedra in the input. Choosing an orientation on each output gives at least as many distinct oriented classes.

There are at most $2\cdot12^{6N}$ possible oriented links. Pigeonholing gives one link with at least
$$
 \frac{d!}{72d^2\cdot 36N\cdot 2\cdot12^{6N}}
$$
completions of the indicated topology. Stirling's formula gives the stated lower bound. Thus a uniform exponential bound on all manifold completions of planar links is impossible. The sphere-only estimate needs an argument that uses the topology of the represented manifold. This also strengthens the lower construction in Problems 1 and 5 to one-vertex triangulations along $N=3d+1$.

### An explicit common link without the planar-map counting loss

Fix the sheet permutation $x=(0\,1\,\ldots\,d-1)$ and let $y$ range over all $d$-cycles in the three-tetrahedron construction. Use sheet zero of tetrahedron $A$ throughout. Perform the arch on its face opposite 0, merging the vertices at corners 1 and 2. The third corner is 3. Denote the resulting oriented link for the special choice $y=x$ by $L_d$. In fact *every* one of these choices of $y$ gives $L_d$.

To see this, the base tetrahedron $A$ has corner partition $0011$. Before the arch, the two vertex links upstairs are the compactifications of connected cyclic degree-$d$ covers of the two base link annuli. Over each base annulus there is a unique such covering up to isomorphism. Its deck group acts transitively on lifts of any specified base dart. On the first link choose the isomorphism to match the marked corner-side dart at $(A,1)$ on sheet zero. On the second link do the same at $(A,2)$. It must then also match the marked dart at $(A,3)$. Indeed, in the base link a path from $(A,2)$ crosses face row 3 to $(B,2)$ and then inverse row 2 to $(A,3)$. Both row permutations on the sheets are the identity, so the path ends on sheet zero for every $y$. Triangle rotations pick out the desired side in each corner. The paired darts on the opposite side of the old face are now determined as well. The changes to the links under the arch are local at exactly those three dart pairs, with the same attaching maps in every cover. The marked link isomorphisms therefore extend over the changed triangles to give the asserted common oriented link.

For this explicit $L_d$, at least $d!/(72d^2\cdot36N)$ distinct oriented realizations have underlying manifold $\#^{d-1}(S^2\times S^1)$, where $N=3d+1$. This bound uses only the losses on forgetting the projection and on recovering the marked arch. The [face-pairing verifier](verify_vertex_merge.py) implements the arch and its inverse face map, checks the new vertex link and first Betti number on small covers, and compares canonical link tables for different meridian permutations.

The [exact count for this family](link-arch-family.md) strengthens the lower bound to precisely $(d-1)!$ orientable realizations of $L_d$ for each $d\ge2$, with no sphere among them. The count remains the same after forgetting orientation.
