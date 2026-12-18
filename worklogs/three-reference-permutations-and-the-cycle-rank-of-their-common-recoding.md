# Three reference permutations in the flag mother group

In the positive cycle presentation from the flag mother Γ=A₄ ∗_{C₃} S₃ take three permutations σ₁,σ₂,σ₃ on n sites and an arbitrary common right multiplier q. Write W(p) for the positive words in the site letters around the cycles of p, and b for the rational abelianization rank of

    J = ⟨ Xᵢ | W(σ₁q), W(σ₂q), W(σ₃q) ⟩.

For a connected planar three-colour anchor the identity J=1 gives the [mother-group sphere test](three-positive-cycle-systems-from-complementary-packet-transports.md). Here the bound applies already at b=0. Both the reference permutations and q may vary. Assume that the three reference permutations generate a transitive group. Write |p|=n−c(p) for transposition length, with c(p) counting all cycles. Put

    t = |σ₁| + |σ₂| + |σ₃| − (n−1).

This is nonnegative. Decomposing the reference permutations into transpositions gives a connected graph with n sites and n−1+t edges. There is an absolute K such that the number of simultaneous conjugacy classes of all four permutations at n with t+b ≤ D is at most

    Kⁿ (1+D)^(O(D)).

For example D=O(n/log(2+n)) gives an exponential count. The constants in the estimate are independent of cycle lengths, blocks of imprimitivity, and the image of the action. For fixed named reference permutations the bound for q has an extra factor of at most n, since their simultaneous centralizer acts freely on a transitive set.

## The rank calculation

Write v=c(q). For each j form the bipartite permutation map on the q-cycles and σⱼ-cycles, joined at every common site. The rotations use q and σⱼ, so the number of faces is fⱼ=c(σⱼq). Let oⱼ be its number of components and gⱼ the sum of their genera, computed from the permutations by

    v+c(σⱼ)+fⱼ = n+2oⱼ−2gⱼ.

Make a second bipartite graph on the v cycles of q and all the colour-map components. Each q-cycle belongs to exactly one component of each colour. Join it to those three components. This graph is connected because the reference permutations are transitive. Its cycle rank is δ=2v−Σoⱼ+1.

Impose the extra cycle words W(q). Their disjoint supports give v independent abelian relations. For each j, the fⱼ further words can add at most fⱼ−oⱼ independent abelian relations. On each joint orbit the sum of their vectors is already the sum of its q-cycle vectors. These dependencies on the fⱼ indexed rows have disjoint supports. Consequently

    b ≥ n−v−Σ(fⱼ−oⱼ) = δ + 2Σgⱼ − t.

Thus if t=b=0, every monochromatic permutation map is planar and the incidence graph of their components with the q-cycles is a tree. The calculation also works over any field.

## Counting and decoding up to conjugacy

A sequence of rooted oriented maps with a total of O(n) edges and total genus G has at most Kⁿ(1+G)^(O(G)) encodings. For each component retain a primal spanning tree and delete the edges of a disjoint dual spanning tree. This leaves a one-face map consisting of the primal tree and 2g other edges. The ordered tree, its corner slots for the other ends, and the positions of the ends of the deleted edges have exponentially many choices in the total size. The 4g extra ends can be matched in at most (4g)! ways. Decode the one-face boundary, then restore the deleted dual-tree edges by a noncrossing matching in its disk. Across components the factorial product is at most (4G)!. Colours, the choice of shore and roots can be included in the exponential factor. The bipartite maps used here have one edge per site per colour and no isolated map vertex.

Choose a spanning tree in the graph of components and q-cycles. Root it at a q-cycle. At each q-cycle its component slots have three named colours. At a component entered from a q-cycle, root its map at an incident dart of the entering vertex and visit all its other q-vertices in the order given by a fixed rooted traversal of the map. Mark the slots belonging to the tree. Each of the δ omitted incidences has a colour slot at a q-cycle and a marked q-vertex in a component. Mark all such ends by bitmaps, then give their bijection in at most δ! ways. This restores the whole component assembly. The three cyclic lists meeting at a q-cycle have the same length and order in q. One offset per incident list identifies its site names with the other lists. The product of the choices is at most ∏ l³ for q-cycle lengths l of total n, hence exponential. After these identifications each site belongs to one cycle of every σⱼ, in the exact order recorded by its map. Both q and all three σⱼ are recovered up to simultaneous naming. This proves the bound using δ+2G ≤ t+b.

## Changing the reference and the unrestricted quartet

For a fixed connected planar anchor (p₁,p₂,p₃) one may choose any extra matching D and use σⱼ=pⱼD⁻¹. The possible moving rows use the common multipliers in this new chart. The differences of the σⱼ are the old differences, so the required transitivity holds. The three pairwise transposition distances sum to 2(n−1) by the planar rotation identity. Thus t is exactly the total length from D to the three pⱼ minus half their pairwise perimeter. A transposition median gives t=0. The [parallel-bundle criterion](face-tree-packets-for-every-natural-symmetric-pair.md#exact-overlap-before-the-switches) characterizes such anchors. The bound counts all successful partners at such a reference.

The [fixed quartet anchor that encodes every sphere](two-fixed-prefixes-for-the-unrestricted-sphere-count.md) has n=4m and permutations 1,R,T. The least possible t over all D is exactly m. To see this, let a,b,c be half the triangle excesses through D for the pairs (1,R),(1,T),(R,T) respectively. They are nonnegative integers with a+b+c=t. Here |R|=2m, |T|=3m−1 and |R⁻¹T|=3m−1, so |D|=m+a+b−c.

The Euler formula for the R,D map gives c(R)−o(R,D) ≤ a, using rotations R and D⁻¹. On a joint orbit containing p of the R-pairs, let h be the number of D-cycles in the orbit. Its contribution to |D| is 2p−h. This is at most 2(p−1), except when h=1, when it exceeds that allowance by one. Summing the allowances costs at most 2a. Every exceptional orbit has a private site and a root site on the same D-cycle. Its private site therefore lies in a private T-pair joined to the long root T-cycle by ⟨T,D⟩. Since c(T)−o(T,D) ≤ b, there are at most b such private T-pairs. Distinct exceptional orbits can be charged to distinct private sites, and each pair has two sites. Thus |D| ≤ 2a+2b. Substituting |D|=m+a+b−c gives m≤a+b+c=t. The identity matching attains equality. In particular the optimal reference in this unrestricted construction still has linear excess.

There is a directly computable sufficient bound for other anchors. Normalize at one of the three colours to (1,A,C). Write e for the number of nonempty intersections of an A-cycle and a C-cycle. In a connected planar anchor the cycles on each parallel bundle have the same order at its two ends in the prefix convention, and the full bundles form a common lower permutation P≤A,C, as in the parallel-bundle proof above. Its length is n−e. At D=P one obtains t=e−c(A)−c(C)+1, the cycle rank of the simple bipartite graph of cycle intersections. Taking the smallest value across the three normalizations gives an upper bound for the best reference without searching permutations.

The [permutation check](verify_three_reference_incidence_rank.py) compares the rank inequality to direct abelian exponent matrices, and checks the quartet estimate against every reference permutation at m=1,2.
