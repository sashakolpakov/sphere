# Graph covers, unordered pairs, and the sphere indicator

Let a connected, orientable face-pairing table have \(N\) tetrahedra and spherical vertex links. Its dual multigraph \(X\) has \(N\) vertices, \(2N\) edges, and one marked cyclic walk \(\gamma_e\) around each primal edge \(e\). Fix a vertex of \(X\) as root. The [universal Hamiltonian refinement](dual-hamiltonian-subdivision.md#simultaneous-control-of-the-edge-degrees) permits one vertex of the triangulation and marked walks of length at most 144 at linear cost with exponential inverse multiplicity.

For an integral homology sphere, let \(\delta\) be the least degree greater than one of a connected cover of \(X\) in which all marked walks close once on every sheet. Let \(\eta\) be the least degree at which such an admissible cover has positive first Betti number over \(\mathbb F_2\) after imposing the lifted marked walks. Empty minima are infinity. A graph construction gives
\[
                       \delta\le\eta\le\binom{\delta}{2}
\]
when finite. Both minima are infinite precisely for \(S^3\). Given the first cover, one obtains the second by searching its fibrewise square. Natural alternating and symmetric actions yield an additional multiplicity inequality for actual subgroups.

## Marked walks and rooted covers

Attaching disks along the \(\gamma_e\) gives the dual two-skeleton. The remaining dual three-cells at material vertices preserve its fundamental group. Thus \(\Pi=\pi_1(M)=\pi_1(X)/\langle\!\langle\gamma_e\rangle\!\rangle\), where paths from the root to the marked walks may be chosen arbitrarily. Orient the graph edges, and choose a spanning tree. Normalize sheet transports on its edges to the identity. A degree-\(d\) graph cover then has one sheet permutation on each of the \(N+1\) remaining edges. It is connected when their joint action is transitive. It extends over the two-cells precisely when the signed permutation product along each \(\gamma_e\) is the identity. This requires the walk starting on each of its \(d\) sheets to return to that sheet after its single prescribed traversal. It imposes every conjugate of each return. The cover extends uniquely up to based isomorphism over the remaining three-cells.

For an admissible transitive tuple \(\rho\), form a binary matrix \(L_\rho\). Rows are the \(2dN\) edges of the lifted graph. Columns are the \(d\) single lifts of each marked walk, represented by their edge traversals modulo two. Each original face pairing has three edge incidences, so each lifted edge occurs exactly three times across all columns before reducing modulo two, including repeated incidences. The graph cycle-space dimension and cellular homology give
\[
 b(\rho)=\dim_{\mathbb F_2}H_1(M_\rho;\mathbb F_2)
          =dN+1-\operatorname{rank}_{\mathbb F_2}L_\rho .
\]
The sparse matrix takes \(O(dN)\) operations to construct from sheet permutation tables since the total length downstairs is \(6N\). A binary cocycle assigns bits to edges with sum zero on the lifted marked walks. The coboundaries, differences of vertex labels, have dimension \(dN-1\). A nonzero cohomology class gives a connected double graph cover satisfying all lifted walk conditions.

Let \(a_d\) be the actual number of index-\(d\) subgroups of \(\Pi\), and set
\[
 u_d(\Pi)=\sum_{[\Pi:J]=d}\big(|\operatorname{Hom}(J,C_2)|-1\big).
\]
The latter counts chains \(K\triangleleft J\le\Pi\) with \([J:K]=2\), \([\Pi:J]=d\). Sum \(1\), respectively \(2^{b(\rho)}-1\), over admissible transitive tuples and divide by \((d-1)!\). Indeed an actual subgroup specifies a pointed coset set. It has exactly \((d-1)!\) distinct labellings of the action taking the basepoint to 1, since a transitive action has trivial centralizer fixing a point. If sheet labels are retained at every graph vertex before the tree normalization, the denominator acquires the additional factor \((d!)^{N-1}\). Forgetting the root counts conjugacy classes.

## A quadratic degree bound by a graph construction

Given any admissible connected \(d\)-cover, take the graph of unordered pairs of distinct sheets over each vertex, transporting both entries by the same original edge map. Over it take the graph of ordered pairs, with its free swap involution. Every marked walk closes in both graphs. Write \(F\le S_d\) for the transitive image. Components of the unordered-pair cover correspond to its orbits \(O\) on pairs. Each component has degree \(|O|\). Its ordered-pair double is connected exactly when the stabilizer of one pair in \(O\) exchanges its entries. The exchange character to \(C_2\) on the component's based subgroup is nonzero precisely in that case.

If \(|F|\) is even, an involution in \(F\) interchanges two letters. Their pair gives a component with connected double. Conversely an element exchanging a pair has even order, so the construction succeeds precisely for even \(|F|\). One can find connected components and check whether a component of ordered pairs is preserved by swap in \(O(Nd^2)\) vertex and edge operations. A spanning tree of the corresponding unordered component gives a cocycle certificate. Order its root pair, propagate the order along the tree and record which edges reverse it. At least one edge reverses it, and every marked walk has sum zero.

If \(M\) is an integral homology sphere, \(\Pi\) is perfect. Every nontrivial finite image is perfect and has even order by Feit–Thompson. Residual finiteness of 3-manifold groups produces a nontrivial connected admissible cover whenever \(\Pi\ne1\). These facts prove the assertions on the two minima and, by Poincaré, the sphere indicator. In particular, for \(D\ge2\), absence of positive binary cover homology up to degree \(\binom D2\) excludes every nontrivial admissible action of degree at most \(D\). For general closed oriented manifold inputs one first checks integral abelianization in the original marked-walk complex. A nontrivial group of odd finite order, for instance, evades a test that uses only binary homology of its subgroups. [Residual finiteness and cover homology](khovanov-spins-and-sphere-subgroups.md) · [Feit–Thompson, Chapter I](https://msp.org/pjm/1963/13-3/pjm-v13-n3-p01-s.pdf#page=1)

A finite cutoff in terms of input size follows from the [common finite target theorem](universal-simple-sphere-detector.md). For every \(N\)-tetrahedron integral homology sphere other than \(S^3\), the target \(Q_N\), with \(\log|Q_N|\le e^{CN}\), supplies a nontrivial finite perfect image \(F\). The preimage of an order-two subgroup gives \(\eta\le |F|/2\le |Q_N|/2\). The quadratic estimate uses the least available transitive degree. For \(A_d,\ d\ge10\), every proper subgroup of index strictly below \(\binom d2\) is \(A_{d-1}\) fixing a letter, by the small-index theorem. These groups are perfect, while a two-letter set stabilizer maps onto \(C_2\). Thus the quadratic degree is sharp for homology characters required to factor through subgroups of that specified finite quotient. Other finite quotients of the manifold may yield smaller witnesses. [Dixon and Mortimer, Theorem 5.2A](https://doi.org/10.1007/978-1-4612-0731-3) · [Small-index theorem with \(4k\le d\), applied with \(k=2\)](https://lemmata.iol.berlin/small-index-subgroups)

The cutoff for a pointwise exact indicator cannot be polynomial in graph size. The [Seifert examples with a prime dividing every nontrivial finite image](common-finite-targets.md) have triangulations of size \(O(\log p)\) for arbitrarily large primes \(p\). A nontrivial image in \(S_d\) forces \(p\mid d!\), hence \(d\ge p\). Linear Hamiltonian bounded-degree recoding preserves the manifold, so along a sequence of bounded-return records of size \(N\), both minima are at least \(e^{cN}\). An upper bound on the count may still allow such inputs as false positives.

On the [simple cubic graph constructed from the triangulation](cubic-local-cover-sphere-graphs.md), one may use all simple cycles of length at most 38 as the marked list. It is intrinsic to the graph. If there are \(v\) base vertices, the rank calculation for a connected admissible degree-\(d\) cover becomes \(1+dv/2-\operatorname{rank}_{\mathbb F_2}L_\rho\). The list of cycles and their total length are \(O(v)\) for fixed length bound and degree three. The same ordered-pair construction therefore supplies graph witnesses for this version of the indicator as well. In an admissible cover the lifted span is also the span of all short simple cycles upstairs. Lifts of a simple marked cycle are simple. Conversely a short cycle upstairs projects to a closed walk of the same length, which splits at repeated vertices into short simple cycles and spurs. Each resulting cycle closes on every sheet, so the splitting lifts recursively and preserves its mod-two edge vector.

## A multiplicity inequality for actual alternating and symmetric actions

Let \(\Pi\) be any finitely generated group. Let \(a_d^A,a_d^S\) count the actual index-\(d\) subgroups whose coset actions have image \(A_d,S_d\), respectively. For \(d\ge7\) and \(e=\binom d2\),
\[
                   u_e(\Pi)\ \ge\ \frac{d-1}{2}
                          \big(a_d^A(\Pi)+3a_d^S(\Pi)\big).
\]
For a fixed normal kernel with quotient isomorphic to \(F=A_d\) or \(S_d\), there are exactly \(d\) actual natural point stabilizers. Indeed all identifications with the natural \(F\) differ by conjugation in \(S_d\) when \(d\ge7\), preserving its \(d\) point stabilizers. The \(e\) two-letter set stabilizers are distinct, since each has its own pair as its unique two-letter orbit. The action on unordered pairs is faithful, so each pulled-back set stabilizer has the original kernel as its core. Stabilizers coming from different kernels cannot overlap. In \(A_d\) the set stabilizer is \(S_{d-2}\), with its action on the pair determined by the sign on the complement. In \(S_d\) it is \(C_2\times S_{d-2}\). The set stabilizers therefore have one and three nonzero binary characters, respectively, all of which pull back to their preimages. Summing over kernels proves the inequality. It survives summation over any ensemble with nonnegative weights. [Wilson, alternating-group automorphisms](https://webspace.maths.qmul.ac.uk/r.a.wilson/FSG/notes1.pdf) · [Symmetric-group automorphisms outside degree six](https://arxiv.org/abs/1412.1855)

## Aggregating graph-cover data over the physical strip

For a conjugacy-invariant weight \(w(F)\) of transitive subgroups of \(S_d\), the normalized sum of \(w(\operatorname{im}\rho)\) over admissible transitive tuples is
\[
 \frac1{(d-1)!}\sum_{\substack{F\le S_d\\F\ {\rm transitive}}}w(F)
       \sum_{J\le F}\mu(J,F)|\operatorname{Hom}(\Pi,J)|.
\]
Here \(\mu\) is the subgroup-lattice Möbius function on actual subgroups. The inner sum counts epimorphisms with image precisely the specified concrete \(F\) by inversion of the image decomposition. For example \(w(F)\) can count unordered-pair orbits of a given degree whose ordered double is connected. It can also select each natural monodromy on the right of the inequality. This computes its guaranteed contribution to binary cover homology at degree \(\binom d2\) using targets of orders dividing \(d!\). The full statistic \(u_e\), including chains arising from other quotient maps, follows from the [transitive wreath formula](graded-strip-homology-transfer.md#homology-of-the-actual-subgroups).

Each finite target uses the [all-mate strip transfer](finite-group-strip-transfer.md). A common circuit weight is obtained by choosing passive multiplicity \(L/|J|\) for \(L=d!\). Thus for fixed \(d\) one can calculate these circuit-weighted aggregate graph-cover statistics in polynomial time in the strip size, including the sum over support words. The [graded transfer](graded-strip-homology-transfer.md) supplies the additional nonnegative determinant weight. Isolating its leading coefficient to impose the one-vertex rational homology sphere condition has the separate interpolation cost specified there. These calculations count ordinary graph covers with all returns closed. An upper estimate for the number of base pairings surviving simultaneous tests in growing degrees remains open.

