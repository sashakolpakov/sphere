# Reading vertex identifications at the opposite suspension pole

Let L be a three-coloured simplicial two-sphere with f triangles. Its suspension is a four-coloured three-sphere with two vertices of colour 3. One pole supplies a working link and the other retains the original L. Each operation described here costs exactly two tetrahedra in a generalized triangulation. All decisions and the resulting identifications of named vertices can be computed on a two-dimensional map.

## Testing three cut faces on any sphere

In the bipartite coloured dual choose a fresh black-white pair joined by colour k. For each other colour choose one old edge. Cut it, attach its old black end to the fresh white vertex and its old white end to the fresh black vertex. In permutation terms extend all four rows to fix x and replace each external row Cₜ by Cₜ(aₜ x), with aₜ the black source of its cut. The cut old graph is connected. Indeed the ends of each old cut remain connected around the rest of its alternating circuit with k, which contains no other cut.

Form a graph on the three cut edges, joining two when they lie on their common bicoloured circuit. In the triangulation this says their triangular faces share the edge of the two remaining vertex colours. On an arbitrary four-coloured sphere the following is the complete test.

* If all three pairs are joined, the result is a sphere and the fresh pair forms a proper one-dipole.
* If exactly two pairs are joined, let i be the colour of the middle cut edge and j,l the end colours. The result is a sphere exactly when the two end faces have **different true vertices of colour i**. The fresh pair then shares just its k-edge and lies in the same complementary residue.
* With at most one joined pair the dual edge-return group surjects onto a nontrivial free group.

For the last assertion give each component of the graph of cuts its own group letter. Orient each new interface edge from the cut old graph to the fresh pair and assign it the letter of its cut. Label all other edges by one. On a bicoloured boundary every excursion into the old graph leaves in the same class as it entered. Its product is one. Thus the labels respect every attaching disk. The old graph and the new pair are individually connected, so paths entering through one class and returning through another surject onto a free group of rank one less than the number of classes after setting a chosen class letter to one. A three-sphere has trivial dual return group.

For the first two assertions choose a joined pair i,j. First cut only those two, with k,l both joining the fresh pair. This is a proper two-dipole since the old i,j circuit splits. Now switch the fresh l-edge with the chosen old l-edge. Their shared circuits are exactly the additional joined pairs. Sharing two gives the direct sphere-preserving ρ₂-switch. In this case the three cut edges in the corresponding k-link form a closed triangle with three different vertex colours. It separates the two-sphere, putting the fresh pair in different complementary residues. Sharing only the i,l circuit permits the inverse switch precisely when the two l-edges belong to different j,k,l components, by the Euler test on that residue. The preliminary dipole simply extends the selected j-edge there. The condition is exactly inequality of the two indicated true vertices in the parent. In the i,j,l residue one circuit splits and one joins. The switch ends stay connected by their common circuit before and after the switch. This argument accommodates disconnected subgraphs on any three specified colours. [Cycle and residue tests](planar-anchor-schreier-lifts.md) · [Bandieri–Gagliardi, Theorem 8](https://arxiv.org/pdf/1105.0507)

## A planar rule with persistent vertex names

Use the middle case, always at the same true vertex of colour k=3. In its link the three selected edges form a path p–u–v–p′ using all three edge types. The ends have colour i. The test is that the global vertex names at p,p′ belong to different classes. Then all four link vertices on this path are distinct. The central link edge corresponds to the selected colour-i face.

Update the planar link by cutting the three coloured edges of its triangular dual and attaching their ends to two new dual vertices by bipartition, one new vertex on each side. The middle link vertices u,v each split into two copies. The two end vertices coalesce. Indeed the bicoloured circuits at the middle vertices split and the two circuits at the separate ends join. Give each split copy its old global name. Identify the endpoint names everywhere. This gives the entire update on global equivalences. In the residue omitting i exactly two components merge. Each of the other two residues containing k has one shared return in the final switch, leaving its old components intact. The working k-link also stays connected. Thus one true vertex is consumed at each move.

The opposite pole's link retains its original face table because none of its dual edges is cut. Initially its link vertices project injectively to true vertices. At every stage two original sites in this link project to the same true vertex exactly when their names have been joined by the planar rule. All three endpoint colours can be used in any order. A joined name can later occur in both copies of a split working vertex, while its full identification remains visible at the other pole.

Let Pₛ(L) count the distinct triples of equivalence relations reached on the named vertices of L after s moves. For s>0 the number of uncoloured, unoriented sphere face tables satisfies
\[
                       S_{2f+2s}\ \ge\ P_s(L)/(24f).
\]
Choose the vertex colouring in at most 24 ways by propagation. Among the two colour-3 vertices the opposite pole is intrinsically distinguished by its smaller link of f triangles. The working link has f+2s triangles. With colours fixed the image of one reference triangle of L fixes all three corners and propagates to every triangle. There are at most f such images. Projecting its named link vertices to true vertices now reads the three partitions. The number of classes starts at |V(L)| and drops by one per step, so summing over step counts and passing back to an exact size costs only O(f). Thus exp(ω(f)) distinct reachable partitions would suffice, including for simplicial sphere counts via bounded subdivision and encoding of the old incidence data. [Simplicial transfer](cube-square-sphere-thickenings.md#boundary-of-a-four-dimensional-handle-construction)

## Simultaneous choices and reuse of an identified vertex

Suppose a family of three-edge paths has distinct endpoints, with no endpoint an internal vertex of any path. The paths may use the same middle edges and vertices. In a regular neighbourhood of their supporting graph in L, suppose they can be drawn as disjoint arcs following their specified edges and taking their specified turns through the vertex disks. Then every submatching of this family can be written in any order at the working pole. Each selected pair costs two tetrahedra and its two original sites are identified at the opposite pole.

To check the assertion locally, slit the link along the first three-edge path. The disk completion has a six-edge seam with one copy of each middle vertex on each side. Identify the two tips and add one triangle on each side to close the seam. This is exactly the dual update above. Every other routed arc at a shared middle edge or vertex uses the copy on its own side, since it does not cross the first path. Its three-edge route persists. The endpoint names of unselected pairs are untouched. Induction allows arbitrary order and arbitrary subsets.

For example a single fixed edge uv can carry a whole pair of ordered lists. Use the edges to a list of distinct colour-i neighbours of u and another list of colour-i neighbours of v, with no repeated terminal between the lists. Read the two lists in the compatible orders along the boundary of a neighbourhood of these two stars and uv. For any t chosen in each list, pair them in compatible order. The arcs can be drawn as parallel lanes on uv with their ends in the prescribed orders. Thus lists of sizes b,c on the same original sphere give at least
\[
                  \binom bt\binom ct/(24f)
\]
uncoloured spheres at exactly 2f+2t tetrahedra. Arbitrarily long lists coexist at f=O(b+c). Take the coloured connected sum, along a triangle, of two suspensions of even cycles. In the first suspension use u as one of the poles, in the second use v as one of the poles, in different colours. Their selected boundary triangles identify the central uv edge. Use the colour-i rim neighbours from the respective suspensions, excluding the common glued vertex. This exhibits overlapping routes at many writes on one working pole without individual tags.

There is a second type of reuse in which the new paths need not have disjoint lanes on the original L. After joining p to p′, a colour-j edge q–p can be followed immediately by a colour-k′ edge p′–w at their merged vertex P, where i,j,k′ are the three link colours. If w has a neighbour q′ of colour j with a different global name from q, the next slit along q–P–w–q′ is legal. Here use surviving incident edges outside the first cut, with the asserted endpoints after the update. P splits in the second operation. The opposite pole retains both p=p′ and q=q′. This is a way to use a previous identification to make a later three-edge route available; the full planar update determines which routes are still present. The growth rate of partitions under repeated use of such identifications is open.

The [Regina verifier](verify_rainbow_link_slits.py) classified all 17,064 choices of three cut faces over all 158 named three-site sphere parents with the first row normalized. It recognized the 4,704 closed triangles and 3,600 allowed open paths as spheres, and rejected all 8,760 other choices. It separately checked the opposite-pole equivalence relations, the exact original link table, and sphere recognition after one, two and three successive slits on a suspended octahedral link.

## Counting adaptive cuts

The preceding three-face moves may also be counted on completely varying coloured spheres. An inverse step is specified by the new black-white pair and its internal colour k. Reconnecting like-coloured neighbours forces the old cuts and recovers the parent. A terminal graph on n black sites has at most 4n such choices.

Suppose that after the first move at least one cut edge touches a tetrahedron introduced at the immediately preceding move. At reversal at least one end of that previous pair is among the at most six old neighbours of the current pair. After undoing the move choose the previous partner from the at most four incident edges of that end. The two pairs need only touch at the time of the cut since all later moves have already been undone. Colours and cut sites can vary with the history. Starting from one named sphere with q black sites, the multiplicity of any uncoloured endpoint among s-step histories is at most
\[
                    48\cdot 4(q+s)\cdot24^{s-1}\cdot 2q
                    \qquad(s\ge1).
\]
The outer factors allow the final frame and the initial root used to align the deleted table with its named representative. A rooted connected coloured graph has no residual automorphism. Count each triple of physical cut edges once. A diverging average log branching along such touching histories with q=O(s) therefore suffices even for a different choice of anchor at each step.
