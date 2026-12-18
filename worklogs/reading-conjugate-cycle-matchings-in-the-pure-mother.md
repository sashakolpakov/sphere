# Counting the matchings between conjugate cycles in the pure mother

Take a transitive degree-d action of F(P,Q), filled at the first returns of P,Q,[P,Q]. For each P-cycle C test whether C meets Q(C) as sets of cosets. If at most k cycles fail this test, the number of simultaneous-conjugacy classes with finite filled abelianization is at most

    exp(O(d)) k!.

Cycle lengths are unrestricted. The same holds with P and Q exchanged. When k log(k+1)=O(d) this gives an exponential inventory. One Q-fixed coset on each P-cycle suffices, but any Q-arrow staying within that cycle is enough.

Put R=QPQ⁻¹. Form the bipartite graph L with one vertex per P-cycle, one per R-cycle and one edge per coset. Use rotations P and R⁻¹, so its facial walks are indexed by cycles of PR⁻¹=[P,Q]. Write m=c(P), v=o(P,R) and j=c([P,Q]). The sum of the genera of its v rotations is

    g_L = v − (2m−d+j)/2.

Finiteness forces g_L=0. The Schreier presentation filled at the commutator returns alone is the square permutation surface with 2d edges, d squares and j corner classes, hence genus G=1+(d−j)/2. The Q-cycles are represented by disjoint curves in this chart. Their rational classes are isotropic for the intersection pairing, so their span has dimension at most G. Finite abelianization after filling P,Q requires the P-cycles to span at least G dimensions.

There are at least v−1 independent linear relations on these m classes. For each ⟨P,R⟩-orbit U sum the commutator-return chains there, writing the word as PR⁻¹. The P-edges contribute the P-cycles in U. Transporting the inverse R-edges back along Q gives the negatives of the P-cycles in Q⁻¹U, and the Q-steps cancel in the sum. These are the incidence relations at the vertices U of the directed graph whose edges C go from the component containing C to the component containing Q(C). It is connected by transitivity and its incidence matrix has rank v−1. Hence G≤m−v+1. Since G=1+m−v+g_L, each component rotation must be planar. The [Schreier square chart](origami-sphere-lifts-on-one-four-cube-base.md) gives the surface and the cycle classes used here.

The coloured planar rotation components of L, up to relabelling, cost exp(O(d)). Root and order their components, encode a plane spanning tree in each, insert the remaining half-edges in its contour and give their noncrossing pairing. This overcounts. After reading L we know P and R on the same edge set.

For each C meeting Q(C), mark one edge of L joining their two vertices. Such an edge is precisely a coset in the intersection. An edge bitmap suffices, since the chosen edges form a matching. This specifies the image under Q of every such cycle as a set. Match the at most k remaining left cycles to the remaining right cycles in at most k! ways. Once C and Q(C) have been paired, at most |C| phases carry P on C to R on its mate. The product of all phase counts is at most 2ᵈ because the cycle lengths sum to d. This reconstructs Q without assigning external coset labels and proves the bound.

There is a sharper count using v. In the connected graph on the v components, all the already marked cycle pairs are loops. Select a spanning tree from the remaining cycle pairs; this uses v−1 of them. Root the tree and each planar component diagram, mark its parent port and its child ports (including their shores), and list children in canonical port order of the rooted rotation map. The ordered tree and these local marks match its ports exactly. Their total code length is O(d): tree shapes cost O(v) bits, and the product of local root and parent-port choices is exponential in d. Pair only the remaining h=k−v+1 outgoing and incoming ports arbitrarily, respecting cycle lengths. For exact k,v the bound is therefore exp(O(d)) h!, or exp(O(d)) times the product of the factorials of the remaining multiplicities at each length when those are specified. This subtracts the connections required for transitivity from the factorial exponent.
