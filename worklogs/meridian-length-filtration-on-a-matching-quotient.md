# How much long-range wiring a typical matching requires

Let \(H\) be the actual tetrahedral dual of a closed triangulated mod-two homology sphere. Let \(\rho:H\to D\) be a graph map inducing a surjection on first homology over \(\mathbb F_2\). It sends each physical dual edge \(e\) to a walk of length \(\ell_e\), possibly zero. Write \(\beta=|E(D)|-|V(D)|+1\) for connected \(D\), and let \(b_{<r}\) be the dimension of the span of its simple circuits of length less than \(r\), counting loops and double edges. For every integer \(r\ge1\),

\[
\boxed{\ \beta-b_{<r}\ \le\ 3\sum_{e\in E(H)}\min\{1,\ell_e/r\}.\ }\tag{1}
\]

This prices both short physical edges and exceptional edges permitted arbitrarily long images. The coefficient three comes from the three sides of one tetrahedral facet.

## Proof of the length bound

The dual 2-cell boundary walks going around primal edges span \(H_1(H;\mathbb F_2)\), by vanishing of the manifold's first homology. In all these walks each physical dual edge occurs exactly three times, including multiplicities in generalized triangulations. One can equally use the dual handle decomposition with a handle per simplex. The projected walks therefore span \(H_1(D;\mathbb F_2)\). A closed walk of length less than \(r\) decomposes in mod-two homology into simple circuits of length less than \(r\). At least \(\beta-b_{<r}\) projected meridians consequently have total walk length at least \(r\). For each of these, the sum of \(\min(1,\ell_e/r)\) over its edge occurrences is at least one. Sum over meridians to get (1).

The untruncated consequence \(3\sum_e\ell_e\ge r(\beta-b_{<r})\) can also be expressed using the minimum total length of a binary circuit basis. Decompose all projected meridians into simple circuits and select a basis from their union. Its total length is at most \(3\sum_e\ell_e\). Inequality (1) additionally bounds the *number* of exceptional seams even when their lengths have no upper bound.

## Random rooted Euler matching

Take the uniform perfect matching of \(m=2n\) stations on a fixed circle, and let \(D\) be its quartic quotient. Here \(\beta=n+1\). Let \(C_{\le r}\) count simple circuits up to length \(r\). For \(1\le r<m/2\),

\[
\mathbb E C_{\le r}\ \le\
\sum_{k=1}^r 2^k {r\choose k}
\left(\frac{m}{m-2k+1}\right)^k .
\tag{2}
\]

To see this, keep the circle and its chords before contraction. Lift a simple circuit in \(D\) by inserting the chord of a visited vertex whenever its turn changes station. The lift projects to the original circuit, so distinct circuits cannot share the same lifted cycle. For \(r<m\), the lift must include at least one chord since the circle alone has length \(m\). A lift using \(k\) chords consists of \(k\) nonempty directed circle runs with total length at most \(r\). This includes a loop traversing a single circle edge and closing along its chord. There are at most \(m^k\) choices of ordered starts, \(2^k\) directions, and \({r\choose k}\) length lists. The joins of valid runs specify \(k\) distinct disjoint matching edges, present with probability \(\prod_{j=1}^k(m-2j+1)^{-1}\). Counting descriptions overcounts cycles. This proves (2).

For \(r=O(\log n)\) the correction inside the sum is \(1+O(r^2/n)\) uniformly, hence \(\mathbb E C_{\le r}\le(1+O(r^2/n))3^r\). Take \(r=\lfloor\log_3 n-2\log_3\log n\rfloor\) for large \(n\). The expectation is \(O(n/(\log n)^2)\). By Markov's inequality, with probability tending to one \(b_{<r}\le C_{\le r}\le n/\log n\). On that single event (1) applies simultaneously to all homology-sphere hosts and maps to \(D\), even those chosen after seeing the matching.

## Consequences for enrichment

* Every such map to a typical matching quotient has total projected length at least \((1/3-o(1))n\log_3 n\).
* Suppose a proposal singles out a set \(J\) of physical dual edges that may encode arbitrarily long jumps. If the total length of all other edges is \(o(n\log n)\), (1) forces \(|J|\ge(1/3-o(1))n\). A sublinear exceptional set cannot discharge the cost, regardless of how many bits its individual jumps appear to carry.
* In a pure vertex replacement with connected chambers over each guest vertex and one exterior seam per guest edge, contract each chamber to its vertex and map each exterior seam to the guest edge. This map surjects on first homology by path lifting through the connected chambers. Its total length is \(|E(D)|=2n\), independently of the number of tetrahedra inside the chambers. Such a replacement cannot realize a typical matching as the exact dual of a homology sphere. This includes the square-root Schreier graph with one \(K_4\) per guest vertex, even if every interior face identification is free. Using extra seams over existing guest edges still fails as long as their total count is \(o(n\log n)\) and their collapse map is surjective.

These assertions constrain graph maps with the stated control on physical edge images. A selected Euler subtrail in an arbitrary sphere does not supply such control on its unused edges. In particular they leave room for the [universal minor and Euler host](every-matching-is-a-pattern-of-a-sphere-euler-tour.md) and for source-dependent spheres with many long-range seams. The [two-cones interface](euler-pattern-pruning-by-unmarked-ball-replacements.md) supplies linearly many actual seams in a sphere, but its graph-map labels by themselves do not encode their walks in its unlabelled triangulation. The count of atypical matchings with many short relations, and the geometric realization of long-range seams, are two distinct ways a lower-bound construction could get around (1).

## A counting bound with unbounded replacement chamber sizes

With one exterior seam per guest edge, the probability that *any* connected vertex replacement of a uniform matching quotient is the dual of a mod-two homology sphere is at most

\[
 \exp\!\bigl(-\tfrac1{112}n\log n+O(n)\bigr).
\]

The event ranges over all shapes, sizes and internal face maps. The projected meridians split into simple binary circuits using each guest edge at most three times in total. Select a basis from this list. It has \(n+1\) circuits and total length at most \(6n\). At least \(n/2\) have length at most 11 since each other circuit costs at least 12. At most six basis circuits can pass through one guest vertex, using two of its twelve available half-edge occurrences each. A short basis circuit meets at most \(11\cdot5=55\) others. Greedy selection gives at least \(s=\lfloor n/112\rfloor\) pairwise vertex-disjoint simple circuits of length at most 11.

Repeat the rim-run count for an ordered list of \(s\) disjoint circuits. The \(k_i\) chord joins of each lift satisfy \(1\le k_i\le11\). The \(K=\sum k_i\le11s\) specified chords are distinct and disjoint by guest vertex disjointness. Their joint probability is at most \((m-2K+1)^{-K}\). The factor \(m^K\) from choosing starts therefore leaves a multiplier at most \(2^K\). Summing directions and run lengths gives at most \((\sum_{k=1}^{11}{11\choose k}4^k)^s\le(5^{11})^s\) for the expectation of the number of ordered disjoint lists. Each realized set gives at least \(s!\) orderings. Divide by \(s!\) and use Stirling. This applies to arbitrary gluings on the square-root Schreier graph. The original sphere-gluing problem at \(n\) tetrahedra has a stronger [rational homology upper bound](first-class-occurrences-in-the-patch-seed-bound.md).
