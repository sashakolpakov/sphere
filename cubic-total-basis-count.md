# Counting cubic graphs with a short total cycle basis

Let B_kappa(n) count unlabelled connected cubic multigraphs on n vertices which admit a simple-cycle basis over a field with sum of lengths at most kappa n. Loops have length one and count twice in the degree. For each fixed kappa at least 3,
$$
B_\kappa(n)\le C_\kappa^n n^{(1/2-3/(4\kappa))n}.
$$
The constant is independent of the field. Only the total basis length is bounded; individual cycles may be arbitrarily long. This extends the fixed-maximum-length argument in [the cubic short-cycle count](short-cycle-cubic.md) by using the [total insertion-length decoder](dual-cycle-basis-length-count.md#encoding-unlabelled-gluings).

In the two-triangle amalgam Lambda, this gives the full homology-restricted estimate
$$
\#\{H\le\Lambda:[\Lambda:H]=6a,\ H\text{ torsion-free},\
 H_1(H/R_H;F)=0\}\le C^a a^{3a/4}
$$
for every field F, with an absolute C. It includes every sphere subgroup, has no orientation-character or cut-surface-component restriction, and does not assume bounded return widths. This is an estimate at the new index parameter a, not an improvement of the original tetrahedron bound.

Using also the fact that an edge has at most four return occurrences gives the stronger exponent 127/191 in [the four-entry matrix argument](bounded-block-four-entry-minors.md). The graph theorem here only requires a bound on total basis length and therefore applies more generally.

## A 3-edge-connected cubic component

Let a cubic 3-edge-connected component have v vertices, rank h=(v+2)/2 and a simple-cycle basis of total length L. The uniform vector with every edge coordinate
$$
c=\frac{2(v-1)}{3v}
$$
lies in its spanning-tree polytope. Indeed it has total v-1, and every proper nonempty vertex set U satisfies 2|E(U)| at most 3(|U|-1), by the three-edge cut bound. Thus there is a distribution on spanning trees including each edge with probability c. This is the same application of Edmonds's theorem used in the fixed-length note.

For a chosen tree T, restrict the h basis cycles to the h cotree edges. The resulting square matrix is invertible. A nonzero determinant term matches the cycles to distinct cotree edges e_i belonging to them. Order the cotree edges uniformly at random, after the tree edges. Edge e_i is the last edge of its cycle with probability 1/|C_i minus T|. Convexity, first over i and then over T, gives expected successful count at least
$$
\frac{h^2}{(1-c)L}=\frac{3v(v+2)}{4L}\ge\frac{3v^2}{4L}.
$$
Choose a tree and order attaining at least this expectation. Keep all unsuccessful cotree edges as seeds, then reinsert successful edges in increasing order. Every other edge of a successful cycle has already been installed. The total charged length of the insertion paths, including their inserted edges, is at most L. The number of seeds is at most h-3v^2/(4L).

The bounded-degree decoder therefore counts these components by
$$
\exp(O(v+L))\,v^{v/2+1-3v^2/(4L)}.
$$
It uses no permutation of an elimination order. This expression also bounds the two-vertex three-parallel-edge component directly. All other 3-edge-connected cubic components are simple: a parallel pair in a larger cubic graph gives a cut of size at most two, and a loop forces a bridge.

## Decomposition and length accounting

Delete bridges and suppress degree-two paths in the remaining nontrivial blocks. Pure cycles and isolated vertices require only exponential assembly data. Then split the bridgeless cubic cores along maximal series classes, closing each resulting piece by one virtual edge, as in [the cubic decomposition](short-cycle-cubic.md#series-classes-in-a-bridgeless-cubic-graph). The final 3-edge-connected components have orders v_i whose sum V is at most n.

The original basis supplies bases in these components with total length at most its original length. To see the length assertion, first project each original simple cycle through bridge deletion and path suppression. No length increases. At a series split every parent cycle either avoids the entire series class, or uses all its edges. In the latter case it projects to one internal path plus a virtual edge in each visited piece. There is one new virtual-edge traversal for each removed series-edge traversal, so the sum of all projected lengths equals the old length. These projections are simple cycles. Projection onto each child's cycle space is surjective: close any child path by an exterior path in the series polygon. The projected basis cycles therefore span each child; discard dependent members to select a basis. Iterate. This yields numbers L_i with
$$
\sum_i L_i\le\kappa n.
$$
The splitting tree, ports, reversals, suppressed paths and bridge tree have exp(O(n)) encodings as in the cited decomposition. Recording the possible integer L_i costs only exp(O_kappa(n)), since their sum is at most kappa n. The extra factors v_i in the component bound cost exp(O(n)).

Put E_i=v_i/2-3v_i^2/(4L_i). These exponents are nonnegative. A simple cubic component has girth at least three, so L_i is at least 3(v_i+2)/2; the exceptional two-vertex component has L_i at least four. Therefore
$$
\prod_i v_i^{E_i}
\le n^{\sum_i E_i}
\le n^{V/2-3V^2/(4\sum_i L_i)}
\le n^{V/2-3V^2/(4\kappa n)}.
$$
The quadratic on the right is increasing for 0 at most V at most n when kappa is at least 3. Its value is therefore at most (1/2-3/(4kappa))n. Together with the exponential factors this proves the count.

## Application to the amalgam

For a torsion-free index-6a subgroup of Lambda, its quotient Bass–Serre graph Y is a connected bipartite cubic multigraph with 2a vertices and 3a edges. The return word of a p-cycle of width j traces a closed Bass–Serre walk of length 2j. All widths sum to 6a, so these walks have total length 12a. The [compression theorem](cubic-peripheral-amalgam.md#the-exact-group-of-the-compression) identifies their quotient with H/R_H. If its first homology over F is zero, their circulations span the cycle space of Y.

Split each closed walk into simple cycles, discarding immediate cancellations and zero circulations. Total length does not increase. Select a basis from this spanning family. Thus Y has a basis of total length at most 12a, which is kappa n with n=2a and kappa=6. The graph estimate is C^a a^(3a/4).

Only exponentially many additional choices recover the coset action from Y. At each of its two sorts of vertices attach a fixed regular six-flag S3 set and biject its three C2-orbits to the incident edges. On each edge identify its two flags equivariantly with those at the other end; there are two choices. These finite choices determine r,s,t up to relabelling. A root flag, with at most 6a choices, determines the actual subgroup. This proves the stated homology-restricted upper bound.

The estimate uses abelianization of the complete return system, rather than just its number of cycles. It does not prove the exponential bound for the normal-generation class.
