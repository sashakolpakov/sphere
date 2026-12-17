# When peripheral words turn an imprimitive action into one cyclic rotation

Suppose a connected oriented ribbon graph of rank \(r\ge1\) has a distinguished spanning tree. Read its \(r\) cotree edges as a free basis. Suppose an action sends these generators to signed basis letters up to one common inner automorphism and preserves the multiset of oriented boundary conjugacy classes. Then it acts on the \(2r\) directed letters by rotations of their order at the contracted tree. This gives an exponential ceiling on records recovered in the graph when its cyclic quotient is planar, even with interchanged packets and unbounded packet size.

Contract the tree to a vertex, with dart reversal \(\iota\), vertex rotation \(R\) a full cycle, and boundary successor \(D=R\iota\). A free cancellation going from \(a\) to \(Da\) would give \(R\iota a=\iota a\), impossible. Each oriented dart appears exactly once across all the cyclically reduced boundary words. Their cyclic conjugacy classes thus specify \(D\) uniquely in the named basis, including words of length one. A common inner automorphism has no effect. Any signed permutation \(P\) preserving this multiset commutes with both \(D\) and \(\iota\), hence with \(R=D\iota\). Thus \(P\in\langle R\rangle\).

## Exact count at prescribed period

Fix a starting dart, its cyclic order, and the subgroup of rotations of order \(L\mid 2r\). Write \(d=2r/L\). The exact number of invariant edge pairings with genus-zero quotient is
\[
 \sum_{e=0}^{\lfloor d/2\rfloor}
 \mathbf 1_{\{L\ {\rm even}\ \text{or}\ 2e=d\}}
 \binom d{2e}\operatorname{Cat}_{e}\,L^e.
\]
This includes pairings invariant under a larger subgroup. Two paired distinct dart orbits can be aligned by exactly \(L\) shifts, the reverse alignment being forced. An orbit paired with itself has to use the half-rotation, available only at even \(L\). In the quotient it is one edge ending at a leaf, after subdivision at the fixed midpoint. The \(e\) pairs of distinct orbits must form a noncrossing matching of their selected germs in quotient cyclic order, the genus-zero criterion for an oriented one-vertex map. Every shift and every forced half-rotation lifts. The [verifier](count_periodic_peripheral_pairings.py) exhausts all pairings and all periods through twelve darts.

The sum is at most \((1+2\sqrt L)^{2r/L}\), hence exponential uniformly in \(L\). Choosing a generator of the subgroup costs at most \(2r\). For a quotient of genus \(g\) the bound becomes \(C^r(4g-1)!!\), with genus-zero factor one. Remove the quotient leaves and delete edges along a dual spanning tree. The remaining one-vertex, one-face map has \(2g\) edges. Mark its \(4g\) surviving darts and encode their pairing arbitrarily. The other ordinary bands form a noncrossing pairing in the single face, whose boundary order is determined by the surviving map and the known vertex slots. The dart marks, noncrossing edges, leaves and relative shifts together cost \(C^r\).

If the original graph has \(O(r)\) edges, restore its tree as a rooted plane tree inside the contracted disk. Distributing the ordered surviving darts among its corners costs \(C^r\) by weak compositions. Root choices, finite edge roles and orientations preserve this bound. Thus it applies to inputs recovered from the marked graph without supplying the names of a basis separately.

In a periodic bundle application the quotient here comes from extending the rotation over the ribbon surface, with possible branch points at the central vertex and inverted-edge midpoints. Its ordinary genus is the genus in the estimate. An application must identify its quotient or its peripheral data with those in the proposed sphere filling. The [central packet table](the-horizontal-register-in-the-central-split-packet-table.md) illustrates how a level graph retains the entire permutation. When different letters have different conjugating words, the action on the literal dart successors requires a separate argument. The [universal inverse-conjugate count](the-inverse-conjugate-slice-contains-every-sphere.md) does not supply the signed-basis hypothesis for arbitrary spheres.
