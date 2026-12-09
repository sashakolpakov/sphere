# Effective resistance in the successive native face pairings

Let \(g=N+1\). Fix a dual spanning tree in a closed orientable triangulation with vanishing rational first Betti number and any number \(v\) of vertices. There are \(g\) paired faces outside the tree, \(g+v-1\) meridian words, and three occurrences of each generator. Start with its known Whitehead graph on \(2g\) spots. When a true pair is installed, remove its two spots and splice their three ports by the face bijection, dropping any closed strand with no outstanding port. Give each resulting edge resistance one, including edges formed by suppressing long old paths. Multiple edges retain their separate conductances. Let \(R_i\) be the effective resistance between the two spots immediately **before** installing the \(i\)-th true pair.

For **every** installation order,
\[
\prod_{i=1}^g (1+R_i)\le
\frac{\det(A^{\mathsf T}A+D)}{|\det A|^2}
\le 12^g/|\operatorname{Tor}H_1(M;\mathbb Z)|^2 .
\tag{1}
\]
Here \(A\) is any nonsingular square submatrix formed by choosing \(g\) columns of the full integer exponent matrix (generators as rows, meridians as columns), and \(D_{jj}\) is the original raw length of its selected meridian \(j\). The full matrix has row rank \(g\) because it presents the abelianization. In a one-vertex triangulation all columns are selected. In particular every pair belongs to one residual connected component. The estimate is uniform over dual trees, phases and word lengths. It applies to spheres through their actual native presentations and also counts eligible rational homology spheres under the residual graph hypotheses below.

## An exponent certificate gives a unit current

Orient the original words. The outstanding port graph at every stage is the Whitehead graph of the residual **raw** cyclic words obtained by erasing the previous generators, before any free reduction. Each of its edges is one turn, from the exit spot of one occurrence to the entrance spot of the next. Each residual turn belongs to exactly one word, even when two turns have the same endpoints. This graph is computable from installed pairs only. [Splice construction](adaptive-peripheral-support-count.md)

For a real column vector \(z\) indexed by the selected words, extend by zero on every other word and send current \(z_j\) along every residual turn of word \(j\), using the word orientation and allowing negative values. The net inflows at the two spots for each remaining generator have opposite signs, given up to the spot orientation by its coordinate in \(Az\). Indeed each occurrence has one incoming turn at its entrance and one outgoing turn at the opposite spot. Thus \(Az=e_i\) modulo the span of the previously erased generator coordinates gives a unit flow between the current pair. Loops do not affect divergence and can be omitted when minimizing energy. The energy is at most \(\sum_j D_{jj}z_j^2\) because erasure only shortens raw words. Such a flow exists since \(A\) is nonsingular over the reals. Thomson's principle bounds \(R_i\) by the minimum of this weighted squared norm.

Put \(V=D^{1/2}A^{-1}\), with columns \(v_i\) indexed by the generators. The minimum is the squared Euclidean distance \(d_i^2\) from \(v_i\) to the span of earlier columns, in whatever order was taken. For any subset \(S\), erasing predecessors outside \(S\) can only increase its successive Gram–Schmidt lengths. Its Gram determinant therefore majorizes \(\prod_{i\in S} d_i^2\). Sum over all subsets and use the principal-minor expansion to obtain
\[
\prod_i(1+d_i^2)\le\det(I+V^{\mathsf T}V)
 =\frac{\det(A^{\mathsf T}A+D)}{|\det A|^2}.
\]
Column \(j\) of \(A\) has squared norm at most \(3D_{jj}\), since individual coefficients have magnitude at most three and their absolute sum is at most that word's raw length. Hadamard and arithmetic–geometric mean give \(\det(A^{\mathsf T}A+D)\le\prod_j4D_{jj}\le12^g\). The selected raw lengths sum to at most \(3g\). The torsion order is the gcd of all nonzero maximal minors of the full exponent matrix by Smith normal form, so it divides \(|\det A|\). This proves (1) for every vertex count. In particular the bound holds for the order resulting from any deterministic decoder that selects a spot using earlier decoded pairs.

The stronger version charges each residual arc its **series resistance**, the number of original turns concatenated into it. These lengths start at one and add during splicing, so the decoder knows them without extra marks. On every contributing arc the current is still the single coefficient of its original meridian. Its total energy over arcs of word \(j\) is at most \(D_{jj}z_j^2\), since the concatenations use disjoint original turns of that word. Hence (1) and the counting results apply unchanged with series resistances. They are at least the unit-edge resistances by monotonicity, so low-resistance candidate sets can shrink.
## The resulting pairing count

Fix a numbered representative of the rooted stacked support. At each stage choose a remaining spot by a deterministic rule using the current record only. Sort the other spots in its connected component by effective resistance, breaking ties by the initial numbering. Specify the actual mate by its index and its phase by a constant-size choice. This recursively decodes the full matching without transmitting an installation order. Rooted stacked supports and their bounded local marks cost \(\exp(O(g))\) by the [native dictionary](sphere-whitehead-presentations.md).

If at each chosen spot the number of other spots of effective resistance at most \(u\) is at most \(L(1+u)^p\), the number of eligible records over all supports is \(\exp(O_{L,p}(g))\). A self-delimiting positive integer index \(j\) costs \(O(1+\log j)\) bits. Apply the volume bound at \(u=R_i\) and sum (1). One may instead encode \(e\) exceptional stages by a flag and explicit spot index, multiplying the bound by at most \(2^g(2g)^e\). The condition is required only along the path of the particular record.

For fixed maximum treewidth of the encountered spot graphs the count is at most
\[
\exp\left(O\left(\frac{g\log(g+2)}{\log\log(g+3)}\right)\right).
\tag{2}
\]
More generally it suffices that the resistance balls at the selected spots have cardinality at most \(L\exp(cu)\), with \(L,c\) fixed. Fix \(U=\max(2,\log(g+2)/\log\log(g+3))\). At \(R_i\le U\) the index costs \(O(1+U)\) bits. At larger \(R_i\) use the explicit spot number in at most \(\lceil\log_2(2g)\rceil\) bits. At most \(g\log(12)/\log(1+U)\) stages need this, by (1). The decisions cost one bit per step. This proves (2).

A bounded-degree graph of bounded treewidth has a partition into bounded-size bags forming a forest, with edges only inside a bag or between neighbouring bags. This theorem is needed for the volume estimate only; no partition is transmitted. If each bag has size \(b\), at most \(3b\) edges cross a cut given by a single bag-tree edge. For spots at bag distance \(k\), these \(k\) cutsets are edge-disjoint. Every unit current crosses each with net current one, paying at least \(1/(3b)\) energy by Cauchy–Schwarz. Thus \(R\ge k/(3b)\). After omitting empty adjacencies the bag tree has degree at most \(3b\) per connected component. Its radius \(3bu\) ball contains at most \(\exp(O_b(1+u))\) spots. Use the theorem on the underlying simple graph; repeated edges still respect the raw degree bound in the resistance calculation. [Wood, *On tree-partition-width*, Theorem 1](https://arxiv.org/abs/math/0602507)

The product estimate is unconditional on the native rational-homology-sphere class. The initial stacked support has bounded treewidth, while later residual graphs depend on the chosen mates. Bounds on the number of choices in the resistance balls, or comparable information that specifies those choices, are still needed for an unrestricted sphere count.

## Planar residuals of unrestricted treewidth

There is a deterministic choice of the next spot for which (2) holds on records whose residual graphs stay planar **along this decoder**. The fixed-treewidth statement above has the same order convention for its chosen rule. The mere existence of an unspecified order with either property does not supply its reconstruction for free.

For bounded-degree finite simple planar graphs, Gurel-Gurevich and Nachmias prove that, for every sufficiently large \(k\), a positive proportion of vertices \(v\) have some set \(B\) containing \(v\) with \(|B|\le Ck\) and wired effective resistance from \(v\) to the complement at least \(c\log k\). This is a statement about suitable choices of the root. For a planar component with parallel conductances use its underlying simple graph; each retained conductance increases by at most three on restoring multiplicities, so the lower bound loses at most that factor by comparison of energies. Loops do not affect this resistance. If the chosen component has at most \(Ck\) vertices take the entire component with infinite escape resistance. [Gurel-Gurevich–Nachmias, Lemma 3.6](https://arxiv.org/pdf/1206.0707#page=11)

Set \(k=\lceil\exp(\sqrt{\log(g+2)})\rceil\), increasing it to a fixed minimum if necessary. At each stage use the component of the least remaining spot. Choose a witnessing root and set deterministically there, for example by exhaustive search with the inherited numbering. Use a fixed fallback rule if there is no witness; a record in the planar sector never needs it. If the true mate lies in \(B\), its index costs \(O(\log k)\) bits. If it lies outside, resistance to that particular spot is at least \(c'\log k\) by Rayleigh monotonicity. By (1) this second case occurs \(O(g/\log\log(g+3))\) times and may then cost \(O(\log g)\) bits. The total, including flags and phases, yields (2). This argument also tolerates \(e\) arbitrary flagged exceptions at the cost stated above; the rule at those stages is again deterministic.

## Averaging over all installation orders

There is an exact way to allow flexible orders while retaining their multiplicity. Fix the numbered support on \(2g\) spots. A completion \(M\) specifies all pairs and their three possible phases. It has exactly \(2^g g!\) oriented installation orders: order its pairs, then choose the first endpoint of each pair. At each partial record and chosen first endpoint, rank **all** possible mates by a deterministic rule, with ranks \(1,\ldots,2h-1\) when \(h\) pairs remain. For the resistance order put candidates in other components last and break every tie by the original numbering. The ranking can depend on the entire previously decoded record, but not on unrevealed pairs. Write \(j_i(M,\omega)\) for the actual mate's rank in order \(\omega\).

For \(s\ge0\), put \(H_m^{(s)}=\sum_{j=1}^m j^{-s}\). Summing over **all** completions gives
\[
\sum_M\mathbb E_{\omega}\prod_{i=1}^g j_i(M,\omega)^{-s}
 =3^g\prod_{h=1}^g H_{2h-1}^{(s)}.
\tag{3}
\]
To prove this, sum weights over the full decision tree of directed installation histories. At a state with \(h\) pairs remaining there are \(2h\) first endpoints, one candidate of each rank for each endpoint, and three phases for each candidate. Inductively the total weight of all descendants depends only on \(h\), so it is \(\prod_{h=1}^g 6h H_{2h-1}^{(s)}\). Divide by the common number \(2^g g!\) of histories of each completion. At \(s=0\) this recovers the ordinary count \(3^g(2g-1)!!\). For \(s>1\), the right side of (3) is at most \((3\zeta(s))^g\). No topology or resistance estimate is used in this identity.

More generally fix any adaptive probability distribution \(\pi\) on the next first endpoint, depending only on the already revealed record. For a specified completion reveal that endpoint's true mate and phase, then repeat. This gives a probability measure on its installation orders, possibly concentrated on a single order. Identity (3) holds unchanged with expectation for this measure: the weighted decision-tree induction now uses \(\sum_v\pi(v)=1\) at every state and gives \(3H_{2h-1}^{(s)}\) per level directly. Uniform endpoint choice recovers the displayed uniform-order identity, and a point mass recovers the deterministic decoder. All expectation and probability consequences below hold for a fixed such policy. The policy cannot depend on unrevealed choices of the particular completion.

Let \(J(M,\omega)=\sum_i\log j_i(M,\omega)\), with natural logarithms. For any \(C\ge0\), (3) gives
\[
\sum_M\Pr_{\omega}\{J(M,\omega)\le Cg\}
 \le \bigl(3\zeta(s)e^{sC}\bigr)^g\qquad(s>1).
\tag{4}
\]
In particular a class is exponentially counted if each of its completions has probability at least \(e^{-C'g}\) of such an order, for fixed \(C,C'\). Alternatively, the mean bound \(\mathbb E_{\omega}J(M,\omega)\le Cg\) implies the same conclusion directly by Jensen's inequality. The exponential count of rooted stacked supports and bounded local marks may be included afterwards. This produces an upper bound for unmarked triangulations whenever every triangulation in question has at least one support representation satisfying the hypothesis.

For the resistance ranking, call an order good if every selected endpoint has at most \(L(1+u)^p\) possible mates of resistance at most \(u\), at least at the actual mate's resistance. On the rational-homology-sphere class, (1) implies
\[
 J(M,\omega)\le g\log L+pg\log12
       -2p\log|\operatorname{Tor}H_1(M;\mathbb Z)|
\]
for every good order. Consequently the sum of the good-order probabilities over all eligible completions is exponentially bounded, even if the probabilities vary between completions. A lower bound \(e^{-O(g)}\) for that probability on **every sphere** would prove the desired exponential sphere upper bound. This is a separate sufficient route from one fixed deterministic decoder: such a decoder might certify just one order per record, without supplying the required fraction of uniform orders. Both routes require more than the unencoded existence of an arbitrary good order.

One sufficient multiplicity condition is a recursively closed collection of good partial states in which, with \(h\) true pairs left, at least \(\alpha h\) of those pairs have an admissible first endpoint and lead to another good state, for fixed \(\alpha>0\). There are then at least \(\alpha^g g!\) good directed histories and their fraction is at least \((\alpha/2)^g\). The remaining pair identities are used only for this lower-bound proof, not supplied to the decoder. In contrast, one good directed history may have fraction only \(1/(2^g g!)\), which cannot cancel the factorial loss.

Equation (3) and its consequences are elementary weighted counting statements. They do not establish that full normal generation gives either the mean rank budget or the required good-order fraction. Proving such coverage, obtaining another counted representation, or constructing a superexponential sphere family remains the open step.
