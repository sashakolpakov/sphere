# Geodesic prefixes in the nine-comparison mother

Use rows \(1,s^{-1},p,u,v\) with \(s\) a fixed cycle on \(d\) sites. Omit the comparison between \(u\) and \(v\). Suppose \(u,v\) both lie on transposition geodesics from the identity to \(p\). Each then refines the cycles of \(p\) by independently chosen noncrossing oriented partitions. Let \(m\) be the number of orbits of \(\langle u,v\rangle\) and \(b=m-c(p)\), the number of mergers of joint orbits in forming the cycles of \(p\).

If the filled stabilizer is finite, both prefixes are noncrossing in the reverse clock \(s^{-1}\). The number of finite-group inputs with a given \(b\) is at most

\[
                  C^d(2b-1)!! ,
\]

with empty matching factor one. This gives an exponential count for \(b=O(d/\log(d+1))\). There is an exact residual presentation with \(b\) generators for arbitrary \(b\). When \(p\) is also a full cycle, the geodesic-prefix hypothesis on any successful input follows from the nine comparisons themselves. The counting argument extends beyond [whole-cycle restrictions](cycle-restrictions-in-the-nine-comparison-mother.md) with the indicated merger cost.

## Six triangle rank inequalities in the physical comparison graph

The nine pairs are the edges of a triangular bipyramid on the five row names. Its base triangle has names \(1,s^{-1},p\), and the two apices are \(u,v\). Use its six triangular facets. This argument applies to any transitive table of the [nine comparisons](nine-permutation-comparisons-in-the-quaternion-mother.md), with arbitrary rows.

Make the bipartite Schreier graph with \(d\) vertices on each shore and five named matching edges at every vertex. For each pair in the bipyramid attach one disk along each alternating cycle of that pair. It is the nine-comparison presentation complex: trivializing one named matching gives the ordinary four-generator Schreier graph, and its disk words are precisely the nine first-return families. Write \(F\) for the total number of disks. For a triangular facet \(t\), restrict to its three names and their pair disks. Its components are closed orientable maps. At a plus vertex of each component use the cyclic colour order of the oriented triangle, and at a minus vertex use the reverse order. The alternating two-colour walks are precisely the face boundaries, even for alternating digons. If \(o_t,g_t,F_t\) are its number of components, sum of genera, and number of faces, then \(2o_t-2g_t=F_t-d\).

Orient the facets consistently around the bipyramid. Each component now gives a rational 2-cycle in the full complex, its oriented face sum. A given pair disk occurs in two such sums with opposite signs, since the two oriented triangles use opposite directions on the shared pair. The matrix of sums is therefore the signed incidence matrix for the graph whose vertices are triangle components and whose edges are the pair disks between them. This graph is connected. At a fixed sheet vertex, the facets containing it are linked as in the connected dual graph of the bipyramid, since every shared pair has a disk through that vertex. Two sheet vertices joined by a named matching belong to the same component of any facet using that name. Connectivity of the full Schreier graph finishes the proof. The face sums consequently span a subspace of dimension \(\sum_t o_t-1\).

The nine-comparison complex has \(2d\) vertices and \(5d\) edges. Counting each disk twice across the six facets and using Euler characteristic gives
\[
  b_1=1+3d-F+b_2\ \ge\ 3d-F+\sum_t o_t=\sum_t g_t .
\]
All ranks here are over the rationals. Thus a finite filled stabilizer requires all six facets to be planar. In particular the facet on \(1,s^{-1},q\), for \(q=u,v\), is connected and gives \(c(q)+c(sq)=d+1\). This says precisely that \(q\) is noncrossing in the order of \(s^{-1}\), including its cyclic orientation. When \(p\) is full the facet on \(1,p,q\) gives \(c(q)+c(pq^{-1})=d+1\) as well, forcing \(q\le p\).

## Common arrow coordinates and the remaining first returns

Impose the first return of the full clock and set all its arrows to one. On each \(p\)-cycle introduce one coordinate \(z_i\) per site, with one equal to one on each cycle. The \(p\)-arrow from \(i\) to \(p i\) has weight \(z_i^{-1}z_{p i}\) since its cycle product has been killed. The comparisons within \(1,p,q\) force the \(q\)-arrow from \(i\) to \(q i\) to have weight \(z_i^{-1}z_{q i}\) when \(q=u,v\) is a geodesic prefix. Indeed its triangle chart on that \(p\)-cycle of length \(l\) is connected with Euler characteristic \(1+c(q)+c(pq^{-1})-l=2\), using local cycle counts. Thus paths between any two of its sites agree in the presented groupoid. The assigned potentials realize all such arrows with no further relation. Apply this to both prefixes using the same \(p\)-paths. There is no comparison between them.

The remaining families for \(q=p,u,v\) run over the cycles of the function \(i\mapsto s(q(i))\). Each step has weight \(z_i^{-1}z_{q i}\). For either prefix, the planarity requirement in the preceding section gives a planar clock map with white vertex of rotation \(s\), black vertices of rotations the \(q\)-cycles, and one connecting edge per site. Its face cycles follow a \(q\) step and a clock step. After choosing one tree edge to each black vertex, its free paths through a black star are generated by the successive differences \(z_i^{-1}z_{q i}\), with their cyclic product already trivial. Its face words normally kill all these differences because the closed map is a sphere. This remains true in the common coordinates by taking the image of the same identities. Conversely each face word is a product of the differences. Applying this argument to both prefixes identifies the \(z_i\) precisely within each joint orbit, before the last family is imposed.

Write \(C(i)\) for the joint orbit of \(i\). The coordinates now use one \(Z_C\) per joint orbit, with one equal to one per \(p\)-cycle. The exact remaining presentation on \(b\) generators has the words
\[
             \prod_{i\text{ in }F} Z_{C(i)}^{-1} Z_{C(p i)}
                    \qquad(F\text{ a cycle of }sp)
\]
in traversal order. All their exponent rows sum to zero, so a further necessary condition for finiteness is \(b\le c(sp)-1\). For \(b=0\) the presentation has no generators. Every globally noncrossing pair of prefixes therefore succeeds for every compatible \(p\) with exactly the joint orbits as its cycles.

## Registering disconnected prefix orbits

For fixed \(u,v\), any possible \(p\)-cycle has a sphere diagram. Put its sites around an oriented circle, realize its noncrossing \(u\)-stars on one side and its noncrossing \(v\)-stars on the other. Join their tips at each site to form an edge with that label, crossing the circle once. The result on that sphere is a union of connected bipartite rotation maps, one for each joint orbit in the cycle. The underlying graphs, their edge labels, and their rotations are specified by \(u,v\), using opposite circular orientations on the two sides. Their components can each be traversed in a fixed named order.

The gaps between consecutive sites of the circle that belong to different components give possible joins. Their graph is connected on this circle. Select gaps for a spanning tree, and in each selected gap draw a bridge slightly to the \(u\) side of the circle, from just above one edge crossing to just above the next. The bridges are disjoint from the circle and do not cross one another. At a shared site they can use the two neighbouring sectors. There are \(b\) bridges over all \(p\)-cycles. Mark their end positions on the given component edges (at most two per site), together with their local insertion sectors and orders, using \(O(d)\) bits. Pair the \(2b\) marked ends, at cost \((2b-1)!!\). This constructs connected oriented rotation maps, one per \(p\)-cycle. Each augmented component is planar, with a disk for each complementary face.

The original circle crosses each site edge once below its bridge ends and avoids the bridges. In each disk face its arcs noncrossingly match the crossing positions on the incident edge sides. These positions and their boundary orders are known even when an edge occurs twice on one face. There are \(\exp(O(d))\) possible matchings over all faces since their total number of ends is \(2d\). Reading the cycles of these arcs and choosing a direction for each circle recovers \(p\), including the assignment of named components to its cycles. The rooted clock fixes every site label, and each of \(u,v\) has at most \(4^d\) globally noncrossing choices. This proves the stated bound.

For linear \(b\), the matching upper factor allows superexponential growth. The remaining first-return words must still decide which of those registrations succeed.

## Consequences for full base clocks

If \(s,p\) are both full, all successful inputs satisfy the hypotheses by the six triangle rank inequalities. Here \(b=m-1\le c(sp)-1\). Therefore the entire sector with \(c(sp)=O(d/\log(d+1))\) is exponential without any condition on the two other rows. If all three equatorial comparisons are full cycles, success forces a single joint orbit. The two globally noncrossing prefix conditions and this orbit condition are then sufficient as well.

There is also a four-family presentation for unrestricted \(p\) when only \(s\) is known to be full. Test first that \(u,v\) are both noncrossing in \(s^{-1}\), as required for finiteness. After collapsing the clock, the charts on \(1,s^{-1},q\) for \(q=u,v\) are simply connected and make all \(q\)-arrows trivial. They have no other nontrivial arrow left. There is now one free generator \(A_i\) for the \(p\)-arrow starting at each site, before the four comparisons involving \(p\) are imposed. Reading the \(p\)-step first, these comparisons give precisely the positive cycle products of the \(A_i\) for
\[
                     p,\qquad sp,\qquad u^{-1}p,\qquad v^{-1}p .
\]
This holds even when the prefixes of the clock move sites between different \(p\)-cycles.

## Entropy of full-clock completions of one fixed sphere table

Fix a single connected four-row sphere table \(1,p,u,v\). Suppose a successful full clock \(s\) is added, giving the nine comparisons with the \(u,v\) pair omitted. Let \(m\) count the joint orbits of \(u,v\), and let \(r\) restrict the cyclic order of \(s\) to each of these orbits. Set
\[
              h=\tfrac12\bigl(|sr^{-1}|-m+1\bigr),
              \qquad |a|=d-c(a).
\]
This is a nonnegative integer by the cycle count, parity and the triangle inequality. The number of such clocks with given \(h\), on the sites of the fixed table, is at most \(C^d(8h-1)!!\). Thus a stock of old tables of exponential size can gain superexponential entropy from their clock completions only with \(h\log(h+1)/d\) unbounded. In particular the successive clock concatenations that use exactly \(m-1\) joins of clock components give only exponentially many endpoints per old sphere table.

To see this, every component of \(\langle u,v\rangle\) is a connected planar two-partition map relative to the reverse clock. The disk-face matching construction above with a single connected component gives at most \(C^d\) possible \(r\) in total. The original sphere table's three-colour anchor on \(1,u,v\) is planar on each component. After contracting these simply connected components, the original three \(p\)-comparison families give a connected groupoid with trivial vertex groups. Identifying its \(m\) objects gives a free group on potentials \(W_C\), one per component with one set to one. Every \(p\)-arrow now has weight \(W_{C(i)}^{-1}W_{C(p i)}\). This identified group has precisely the three positive \(p,u^{-1}p,v^{-1}p\) families on its site arrows, since the deleted anchor comparisons all have unit weight after contraction. The additional \(sp\) rows must eliminate rational rank \(m-1\).

Initially the \(rp\) rows are all empty after reduction in the \(W_C\) since \(r\) preserves each \(C\). Join \(r\) to \(s\) by \(t=m-1+2h\) transpositions on the left. At each step the corresponding permutation of the \(p\)-clock rows is left-multiplied by the same transposition. In a split the old row's exponent vector is the sum of the two new ones and rank rises by at most one. In a join the two rows are replaced by their sum and rank cannot increase. Therefore at least \(m-1\) steps split and at most \(2h\) steps join. For a path of minimal length \(t\), the actual number of joins is the endpoint invariant
\[
 j=\tfrac12\bigl(|Q|+|Q^{-1}P|-|P|\bigr),
 \qquad Q=sp,\quad P=rp .
\]
In particular at \(h=0\), every step splits and the possible \(Q\)'s lie in the noncrossing interval below \(P\).

For completeness, the inventory at defect \(j\) from a fixed \(P\) is at most \(C_1^d(4j-1)!!\). Use the bipartite map with black and white rotations \(Q,Q^{-1}P\); its face permutation is \(P\) up to traversal convention. If there are \(o\) components of total genus \(G\), Euler characteristic gives \(j=G+a\) with \(a=c(P)-o\). List rooted component maps in increasing order of their minimum face labels, labelling the cycles of \(P\) by their smallest site. The [tree and dual-tree code](two-clock-face-relations-on-the-sextuple-schedule.md#further-return-families-of-bounded-homology-rank) uses \(C_2^d (4G-1)!!\) choices across all components, including the ordered composition of their sizes. Mark the minimum-labelled face in each component, record the subset of those minimum labels, and assign the remaining \(a\) labels to the remaining faces at cost \(a!\). Matching a fixed face cycle to its sites costs at most its length in cyclic origins, whose product is at most \(2^d\). A uniform choice of traversal convention, or a bit per component, fixes its orientation. Face traversal now labels every site and determines \(Q\). The product of the two factorial costs is at most \((4j-1)!!\), by matching on disjoint sets and using \(a!\le(2a-1)!!\). Summing the admissible choices \(j\le2h\) fits the asserted bound.
