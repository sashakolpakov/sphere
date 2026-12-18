# One commutator in C₃ ∗ C₃, or nine squares in a cover of K₃,₃

Let C(n) count connected n-sheeted graph covers of the **fixed named** K₃,₃ up to isomorphism over that graph. Count a cover only if the first closed lifts of its nine simple squares normally generate the free group of its covering graph. Take one lift per orbit and base it by a path from a common root. For S(N) the number of unmarked sphere triangulations in the ordinary face-pairing model,

    S(N) ≤ C(12N),                    C(n) ≤ 5184 S(216n).

Thus unbounded log count per covering sheet for this single cubic base would give the unrestricted lower bound. An exponential inventory would give the unrestricted upper bound. The free group to be killed has rank 3n+1, since the cover has 6n vertices and 9n edges.

## The mother and its forced quotient action

Take G=⟨P,Q | P³=Q³=1⟩=C₃∗C₃ and w=PQP⁻¹Q⁻¹. Use transitive actions where both generators have only cycles of length three. The pure returns in the free two-generator test impose the displayed ambient relations with all conjugates. In G the remaining test is that the based first returns of w normally generate the point stabilizer H.

Each return is a conjugate of a power of w. Hence H≤G′ for every passing action, by projection to G/G′=C₃×C₃. This gives an equivariant nine-sheet quotient. The incidence graph of its factor orbits has three P-vertices, three Q-vertices and one edge for each pair, giving K₃,₃. For H≤G′ the factor-orbit graph with one edge per coset of H covers K₃,₃. The cyclic order at a vertex is inherited from the base and gives the action of the appropriate order-three generator on its incident edges. Conversely any connected cover inherits a transitive G-action this way. Its graph fundamental group is the stabilizer: splitting each coset into two joined ends and contracting the filled P- and Q-cycles gives this incidence graph.

The word w turns alternately at the two vertex types, with opposite turns on its return trip. Starting from a base edge (i,j) traces the rectangle on two consecutive row indices and two consecutive column indices modulo three. These are all nine squares, each once, since the three unordered pairs are distinct consecutive pairs. Thus the first w-returns give precisely the first closed lifts of the nine squares. Forgetting the projection to the nine-sheet action loses at most nine readings: an equivariant map from a transitive action is fixed by the image of one coset. The [fixed pure-mother transfer](origami-sphere-lifts-on-one-four-cube-base.md) sends a passing action on 9n cosets to an unmarked sphere of 216n tetrahedra with at most 576 simultaneous-conjugacy classes per output. This gives the upper inequality on C(n).

## Four free permutation entries, and a universal three-entry specialization

An edge from left vertex i to right vertex j carries a bijection of the two n-site fibres. Use the five edges of row zero and column zero as a spanning tree to label all six fibres from one of them. Their bijections become identities. The four other permutations are free, up to simultaneous conjugacy. Connectedness is transitivity of the four. With rightmost-first composition, a square on rows i,k and columns j,l has word

    g_i,l⁻¹ g_k,l g_k,j⁻¹ g_i,j .

This also specifies an algorithm using the actual directed words in the covering graph, without an abelianization or genus filter.

Take any connected, named bipartite four-colour diagram with n sites on each shore. Name the right shore by its reference matching; its four matching permutations are 1,a,b,c. Assign the following table to K₃,₃:

    1   1   1
    1   a   a
    1   b   c

On the square using the first two rows and last two columns the monodromy is the identity. Its singleton lifts identify the two occurrences of the matching a as actual arrows, after contracting the five reference edges in every sheet. Formally its base relator identifies the two free generators of the normalized table; every lift of this relator is present. The remaining words, up to conjugacy and reversal, are precisely a,b,c,a⁻¹b,a⁻¹c,b⁻¹c with repetitions. Those are exactly the six bicoloured return families of the input after contracting its reference matching. The nonabelian filled group is therefore the same. A graph cover over the named K₃,₃ recovers the three permutations up to simultaneous conjugacy by that fixed spanning tree. Splitting the reference matching recovers the input diagram.

The [flag recoding](pure-triple-origamis-encode-sphere-triangulations.md) assigns n=12N sites per shore to any N-tetrahedron sphere. Its six bicoloured returns present the trivial group and the named diagram recovers all the initial face identifications. Choosing either orientation of the input does not impede the inverse to its unoriented triangulation. This proves S(N)≤C(12N).

The [word verifier](verify_nine_k33_returns.py) builds the two rotations from the graph-cover bijections and independently walks each lifted square. It compares cyclically reduced signed edge words, including multiplicities before specialization. On the three-entry stock it additionally compares the projected words with the six original matching returns, removing only trivial and duplicate relators.
