# An orbit of a prepared permutation can itself be used as an ordered port

Let \(b(\pi)\) be the prepared tetrahedron cost of the ordered ball tangle for a permutation on \(n\) sites. If \(\pi\) is an \(n\)-cycle and \(a\) is any chosen initial site, there is a genuine registered permutation port for

$$
             L_{\pi,a}(j)=\pi^j(a),\qquad 0\le j<n
$$

in \(O(b(\pi)+n)\) tetrahedra. The output on the right uses the original numerical site order. The bound includes the galleries presenting both diameter orders. This lets multiplicative finite-field coordinates be used even when the degree of the extension is prime.

## A ball for the numerical and orbit orders

Glue a second ball to the **whole boundary** of the first, producing \(S^3\). On the complementary ball use the standard identity return tangle, which brings output site \(i\) straight back to input site \(i\). Its outer chart agrees with the two port disks and the lateral annulus. Its parallel returns and the boundary charts cost \(O(n)\). The \(\pi\) strands together with these returns form one polygonal circle. Traversing in the forward direction meets the returns in \(\pi\)-orbit order.

Inside this identity ball place a short straight rail beside the transverse line through the return strands, in numerical order. It is an interval \(J\). Give each return a short rung from the corresponding site of \(J\), with the interiors of the rungs disjoint from both rail and returns. For example, in a middle rectangle the transverse line and the rail form two parallel rows and the rungs are the disjoint cross edges. A single linear-size product layer meshes these rows. Cut a small open subarc of the polygonal circle just before the rung on the return \(a\), keeping both cut ends as vertices. The remaining marked interval \(I\) meets all rungs, in the order \(a,\pi(a),\ldots,\pi^{n-1}(a)\). Add one extra short parallel connector from \(I\) to \(J\) beside the first rung, with a separate foot.

The two intervals and this extra connector form a PL tree. Its regular neighbourhood is a ball, including when the original closed circle was knotted. Its closed exterior in the three-sphere is a ball. Truncate the \(n\) rungs at the neighbourhood frontier; their surviving interiors give disjoint proper strands. On each longitudinal interval tube one can take a path in the lateral boundary through the rung tips in their longitudinal order, avoiding the single small auxiliary foot. A disk collar of each path supplies the two ordered terminal disks, and the rest of the boundary is their lateral annulus. This is the [two-interval extraction](bi-eulerian-enrichment-of-registered-permutation-tangles.md) in the special case of one supplied cycle and one numerical rail.

For the price, a fixed derived-neighbourhood construction on the marked sphere, followed by the standard end chart, costs \(O(b(\pi)+n)\). Concretely, the \(\pi\)-port is prepared, so at its strand vertices the number of incident cells and the total strand lengths are \(O(n)\). The auxiliary path, rungs and identity bundle lie in \(O(n)\) more cells. The small tubes, the two longitudinal paths and their disk-port collars are charged to these cells. Applying the [prepared normal form](prepared-strands-for-composition-and-cabling.md) once keeps the asserted big-O bound. Reflection also gives the inverse list port at this cost. No knot-unknot assumption about the original orbit enters the operation.

## Several cycles and their independent powers

Choose a representative in each cycle of an arbitrary supplied \(\pi\). In increasing numerical order of the representatives, rotate their selected sites by one cycle and fix all other sites. This auxiliary permutation \(\delta\) has a linear port, by stably partitioning the selected sites onto an interval, making its cyclic shift, and undoing the partition. In \(\delta\pi\) the predecessor of each representative now runs into the next cycle. Thus \(\delta\pi\) is a single cycle whose listing starting at the first representative is a concatenation of the individual old orbit lists. This gives the entire change of coordinates between numerical names and the concatenated orbits, in \(O(b(\pi)+n)\) cells.

In these coordinates rotate the sites in each orbit block by an independently specified amount. Disjoint cyclic shifts on the consecutive blocks and their end collars cost \(O(n)\). Conjugation by the listing yields independently prescribed powers on every original orbit at the original size order. More generally use a cyclic multiplier coprime to the block length followed by any shift on that block; every unit multiplier has a [linear torus port](distinct-chord-lengths-for-every-knot-contact-matching.md). Again the summed block sizes are \(n\).

## Finite fields in both coordinate systems

Let \(q=p^k\). Number the elements of \(\mathbb F_q\) by the lexicographic coordinates of any fixed \(\mathbb F_p\)-basis. All invertible \(\mathbb F_p\)-linear maps have [uniform \(O(q)\) prepared ports in precisely these coordinates](linear-permutation-ports-for-solvable-schreier-actions.md). Take a generator \(g\) of \(\mathbb F_q^\times\). The map \(x\mapsto gx\) is linear and fixes zero. Remove the unused zero strand, with a linear collar passing to the standard disks for \(q-1\) terminals. The rest is a single cycle, and its orbit listing starting at 1 is

$$
      0,1,\ldots,q-2\longmapsto 1,g,g^2,\ldots,g^{q-2}.
$$

Consequently both the discrete-log change of coordinates and its inverse have \(O(q)\) geometric ports. This is a statement of triangulation size for a supplied field and generator; the construction includes choosing \(g\) and enumerating its orbit. For every \(e\) coprime to \(q-1\), a unit multiplier on \(\mathbb Z/(q-1)\) now supplies \(x\mapsto x^e\) on nonzero field elements. A modular shift on the exponent adds any fixed nonzero scalar multiplier. Restore zero as a separate fixed strand. This gives uniform linear ports including multiplicative inversion over every finite field.

Translations and scalar maps on the affine chart, extended by a fixed point at infinity, cost \(O(q)\). Extend inversion by exchanging zero and infinity, a bounded number of single-site interval rearrangements with linear collars. Every Möbius transformation on \(\mathbb P^1(\mathbb F_q)\) is then linear-cost. Indeed for a nonzero lower coefficient \(c\) one can write

$$
    \frac{a x+b}{c x+d}
       = \frac ac + \frac{bc-ad}{c^2}\,\frac1{x+d/c},
$$

with the usual projective conventions at the pole and infinity. The remaining affine case is immediate. None of these geometric size estimates asserts that the number of field maps by itself is superexponential in the number of sites.

## All dimensions of projective space

Let \(X_d=\mathbb P^{d-1}(\mathbb F_q)\), with \(d\ge1\). Order its points by their charts, first the points \([1,z]\) in the lexicographic order of \(z\in\mathbb F_q^{d-1}\), then the remaining \([0,z]\) in the recursively defined order on \(X_{d-1}\). Every projective semilinear map of \(X_d\) has a prepared port of size \(O(|X_d|)\), uniformly in \(q,d\) and the map.

Let \(H\) be the hyperplane at infinity. Its stabilizer \(P\) in the projective linear group acts affinely on the first chart and projectively on \(H\). The first action is affine over the prime field and therefore costs \(O(q^{d-1})\). An element \(W\) interchanging coordinates zero and one has the same linear-in-chart-size cost. It exchanges the two consecutive parameter blocks \([1,0,u]\) and \([0,1,u]\), which each contain \(q^{d-2}\) sites, and fixes the later infinity charts. On the open blocks its formula is

$$
                   [1,t,u]\longmapsto[1,t^{-1},u/t],\qquad t\ne0 .
$$

The block exchange across the intervening block is a fixed permutation of a bounded number of intervals, realizable in linear size. Inside each nonzero \(t\)-row one affine prime-field port realizes the indicated scaling of \(u\), totalling \(O(q^{d-1})\). The coarse inversion on the \(q-1\) nonzero rows uses the finite-field port above, cabled by the row width. All joins and ports are prepared at the same order. The same formula with an empty \(u\) covers \(d=2\).

Every projective linear map \(M\) belongs to \(P\) or to \(PWP\). For \(M\notin P\), the intersection of \(M^{-1}(H)\) with the first chart is an affine hyperplane. Choose \(P_2\in P\) taking this affine hyperplane to the first-affine-coordinate zero hyperplane. Its projective closure is \(W^{-1}(H)\); thus \(M(WP_2)^{-1}\) stabilizes \(H\). This supplies the two stabilizer factors and just one \(W\). Juxtaposition on the two charts, the displayed operations, and the [additive composition bound](prepared-strands-for-composition-and-cabling.md) with coefficient one on old prepared inputs give

$$
             T_d\le 2T_{d-1}+Cq^{d-1},\qquad T_1=O(1).
$$

Here an action juxtaposed on separate consecutive blocks keeps the two prepared interiors intact, adding only linear end charts. Their open strand stars away from the bounded end attachments remain intact, so the elementary relative preparation in the additive bound reestablishes a prepared port with only linear extra cost. For \(q\ge3\) the geometric series yields \(T_d=O(q^{d-1})\) uniformly. For \(q=2\), the projective points are the nonzero vectors themselves. Our chart order sorts them by the position of their first one, which is the reverse order of the consecutive leading-one blocks in ordinary binary lexicographic order. This block reversal costs \(O(2^d)\): reverse the full interval, then reverse the order inside each block, so all within-block orders are restored. Use the single linear port on nonzero vectors between this chart conversion and its inverse. Finally, a field automorphism fixes every normalized leading one, and acts prime-field linearly on each remaining coordinate array. Summing those disjoint chart sizes adds \(O(|X_d|)\), covering semilinear maps too.
