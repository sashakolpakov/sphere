# Realizing any directed plane edge map with visible guard pairs

Let \(H=(R_0,a)\) be a connected oriented plane map with \(e>0\) edges. Fix independently the first dart of each edge. There is a [four-comparison chart](four-positive-comparisons-on-paired-doublets.md) on exactly
\[
                             e+2\beta_1(H)
\]
numerical doublets which realizes \(H\) on its straight slots with precisely these orders of the darts. The visible pairs, all numerical positions and \(B\) are fixed before choosing the straight matching. A perfect matching of the directed edges of \(H\), identifying first darts with first darts, can then be used without any change to the visible comparisons.

## A contour with one elementary word per tree direction

Choose a spanning tree \(T\). On all darts let \(a_T\) reverse each tree edge and fix both darts of every cotree edge. The permutation \(R_0a_T\) is a single cycle. It is the contour of a disk neighbourhood of the plane tree, with the cotree darts appearing as buds at their vertices. The two buds of each cotree edge are joined by a disjoint arc in the outside disk, including the two buds of a loop. Read this contour once in its orientation.

For a tree edge with prescribed first dart \(d\), emit one free doublet on the traversal \(d\to ad\), and emit nothing on the other traversal. Its first slot belongs to the old vertex disk of \(d\), the second to that of \(ad\). Either traversal is available, including at degree-one endpoints. In the tree neighbourhood the two slots are consecutive on one side of the edge strip.

For each cotree edge with prescribed first dart \(d\), emit at its source bud a free doublet \((F_0,F_1)\) followed by one guard doublet \((S_0,S_1)\). At its target bud \(ad\) emit one guard doublet \((T_0,T_1)\). Make the following assignments.

- Put \(F_0\) on the old vertex disk at the source and \(T_1\) on the old vertex disk at the target.
- Put \(F_1,S_0\) on one private two-slot disk. Give \(S_1\) and \(T_0\) separate singleton disks.
- Match the two guard doublets with visible orientation, connecting \(S_0\) to \(T_1\) and \(S_1\) to \(T_0\).

The cycles of \(B\) are these private disks and the port lists of each old vertex disk in forward contour order. The old vertex lists are noncrossing on that contour. Indeed their ports can be joined inside the tree neighbourhood by disjoint vertex stars, extending each star along its own half of an edge strip for its chosen tree ports. Around each star these directions have exactly the given \(R_0\)-order: a chosen tree dart can be marked at departure along it or on arrival from its mate, with the same position among that vertex's directions. Each private two-slot disk uses consecutive positions, so all of \(B\) is noncrossing. The visible pairs are noncrossing because their source and target guards are at the original cotree buds in the outside disk.

At a cotree target the first return on free slots replaces \(T_1\) in its old vertex cycle by \(F_1\). Indeed hitting \(T_1\) advances through \(S_0\) to \(F_1\); starting at \(F_1\) next reaches \(S_0\) and then the successor of \(T_1\) on the old disk. These bypasses concatenate if successive old directions are both cotree targets, and the unused lane has no free port. Tree slots and cotree source slots retain their old vertex positions. Thus the reduced first-return rotation is literally \(R_0\) on the specified darts, while the free doublet reversal is \(a\). There is one free doublet per old edge and one guard pair per cotree edge, as claimed.

## Arbitrary signed edge identifications and counting

If a matched pair of undirected \(H\)-edges includes a specified identification of their two darts, choose a direction for the first edge and transport it to its mate. The construction then realizes this identification by a straight pairing. Changing these choices over different signed matchings is allowed; there are at most \(2^e\) choices of all edge directions. For a fixed direction record, the chart before the straight matching is fixed.

In the opposite direction a marked four-comparison chart gives its full numerical cycle, hidden involution and visible comparisons, up to choosing a numerical root. Its straight slots and its visible signed crossings are read directly. First return gives \(R_0,a\), with the actual assigned mate of each of the two darts of every free edge. If a fixed connected named map is required, the image of one root dart determines the entire isomorphism and costs at most \(2e\) choices. The bounded phase and bank marks of the native clock cost only exponentially many readings in the chart size. This counts signed matchings of the map even when the direction choice varies.

Consequently exponential inventory for the entire four-comparison chart is equivalent to a uniform exponential bound over connected oriented plane maps on the number of signed edge matchings with planar track map and normally generating graph quotient. For the forward implication use the linear construction and recovery. For the converse, on a numerical circle of size \(2m\) the choices of \(B\), visible positions and their noncrossing matching have exponential inventory. These data determine the full remaining plane map, and a successful matching preserves every connected component. Multiplying uniform component bounds retains an exponential bound in \(m\). An unbounded exponential rate in this plane-map registration problem would therefore give a superexponential rate for unmarked sphere triangulations.

The [verifier](verify_guards_for_plane_edge_quotients.py) constructs the permutations and recovers every selected original dart, the actual vertex rotation and the guard count. It checks all 3,532 directed labelled connected plane maps through three edges with the edge involution fixed and the vertex rotation ranging over all permutations.
