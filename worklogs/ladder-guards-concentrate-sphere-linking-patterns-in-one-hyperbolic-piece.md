# A ladder concentrates the linking pattern in a single hyperbolic piece

For every permutation on n strands with an ordered tangle ball of t tetrahedra, there is an edge link in an O(t+n)-tetrahedron sphere whose unlabelled odd-linking graph uniquely recovers the permutation. It has 3n+8 vertices and is a permutation graph. No cut with at least two vertices on each side has binary crossing rank at most one. Every link with that graph has a hyperbolic JSJ piece with at least 3n+8 boundary tori.

## Construction and inverse

Set \(q=n+4\). The \(2\times q\) ladder has one black and one white vertex in each column, with the position of black alternating between rows. Black \(b_i\) meets white \(w_j\) exactly for \(|i-j|\le1\). In both bank orders put the whites in increasing order and likewise the blacks. In the first bank insert \(b_i\) after \(\max(0,i-2)\) whites; on the second insert it after \(\min(q,i+1)\) whites. Inversions give precisely the ladder.

Insert datum \(d_i\) immediately before the \(i\)-th ladder vertex on the first bank. On the other bank put the data, in the input's second order, after every ladder vertex. Put all black strands on one complementary disk page, all whites on a second. No chords of a single colour interlace. The rim collar, the separate polygon triangulations and the coned page sectors have total size \(O(t+n)\). Take the double cover branched over the common rim. Odd linking is endpoint alternation even for knotted data. [Ball and cover proof](sphere-growth-from-permutation-graphs-of-linking-parity.md)

Datum \(d_i\) has \(2q-i+1\) ladder neighbours, at least \(n+9\). Every guard has total degree at most \(n+3\). Thus the degrees identify the data, and the counts of their guard neighbours give their entire first order. The induced data graph gives every comparison in the second order. The graph order specifies \(n\).

## A rank-one split cannot occur

The ladder is 2-connected. Across a cut of rank one over \(\mathbb F_2\) the crossing edges form a complete bipartite graph on the active vertices. If only one vertex on either side were active it would be a cut vertex. Since any two ladder vertices have at most two common neighbours, the cut must give exactly one four-cycle. All four-cycles are unit squares. The endpoints of either rung of that square lie on opposite sides, yet at least one rung has another square alongside it. This gives a path between its endpoints avoiding all four alleged cut edges. Rank zero is excluded by connectivity.

Thus a cut of the full graph of rank at most one must put at most one guard on one side. If that side has no guard, two data give distinct nonzero rows to the ladder. If it has one guard and at least one datum, the guard has a nonzero row of weight at most three to the remaining guards, while the datum has weight at least \(n+8\) there. In either case the cut rank is at least two.

## Consequence for every realization

A torus separating \(S^3\) has two sides of first Betti number one over \(\mathbb F_2\), by Alexander duality and Mayer–Vietoris. Linking across it factors through those groups. Every such torus gives a cut of rank at most one. A splitting sphere gives rank zero. The connected graph excludes a split link.

Cut its exterior along JSJ tori and further divide the Seifert pieces along vertical tori to pieces with at most three boundary tori. Their bases are planar: a one-sided loop would lift to an embedded Klein bottle, and a nonseparating orientable-base loop would give a torus nonseparating even in the piece. Excise neighbourhoods of exceptional fibres before decomposing into pants. All cutting tori separate in the ambient sphere. Prune the tree to its link-component leaves and suppress degree-two vertices. An internal edge between branching vertices would give a rank-at-most-one cut with at least two link components on either side. The tree must therefore be a star. Its centre has degree \(3n+8>3\), so comes from one hyperbolic piece; each component lies in a different direction through its boundary.

Applying the [sphere-to-permutation reduction](sphere-growth-from-permutation-graphs-of-linking-parity.md) proves the same growth equivalence for the smaller class of permutation graphs without nontrivial rank-one splits. All \(n!\) inputs give distinct graphs at \(O(n\log(n+1))\) tetrahedra by the general ordered tangle construction. No triangulation estimate for the isolated hyperbolic piece with specified filling slopes follows from the star conclusion.

## Independent combinatorial and relative-mesh audit (words)

The two ladder orders, written without insertion shorthand, are

    L_G = b_1,b_2,w_1,b_3,w_2,...,b_q,w_(q-1),w_q;
    R_G = w_1,w_2,b_1,w_3,b_2,...,w_q,b_(q-1),b_q.

They put the pair b_i,w_j in opposite orders exactly when |i-j|<=1.
In particular each colour is an independent set in the inversion graph
and a noncrossing family in the common-rim chord picture.

The split-primality argument is valid for q>=3. Here is an explicit
check of its final step. A rank-one cut with both sides of size at least
two has at least two active vertices on each side, by 2-connectivity.
No two vertices of a ladder have three common neighbours, so each side
has exactly two active vertices. The four crossing edges are one unit
square. An adjacent outside column exists because q>=3; together with
the rung it meets, its two horizontal edges and outer rung give a path
between oppositely assigned endpoints avoiding those four crossing
edges. Some edge on this path would also cross the cut, a contradiction.

With the displayed BEFORE-the-i-th-guard convention, the exact data
guard degree is 2q-i+1, not 2q-i. Thus all numerical thresholds in the
construction above agree. The total vertex count 3n+8 specifies n;
the degree threshold identifies the guard set intrinsically; the
distinct guard degrees name every d_i. Consequently this is an
injective map from permutations to unlabelled graphs, not merely an
exponentially bounded inverse. The proof excluding a side with at most
one guard remains valid even if it contains many data: restrict the
crossing matrix to two of the specified rows and the guard columns.

For the relative mesh, draw the two monochromatic chord families in
one port disk before assigning them their two distinct collar levels.
The only crossings between the two families are the 3q-2 ladder edges.
This gives a planar arrangement of O(q) size, so a constant number of
product layers costs O(q). The quadratic number of data-guard
alternations does not enter this arrangement: the old data arcs remain
in the original ball, meeting the new collar only at their separate
endpoint stubs. A fresh disk-product transition charges the supplied
port boundary chart once. The added construction therefore costs O(n)
with standard native ports, or O(t+n) total for a t-cell supplied ball,
without requiring a large common refinement or an unpriced matching.

This independent audit establishes the representation, exact inverse,
absence of nontrivial binary-rank-one cuts, and relative mesh claim.
The JSJ conclusion is a separate topological argument above.
