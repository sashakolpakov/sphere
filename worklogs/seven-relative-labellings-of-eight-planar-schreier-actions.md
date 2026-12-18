# Seven relative labellings of eight planar Schreier actions

In the [rank-17 subgroup bound](inducing-column-subgroups-from-the-quaternion-kernel.md), seven relative permutations specify an action once eight unlabelled planar actions are prescribed. The following count includes the normal-generation condition.

Write U_j for the 24 named returns, grouped in eight ordered triples with j=3h+i in the [explicit free basis](a-balanced-free-basis-of-quaternion-return-words.md). Seventeen U_j form a basis of T. For each remaining j let W_j be its certified expression in the basis. On formal letters A_j a presentation of T has exactly seven relations r_j=A_j⁻¹W_j(A).

Fix eight ordered permutation triples (a_{0,h},a_{1,h},a_{2,h}) on k points. Their fourth rotations are a_{0,h}a_{2,h}a_{1,h}. Require each orbit of each triple to satisfy the planar cycle identity. Choose g₁,…,g₇ in S_k, take g₀=1 and set A_{3h+i}=g_h a_{i,h} g_h⁻¹. Two tests single out exactly the admissible labellings.

1. Require the seven r_j to evaluate to the identity and the 24 A_j jointly to be transitive.
2. Form the bipartite graph B of sheets and local orbits. Put one edge from each sheet x to the orbit (h,O) containing x for each h. For each r_j and starting sheet, follow its letters from right to left. Replace each letter of triple h taking x to y by the two edges from x through (h,O) to y. Require these 7k walks to generate π₁(B) normally, based along a spanning tree.

For the proof, first work in the free group on the 24 formal letters. Its point stabilizer has the 24-colour Schreier graph for its free presentation space. Passing to T contributes the lifts of the seven r_j at every sheet. For a fixed h attach the cycle relations for the three rotations and their product on each orbit O. The resulting local complex has trivial fundamental group. Indeed, start with a sphere with four boundary components retracting onto a bouquet of three circles. Its boundary words are the three generators and the inverse of their product in the indicated cyclic order. The permutations give its connected degree-|O| covering on that orbit. Filling its boundaries gives a closed orientable surface of Euler characteristic −2|O| plus the four cycle counts, hence two. The fillings impose precisely the local cycle relations. Thus all paths within O with the same endpoints agree in its fundamental groupoid. Replacing the local complex by the star of its sheets preserves the path classes between those sheets. Doing this for all eight triples yields B and sends each lifted r_j to exactly the stated walk. This calculates the filled stabilizer in the flag mother.

With eight connected local triples, B=K_{8,k}. Its tree consisting of all edges at sheet 0 and all edges at triple 0 leaves 7(k−1) free letters Y_{h,x}, with Y_{h,0}=Y_{0,x}=1. A step of triple h from x to y reads Y_{h,x}Y_{h,y}⁻¹. Even the abelianization has a square test. For each r_j take the exponent-sum rows of its k walks and delete the row for starting sheet 0. Their integral span is unchanged because each prefix permutes the sheets and the two edge contributions cancel in that sum at every position. The resulting 7(k−1)-square matrix presents the abelianization. Determinant ±1 is necessary. The free-group test uses the full 7k walks.

## From labellings to conjugacy classes

Let D be the set of seven-tuples g passing both tests. Write C_h for the centralizer of the h-th model triple in S_k. The number of T-conjugacy classes with these local models is exactly

    (1/∏_h |C_h|) ∑_{g∈D} |⋂_h g_h C_h g_h⁻¹|.

The only remaining simultaneous renaming is by c₀∈C₀, and each local parametrization is redundant by its own c_h∈C_h. The product of the eight groups acts by g_h↦c₀g_h c_h⁻¹ for h>0. The intersection in the formula specifies exactly one stabilizer element for each of its members. Every orbit gives one subgroup conjugacy class because the 24 letters generate T. This proves the formula by orbit-stabilizer.

For connected local triples |C_h|≤k because the image of any sheet determines a commuting permutation. Hence any such fixed set of models gives

    S_{864k} ≥ |D|/(1152 k⁸).

For arbitrary local models the intersection factor is still at most k on every transitive pass. The number of unlabelled planar models costs only exp(O(k)) even with disconnected orbits. A component of size m is a planar constellation with O(m) darts. For instance, lift a fixed triangulation of the sphere having the four branch values as its vertices. This gives O(m) triangles, with the image of each simplex chosen from a fixed finite list. That projection recovers the permutation action up to conjugacy by path lifting. A rooted planar map of size O(m) has an O(m)-bit spanning-tree and noncrossing-edge encoding. Delimiting a list of components costs O(k) further bits and overcounts the multisets. There are eight lists. Thus within the rank-17 construction, unbounded log U_k/k is equivalent to unbounded k⁻¹log(|D|/∏|C_h|) for a choice of eight models at each selected k. For connected models this asks exactly for unbounded log |D|/k.

In the two [seven-sheet actions](inducing-column-subgroups-from-the-quaternion-kernel.md#two-different-seven-point-actions-with-the-same-named-returns), take the same triple at all eight places. Its centralizer is trivial because sheet 1 is uniquely moved by all three generators and its orbit is transitive. The [computation](verify_seven_relative_quaternion_labellings.py) checks all seven equations, obtains determinant −1 for both 42-by-42 matrices and simplifies both full walk presentations to the trivial group. The two sets of relative labellings differ and the native computation distinguishes their unmarked outputs.
