# Recovering a reference matching from native sphere insertions

Consider the following family of four-vertex sphere triangulations. A count of permutation tuples up to simultaneous conjugacy transfers to unflagged triangulations at the cost of an exponential factor. The reference matching between black and white chambers can differ from all four colour matchings. Forgetting an arbitrary reference matching on \(m\) pairs would cost \(m!\).

## The permutation family

On one symbol take four identity permutations. For each extension choose two colours \(a,b\) and two symbols \(x,y\) in the same cycle of \(\rho=\sigma_b^{-1}\sigma_a\). Extend all four permutations by the fixed point \(z\), then set
\[
 \sigma'_a=\sigma_a(x\ z),\qquad \sigma'_b=\sigma_b(y\ z).
\]
The other two permutations keep \(z\) fixed. Let \(P_m\) count simultaneous conjugacy classes on \(m\) symbols obtainable by these rules. Colour names are fixed. For an absolute \(C\),
\[
                            S_{2m}\ \ge\ P_m/C^m.                         \tag{1}
\]
Thus unbounded \(P_m^{1/m}\) along any sequence would prove the unrestricted superexponential lower bound, including divergence of \(S_N^{1/N}\) at all sufficiently large exact sizes by [sphere amplification](../sphere-growth-alternatives.md#parallel-tasks).

Put one black and one white tetrahedron at each symbol. Glue facet \(i\) of black \(u\) to facet \(i\) of white \(\sigma_i(u)\) by the vertex-colour-preserving map. Initially this doubles a tetrahedron across its boundary, giving \(S^3\). The alternating \(a,b\) circuits are the physical edge links for edges of complementary endpoint colours. Their black chambers form the cycles of \(\rho\). The designated facets have different colours and admit a native \(0\to2\) move along their common physical edge. The new black and white chambers meet in the complementary colours. In colour \(a\) the black bank \(x\) meets the new white chamber and the new black one meets the former white partner of \(x\). The identical bank rule in colour \(b\) gives the recurrence. Each step preserves the manifold and its four vertices.

## Local data recover every birth pair

Orient a dual edge from black to white. Whenever the operation opens two edges, replace each old edge by a three-segment route. For the old colour-\(a\) edge these run from its old black bank to the new white chamber, back to the new black chamber along one of their two internal adjacencies, and out to its former white bank. The colour-\(b\) edge uses the remaining internal adjacency. This replaces each old edge by a trail between its original ends, uses every new edge exactly once, and preserves each prior trail's order under further replacements. At each new chamber the two transits partition its four facets into pairs. Recording the pairing takes three choices. The four initial directed seed edges give four directed trails covering every final edge exactly once, even when a trail visits a chamber twice.

At each insertion, orient each affected segment by its direction in its ancestral trail. For that replacement record an opening bracket at the first new chamber encountered and a closing bracket at the second, on the corresponding transit. The chamber pairing and one bit on each transit suffice. This inserts an adjacent matched pair in the word for the ancestral trail. Such an insertion preserves all old matches in the stack matching of a balanced word. This applies at both sites if the two cut edges lie on the same ancestral trail.

From the final uncoloured table, mark the two seed chambers, vertex colours, and bipartition. Even independent local colour and side choices and the two seed marks cost at most \(C_0^m\). Specify the finite transit data at each remaining chamber. Follow the four trails from the initial black chamber and match the brackets separately on each. Each match identifies a pair of final chambers born in the same move. The two readings for that move agree, so the entire reference matching is recovered. Naming its pairs arbitrarily gives a single simultaneous conjugacy class of the four permutations. This proves (1). The same record gives the original edge names involved in each move and the order of all visits along each original edge. Chronologies can still agree on all those data.

The bracket argument works for a sequence of native moves at two distinct physical faces of an arbitrary starting sphere table, even with repeated vertices or with both banks of a face in the same tetrahedron. Orient the old parameter-bank pairs. Each step still replaces two distinct dual edges by edge-disjoint three-segment routes. At each new chamber one may additionally store the two affine transports needed to reinstate parameter maps. The transports on a three-segment route can be chosen to give its old composite by choosing the first transit and solving for the second. The two routes use disjoint transit slots. Marking old versus new chambers and providing this constant alphabet per chamber costs at most exponential in the output size. Tracing from the old banks recovers the birth pairing and contact orders without a time label at every step.

## Reading the admissibility test on the final tuple

For colours \(i,j\) use the bipartite ribbon map with vertex rotations \(\sigma_i\) and \(\sigma_j^{-1}\), with the symbols as its edges. Its components are the orbits of the two permutations. Its faces are counted by the cycles of \(\sigma_j^{-1}\sigma_i\). All six maps are planar in every reachable tuple. In the active pair, the new edge joins corners of the same face, splitting it. A pair containing exactly one active colour gains a pendant edge, and the complementary pair gains an isolated edge with two new end vertices. If \(k_{ij}\) steps used \(i,j\) and \(\{u,v\}\) is their complement, the component and face counts are
\[
          h_{ij}=1+k_{uv},\qquad f_{ij}=1+k_{ij}+k_{uv}.
\]
These recover the six event-type totals.

A recursive test uses the final permutations. Apart from the singleton seed, a prospective last symbol \(z\) must be moved in precisely two colours \(a,b\). Delete \(z\) from their cycles and restrict all colours to the other symbols. Its two predecessors \(x=\sigma_a^{-1}(z)\), \(y=\sigma_b^{-1}(z)\) must lie in the same cycle of the restricted \(\sigma_b^{-1}\sigma_a\). This condition is necessary and sufficient for reinstalling \(z\) in that step. Global membership means that some such deletion sequence reaches the seed. Within six planar pair maps this local test says that \(z\) is a nonbridge edge of the \(a,b\) map. Deleting a nonbridge in a plane map merges its two incident faces, and deleting a bridge separates its two components. The [positive dipole endpoint bound](../positive-dipole-descendants.md#counting-additions-with-arbitrary-colours) applies to all these physical outputs from the doubled tetrahedron. The matching reconstruction bounds the tuple classes per output by an exponential factor, so their product gives \(P_m\le K^m\) for an absolute \(K\). To use the matching to prove the unrestricted lower bound requires a family beyond positive dipole histories. The [choice-independent recognition theorem](choice-independent-peeling-of-four-permutation-sphere-histories.md) also gives a polynomial-time test for the positive class.

The [native checker](verify_lune_contact_permutations.py) compares each algebraic update with Regina's actual move, checks component, face and Euler counts, and recovers the reference matching after permuting the chamber names independently on the black and white sides. Its fixed runs cover 480 moves, including 132 with both operands on one ancestral trail.
