# Quadratically bounded unordered linking numbers recover a permutation port

Given a two-bank permutation tangle with n sites on each bank in a triangulated ball of size T, one can construct an O(T+n)-tetrahedron sphere containing one distinguished unknot K and n unlabelled data components. The unordered absolute linking numbers of the data components with K are

    { i + (n+1)π(i) : 1≤i≤n }.

Each number is at most n²+2n. The data need no marked order, orientations, clock or whiskers in the inverse. The construction works with knotted input strands. It gives a quadratic replacement for the values in the [powers-of-two encoding of an Euler matching](ordinary-linking-numbers-recover-the-whole-euler-matching.md).

## Two sorted registers outside the tangle ball

Use two split copies of the [linear sorted register](a-single-linking-functional-for-the-star-rails.md#a-direct-on-log-n-sphere-baseline-for-every-scalar-vector), each with the fixed list 1,…,n. In the left ball the oriented unknot K_L links the n disjoint loops L_i by i. In the right ball the corresponding K_R links R_j by j. The private access arcs from each bank to its loops are part of the linear charts. Choose a small interval on each loop at its access point. The two copies and the intervening ball can be placed with the two access banks in the orders given by the input. A fixed orientation choice at each bank accommodates reading it from either end.

In the right ball replace K_R by an oriented curve of longitudinal winding n+1 and meridional winding 1 in its zero-framed tube. This is an unknot since K_R is an unknot. It represents (n+1)[K_R] in the tube, so its linking with R_j is (n+1)j.

Here the framing conversion has linear cost. The register presents K_R as a material curve of slope (n,1) on the boundary of an unknotted solid torus. Its torus push-off is visible along the same O(n) chart. The surface framing has signed linking ±n with K_R: a torus push-off of slope (a,b) links by ±ab, as follows by pairing longitude and meridian on opposite parallel tori. On the boundary of a derived tube of the curve, take this push-off longitude and a meridian meeting it once. Their charts have O(n) total size, including the tube frontier, by bounded derived refinement of the O(n) original cells. Cut the torus along this pair to a disk. A disk collar matches its triangulation to a fixed fundamental-square chart at linear cost with the edge identifications retained. The change from the push-off longitude to the zero longitude is n signed unit meridian twists, each of constant cost on this fixed torus chart. Inside the zero-framed tube, slope (n+1,1) can itself be supplied in O(n) cells, for instance by n+1 unit longitude twists of the torus chart followed by the fixed meridian-curve chart. The remaining solid torus is filled in its original parametrization, using the reverse chart transition if required. Thus the number of tetrahedra is linear even though the slope in the initial surface framing can have a quadratic coefficient.

Connect-sum this cable with K_L along an exterior band disjoint from the data loops, the tangle ball and their access arcs. Such a band can be supplied explicitly in the two split summands: reserve a point of each axis in the return part away from its decorated meridian disk, extend radially at that level to the outside, and join the two escape arcs across the summing neck. An extra marked meridian section of each return chart costs O(n) once. The cable needs only one parallel access through its tube at the chosen site. The summing sphere separates the two original knots, so this operation gives their ordinary connected sum, an unknot K. As a cycle outside the data loops it is homologous to the sum of the two oriented knots.

## Close the strands and forget the indexing

Concatenate each supplied strand with its left and right access arcs. Take a narrow band along that path and band-sum L_i with R_(π(i)). All these paths and bands are private. Orient their two attaching intervals to give the positive sum of the two old cycles; if needed insert a half-turn in a private end chart. In the complement of K the resulting component is homologous to L_i+R_(π(i)). Disjoint regular tubes of the material tangle arcs and their end charts cost O(T+n) after bounded derived refinement, including the boundary curves of the bands. Gluing the supplied ball along its marked boundary sphere preserves the ambient S³. The argument only requires the resulting data components to be a link.

Read n from the number of data components. The remainder of each absolute linking number modulo n+1 recovers i, and its quotient recovers π(i). Only K and the union of the data loops have to be marked in the output triangulation.

The circle collars can also be prepared as the preferred longitudes of a simultaneous data unlink. Trefoil infection then puts the same permutation into the Alexander polynomial of a single edge knot, whose value at two suffices to recover it. [Frame preparation and algebraic inverse](permutation-ports-in-one-alexander-polynomial.md)

## Comparison with sphere counts

Let S(N) count unlabelled generalized sphere triangulations with at most N tetrahedra. Let L(N) count distinct unordered multisets arising from a marked edge link in such a sphere, with one distinguished unknot and n≥1 other components, and with all absolute linkings at most n²+2n. For absolute constants c,C,

    L(N) ≤ exp(cN) S(N),           S(N) ≤ exp(cN) L(CN).

For the first inequality there are at most 6N edges to mark, with separate roles for the distinguished knot and for the data link. The chosen edge link determines one multiset. For the second, use the [sphere-to-involution port](expanding-theta-port-reduction.md#from-a-sphere-to-an-involution-port) on any input sphere of size t≤N. The port has 2t sites per bank and O(t) cost. Its numbered involution identifies the two visits of an Euler tour at each tetrahedron, hence determines the dual multigraph. At most 24^t 6^(2t) tetrahedral face assignments and face maps give the same involution. The two-register construction recovers that very involution from the unordered numbers; their cardinality also fixes t. This proves the claimed comparison, including the exponential loss on passing to ordinary triangulations. It leaves open how many such multisets have inexpensive sphere realizations.

The quadratic range is also the right order of magnitude for this particular encoding task. With n unordered integers in [1,M] there are at most binom(M+n−1,n) possibilities. To distinguish n! permutations, even allowing exp(O(n)) permutations per record, this binomial coefficient must be at least n! exp(−O(n)). The bounds binom(M+n−1,n)≤[e(M+n−1)/n]^n and n!≥(n/e)^n force M=Ω(n²). This last argument concerns the output alphabet of n unordered integers.
