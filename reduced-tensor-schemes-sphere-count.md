# Reduced tensor schemes at the sphere-counting scale

All sphere triangulations occur, with linear size and exponential inverse ambiguity, already among four-coloured graphs which **are their entire Gurau–Schaeffer reduced scheme**, at a common triple of linear jacket genera for each original size budget. There are also factorially many nonspherical schemes in exactly that stratum before homology conditioning.

## A common stratum of unreduced size

Gurau–Schaeffer first remove melonic decorations, then replace chains of \((D-1)\)-dipoles by chain vertices. At \(D=3\) a two-dipole requires two parallel graph edges and an elementary melon requires three. Therefore a simple connected four-coloured graph of positive degree already equals its own reduced scheme. Their finiteness theorem concerns fixed degree and dimension. [Gurau–Schaeffer, Theorems 1, 5 and 6](https://arxiv.org/pdf/1307.5279#page=18)

Use the [linear common-profile padding](proper-colour-return-quotients.md#one-common-profile-at-linear-size) of every connected closed orientable triangulation of size at most \(N\) to an **honest simplicial** triangulation with the same \(T=O(N)\) tetrahedra and \(V\) vertices for all inputs at this size budget. This preserves the underlying manifold with inverse multiplicity \(\exp(O(N))\). Its flag subdivision has \(n=24T\) tetrahedra, with the four ranks colouring the transitions. The dual graph is simple: changing one rank of a maximal chain cannot produce the same different chain as changing another rank. This uses genuine simplicial input; the first subdivision of a generalized self-paired tetrahedron may still have parallel dual edges.

The six bicoloured circle counts in order \(01,02,03,12,13,23\) are \(4T,6T,6T,4T,6T,2(T+V)\), by counting incidences of old simplices of the complementary ranks. A jacket has \(24T\) vertices, \(48T\) edges, and every bicoloured face except one pair of opposite colour pairs. Euler characteristic therefore gives its three genera as the multiset
\[
 \{T+1,\quad 3T-V+1,\quad 4T-V+1\}.
\]
Their sum is \(8T-2V+3\). Thus each jacket genus is linear on the common padded family, and every graph is already a reduced scheme, with zero chain vertices. An exponential bound for the spheres among these particular schemes would bound every sphere triangulation at the original scale. Conversely the unrestricted sphere bound would bound that subclass since its size is \(O(N)\) and the colours cost at most an exponential. [Earlier degree-only comparison](homology-projector-estimates.md)

At that same linear degree and jacket profile there are \(\exp(\Omega(N\log N))\) nonspherical schemes. A fixed triangulated \(\#^2(S^1\times S^2)\) has at least \(d!\) actual connected degree-\(d\) covers: take one generator of \(F_2\) to be a full cycle and the other arbitrary in \(S_d\), divided by \((d-1)!\) permutations of nonroot sheets. All the completed groups are \(F_{d+1}\). Take \(d\) proportional to \(N\) under the size budget. Forgetting the cover and applying the common padding costs at most \(\exp(O(N))\) choices. This is a positive-first-Betti-number construction. No factorial lower count for integral homology spheres follows.

## Uniform degree range

Among the three jackets choose one of least genus \(h\le\omega/3\). Its rooted map contains the entire graph after recording the edge colours with a constant number of choices per edge. Rooted orientable maps of genus \(h\) with \(O(n)\) edges have count \(C^n(h+1)^{2h}\) uniformly: take a primal tree and disjoint dual spanning tree. The remaining \(2h\) edges have ends distributed among the corners of the first tree at exponential cost; pairing them costs at most \((4h)^{2h}\). The resulting unicellular submap has a disk complement, in which the remaining ends and noncrossing chords have exponential cost. Summing over the possible genera gives
\[
 \#\{\text{rooted connected four-coloured bipartite graphs of size }n
                   \text{ with degree }\le w\}
 \ \le\ C^n(w+1)^{2w/3}.
\]
The number of possible genera is \(O(n)\). In particular \(w=O(n/\log(n+1))\) gives an exponential count with no assumption on the represented manifold. Rivasseau uses the low-genus jacket principle for homology spheres; here the stipulated total degree gives the uniform bound. [Rivasseau, §3](https://arxiv.org/pdf/1303.7371#page=7) · [Uniform tree–cotree map count](partial-surface-cover-count.md)

The scale \(w\log(w+1)=O(n)\) is necessary for such a uniform guarantee using only a degree cutoff on manifold triangulations. Take the degree-\(d\) covers above of one fixed honest triangulation with \(t_0\) tetrahedra and \(v_0\) vertices. Flag-subdivide without common padding. At least \(d!\exp(-O(d))\) distinct rooted cores occur, all at \(n_d=24t_0d\), with degree \(\omega_d=(8t_0-2v_0)d+3=\Theta(d)\). Insert any number of elementary melons away from the marked edge to reach any even order \(n\ge n_d\); these standard insertions replace a local ball, preserve the manifold and preserve degree. The rooted melonic core recovers the initial graph. Thus on every even sequence \(n_d\le n=o(d\log d)\), the number at the single degree \(\omega_d\) is superexponential in \(n\). Passing to unrooted graphs costs at most \(O(n)\). This proves sharpness at the stated scale, without specifying counts at every integer degree. [Gurau–Schaeffer, §4](https://arxiv.org/pdf/1307.5279#page=11)

## Amplitudes and convergence

Boulatov's finite-group amplitude imposes every face equation on a single assignment. Gauge normalization recovers the number of based homomorphisms; the trivial homomorphism always contributes. On the factorial family at the common profile the count is \(|Q|^{d+1}\), compared to one on spheres. Thus positive, unrestricted finite-group amplitudes cannot have an exponential sphere-normalized aggregate at that profile. For integral-homology examples with the sphere values of quantum and finite-target probes on the **same** cubic graph, see the [separate signed-layer result](layered-quantum-sphere-phases.md).

Magnen–Noui–Rivasseau–Smerlak's Theorem V.1 establishes Borel summability of the modified BFL perturbation series with its specified cutoff and couplings. Borel summability allows factorial ordinary coefficients. Positive ordinary radius for a fixed-degree Gurau–Schaeffer series or the leading melonic Boulatov series likewise gives no uniform estimate across the linear degrees here. The required series would have to select, or suitably bound, the normally generating strand assignments on the irreducible schemes themselves. [Boulatov, equations (35)–(38)](https://arxiv.org/pdf/hep-th/9202074#page=10) · [Magnen–Noui–Rivasseau–Smerlak, Theorem V.1](https://arxiv.org/pdf/0906.5477) · [Baratin et al., melonic sector](https://arxiv.org/pdf/1307.5026)
