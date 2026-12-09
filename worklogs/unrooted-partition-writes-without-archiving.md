# Unrooted writes for arbitrary unordered partitions

For m≥5 start with the ordinary sphere C4*C_m, with the four-cycle in order U,A,V,B. Its size is 4m. The sites are the m true vertices of C_m. In the link of U start with the helper star from A to all m sites.

Keep a plane tree in the actual link of U whose leaves are exactly the unused sites. For a new block of b≥2 unused sites take its minimal connecting subtree T. Its only site vertices are those b leaves, irrespective of their cyclic order. Apply the [tree slit](receipt-writes-along-trees-in-a-single-vertex-link.md) to its s edges. This costs exactly 2s tetrahedra. The new true vertex w has a working fan direction, and its true site neighbours are precisely the b selected leaves.

Cutting along T creates one copy of each internal direction per sector. Retain each nonempty sector of off-tree branches at its own copy and join it to the fresh fan centre by the existing spoke. Omit the processed leaves and old tree edges from the helper selection. Recursively prune helper leaves. Each component outside T attached at exactly one old vertex, so the result is a tree on the remaining sites. This is the unrooted update in the [branch-visit amortization](unrooted-pair-path-compression-through-free-contours.md). No added fan centre, polygon filling or noncrossing condition on a group is required.

Future writes can use w as a helper. A slit introduces no adjacency between two pre-existing nonworking vertices. Its opposite edges all existed in the old star boundary. Every old site adjacency of w persists and none is added. Every old working triangle reappears, so U stays adjacent to every original site, including processed ones dropped from the helper tree.

## Reading the groups

The untouched link of V is the suspension of C_m. Its two degree-m directions are A,B, and deleting them recovers the cyclic sites. Outside V and its neighbours, U sees every site, and each remaining true vertex is a receipt which sees exactly its block. For t≥2 blocks all of size at least two, every receipt misses at least one site. Thus guessing V alone recovers the unordered partition up to dihedral symmetry. There are at most 4N pole guesses for a sphere with N tetrahedra.

For t equal blocks of size b, m=tb, the number of indexed inputs before the dihedral quotient is m!/((b!)^t t!). Write P for the total number of visited tree vertices with ambient tree degree at least three and degree exactly two in the current selected subtree. The edge inventory gives

    N = 4m + 2 sum_j s_j ≤ 12m + 4P − 12t.

Indeed a two-valent passage has at most two occupied off-tree sectors at an ambient branch and zero otherwise. For all chosen-subtree vertices of degree at least three the sum of their subtree degrees is at most 3b−6. The update adds at most 2P_j+3b−6 helper edges and removes s_j before pruning. Sum over the batches and use the original m edges. An exp(Ω(m log t)) collection with P=o(m log t) and growing t would suffice. The passage estimate for such a rich family is open.

## What the subgroup count measures

Orient the indexed rim and let the first generator of the fixed free group F(a,b) act by the cyclic successor r. Let the second act by the permutation that cycles the sites of each block in their induced rim order. The action is transitive since r is an m-cycle. Its based stabilizer has index m. Two such actions give conjugate stabilizers exactly when there is a bijection commuting with both named actions. Commuting with r forces a rotation of the rim, and the cycles of the second action recover exactly the blocks. Conversely a rotation carrying one partition to another intertwines the two actions. Thus the oriented records count unbased subgroup conjugacy classes. Forgetting the orientation of the sphere's rim can merge at most two of those classes per pole choice. No claim is made about uncoloured graph isomorphism, which forgets the named generator moves.

The [native receipt test](verify_unrooted_partition_receipts.py) reconstructs the partition from an isomorphism signature after discarding all construction labels. Both fixtures repeatedly use the previous receipt as a later helper. For more general full-link trees one can allow unselected sites among their internal vertices by marking only the terminal receipt–site spokes. There are at most 2^(6N) possible edge-subset marks. This permits arbitrary shortcuts in the actual link while retaining enough inverse information for a superexponential count. The bare-slit option in [the polygon and link simulator](route_material_matchings_in_link.py) implements this version for pairs.

The required cost estimate may hold on a rare subfamily. Under the uniform equal-block law let p_m be the probability of a schedule with P≤q_m. If q_m=o(m log t) and log(1/p_m)=o(m log t), then in the regime b,t→∞ the qualifying partitions still number exp((1−o(1))m log t). This follows by multiplying their probability by the exact partition count. Dividing by 2m, by at most 4N pole choices and by the number of possible sizes up to N≤12m+4q_m leaves the same leading logarithm. A typical-cost bound would be sufficient, but this lower-tail version is already enough.
