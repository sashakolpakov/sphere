# Reversing cycle registrations and the remaining signed words

Fix permutations \(a,b\) on \(d\) sites such that their action is transitive and
\[
                  c(a)+c(b)+c(a^{-1}b)=d+2 .
\]
Thus the three-colour base \((1,a,b)\) is connected and planar. Register its fourth matching by an involution \(p\) satisfying \(pap=a^{-1}\). The [connected-base positive presentation](three-positive-cycle-orders-at-each-cubic-pole.md#which-three-fixed-shifts-occur) reads the positive cycles of the three permutations
\[
                          p,\qquad a^{-1}p,\qquad b^{-1}p .
\]
These permutations are the inverses of the convention used in that presentation. Reversing all cyclic words gives an isomorphic group by inverting every generator. This stock can be used directly on \(2d\) native tetrahedra, or independently at both poles of the fixed cubic parent.

**Signed presentation.** The involution \(p\) pairs some equal-length cycles of \(a\) by reversals and reflects each other cycle individually. For every pair choose a first member, assign its sites a letter \(x\) and assign the partner's sites \(x^{-1}\). Assign the identity to every site in an individually reflected cycle. The full quotient is presented on these pair variables by the signed products along the cycles of \(b^{-1}p\). In particular testing this last group for triviality alone decides the sphere condition.

Indeed the first two involutions impose inverse labels across each transposition and the identity at each fixed point. Since their product is \(a^{\pm1}\), all sites in one \(a\)-cycle carry the same letter. On a reflected cycle with slots numbered modulo \(l\), the involutions act by \(j\mapsto t-j\) and \(j\mapsto t-1-j\). One of them has a fixed point, including when \(l\) is even. On a paired pair there are no more constraints than the single inverse identification. These substitutions are Tietze eliminations. For \(h_l\) named cycles of length \(l\), choosing exactly \(k_l\) paired pairs contributes
\[
   \frac{h_l!}{(h_l-2k_l)!\,2^{k_l}k_l!}\ l^{h_l-k_l}
\]
registrations, independently for each length. In particular \(2q\) triangles paired without fixed triangles give \((2q-1)!!\,3^q\) registrations *on one fixed base*, before the last test. On a fixed connected base at most \(48d\) such named registrations give the same unmarked output. Indeed the four vertex colour names extend from one tetrahedron by propagation across faces, and the two shore choices cost two. The gauge on normalized connected base permutations is then determined by the image of one named site. A rooted fibre suffices in the opposite-pole transfer as well.

## Boundary templates include every sphere

Take the oriented side occurrences of the \(2q\) triangles of a triangulated two-sphere. Set \(a\) equal to the triangle rotation, and \(b\) to the exchange across an edge, so \(d=6q\). The displayed Euler count is the Euler formula for this map since \(b=b^{-1}\). A matched triangle pair and an orientation-reversing side identification give exactly a paired pair above. In the all-paired case the \(bp\)-orbit crosses a glued triangle and then advances to the other occurrence of its identified edge. Its signed word reads the face-pair crossings around that edge. The two traversal directions give inverse cyclic relators.

For an arbitrary closed orientable \(N\)-tetrahedron triangulation, open its dual spanning tree to a stacked ball. Its \(2N+2\) boundary triangles produce just such a base, with \(q=N+1\). Every edge of this ball is on its boundary, as seen by attaching each tetrahedron to one boundary triangle in turn. In the original dual presentation, contracting the opening tree therefore leaves exactly the generators and edge relators just described. In particular each original sphere gives a passing registration. A rooted decorated tree of the \(N\) tetrahedra and one boundary-flag image recover the original input from its registered base, with at most \(C^N\) choices. The same bound applies to the number of base templates as the decorated tree determines its boundary rotation and edge pairing. Thus unbounded logarithmic count per tetrahedron for unrestricted spheres is equivalent to unbounded logarithmic count per side in the *largest passing all-paired stock on one boundary template at each size*. This counting reduction permits different templates at different sizes. It [uses the earlier dual-tree opening](involutive-fourth-mapping-cone.md#the-fixed-triangular-dipole-sector-contains-every-opened-sphere-table).

## A positive inventory at one fixed template

Suppose the boundary has a simple dual graph \(D\). Choose any graph matching \(M\). For each matching edge pair its endpoint triangles using the unique reversal registering their shared edge. Reflect all other triangles, with any of the three phases per triangle. One side of every paired triangle is fixed by \(bp\), giving a unit word for its pair generator. Hence all
\[
                         \sum_{M\text{ matching in }D} 3^{2q-2|M|}
\]
registrations give spheres and are distinct on the named base. For the triangular bipyramid on a \(q\)-gon, \(q\ge3\), the dual is the prism \(C_q\mathbin{\square}K_2\). The inventory equals \(\operatorname{tr}(T^q)\), where the row and column index subsets of the two horizontal edges occupied at successive vertical rungs, in the order empty, top, bottom, both, and
\[
 T=\begin{pmatrix}10&3&3&1\\3&0&1&0\\3&1&0&0\\1&0&0&0\end{pmatrix}.
\]
Intersecting incoming and outgoing sets conflict. For disjoint sets each unmatched vertex receives one of three reflection phases; at an empty-to-empty transition the vertical dimer contributes one more option. The exponential growth constant is the largest root of \(x^3-11x^2-9x+1\). Indeed the antisymmetric eigenvalue is \(-1\) and the remaining characteristic polynomial follows on the symmetric subspace. Rung subsets alone supply \(10^q\).

## Finite cyclic examples and arbitrary inactive reflections

With exactly one paired pair the group is cyclic. For each \(bp\)-cycle subtract its number of visits to the second triangle from its number to the first. The group is \(C_h\) where \(h\) is the gcd of these absolute differences, using \(C_0=\mathbb Z\).

For an explicit infinite family on the same prism choose just the two triangles at a single rung as the active pair. The rung and the length-three detours via the previous and next rungs give three internally disjoint dual paths between them. At the four internal triangles set the reflection to exchange the two traversed sides. Reflect each of the other \(2q-6\) triangles arbitrarily. Following a side through the inactive reflections now connects the three ports of the first active triangle bijectively to the three ports of the second. This bijection reverses the oriented orders: deleting the interiors of the active triangles leaves an annulus, and these three disjoint strands carry the induced orders on its two boundary components oppositely. Equivalently, orient the bipyramid's triangles consistently and read the three paths as left, rung, right on one end and right, rung, left on the other. One of the three active registrations aligns with these connections and yields three unit words. Either of the other two gives a three-cycle on each active triangle after suppressing the inactive sites. The two words are \(x^3,x^{-3}\), hence the complete group is \(C_3\). This gives exactly \(2\cdot 3^{2q-6}\) named choices in the stated family at the chosen rung.

More generally the same suppression is a first-return computation. Take the graph of \(b\)-edges and the reflection transpositions of inactive triangles. A path starting at an active port reaches either another active port or a fixed reflection terminal. In the latter case it retraces itself. This gives an effective involution on the active ports. Its product with the active registration reads every remaining signed word; cycles avoiding the active ports contribute empty words.

The [checker](verify_reversing_cycle_registrations.py) compares the signed reductions with direct native sphere recognition and fundamental groups, enumerates the prism's matching inventory, and checks the cyclic family with arbitrary inactive phases.
