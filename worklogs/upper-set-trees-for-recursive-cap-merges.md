# Upper-set trees across a packet merge

For a permutation \(P\), let \(A(x)\) be the inclusive principal upper set and give the outside vertex the empty set. Write \(\mu(P)\) for the minimum spanning tree weight on these sets in symmetric-difference distance. The strict-and-inclusive weight \(M(P)\) in the sphere construction satisfies \(2\mu(P)-2|P|\le M(P)\le2\mu(P)\). Indeed a distinct incomparable pair costs two less than twice its inclusive distance, a comparable pair costs exactly twice that distance, and an outside edge costs one less. Thus an upper bound on \(\mu\) can be used directly in the [cut-tree certificate](a-cut-tree-for-donor-rectangle-loops.md) and the [annular size bound](annular-sector-compression-for-donor-cut-trees.md).

Use the packet order \(L_i,C_i,R_i\) in time, with all low ranks below the cap ranks in index order, followed by all high ranks. Define

\[
 Z_i=\{C_i,\dots,C_q\}\cup R_i\cup\cdots\cup R_q,\qquad s_i=|Z_i|.
\]

The inclusive vectors of a low point \(x\in L_i\), a cap \(C_i\), and a high point \(y\) are respectively \(A_L(x)\cup Z_i,\ Z_i,\ A_R(y)\). This does not require the packets themselves to be increasing. In particular,

\[
 d_P(x,x')=d_L(x,x')+|s_i-s_j|\qquad(x\in L_i,\ x'\in L_j).
\]

For each high point or outside vertex \(y\), the distance from \(x\in L_i\) to \(y\) is exactly \(|A_L(x)|+d_P(C_i,y)\). Thus one can compute the *exact* spanning tree while forbidding all direct low-to-high and low-to-outside edges. Replace each such edge in a minimum tree by its equal-length path through \(C_i\), then take a spanning tree of the resulting connected graph.

## A constructive forest bound

Let \(K_R\) be the MST on the high points, all cap vectors \(Z_i\), and the outside vertex. Its high-to-high edge weights are unchanged. The cap-to-high weights are

\[
 d_P(C_i,y)=(q-i+1)+|(R_i\cup\cdots\cup R_q)\mathbin\triangle A_R(y)|.
\]

One can always connect the high tree and the cap chain through the outside vertex, giving \(K_R\le\mu(R)+q+|R|\). Computing \(K_R\) allows high points to join the cap chain at intermediate positions.

Choose any forest \(F\) on the low points, including isolated vertices. Each of its components \(B\) connects at a point with minimum \(|A_L(x)|\) in \(B\) to that point's own cap. Write \(i(x)\) for its packet. These edges, the forest and a tree attaining \(K_R\) give

\[
 \mu(P)\le K_R+
 \sum_{xx'\in F}\left(d_L(x,x')+|s_{i(x)}-s_{i(x')}|\right)
 +\sum_{B\in\pi_0(F)}\min_{x\in B}|A_L(x)|.
\]

Optimizing the two sums requires one MST on the low points and an artificial root, with the displayed pair weights and root edge \(|A_L(x)|\) at every point. Thus a low component may attach to its local cap and avoid paying long jumps in the packet index. The jump sum also equals \(\sum_{h=1}^{q-1}(1+|R_h|)b_h(F)\), where \(b_h(F)\) counts forest edges crossing the temporal boundary after \(L_h\). Only the sampled boundaries occur in this quantity. [Exhaustive check on all 313 merges of two permutations of sizes at most three with arbitrary equally numerous packets](verify_cap_hamming_metric.py)

For a merge without caps the same calculation gives an added low edge weight equal to the number of high events in the intervening time interval. A single ascending low chain therefore costs at most \(|P|\) in addition to an arbitrary high tree: traverse the chain in order and attach its last point to the outside. Its upper sets are nested and the path telescopes. Iterating this estimate charges the size of each merged subtree; this alone does not give the required rate on the balanced cut stock.

## A packing test

Suppose there are \(r\) disjoint consecutive time bands and \(r\) disjoint consecutive rank bands in their natural orders, with a point in each of the \(r^2\) cells. Then \(\mu(P)=\Omega(r^3)\). Choose one point in each cell of the bottom-left quarter having even time and rank band indices. Two different chosen time indices have an entire intervening time band. In each of that band's upper-half rank cells a point belongs to the upper set of the earlier terminal alone. If the time indices coincide, two different rank indices have an intervening rank band, whose right-half time cells give the same separation. Hence any two chosen terminals have distance \(\Omega(r)\). A traversal of any spanning tree visiting all \(\Omega(r^2)\) chosen terminals has length at least \(\Omega(r^3)\), and doubling the tree supplies such a traversal. This test is independent of the auxiliary path or the further sphere compression.
