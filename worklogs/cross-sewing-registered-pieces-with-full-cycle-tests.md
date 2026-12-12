# Cross-sewing registered pieces with simultaneous full-cycle tests

A diagonal family is a list of left and right records $(L_i,R_i)$, $1\le i\le D$, for which each original pairing passes the sewing test. The list may be concentrated on a very small part of a permutation group. Suppose a cross-pair $(L_i,R_j)$ is accepted if $t$ specified permutations $A_{i,u}B_{j,u}$ are each a single cycle. For test $u$ both factors act on the same $m_u\ge1$ sites. Only the left record determines $A_{i,u}$ and only the right determines $B_{j,u}$. Within one record the factors in different tests can depend arbitrarily on one another. Define
$$
             r=2^{\sum_{u=1}^t(m_u-1)}.
$$
For nonnegative weights $w_i$, the total weight of accepted ordered cross-pairs satisfies
$$
      \sum_{(i,j)\ \mathrm{accepted}} w_i w_j
          \ \ge\ \frac{(\sum_i w_i)^2}{r}.
$$
In particular, when $\sum_u m_u=O(n)$, at most a factor $e^{O(n)}$ of the full product count is lost. The factor $r$ is optimal, including for one test. The statement concerns the actual given records at their given site numbering. There is no random translation of the library. Multiplicities in the records must still be accounted for when counting different outputs.

## Counting the nonzero entries

The following support estimate works over any field. Let $M$ be any rank-$r$ matrix with nonzero diagonal. Discard indices of zero weight. Give the indices independent exponential clocks of rates $w_i$. Select $i$ if its clock is the earliest in the row support $\{j:M_{ij}\ne0\}$. On selected vertices every nonzero off-diagonal entry points from an earlier clock to a later one. Their principal submatrix is triangular in clock order with nonzero diagonal, so at most $r$ vertices are selected. If $d_i=\sum_{j:M_{ij}\ne0}w_j$, selection probability is $w_i/d_i$. Cauchy–Schwarz gives
$$
       (\sum_i w_i)^2\le (\sum_i w_i/d_i)(\sum_i w_i d_i)
                          \le r\sum_i w_i d_i.
$$
The last sum is exactly the directed support weight. For both directions use the entrywise product with the transpose, of rank at most $r^2$. This proof needs neither symmetry nor a common sign for the nonzero determinants.

For a single full-cycle test the binary indicator matrix has rank at most $2^{m-1}$, as proved below using the matching Lagrangian. Multiplying separated expansions gives rank at most $r$ for the entrywise product of all test matrices. For successful sewing in both directions use the entrywise product with its transpose. In the unweighted case the resulting graph, with loops counted once in neighbour counts, has a nonempty subgraph of minimum neighbour count at least $D/(2r^2)$. Deleting a vertex with smaller current count removes fewer than $D/r^2$ ordered pairs.

## An actual same-degree stock of sphere-hosted cubic graphs

Take odd $m\ge3$ and $h=(1\ \cdots\ m)$. Let $\mathcal T$ be any set of distinct permutations, each supplied with a triangulated ball containing disjoint proper arcs between two standard ordered banks realizing that permutation, of size at most $b$. For $x,y\in\mathcal T$, put
$$
                       p=h^2 x y^{-1}.
$$
The two tests that $p$ and $h^{-1}p$ are full have a successful diagonal since $m$ is odd. There are at least
$$
        |\mathcal T|^2/4^{m-1}
$$
accepted ordered pairs, and at least $|\mathcal T|/4^{m-1}$ distinct accepted permutations $p$. For a fixed $p$ each choice of $y$ determines $x$. For a weighted stock the first bound above can likewise use the actual costs in each weight.

These are spatial graphs at the same $m$. Read the $y$ ball backwards and concatenate it with the $x$ ball. The two sewing banks have the same registered order. One can attach them along matching disk ports or insert a fixed collar between their standard boundaries, carrying the sites across in order. Add the cyclic shift by two in a third room of size $O(m)$. For example rotate the cyclically ordered terminals on a disk through two adjacent slots by a homeomorphism in a disk product. A fan at the disk centre and constant-width sectors along the rim triangulate this fixed shift with $O(m)$ cells at the prescribed two ends. Rim-bank and disk-port charts are equivalent at linear cost. The old interiors are used once each. This yields a bank for $p$ of size $2b+O(m)$ under the standard relative convention. [Registered tangle rooms](rectangular-permutation-products-in-sphere-tangles.md#the-relative-construction)

In a ball on the other side take the alternating rim visiting input $i$, its corresponding output and the next input cyclically, with the orientation chosen so its two matchings are the identity and $h$ from inputs to outputs. For the linear two-list chart the corresponding edges and the next-site diagonals run across successive rectangles of a ladder, with a single exterior return. It has linear size and meets the $p$ arcs only at their ends. Capping therefore gives a triangulated $S^3$ supporting the cubic bipartite graph with matchings $I,h,p$. Each pair of colours is Hamiltonian. Its named colours and a marked starting site recover $p$. If the two old rooms and their strands are also marked, their order and their banks recover $x,y$ individually. These markings use a fixed palette on the simplices of the assembled sphere, giving the usual exponential cost on forgetting them. Alternatively a root and the colours identify the ordered graph as in the native three-return construction. [Spatial cubic graph and subgroup transfer](three-full-returns-at-nearly-the-original-schreier-degree.md)

This bound counts successful *pairwise* compositions of the original inexpensive tangles, with both factors still present, even for a rare deterministic stock. A general comparison using a correction built separately for each input already preserves more of the distinct one-input permutations. [Individual same-degree corrections](same-degree-three-return-fractions.md)

## When a connectivity determinant certifies the three-sphere itself

Consider registered oriented pieces with $p\ge1$ spherical boundary ports at identical labelled meshes, each with a fixed orientation-reversing identification across the seam. Every connected component of either piece is a sphere with open balls removed and has a port. Suppose each $L_i$ has $a$ components and each $R_i$ has $p+1-a$, and all the diagonal sewings give $S^3$. In this situation the weight of the pairs giving $S^3$ is at least
$$
                    \frac{(\sum_i w_i)^2}{\binom{p-1}{a-1}} .
$$
In particular a single right partner works with at least $D/\binom{p-1}{a-1}$ left indices. This is a lower count for the actual closed topology. To use it for unlabelled triangulations one must recover the pieces and the registration with the stated counting loss. Arbitrary external names on $p$ identical ports can entail $p!$ readings.

Indeed the bipartite incidence graph has one vertex per component and an edge per port. It has $p+1$ vertices and $p$ edges. The sewn manifold is connected precisely when this graph is connected, in which case it is a tree. Sewing from its leaves successively fills sphere holes, giving $S^3$. For each side choose a forest on the $p$ port labels that connects the ports of each component by a tree. The two forests together connect the labels exactly when the incidence graph is connected. Their total number of edges, with repeats counted, is $p-1$.

Orient these forest edges and take columns of the vertex-edge incidence matrix on the port set, dropping the same row in every record. The square matrix formed by juxtaposing the left and right columns has determinant $\pm1$ for a spanning tree and zero otherwise, by leaf elimination or a dependence on a cycle. Its determinant as a matrix of pairs $(i,j)$ has rank at most $\binom{p-1}{a-1}$ by Laplace expansion in the $p-a$ left columns. Change the signs of entire rows to make the diagonal positive. The support of this matrix is exactly the sphere indicator, so the directed support estimate applies. The same proof lets one impose extra full-cycle tests along with this spherical sewing, multiplying the two rank bounds.

Both applications identify a regime in which correlated compatibility tests cost at most exponentially many choices. In the tangle application the open lower-bound step is constructing a library with unbounded log cardinality per tetrahedron. In the punctured-sphere application the remaining costs include identifying the actual ports after the seam is forgotten.

## Heegaard surfaces and the remaining nonabelian test

There is an unconditional cross-pair conclusion for genuine Heegaard splittings. Fix a prime $p$ and a closed oriented surface $F$ of genus $g$, with the boundary identifications included. Let $(H_i,K_i)$ be pairs of parametrized handlebodies on $F$ for which all $H_i\cup K_i$ are spheres. Then at least
$$
              \frac{D^2}{\binom{2g}{g}}
$$
ordered cross-pairs give mod-$p$ homology spheres. At least $D^2/\binom{2g}{g}^2$ have this property in *both* directions. These estimates concern the specified boundary identifications. To count triangulations, the relative cost of realizing them and any ambiguity in recovering the two halves must be included.

In $H_1(F;\mathbb F_p)$ take a basis for each handlebody's $g$-dimensional meridian space, the kernel of inclusion. For each pair concatenate the two bases as columns and take the determinant. Mayer–Vietoris identifies $H_1(H_i\cup K_j;\mathbb F_p)$ with the quotient of $H_1(F;\mathbb F_p)$ by the sum of the meridian spaces. Thus the determinant is nonzero exactly for the desired cross-pairs. The determinant matrix over $\mathbb F_p$ has rank at most $r=\binom{2g}{g}$ by expansion in the first $g$ columns, and every diagonal entry is nonzero.

Applying the directed support estimate to this matrix, and to its entrywise product with the transpose, gives the two claims.

The same lower bounds count actual $S^3$ sewings whenever *every nontrivial cross fundamental group has a quotient $C_p$*. In particular this applies to cross-pairs known to have free fundamental groups, finite $p$-groups, or free products of such groups. A nontrivial free group surjects onto $C_p$ and so does a nontrivial finite $p$-group, by taking a maximal subgroup. A nontrivial free factor can be used after killing the other factors. A surviving mod-$p$ homology sphere must therefore be simply connected; Poincaré gives $S^3$. For general handlebody cross-pairs, excluding nontrivial groups with no quotient $C_p$ is a separate requirement.

There is also a presentation-level certificate with arbitrary conjugating words. In each cross presentation, select unit relators and relators equating a generator to a conjugate of another generator or its inverse. Form a graph on the generators using the selected conjugacies as edges, and mark the vertices killed by units. Suppose every other relator's vector of exponents modulo two belongs to the span of the selected rows. Then the mod-two abelianization has one basis vector per graph component without a mark. If it vanishes, every generator is connected to a killed vertex and is actually trivial in the nonabelian group. This suffices on any family where the presentation certificate holds for all cross-pairs. Pure even powers and commutators have zero rows and do not affect the test. [Boundary normal-generation certificates](complementary-caps-for-marked-turn-graph-cobordisms.md#a-one-sided-group-test)

One quantitative use is an orbit of boundary registrations. Suppose a finite group $G$ indexes diagonal successes, and the mixed construction depends on $u,v\in G$ through $u^{-1}v$. If the preceding group detection applies, at least $|G|/\binom{2g}{g}$ *different registrations* give spheres. Each relative element has exactly $|G|$ ordered representatives. If all registrations cost $O(n)$ and each unmarked output has at most $e^{O(n)}$ such readings, then $g=O(n)$ and $\log|G|/n\to\infty$ would prove superexponential growth. Genus alone cannot absorb a factorial orbit through this compatibility test. Establishing the stated detection and the geometric cost on one such orbit is open.

### The sharp loss at the prime two

For $p=2$ the weighted directed lower bound improves to $(\sum_i w_i)^2/2^g$. This factor is optimal even for families where the tested zero homology certifies $S^3$.

Choose a symplectic basis $e_1,f_1,\ldots,e_g,f_g$. Write $\bar I$ for the set obtained by swapping the two coordinates in every pair of a coordinate subset $I$. For a meridian Lagrangian $L$ let $P_I(L)$ be its maximal minor on rows $I$, in any basis of $L$. Over $\mathbb F_2$ each change of basis has determinant one. Complementary minors of a space and its ordinary dot-product orthogonal complement agree after swapping complementary coordinate sets: this follows by putting a basis matrix in graph form at a nonsingular minor and using the transposed graph matrix for the orthogonal complement. The symplectic orthogonal is obtained from the ordinary one by swapping $e_i,f_i$. Since $L$ equals its symplectic orthogonal, $P_I(L)=P_{\overline{I^c}}(L)$.

Expand the determinant of the two meridian bases by their two sets of columns. Its summands are $P_I(L) P_{I^c}(K)$. The involution $I\mapsto\overline{I^c}$ pairs equal terms, which cancel in characteristic two. The fixed sets choose exactly one from each symplectic pair. Only $2^g$ separated terms remain. Apply the weighted directed support estimate to this smaller rank, and use $4^g$ for the two-direction version. For the group-orbit criterion above at $p=2$, one consequently obtains at least $|G|/2^g$ different successful registrations under its stated hypotheses.

For sharpness take the connected sum of $g$ genus-one splittings. Index both sides by bit vectors. At the $i$-th torus choose the left meridian to be $e_i$ or $f_i$ according to the bit, and the right meridian to be the other choice for its own bit. Equal vectors give $S^3$. Each coordinate on which they differ contributes an $S^1\times S^2$ summand. The $2^g$ by $2^g$ matrix of successes is the identity. This comparison concerns registered diagrams.

There is an application to large libraries of planar matchings without assuming their crossing behaviour is independent. Use two hemispheres with $2m$ common cyclic spots. Take any library of noncrossing perfect matchings $\alpha$ on the first side, and on the second use their cyclic one-site shifts. Each diagonal is a connected meander: remove an adjacent pair $i,i+1$ of $\alpha$, whose shifted pair is $i+1,i+2$. The alternating path through the two deleted spots shortens to one edge, and the reduced second matching is the shift of the reduced first in the induced circular order. The base case is a double edge on two spots. Every cross-pair is an unlink, since the two matchings can be drawn in opposite hemispheres of one sphere. Push the interiors into opposite balls. Each twofold branched cover is a genus-$(m-1)$ handlebody (the cover of a disk branched at $m$ points, times an interval). The closed cover of an unlink with $b$ components is $\#^{b-1}(S^1\times S^2)$: adding a split unknot adds a genus-one summand by lifting the splitting sphere, whose two lifts connect the two sides. Equivalently cut its two trivial tangle covers at the standard separating disks. Thus the mod-two success condition tests an actual sphere. For a library of $D$ distinct matchings this gives at least $D^2/2^{m-1}$ ordered connected meander pairs from that library and its shift. The full Catalan library gives at least $\mathrm{Cat}(m)^2/2^{m-1}$ such pairs. This application bounds registered pairs; forgetting the common circle and its named spots needs a separate inverse for an unmarked triangulation count.

### The same sharp bound for a full-cycle test

Represent $A_i$ and $B_j$ by perfect matchings of two copies of their $m$ sites, traversing the first matching in one direction and the other back. The number of alternating components is the number of cycles of $A_iB_j$. This construction also works without a bipartition for arbitrary perfect matchings. In $\mathbb F_2^{2m}$ take the even coordinate-sum subspace modulo the all-ones vector. The dot product there is nondegenerate alternating and the dimension is $2m-2$. For a matching $M$ the vectors constant on matched pairs form an $m$-dimensional isotropic subspace containing the ones vector. Its image $L_M$ is Lagrangian. For two matchings the dimension of $L_M\cap L_N$ is the number of alternating components minus one, by constancy on each component. Thus the mod-two transversality determinant is exactly the full-cycle indicator. The sharp Lagrangian rank estimate gives $2^{m-1}$ for one test, also when $m$ is even. Entrywise products over this same field prove the stated product bound for all tests together. It also applies if one appends a punctured-sphere incidence determinant reduced modulo two, since its nonzero integer values are units.

The rank of the matching connectivity matrix, and an explicit basis of this size, were established by Cygan, Kratsch and Nederlof. The Lagrangian argument here gives the matching bound from the same calculation as the Heegaard estimate. [Matching connectivity matrix](https://arxiv.org/abs/1211.1506)

For exact sharpness, use a line of $m+1$ layers of sizes $1,2,\ldots,2,1$ (just $1,1$ if $m=1$). A bit in each of the $m-1$ interior layers chooses which of its two vertices matches left and which matches right. Join the designated vertices across every consecutive pair of layers, giving $2^{m-1}$ perfect matchings. The layers of either parity contain $m$ vertices, so the matchings are actual permutation records on one common bipartition. Take the second record of an index to use the complementary bits. If two matchings choose the same left-facing vertex at any layer, the union has no passage between its left and right parts there. If the choices differ at every interior layer, both alternating tracks pass all the way between the end layers and close into a single circuit. Thus the success matrix is the identity of size $2^{m-1}$. Independent products give sharpness for multiple tests.

An exact finite check enumerates every binary meridian Lagrangian in genera one through three and all permutation matchings through six sites. Its ranks attain both formulas at every tested size. [Binary rank check](verify_mod_two_heegaard_sewing_rank.py)
