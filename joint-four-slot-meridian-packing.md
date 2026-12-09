# Packing meridian cycles after identifying equal tetrahedral slot sets

**Later improvement.** The [short-meridian count](native-short-meridian-packing.md) and [stronger matrix theorem](three-entry-tree-pivots.md) strengthen the bound below to $C^N N^{6N/19}$ at zero rational Betti number. This note supplies the joint encoder and earlier crossover used there.

For fixed \(0\le\theta<1/3\), put \(s=1/3-\theta\). The number of connected uncoloured generalized triangulations of closed 3-manifolds with \(N\) original tetrahedra and \(b_1(M;\mathbb Q)\le\theta N\), allowing either orientability, is at most
\[
 C_\theta^N N^{(1/3-27s^2/190)N}.
\]
For rational homology spheres this gives \(C^N N^{181N/570}\), with limiting factorial exponent below \(0.317539\). This improves the earlier \(8/25=0.32\). A matched pair of tetrahedra with four equal slot labels can contribute to the same encoding as a forest of meridian cycles. Removing dual self-loops when accounting for visits also charges at least two visits per surviving omitted primal meridian. These two changes alone give \(61/192\). The stronger coefficient additionally uses the three-entry matrix theorem with larger bounded pivot blocks. [Previous three-strand count](three-strand-link-clusters.md) · [Shared-edge packing and palette](shared-edge-meridian-packing.md) · [Bounded-block pivot theorem](bounded-block-three-entry-minors.md)

## The earlier crossover

Use the preceding notes' notation. Link clusters have fixed size bound \(D\), at most \(b\le C_0N/\sqrt D\) face pairs are exceptional, \(h\) is the incidence-graph rank, and \(t=b_1(M;\mathbb Q)\). Each tetrahedron carries four distinct formal slots whose true labels are its cluster names with multiplicity positions. A face omits the last slot of the part containing its opposite corner. A good face pair has three common true labels. Let \(B\) count good nonloop face pairs whose endpoint tetrahedra have the same full set of four labels.

The earlier bounds have exponents \((h+t)/2,\ (N-B/4)/3+b,\ (N-p)/3+b\), with \(p\ge m^2/(9N+3B+m)\) and \(m\ge h-t-3b\) in the high-rank range. For a desired saving \(\delta\), taking \(b/N\) arbitrarily small gives the critical worst-case parameters \(m/N=2(s-\delta)\) and \(B/N=12\delta\). Thus the optimized crossover of those displayed scalar bounds alone is the positive root of
\[
 98\delta^2+(27+14s)\delta-4s^2=0.
\]
Any strictly smaller positive saving gives an exponential prefactor by choosing \(D\) sufficiently large. At \(\theta=0\) this crossover gives coefficient about \(0.3198601\).

## Contracting matched tetrahedra before choosing the cycles

Choose a maximal matching among the \(B\) face pairs. Its \(z\) edges cover all \(B\) edges by adjacency, so \(B\le7z\) by maximum degree four, with parallel edges allowed. Contract each matched face pair in the dual graph \(G\). A two-tetrahedron unit has four common true slots, six remaining face occurrences and a bounded local record. It records both tetrahedra, their face bijection and the identification of all four same-labelled slots. A one-tetrahedron unit is unchanged. The new dual graph has \(N-z\) units. At every unit split the remaining face half-edges by the slot they omit. Again discard exceptional edges to form its good split graph.

The cycle space of the contracted dual graph is naturally isomorphic to that of \(G\), since the matched edges are a forest. The good split graph before contraction is \(G_0\). First contract the matching edges in \(G_0\), preserving its cycle rank. In a matched unit the two split nodes for the common omitted slot have thereby been identified. Identifying split nodes for its at most three other common omitted slots costs at most three further dimensions of quotient rank. This constructs the new split graph, up to isolated nodes. Split-graph cycle spaces inject into the dual edge chain spaces, since splitting vertices never duplicates edges. Thus the image of the original meridian span modulo the new split graph has dimension at least \(h-t-3z\). Discard meridians meeting exceptional faces, losing at most \(3b\) more dimensions.

Take an integer \(0\le m_0\le \min\{3N/4,h-t-3b\}\) and set \(m=\max(0,m_0-3z)\). Choose exactly \(m\) independent images. Decompose their oriented walks in the contracted dual graph into simple cycles. Multilinearity of their nonzero exterior product selects one simple cycle from each of the \(m\) original distinct primal meridians with independent images. Their edges are inherited from the original walks and are good. Every selected cycle has a turn between distinct omitted slots at some unit, since otherwise it lifts to the split graph. [Simple-cycle selection](cactus-meridian-packing.md#choosing-independent-simple-cycles)

## Visits left by omitted meridians

Assume \(N>1\). Write \(J\) for the number of dual self-loops before contracting the matching. No tetrahedron has two, since that would isolate it in the connected dual graph. A selected simple cycle in the contracted graph never uses any of the \(J\) original self-loops. An exceptional face is avoided. At a good self-loop the two original faces have identical triples inside the same four-slot set, hence omit the same slot. The loop still lies in the split graph after contraction, and a simple cycle containing that loop could only be the loop itself, with zero quotient image. This argument does not exclude loops newly created by the matching.

Erase the \(J\) original self-loops from all raw meridian walks, before contracting any matched face. The remaining walks have total length \(6N-3J\) because each dual face pair carried three strands. A walk which becomes empty had to stay at a single tetrahedron with one self-loop and use only its two half-edges. The two corresponding local faces have just one common local primal edge, so at most one primal meridian disappears per loop. Every remaining nonempty walk has length at least two, since it is closed in a loopless graph. This counts raw occurrences, retaining any immediate backtracking. There are \(E=N+V\) primal edges by the Euler formula, where \(V\) is the original vertex count. At least \(E-m-J\) of the omitted meridians retain length at least two. Every selected simple-cycle edge is a different retained occurrence of its own meridian (even if two retained edges become parallel or become a loop at some unit). Thus, writing \(q_U\) for the number of selected simple cycles visiting unit \(U\),
\[
 \sum_U q_U\le 6N-3J-2(E-m-J)
                =4N-2V+2m-J\le 4N+2m .
\]
The inequality remains valid when the lower estimate \(E-m-J\) is negative.

## One spanning code for both savings

For a remaining dual edge \(e\), let \(q_e\le3\) be its selected-cycle load, and let \(a_U\) count pairs of cycles using the very same two half-edges at \(U\). The shared-edge proof merges disjoint eligible edges on each pair's intersection paths, where eligible means nonloop with five distinct true labels on its two endpoint units together. All other good nonloop edges between units had identical quartets before contraction if they do now. Hence at most \(B\) such edges are ineligible. A common full cycle between two selected simple cycles is forbidden by independence, and a loop cannot be shared. The intersection multigraph consequently has at most \(\sum_U f_U+3B\) edges, where
\[
 f_U=\binom{q_U}{2}
       -\tfrac12\sum_{e\ {\rm half\text{-}edges\ at}\ U}\binom{q_e}{2}+a_U .
\]
This pairwise intersection-path argument works for six incident faces just as it does for four. Each equal-turn pair contributes twice to the half-edge sum, so \(f_U\le\binom{q_U}{2}\).

For an original one-tetrahedron unit, \(f_U\le 3q_U/2\). This follows from the last inequality for \(q_U\le4\). For \(q_U=5\), four of the five distinct original meridians had exactly one visit there, with distinct turns, and at most one turn could have been newly spliced. The four half-edge loads sum to ten, giving \(f_U\le10-4+1=7\). For \(q_U=6\) all six original turns are distinct and each incident face has load three, giving \(f_U=9\). The argument uses an original meridian's visits at this particular singleton unit. Contraction elsewhere cannot increase that number.

At a two-tetrahedron unit the six half-edges each carry at most three strands and each selected cycle uses two half-edges, so \(q_U\le9\). Then \(\binom{q_U}{2}\le 3q_U/2+23\). The visit bound and \(B\le7z\) give
\[
 e_{\rm int}\le \tfrac32\sum_U q_U+23z+3B
                  \le 6N+3m+44z.
\]
The random-order induced-forest bound for multigraphs supplies a forest of at least \(p\ge m^2/(6N+4m+44z)\) cycles, taking \(p=0\) when \(m=0\). [Induced-forest estimate](cactus-meridian-packing.md#a-forest-in-the-intersection-multigraph)

The graph on the \(N-z\) units containing these cycles, unused units and connecting bridges has a plane embedding. In each component of the intersection forest, attach polygonal cycles one at a time at one unit or along an eligible shared edge, with disjoint attachment sets on each polygon, then add the bridges. The number of rooted plane records is \(C^N\), including the choices of all local incident ports, unit programs and loop or parallel-edge identifications. A cycle of length \(l\) costs at most \(l+2\) slot variables because it changes omitted slot somewhere. A one-unit attachment identifies four separate true labels on each side, and an eligible edge attachment identifies five. Consequently each cycle saves one variable in the connected four-slot count, just as in the original shared-edge proof. All bridges except possibly \(b'\le b\) exceptional ones identify three variables. The number of formal colour variables is at most \(N-z+3+3b'-p\). Expanding a matched unit back into its two tetrahedra requires no new colour, since all four of its formal labels were identified in the unit program. The palette decoder runs on the expanded original faces, for which its \(O_D(N)\) compatible-pair bound applies unchanged. Since each exceptional bridge is already glued, paying for unrecorded exceptional pairs together with the lost bridge equalities gives
\[
                 C_D^N N^{(N-z-p)/3+b}.
\]
The plane embedding is only for the auxiliary graph of units. Expanding a marked two-tetrahedron unit need not preserve that embedding. The bounded local record suffices to reconstruct its actual tetrahedra and face incidences. [Spanning code and slot accounting](shared-edge-meridian-packing.md#encoding-the-union-and-its-slot-equalities)

Set \(Y=6N+4m_0\) and \(u=m_0/Y\le1/12\). If \(3z\ge m_0\), then \(z\ge m_0/3\ge m_0^2/Y\). Otherwise, using \(x^2/y\ge2ux-u^2y\) for \(y>0\), we obtain
\[
 z+p\ \ge\ z+\frac{(m_0-3z)^2}{Y+44z}
 \ \ge\ \frac{m_0^2}{Y}+(1-6u-44u^2)z
 \ \ge\ \frac{m_0^2}{6N+4m_0}.
\]
Thus the old penalty depending on \(B\) disappears uniformly.

## Crossover on the original tetrahedron count

The low-rank count has exponent at most \((h+t)/2\). If this fails to give \((1/3-\delta)N\), then \(h-t>2(s-\delta)N\). For \(0<\delta<s\) and \(b/N\) sufficiently small, we may take \(m_0=\lfloor2(s-\delta)N-3b\rfloor\). The high-rank saving per tetrahedron, in the limit \(b/N\to0\), is at least
\[
       \frac{4(s-\delta)^2}{3(6+8(s-\delta))}.
\]
The intersection with \(\delta\) is the smaller root \(\delta_*(s)\) of
\[
 28\delta^2-(18+32s)\delta+4s^2=0.
\]
For every \(0<\delta<\delta_*(s)\), strictness allows a sufficiently large fixed \(D\) and absorbs the floor, the extra \(b\) in the exponent and all sufficiently small \(N\) into \(C_{\theta,\delta}^N\). Polynomially many integer choices for the count parameters also cost an exponential factor. In particular \(\delta=9s^2/64\) is valid throughout. Indeed \(4(1-9s/64)^2\) decreases and \((27/64)(6+8s-72s^2/64)\) increases on \(0\le s\le1/3\). At \(s=1/3\) their difference is \(31/1024>0\). At \(s=1/3\) the limiting exponent is \((\sqrt{1737}-15)/84\).

## Combination with larger bounded pivot blocks

The [three-entry matrix theorem with blocks of size at most 256](bounded-block-three-entry-minors.md) gives the improved low-rank exponent \(t+\kappa(h'-t)\) for \(h'>t\), where \(\kappa=511/1024\) and \(h'\le h\). For \(h'\le t\) the direct low-rank code suffices. Failure of this bound to reach \((1/3-\delta)N\) implies \(h-t>(s-\delta)N/\kappa\). Replace \(2(s-\delta)\) in the preceding crossover by \(x=(s-\delta)/\kappa\), still less than \(3/4\). The same strictness and choice of fixed \(D\) apply. Thus every strictly positive \(\delta\) below the smaller root of
\[
   (1+12\kappa)\delta^2-
      [18\kappa^2+(2+12\kappa)s]\delta+s^2=0
\]
is admissible. Equivalently \(x^2>3\delta(6+4x)\) in this range. For \(a=27/190\), \(\delta=as^2\) meets this strict inequality throughout \(0<s\le1/3\). Indeed \((1-as)^2\) decreases and \(3a[6\kappa^2+4\kappa(s-as^2)]\) increases on this interval. At \(s=1/3\) the difference is \(2930131/9463398400>0\). This gives the stated explicit coefficient \(181/570\). Subtracting the limiting smaller root from \(1/3\) gives approximately \(0.3175388913\) at zero Betti number.

The bounds include finite-field Betti cutoffs because rational Betti number is at most the corresponding finite-field Betti number. The same rational-homology-sphere bounds apply to the oriented actual-subgroup count and positive determinant sum by the \(12N\) rooting factor and \(9^{N+1}\) determinant bound. For \(r=N+1,\ q=\ell^r\) the positive wreath event is bounded by \(q^{-r}C^N N^{181N/570}\), uniformly in the prime \(\ell\). This estimate uses the actual face-matching law via its positive counting identity. The exponential upper bound for unrestricted sphere triangulations remains open. [Basis-event normalization](positive-homology-count.md#the-proved-bound-for-the-actual-subgroup-ensemble)
