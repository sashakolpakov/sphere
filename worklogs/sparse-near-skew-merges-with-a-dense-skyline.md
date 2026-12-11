# Sparse near-skew merges with persistently dense maximal points

There is an explicit stock of orders with (n_d=\Theta(2^d)) points and at least (\exp(c n_d\log\log d)) members for large (d). Each scattering event supplies both a complete suffix and a true maximal point at adjacent temporal positions. Maximal points occur at gaps of length (O(d\log^2(d+1))) throughout every final order. This is information in the permutations themselves. To obtain a superexponential sphere bound from the [square-root certificate](annular-sector-compression-for-donor-cut-trees.md) one still needs a low-cost tree on a sufficiently large substock.

## The merge and its inverse

At level (j), choose two independent orders of the preceding size (m=n_{j-1}). Place the high child first. Interleave the low child with (q) pairs (c_i,z_i), each pair inserted after its own positive number of low points, with the cut positions strictly increasing. In rank order, place the low child below the increasing (c_i), followed by the decreasing (z_i), followed by the entire high child. Thus the high-prefix ranks occupy an interval disjoint from all of the inserted ranks. The sizes and (q) are deterministic at each depth. Removing the known rank bands recovers both children and reading the positions of the (c_i) recovers all cuts.

Use (n_0=1) and (B_j=\max(4,\lceil j\log^2(j+1)\rceil)). Split the low word into complete blocks of (B_j) entries and a final remainder. Take one cut in the middle half of each complete block, choosing independently among at least (\lfloor B_j/2\rfloor) positive local positions. The number of pairs is (q_j=\lfloor m/B_j\rfloor). When this is zero, the two children form a skew sum. Otherwise (n_j=2m+2q_j), which is also the correct formula for zero pairs. Hence

\[
  2^j\le n_j\le 2^j\prod_{h\le j}(1+1/B_h)=O(2^j).
\]

Writing (L_j) for the logarithm of the stock size gives (L_j\ge 2L_{j-1}+q_j\log\lfloor B_j/2\rfloor). For all sufficiently large (j), (q_j\ge 2^{j-2}/B_j). Dividing the recurrence by (2^j) gives (L_d/n_d=\Omega(\sum_{j\le d}(\log B_j)/B_j)=\Omega(\log\log d)). Equivalently the extra factor in the log count per point is of order at least (\log\log\log n_d). The total number of added points per (2^d) stays bounded although the information per point diverges.

## Exact upper sets and a bridge transfer

Use the inclusive upper set (A(x)) in the time-rank dominance order. Let (S_i=\{c_i,z_i,\ldots,c_q,z_q\}) and (S_{q+1}=\varnothing). Every point in the high child has its original upper set. For a low point (x) let (i) be the first pair after it, using (q+1) when none exists. Then

\[
 A(x)=A_L(x)\sqcup S_i,\qquad A(c_i)=S_i,\qquad A(z_i)=\{z_i\}.
\]

In particular every high-child maximal point survives, and the (z_i) are maximal points placed throughout the low region. The last high point is maximal. A subword between consecutive (z_i) in the low region has length at most (2B_j+2), including the inserted entries, and the first and last uncovered portions obey the same bound. If (q_j=0), that region has fewer than (B_j) entries. Induction bounds the longest subword containing no maximal point by (2B_j+2) at level (j).

Take any two low terminals (x,x') in temporal order, with one or more (c_i) strictly between them. In the full inclusive Hamming metric replace the edge (xx') by the path through all those (c_i) in their temporal order. The excess over the full edge weight is **exactly**

\[
                          2\lvert A_L(x)\cap A_L(x')\rvert.
\]

On the new coordinates the suffix sets are nested, so the path telescopes. On the old coordinates every interior point of the path has the empty set. Thus the excess vanishes between any distinct old maximal points regardless of the number of interpolated bridges. This identity also applies if the old tree uses a bridge whose endpoints are remote from the cut. The global skyline in the child supplies actual terminals with these disjoint singleton upper sets.

To see the remaining expense, give the outside vertex empty upper set and place it after the low word. For any fixed low tree (T), let (b_i(T)) count its edges crossing the temporal cut used by pair (i). Lifting the unchanged low edges adds precisely (2\sum_i b_i(T)), since both new coordinates are the indicators of that temporal prefix when restricted to low points. A separate decreasing skyline path on the (z_i) costs only (O(q)), as does a separate nested path on the (c_i). The bridge identity permits fusing the latter with suitable low edges. The old paths that have ceased to be maximal can continue to cross later sampled cuts. Dense new maxima and the entropy recurrence leave this repeated crossing charge to be bounded. For this stock the sufficient target is (M=o(n_d(\log\log d)^2)) with comparable retained entropy.

The [exact checker](verify_sparse_skyline_merges.py) verifies the two kinds of terminals, the unmarked rank-band inverse, and every intervening-bridge identity on 3,681 merges over low orders of size at most four and high orders of size at most three.
