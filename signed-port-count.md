# Signed meridian incidences and the rational homology sphere bound

A subsequent cactus packing gives \(C^N N^{(1/3-1/198)N}\), with \(\delta_\theta=(1/3-\theta)^2/22\), using the low-rank port encoding proved below. [Cactus packing and combined estimate](cactus-meridian-packing.md) Allowing shared dual edges further improves the two savings to \(1/126\) and \((1/3-\theta)^2/14\). [Shared-edge estimate](shared-edge-meridian-packing.md) The current combined rational-homology-sphere and \(S^3\) upper bound is \(C^N N^{181N/570}\) at the original tetrahedron count, using blocks of size at most 256 in this decoder. [Combined estimate](joint-four-slot-meridian-packing.md#combination-with-larger-bounded-pivot-blocks)

Let \(R_N\) count uncoloured connected triangulations of closed rational homology 3-spheres, allowing affine identifications of distinct face occurrences. For an absolute \(C\),
\[
                R_N\le C^N N^{(1/3-1/396)N}.
\]

This also applies to \(S^3\) and to the positive determinant sum over actual free subgroups. For closed 3-manifolds satisfying \(b_1(M;\mathbb Q)\le\theta N\), \(0\le\theta<1/3\), the saving in place of \(1/396\) is \(\delta_\theta=(1/3-\theta)^2/44\). We count the port pairings in the low-rank branch of the [planar-link argument](homology-palette-saving.md). This improves the earlier zero-Betti saving from $1/990$ to $1/396$. The exponential sphere upper bound remains open. The comparison concerns the two estimates proved in these notes and makes no priority claim.

## Encoding port pairings

Consider a connected graph assembled from \(O(N)\) bounded-size vertex patterns. A port is a group of at most \(L\) strand ends at one vertex. A graph edge pairs two ports, bijecting their strands. A perfect matching of strand ends at each vertex describes how walks pass through it. The full graph therefore carries a collection of closed walks, every strand used once. Empty ports are permitted. The maximum vertex degree, \(L\) and the possible vertex patterns are constant. Each allowed port gluing can have bounded extra local decoration.

Choose a spanning tree of the graph and use its \(h\) non-tree edges as cycle coordinates, with an orientation on every edge. Orient each strand circuit. Suppose some \(a\) rows (port pairs) and \(a\) walk columns of the oriented incidence matrix give a block lower triangular matrix with nonsingular diagonal blocks over \(\mathbb Q\), of size at most two. Then the number of possible graph and decoration isomorphism classes admitting such a choice is at most \(C^N N^{h-a}\).

Record the rooted plane tree, its vertex patterns, port assignments and the tree-edge bijections in \(\exp(O(N))\) choices. Mark and pair the \(2(h-a)\) ports outside the selected rows, at cost \(\exp(O(N))N^{h-a}\), and specify those gluing maps. At each port group its strand ends by their final circuit. Within each group temporarily match arrivals to departures until at most one direction remains. Record these temporary pairs and all directions at bounded cost per port. The circuit names are unnecessary for decoding. For each circuit the residual count on a port is the absolute value of its signed incidence at the true edge, all with a common sign. The two true ports have the same magnitude and opposite signs.

Combine the vertex matchings with the temporary matchings on open ports and the true matchings on glued ports. The resulting directed graph on the strand ends is a union of paths and circuits. Form a graph on open ports by joining the endpoints of every path. Its degree is at most \(L\), including multiplicities. On a valid encoding each path stays on one final circuit.

Take the last remaining diagonal block, of size \(j\le2\). Its chosen columns vanish on all other unglued rows, so all exposed ends on the corresponding \(j\) circuits lie on these \(2j\) ports. Retain only those circuits' endpoint partnerships on this port set. Every connected component \(U\) balances arrivals against departures separately for each circuit: both endpoints of each of its directed paths lie in \(U\). Write \(z_i=\mathbf1_U(\text{first port of }i)-\mathbf1_U(\text{second port of }i)\) in the chosen orientation of edge \(i\). Balance gives \(D_{\rm block}^{\mathsf T}z=0\). Invertibility implies \(z=0\), so each matched pair belongs to the same component. Their distance in the full current partner graph is at most \(2j-1\le3\). Integer incidence zero, used to exhaust the opposite temporary signs, is essential here.

Queue all distinct pairs of open ports at distance at most three in deterministic order. Answer yes for every true pair encountered and specify its actual gluing. Discard stale candidates, adding newly eligible pairs including reappearances. A port gluing deletes and inserts only boundedly many strand connections. Each elementary change alters only boundedly many path-end partnerships, by splitting or joining paths or circuits. A bounded-degree graph then changes only boundedly many distance-at-most-three pairs. Thus the initial queue and all later insertions have \(O(N)\) total entries.

An early gluing may remove rows from any block. In each diagonal block the surviving rows remain independent on its original columns, so retain equally many columns giving a nonsingular smaller block, discarding the others. The zeros above the diagonal persist. This works after any such gluings, with witnesses chosen afresh if necessary. If the queue exhausted with unglued pairs, the last surviving block would provide a current true candidate. It would either have persisted or been reinserted at its latest reappearance, hence would have been glued. This reconstructs the pairing in the claimed number of records. [Mod-two singleton version](zero-anchor-marginal.md)

## Selecting the pivot blocks

An invertible square matrix of order \(u\) with at most four nonzero entries per row has a block-triangular selection as above of size at least \(\lceil u/3\rceil\). Split it into components of the row-column support graph. Each is square and invertible. In one component an ordinary marking step chooses a row meeting new columns, retains one nonzero new column as pivot, and marks all new columns on this row processed. Future pivots avoid the witness row. Once some columns are processed, connectivity gives a frontier row meeting both old and new columns until none are left. It marks at most three new columns per pivot.

A row of weight at most three starts at this same rate. If all rows have weight four and two have identical support, these independent rows have an invertible two-by-two minor. Retain its two pivot columns and mark all four processed. If two different supports share at least two columns, they can start with two ordinary steps marking at most \(4+2\) columns. Otherwise the four-element supports meet pairwise in at most one column. In a component of order \(v\), its bipartite incidence graph has \(4v\) edges on \(2v\) vertices and contains a shortest cycle. Its cyclically adjacent row nodes meet only in their prescribed junction column. Every other column of a cycle row is private among these rows: an extra incidence on the cycle gives a chord, and a shared outside column gives a shorter cycle by a two-edge shortcut between nonconsecutive rows. For \(p\) cycle rows, their union has \(3p\) columns; every row introduces a new column in cyclic order. Select one pivot from each, then use ordinary frontier steps. All cases process at most three columns per retained pivot on average. Each witness block sees no subsequent pivot columns. Taking the union over components proves the claim. [Weight-three version](anchored-half-rank.md#a-sparse-matrix-lemma)

## Application to the incidence graph of the partitioned links

Partition the sphere links into clusters of at most \(D\) corner triangles with \(b\le C_0N/\sqrt D\) exceptional dual edges, as in the planar-link proof. Use its incidence graph \(I\) unchanged. There is a node \(T\) at each physical tetrahedron and a node \(B\) for each connected component of \(G_0\), formed by splitting tetrahedra by their opposite-corner parts and deleting the exceptional edges. Each part gives an incidence edge \(TB\), and each exceptional face pair gives a direct edge between its physical tetrahedra. Each \(B\) has at most \(3D\) split nodes. Let \(h=b_1(I)\).

To see the cycle-space projection explicitly, expand each dual vertex to a star from \(T\) to its part nodes. Attach the retained dual edges to the part nodes and the exceptional edges directly to \(T\). Contracting all star edges gives the original dual graph \(G\); contracting each component \(B\) instead gives \(I\). Thus \(H_1(G;\mathbb Q)\) maps onto \(H_1(I;\mathbb Q)\), via the inverse of the tree contractions followed by the component contractions. It kills exactly the cycles of \(G_0\). Write \(t=b_1(M;\mathbb Q)\). The original edge-meridian walks have span of codimension \(t\) in \(H_1(G;\mathbb Q)\), hence their projected walks have rank at least \(h-t\) in \(I\). [Dual homology and the split graph](homology-palette-saving.md#splitting-the-dual-graph)

The ports realize these projected walks. At \(T\), group the three side occurrences of each **retained** face according to its opposite part, giving one port per part. Give each exceptional face its own three-strand direct port instead. A part containing no retained face gives an empty port. Match at \(T\) the two sides incident to each of its six local tetrahedral edges. At \(B\) there is a port for each of its constituent part nodes, with the retained face-side occurrences there. Match these strands by the actual face maps on retained dual edges in \(B\). Pair the \(TB\) ports using the natural identification of those occurrences; a direct exceptional pair uses its affine face gluing. These local vertex diagrams, including the bounded graph and face data in each \(B\), have bounded size depending on \(D\). Their port identifications recover the original face table. Every resulting strand circuit follows one original meridian with a retained dual step replaced by its two incidence edges and an exceptional step left as a direct edge. A passage which projects to immediate backtracking can be kept in the circuit.

For an incidence port at \(T\), let \(s\) be its number of retained faces. Of the six local tetrahedral edges, exactly \(s(4-s)\) have one incident face in this port and the other outside. A local edge having both in the port contributes two opposite crossings to its own meridian column and cancels. Thus the row for \(TB\) has at most \(s(4-s)\le4\) nonzero signed columns, even if the port has up to twelve strands or distinct local edges become globally identified. A direct exceptional edge has at most three nonzero columns. These bounds hold for the coordinates on any complement of a spanning tree in \(I\).

Take a nonsingular square minor of order at least \(h-t\) from the projected meridian matrix when \(h>t\). The sparse matrix lemma selects at least \((h-t)/3\) rows and columns in invertible blocks of size at most two. Use the port encoding to bound the number of graphs and face tables. Summing over possible sizes costs only \(\exp(O(N))\), and if \(h\le t\) the unrestricted spanning-tree encoding costs at most \(C_D^N N^h\). In either case the count at these parameters is at most
\[
                         C_D^N N^{(2h+t)/3}.
\]

## Combining the two ranges

The existing large-\(h\) argument supplies a code count \(C_D^N N^{(N-p)/3+b}\), where
\[
       p\ge\frac{(h-t-3b)^2}{31N+1}
             \qquad\text{whenever }h-t-3b\ge0 .
\]
Here \(p\) is a number of vertex-disjoint projected-nonzero simple cycles in the original dual graph. The graph \(I\) and rank \(h\) above are precisely those used for that estimate. [Cycle packing and the colour code](homology-palette-saving.md#finding-cycles-at-large-quotient-rank)

Write \(s=1/3-\theta\), \(\delta=s^2/44\), and choose a fixed \(D\) large enough that \(b/N\le\delta/100\). If \((2h+t)/3\le(1/3-\delta)N\), apply the port count directly. Otherwise \(t\le\theta N\) gives
\[
 h-t-3b\ \ge\ (1.5s-1.53\delta)N\ \ge\ 1.488sN
\]
using \(s\le 1/3\). Since \(31N+1\le32N\),
\[
 p/3-b\ \ge\left(\frac{1.488^2}{96}-\frac1{4400}\right)s^2N
                     >\frac{s^2}{44}N .
\]
The colour code gives the same desired exponent. Sum over the \(O(N^2)\) possible integer \(h,t\) to conclude. At \(\theta=0\), \(\delta=1/396\). The number of actual subgroups per oriented triangulation is at most \(12N\) and its positive determinant weight is at most \(9^{N+1}\). Both factors are absorbed into \(C^N\). Thus the new estimate applies also to the [unrestricted determinant sum](homology-projector-estimates.md#a-positive-determinant). This quantitative bound uses the port-incidence data in addition to the virtually free ambient subgroup enumeration.
