# Native row registration as simultaneous planar band groups

Take a connected bipartite four-colour graph on 2s flags, with each colour a perfect matching, whose three-colour residues are spheres. The following code works with multiple components of a residue. It uses two input charts and the two remaining *actual* planar residues as simultaneous outputs.

Supply the two coloured planar charts on colours 012 and 013 independently as rooted planar maps with finite flags. Each chart has O(s) cells; a list of disconnected maps of total size O(s) still costs exp(O(s)) possibilities by the rooted plane tree and noncrossing cotree code, plus compositions of component sizes. Dart names inside each supplied chart are now known. Their cross-chart alignment is precisely a pairing of their 01 cycles with a colour- and shore-compatible isomorphism of the corresponding alternating polygon. If its length is 2ℓ the cyclic offset and direction have at most 4ℓ options. Such row pairings determine the entire four-colour graph up to the forgotten chart roots.

In one band channel start with a disk for every 02 cycle in the first chart and every 03 cycle in the second. Their boundary ports are their colour-0 matching edges in cyclic order. The order and orientation use the native bipartite orientation of each alternating polygon; opposite initial orientations for the two shores of the map give the orientable ribbon map. A choice of chart-component orientation and opposite disk conventions would also cost O(s) bits. At each corresponding pair of colour-0 edge occurrences insert a band. The output is the bipartite map with the 02 and 03 cycles as its vertex disks and one edge at every 0-matching edge in the common 023 graph. Its faces follow the 23 cycles. This is cellular on the actual 023 residue spheres: in their rank-coloured triangular model, connect the 02 and 03 vertex neighbourhoods through their common edge, with the opposite old vertex at the center of each complementary face. This interpretation applies even if faces or edges repeat in a boundary walk.

The other channel starts with disks for all 12 cycles in the first chart and all 13 cycles in the second; their ports are their colour-1 matching edges. The same construction using identified colour-1 occurrences is cellular on the 123 residue spheres. The channels use separate surfaces and no bands go between them. For a given 01 polygon of either input, take its ℓ colour-0 ports from the first channel and its ℓ colour-1 ports from the second as ONE half-record. Thus every port belongs to a known half-record. Each polygon pairing with offset specifies all its 2ℓ bands across the two channels. In particular no arbitrary grouping of ports is supplied from the desired unknown registration.

Let j be the number of nonlocal row pairings in some history of this registered graph. Here an entire polygon pair is local if even one of its 2ℓ bands has both ends in an already connected surface component in the appropriate channel. Then the number of such native graphs is bounded by

    exp(O(s)) j! .

Indeed the [bounded-group seam code](planar-band-groups-as-a-clock-inverse.md) extends to these variable lengths. The total number of ports on all input polygons is 4s. Choosing the witness port at each nonexceptional half costs at most Σ log(2ℓ)=O(s), as does specifying a compatible dihedral phase on every revealed polygon pair. Each true band is queued or exposed only once. The same Motzkin code and contour/merger potentials operate at total cost O(s). The exceptional half-record mask and the sizes of the planar input charts cost O(s); the unordered pairing of at most 2j exceptions costs exp(O(s)) j!. The seed bands may all be installed first in this planar model.

This criterion directly prices alignments surviving all four residue-planarity tests. A low-defect history does not require the full 2ℓ-port row to live in one initial component. Without the extra condition on the number or entropy of exceptional row pairs, the two supplying plane charts can still have many possible alignments. In particular the above argument alone does not bound j by O(s/log s) on spheres or assert that planarity implies the native normal-generation test.

## Independent root audit

Root checked that the two input maps determine the half-record partition without cross-chart labels: each 01 cycle owns exactly its colour-0 and colour-1 matching-edge occurrences. Its colour/shore-compatible polygon map determines all bands in both channels. In permutation coordinates the opposite disk rotations in the first channel give the 23 face cycles gamma^(-1)sigma; the second channel gives the same cycles from (tau^(-1)gamma)^(-1)(tau^(-1)sigma). Thus these are the actual remaining residue maps, including repeated face walks.

Root also checked the variable-length budget. There are only dihedral phases for a row, not arbitrary permutations of its ports. The witness and phase logarithms sum to O(s), and all queued bands together number 2s. The fixed-group proof therefore extends with a uniform exponential factor. Residue planarity establishes the manifold condition; it does not supply the additional trivial-group condition for S³.

## A homological sparsity constraint on every subfamily of rows

Now assume a contracted rational-homology-sphere chart. Write k for the common number of 01 and 23 returns. Each channel is connected and has k faces, the 23 returns. Let K_i denote its primal plane map and K_i* its plane dual, for i=0,1. Let E_i(U) be all channel-i edges contributed by a subset U of the 01 rows. For every nonempty U one has

    |E_i(U)|−r_Ki(E_i(U)) ≤ |U|−1 ,

with equality on the full set. In particular the bands of a single entire row form a forest in each channel, regardless of their number.

To prove it, use the signed intersection matrix D with 23 rows and 01 columns, whose entries count the white minus black flags at the corresponding pair of returns. Its rational rank is k−1 and its kernel is spanned by the all-ones vector. Any proper subset of its columns is therefore independent. The chart and rank conventions are derived in [the native Heegaard dictionary](fixed-sheets-in-planar-chart-registration.md). At a channel-i edge, the two incident 23 faces are precisely those of the black and white flags at the ends of the corresponding colour-i matching edge. Orient the dual edge from the black flag's 23 face to the white flag's 23 face. The incidence vector is zero for a loop. Summing the dual incidence vectors over one 01 row α gives exactly the column D_α: the colour-i matching partitions every flag of α into one such pair. Thus, for any proper row subset R,

    r_(Ki*)(E_i(R)) ≥ |R| .

For nonempty U apply this to its proper complement. The dual spanning-tree rank identity gives

    |E_i(U)|−r_Ki(E_i(U)) = (k−1)−r_(Ki*)(E_i(complement U)).

This proves the inequality, including the k=1 case where the connected channel map has one face and is already a tree.

In fact, fix ANY omitted 01 row and ANY omitted 23 face. Expanding the nonzero Heegaard cofactor by multilinearity exhibits a nonzero dual incidence determinant selecting one edge of each nonomitted 01 row. Those selected k−1 edges constitute a dual spanning tree. Its complement is a primal spanning tree omitting precisely one band from each nonomitted row and no bands from the omitted row. The statement applies separately to both channels. It is a constraint on the true registration. The locations of the spanning trees have not been sent to the decoder for free; the existence of a completed cycle involving several bands of one newly added row does not by itself give an already-local witness for that row.

## Exact bridge test against the remaining opposite words

At a stage with row subset R still unknown, an edge of a prospective row is local in channel i precisely when it is a bridge in the dual graph K_i* restricted to E_i(R), including all isolated opposite-row vertices. Indeed contract all exposed primal edges: a remaining edge is a loop precisely when its endpoints were already in one connected component. In matroid duality the corresponding minor is obtained by deleting the duals of the exposed edges. Loops become coloops, which here are exactly graphic bridges; no assumption about an embedding of the contraction as a single disk is needed for the test. Thus a row is local exactly when some edge contributed by it is a bridge of one of these two remaining dual graphs. A cycle made out of several bands of the same group does not suffice.

Both dual graphs have the SAME named 23 vertices in the actual completion. Along each original 01 polygon their two colour contributions are the alternating pairs of the cyclic list of the incident 23 names. This is extra structure relative to arbitrary vertex-disjoint band systems. The criterion tests a supplied history or proves existence of one; the decoder does not get the unknown 23 assignments for free.

Root independently checked the subset sparsity proof: the columns from a proper row subset are independent, both channel sums give the same signed column, and plane duality converts the complementary dual rank into the displayed primal cycle bound. Multilinearity of a nonzero cofactor gives the dual tree with one representative edge from each nonomitted row. Root also checked the exact locality criterion using contraction/deletion duality: an already-local band is precisely a primal loop after contraction of known edges, hence a bridge of the remaining dual graph. Neither check replaces a cycle completed inside a new row by a witness available before that row.
