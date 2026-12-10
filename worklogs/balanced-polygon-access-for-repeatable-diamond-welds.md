# Balanced polygon access restores every diamond weld logarithmically

Every fresh-station full-period diamond-weld history has an actual sphere realization retaining its station-pair register, with

    O(B p0 [k + J log(k+2)])                                  (1)

tetrahedra. Here B=2^J is the number of seed balls, p0 is their initial period and k is the number of ordinary stations per block. The constant is absolute. The freshness and exterior-custody conditions are those of the [terminal construction](terminal-slit-monodromy.md) and the [repeatable sector invariant](defect-sensitive-repeatable-diamond-welds.md).

Unlike the original strip invariant, this construction charges O(log(k+2)) for EVERY hub visit, including equal station indices and pole exits. It retains a canonical working disk chart, not a simultaneous family of one-edge station fibres. The geometry is a genuine improvement over O(k) per general defect. Its counting rate remains bounded: logarithmic distance or logarithmic alphabet costs already pay the information scale of the station choices, as explained in the [distance-charge criterion](variation-priced-repeatable-diamond-welds.md#the-exact-entropy-threshold-for-separate-distance-charges).

## The new working sector and its initialization

The exposed positive disk of a standard hub sector is the cone from its apex X on the cyclic rim

    N, U_1^-,...,U_k^-, S, U_k^+,...,U_1^+.

It has 2k+2 rim vertices and 2k+2 fan triangles. The old inner strip T0 has this same rim, with the two pole fibres collapsed. It is a disk with 2k triangles. The old sector is X*T0.

Choose once and for all a triangulation T* of the polygon with this rim and NO interior vertices, whose triangle-dual tree has diameter O(log(k+2)). There is an elementary recursive construction. Root at one boundary edge, choose the third vertex of its incident triangle to divide the remaining triangle count as equally as possible, and recurse on the two remaining polygons. Its rooted dual tree has depth at most ceil(log_2(2k+1)); in particular any dual path uses at most

    L_k = 2 ceil(log_2(2k+1)) + 1                             (2)

triangles. All diagonal choices are fixed by the station-rim labels.

Install the new working sector X*T* relative to the old outside boundary. Cone the sphere T0 union T* from a private core vertex, then attach X*T* along its T* disk. The resulting ball has boundary T0 union (X*boundary(T0)), exactly the old sector boundary. Thus T0 keeps its old-core attachment and the exposed positive disk is unchanged. This costs O(k) once per seed sector. In the literal polygon charts it replaces 2k tetrahedra by 6k, so the increase is 4k.

Maintain the following invariant: each current positive occurrence has a working sector that is EXACTLY the cone X*T* with its prescribed rim correspondence. Distinct working-sector interiors are disjoint. All protected old records and the fixed exterior witness collar are outside their interiors. The actual bases can carry the permitted old-core boundary identifications; their individual parameter triangulations remain T*.

The radial fibre joining U_s^- to U_s^+ need not be a single edge of T*. In particular the old zero-cost matched-access assertion is not used.

## A short dual path gives an actual relative cone patch

For a requested trace a-X-b, choose one triangle of T* incident to each of its two distinct rim endpoints a,b. A fixed tie rule suffices. Take the path between these triangles in the dual tree, and let R be the union of its closed triangles. It has r<=L_k triangles.

R is a polygonal disk. More generally a connected collection of triangles in a triangulated polygon is a disk when its dual edges form a subtree: one can successively attach the triangles across the subtree edges, and a separated pair of angular sectors at a boundary vertex would force the intervening dual path to be present. No interior polygon vertex or missing internal triangle can produce a hole. Every component of the omitted triangles is the polygon on the far side of exactly one diagonal e of boundary(R). Its closure meets R in precisely e. This follows as well by deleting the path vertices from the dual TREE: each remaining component has exactly one edge back to the path, and the corresponding diagonal separates the original polygon.

Consequently Q_R=X*R is a ball with r tetrahedra. Each omitted cone piece meets it in the WHOLE triangle X*e. These are exact material attachment faces. All vertices of R already lie on the original station rim; no independent interior vertex orders have been introduced.

The exposed disk X*boundary(R) contains the proper trace a-X-b. Each interface triangle X*e lies entirely on one side of that trace, possibly sharing its boundary edge Xa or Xb. Its open triangle is never cut. Thus its entire omitted cone piece has a definite donor-side assignment after the weld.

## The relative patch weld and the exact restored disk

Use the two donor copies of Q_R. The [relative cone-patch repair](variation-priced-repeatable-diamond-welds.md#the-local-cross-weld-is-a-relative-ball) applies to an arbitrary polygonal disk R; it does not require the old rectangular strip. For completeness, cone the entire boundary of Q_R from an interior c. The two triangles cXa,cXb span a boundary-parallel slit whose outer trace is a-X-b and whose inner proper arc is a-c-b. Cross-sewing the two donors on this slit is the double branched ball along a trivial proper arc, hence a ball. It has the exact old bases R_A,R_B and two mixed apex disks D_1,D_2 on its boundary.

Each mixed disk is the cone on boundary(R), using one boundary arc from donor A and the other from donor B. The apices X_1,X_2 are the ones prescribed by the native cross-weld. Replace D_1,D_2 in that boundary sphere by copies R'_1,R'_2 of the SAME triangulation R, with these exact mixed rim maps. Cone the resulting sphere to a core ball and attach X_i*R'_i along each R'_i. This restores both exposed apex disks, with all their interface triangles unchanged. The old bases R_A,R_B remain attached to their old core; the fresh bases R'_i are the working interfaces. They must not be identified with the old bases.

This final patch has 6r tetrahedra: its core boundary has the four r-triangle disks R_A,R_B,R'_1,R'_2, and the two fresh sector cones add 2r. It replaces the two old r-tetrahedron cone patches. Thus its local size increase is 4r. The preliminary coned slit construction proves the topology and boundary map; it need not be retained as extra tetrahedra in the final patch.

Reglue every omitted cone piece on its whole interface triangle X_i*e, assigning it to the side determined above. It attaches to the CHANGED REGION only at that one triangle; its old base and exterior attachments are also retained. In each output sector, for every component of T* outside R, EXACTLY one of its two donor copies appears. The other copy appears in the other output sector. Both donors used the identical labelled triangulation T*, and the central working patch was restored with that identical R. Therefore the two full new working sectors are again precisely

    X_1*T*,     X_2*T*.

This is an exact chart restoration, not merely a claim that their bases are abstract disks. Their triangle adjacency, internal diagonals and all station-rim maps are the original canonical ones. The next visit can use the same bounded-diameter dual tree.

## Custody of the old geometry and the source inverse

The unchanged omitted pieces keep their complete internal face tables and cyclic orders. Their reassignment is forced by the two boundary arcs of R between a and b. A piece meets the changed region in a single diagonal-cone face, so no independent permutation of several attachment sites is being made.

The new outside positive disks inherit the native donor triangles on the corresponding sides of a-X-b. At a nonselected rim vertex, its whole surviving outer fan remains in its prescribed donor side. Only the selected trace and its endpoints receive the identifications of the original weld. At a or b, whole outside interface triangles may share the selected radial edge, but their bank is fixed by their open interior; the cross-weld gives the intended two output apex directions. This is exactly the original station correspondence, not a change of portal labels.

The old bases R_A,R_B and all external attachment maps stay fixed, including any previously permitted aliases of spent fibres in the old core. The rest of each old working base lies in an untouched omitted component. The rebuilt working sectors have no protected history in their interiors. Completed station receipts, the actual station vertices and the exterior collar used by the cyclic-distance decoder are retained outside those interiors, as in the terminal construction. The old and new working base interfaces may differ without moving those data.

Different simultaneous hub visits use disjoint working-sector interiors. Their shared rim vertices and caps keep their existing identifications. Each cone-patch substitution has the exact boundary of the corresponding boundary-parallel curtain weld; replacing it therefore preserves the global ball induction. The unchanged outer cap closes the final ball to S³. This verifies sphere topology and the same finite-palette source inverse at every depth.

Equal ordinary indices have two different rim endpoints U_j^-,U_j^+, so the same patch proof applies. A pole is the single rim vertex N or S; every legal pole trace still has two different endpoints. Hence (2) covers matches, unequal visits and pole exits uniformly. There is no bypass that assumes a former one-edge station fibre is still present.

## Total cost

At height s there are B/2^s merges. Each uses a parent period q_s=2^(s-1)p0 and visits q_s hub occurrences along its pole-to-pole path. The total number of donor-pair hub visits is therefore

    H = sum_(s=1)^J (B/2^s) q_s = B p0 J / 2.

Initialization and the fixed exterior/cap stock cost O(B p0 k). The added local tetrahedra are at most 4 L_k H. This proves (1). Whole patch interiors are discarded and replaced; no past intermediate cones or slit meshes are counted as if they had to remain.

For fixed p0 and J of order k, the rich full-period source thus has an actual sphere-host bound O(B k log k), in place of O(B k^2) from repairing each visit across the whole alphabet. Its input entropy is Omega(B k log k). The theorem provides the geometry at that scale; a further unbounded saving, or a source using shared repairs with a richer paid inverse, is still needed for a superexponential lower bound.

## Constant-cost visits from one persistent fan anchor

The cone-patch construction works for ANY fixed polygon triangulation, not only the balanced one. If T* is the fan from a fixed rim vertex a, every other rim vertex b is in a common triangle with a. Thus a requested trace a-X-b uses r=1, and its relative repair adds only four tetrahedra. The exact same fan is restored for the next visit.

This is a geometric statement conditional on the requested endpoint being that same actual rim site a and on the usual source/collar custody. It does not make a repeatedly used source station fresh. In the full-period source the anchor has already acquired bottom identifications after its first use. Reusing it can produce self-contacts along its incident old hub edges, beyond the hub-vertex contacts handled by the existing fresh-station proof. Distinct fresh height anchors, or a new physical cloning/edge-neighbourhood construction, are still required. Nothing here treats several different vertices as one fan anchor for free.

## A fixed chart with distinct fresh anchors remains entropy-priced

For precision let a polygon have m boundary sites and a fixed triangulation T. Let t(a) be the number of triangles incident to its boundary vertex a. Its triangle-dual tree has maximum degree three. From a triangle incident to a, at most O(2^r) triangles lie within dual radius r, and each contains only three boundary labels. Consequently there are at most

    C t(a) 2^r

possible targets accessible by a patch of radius at most r from some triangle at a.

Take J DISTINCT anchors in a decoder-known order, and let L be the sum of the individual access radii. For fixed radii their target count is at most C^J 2^L product_a t(a). Summing over nonnegative radius vectors of sum at most L costs at most binomial(L+J,J)<=2^(L+J). Since

    sum_(all boundary a) t(a)=3(m-2),

Jensen bounds the remaining initial-triangle choices by

    sum_(chosen a) log(1+t(a))
        <= J log(1+3(m-2)/J).

Thus, when T is already fixed and known, the logarithmic target count is

    O(J + L + J log(1+m/J)).                                 (3)

Allowing T itself to vary costs only O(m) bits, by the usual rooted plane binary-tree code for polygon triangulations. This gives exp(O(m+J+L)) target lists. The fixed-chart bound was independently checked by the receipts agent.

The statement allows high-degree fan poles but uses each prescribed anchor only once. It does not cover repeated use of one high-degree pole, an unrecorded permutation of the anchor order, changing the boundary order, or repeated changes of the triangulation. These are separate geometric obligations.

## Free re-fanning on an actual two-cone region

There is a genuine zero-net-size chart change when BOTH sides of the working disk are available. Let P be an actual polygonal disk with m_P boundary vertices, triangulated without interior vertices. Suppose the full local region is exactly the two cones

    (X*P) union_P (z*P),

with distinct cone directions X,z and the displayed physical common-face identifications. Assume it is a relative ball, or a parameter ball whose only additional identifications are fixed on its outer boundary. No protected data lie in its interior, including the diagonals of P. The outside boundary is

    (X*boundary P) union (z*boundary P).

It does not depend on the diagonals of P. Replacing P by ANY other triangulation of the same polygon therefore replaces this ball relative to its EXACT outside face maps. Both versions have 2(m_P-2) tetrahedra. In particular P can be re-fanned from any prescribed boundary vertex with zero net change in size. The two actual cone-side incidences are essential; sharing only the true vertex name z does not establish this ball.

The balanced-weld construction has a literal backing-apex description to which this applies locally. At initialization, every triangle of T* is backed by its one private core apex z. After a repair, each new working patch R'_i is backed by the new core apex c, while every untouched outside triangle retains its former backing tetrahedron and apex. Hence the current working disk carries a piecewise-constant label by ACTUAL backing-cone direction.

A connected component of triangles with one common backing direction is a polygonal disk: its dual is a connected subtree of the polygon dual tree. Whenever its two cones have the stated relative-ball property and no internal protected data, it can be retriangulated relative to its rim at zero net size. All seams where the backing direction changes are retained, and a target outside that polygon is not made adjacent to its fan anchor.

This gives a concrete prospective adaptive state. It does NOT yet give a sublogarithmic amortized bound. A repair inserts a new backing-apex patch and may split older monochromatic components. It does not automatically merge every region traversed by the route, and old core identifications must still satisfy the two-cone relative-ball hypothesis before a re-fan. Whether fresh anchors can be scheduled so that most targets cross only a sublogarithmic number of those actual seams remains unresolved.

### The donors may use different interior diagonal charts

There is no need to synchronize independent free re-fans before the next weld. Suppose the two working sectors are X_A*T_A and X_B*T_B, where the polygon triangulations have the same prescribed outer rim but may differ internally. Choose dual-path disks R_A,R_B containing the requested rim endpoints a,b. If ab is an edge in both disks T_A,T_B, take in each donor the one triangle at ab on the same side of that chord in the common rim order (the interior side if ab is a rim edge). This also minimizes the number of route triangles in that case. Each outside component still meets its route disk along exactly one diagonal. Write r_A,r_B for their triangle counts.

Cone each patch boundary and use the same two-triangle slit cXa,cXb. The slit disks have identical parameter charts even when the surrounding polygon sizes differ. Their cross-weld is a ball with old bases R_A,R_B and two mixed apex disks. One mixed rim uses the a-to-b boundary arc of R_A and the complementary arc of R_B; the other uses the opposite two arcs. Every polygon here has all its vertices on the common outer rim and inherits that cyclic order. Hence the two arcs in a mixed rim have no repeated vertex except a,b: their other vertices belong to the two complementary open arcs of the original rim. Each mixed rim also has at least three vertices. A two-edge rim could occur only if both contributing arcs were single ab edges. When ab occurs in both triangulations the same-side choice puts those single edges on the same donor arc side, so they go to different mixed rims. Thus both mixed rims are genuine polygon boundaries with the required outside attachment order.

Triangulate those two mixed polygons arbitrarily, using their actual boundary labels, and call the new working bases R'_1,R'_2. Their total triangle count is r_A+r_B, since the sum of their boundary lengths is (r_A+2)+(r_B+2). The core boundary has R_A,R_B,R'_1,R'_2, with 2(r_A+r_B) triangles altogether. Its cone plus the two new working cones therefore has 3(r_A+r_B) tetrahedra, replacing r_A+r_B; the net increase is

    2(r_A+r_B).

Reglue each omitted component at its whole diagonal-cone interface. Each component occupies an outer-rim interval entirely on one side of a,b, so the side assignment restores each original rim site exactly once in each full output disk. The resulting sectors are cones on possibly different NEW polygon triangulations. All old base and exterior maps remain fixed as before. This proves that an adaptive two-cone re-fan need not be followed by a costly common triangulation of the two donors. It does not bound their subsequent route lengths or seam counts.

## Independent review

The words agent independently checked the full logarithmic construction, including that each omitted component meets the changed region along exactly one diagonal-cone triangle, that the same labelled T* is restored, that the old base attachments are kept distinct from the new working bases, and that the final patch has 6r tetrahedra, hence net increase 4r. The review also confirmed the outside donor assignment and the coverage of matched and pole visits. The receipts agent separately checked the fixed-chart fresh-anchor estimate above. The variable-seam and anchor-reuse extensions are not claimed as proved constructions.
