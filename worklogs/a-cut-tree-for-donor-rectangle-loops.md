# A minimum spanning tree prices a basis of donor loops

Let \(p\) be an arbitrary permutation of \(n\) points and order its points by coordinatewise dominance in time and rank. For each point \(t\) take its strict predecessor set \(J_t\) and its principal ideal \(I_t=J_t\cup\{t\}\). Give every point its binary membership vector in these \(2n\) sets and give one additional vertex the all-zero vector. Let \(M(p)\) be the weight of a minimum spanning tree on these \(n+1\) vertices for Hamming distance, counting coordinates with multiplicity.

There is a common free basis in which the total length of the [actual donor words](one-use-pairs-in-sparse-portal-merges.md#exact-price-from-the-two-ends-of-one-prefix-per-donor) \(G_t,H_t\) is exactly \(M(p)\). In particular the single-use sphere construction has at most

\[
                    264n+40M(p)+8
\]

tetrahedra. No length of a conjugating access path is missing from this estimate. The loops and the change of basis are based at one point throughout. The equality concerns a basis obtained by cuts in a punctured disk. Other free-group bases may have lower cost.

## The based loops and the metric

Put point \(t\) at \((t,p_t)\) in the interior of a square with southwest corner \(o\). Starting at \(o\), follow the left side up, go right, then down, then left along the bottom side to \(o\). Use the northeast corner \((t-1/4,p_t-1/4)\) for \(J_t\) and \((t+1/4,p_t+1/4)\) for \(I_t\). Cut from each puncture vertically to the top side. Each rectangle loop crosses precisely the vertical cuts of its members, once apiece, in chronological order, with the same sign. Orient the cut letters to make that sign positive. Thus the two loops read precisely \(G_t\) and \(G_ty_t=H_t\) in the original donor basis.

For distinct points \(a,b\), put \(U_a=\{t:a<t\}\), the strict upper set. The edge weights can be computed using just these sets,

\[
 w(a,b)=2|U_a\mathbin\triangle U_b|+2\mathbf1_{a\parallel b},
 \qquad w(a,*)=2|U_a|+1 .
\]

Indeed the inclusive coordinates change the strict weight by two when the points are incomparable and by zero when they are comparable. The outside vertex \(*\) is the northeast corner of the ambient square, above all the test rectangles.

Connect two interior terminals through their coordinatewise maximum. Use a coordinatewise nondecreasing arc from each terminal to the maximum and traverse the second one backwards. A southwest rectangle containing both ends also contains their maximum and both segments. An endpoint outside the rectangle stays outside going up to the maximum. Consequently this route crosses each rectangle boundary exactly when the endpoints have different membership. The same argument works for routes to \(*\). Keep these arcs off the two southwest sides, which are shared parts of the based loops.

## Simultaneous planar realization at the minimum weight

Draw all edges of a Hamming minimum spanning tree by those routes. Put their interiors in general position. This can be done with the same crossings against the rectangle loops. The point coordinates are integers while all moving rectangle boundaries have quarter offsets. One may detour around any unintended puncture in a disk disjoint from those boundaries, perturb overlapping routes separately, and cross each required rectangle side transversely away from its corner and from crossings of the other routes. For comparable endpoints one may take a generic increasing polygonal line through their common bounding box. No nonincident terminal lies in an edge after this perturbation.

Uncross two different tree arcs at an interior crossing in a disk missing all test loops. Deleting the two edges of the abstract tree leaves three components. Name the arcs \(ab,cd\) with \(a,c\) in the middle component and \(b,d\) in the other two. Reconnect at the crossing to join \(a\) to \(d\) and \(c\) to \(b\). This is one of the two noncrossing smoothings and gives a spanning tree again, including when \(a=c\). The rerouted edges together have exactly the old crossings with the test loops. Remove a self-crossing by discarding the closed subarc between the two visits and smoothing; this cannot increase the total. Each operation decreases the number of interior crossings of the tree drawing. After finitely many operations it is an embedded tree whose vertices are the punctures and \(*\).

For any such arc between two terminals each test loop separating its ends has to cross it. Hence the total number of crossings of every tree is at least its abstract Hamming weight, and every spanning tree has weight at least \(M(p)\). The embedded tree obtained above has exactly \(M(p)\) crossings. In particular every edge crosses each separating loop exactly once and all its other loops zero times.

Remove small open disks at the punctures. The \(n\) tree edges become disjoint properly embedded arcs connecting the \(n+1\) boundary components in a tree. Cutting along them gives a disk, as each edge between different components of the boundary tree joins those two boundary circles. Crossing their oriented sides therefore reads a free basis of the based fundamental group. Each rectangle crosses each of these cuts at most once, so its word is already reduced. More generally, the algebraic intersection with an oriented cut arc is, up to sign, the difference of the indicators at the arc's ends. Any based word in a tree-cut basis therefore costs at least the total Hamming weight of its tree. This establishes the claimed equality and optimality within this class of bases.

If \(E=\sum_t (|G_t|+|H_t|)\), then \(\sum_t |y_t|\le E\) by \(y_t=G_t^{-1}H_t\). The native word inventory is at most \(9n+5E\), and the native size is at most eight times \(24n+1\) plus eight times that word inventory. The claimed tetrahedron bound follows.

## Consequence for counting

Along any ordering of all the point vectors starting at \(*\), the sum of the Hamming edge weights counts the membership changes of all the ideals. Each interval of membership incurs at most two changes. Conversely a doubled traversal of the minimum spanning tree, shortcutting repeated vertices in the Hamming metric, visits all the points from \(*\) at cost at most \(2M(p)\). Thus minimizing the total number of intervals occupied by the \(2n\) ideals in one common point order is equivalent to minimizing tree weight up to a factor of two. A simpler candidate tree sends every nonmaximal point \(a\) to the point above it with the largest strict upper set, and each maximum to \(*\). Its edge out of a nonmaximal point costs twice the number of points of \(U_a\) missing from that chosen upper set.

For any stock \(\mathcal P_n\) with \(M(p)\le L_n\) throughout, the [inverse of the single-use construction](one-use-pairs-in-sparse-portal-merges.md) loses only polynomial multiplicity when flags are forgotten. Pigeonholing the output size also costs only a polynomial in \(n+L_n\). Thus \(\log |\mathcal P_n|/(n+L_n)\to\infty\) suffices for the requested sphere bound. The metric and its native realization hold for every permutation. An asymptotic count giving this diverging ratio remains to be established.

The [checker](verify_donor_rectangle_cut_tree.py) reconstructs the exact tree weights through nearest-terminal regions on an embedded grid. It also obtains a based free-group change of coordinates meeting the stated length bound independently by Whitehead moves for every permutation through size six (873 in total), and compiles ten resulting native disk systems.

## Unequal blocks at arbitrary depth

An inflation replaces each point of a permutation by a nonempty block, contiguous in each coordinate order, whose internal permutation can be chosen separately. Suppose a hierarchy of such inflations has \(n\) final points. At each internal node \(v\), choose any tree \(T_v\) on its children. Let \(s_{v,j}\) denote the final size of child \(j\), let \(c_{v,j}\) count the edges of \(T_v\) with exactly one endpoint strictly below \(j\) in the local permutation, and let \(k_v\) count the edges with incomparable endpoints. Then one explicit spanning tree of the final membership vectors has weight

\[
             1+2\sum_v k_v+2\sum_{v,j} s_{v,j}c_{v,j}.
\]

To build it, choose a maximal representative of every block, starting with the leaves. At each node use the representative of a maximal child for the node's own representative. Realize every edge of \(T_v\) by joining the representatives of its two children. These edges give a tree on all original points. Join the final representative to the outside vertex at cost one.

For representatives in different children at \(v\), all strict upper memberships outside the node coincide. Inside their respective blocks the representatives have no strict successors. The strict upper set of either representative inside the node is therefore exactly the union of all blocks above its child. Their Hamming distance is twice the sum of the sizes of the blocks present on just one side, plus two if the children are incomparable. Summing first over children proves the formula, with no factor from the depth of the hierarchy.

One may minimize independently over the local trees. A child at a minimal point has \(c_{v,j}=0\) for every tree. Thus a block of arbitrary size can occupy that point without adding a size-dependent cost at this node. For the other children the multiplier is the cut of their strict predecessor set, whose size is known at that node. For a hierarchy with distinct recoverable permutations, inserting the resulting tree weight in the [square-root sphere bound](annular-sector-compression-for-donor-cut-trees.md) prices all these choices together.
