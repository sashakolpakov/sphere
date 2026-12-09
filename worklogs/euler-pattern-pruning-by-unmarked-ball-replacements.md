# Pruning Euler hosts by unmarked ball replacements

The Euler-pattern inverse permits a relative replacement that forgets the knotting of the unused carrier. Its input is geometric: the patches must be actual embedded balls with specified boundary face occurrences. It is not a free contraction of arbitrary connected dual branch sets.

## A relative pairing ball

Let S be a triangulated two-sphere with b triangular faces. Select 2r distinct faces, and pair them arbitrarily. There is a triangulated ball with boundary exactly S, of size

    O(b + r log(r+1)),

whose dual contains mutually internally vertex-disjoint paths joining the selected boundary facets in the prescribed pairs. The paths meet no other boundary facets. No relative isotopy class or knot type of an earlier collection of paths is prescribed.

Here and below the constants are absolute. For r=0, cone S. For r>0, first give S an inward product collar, retaining its outer triangles intact. Its triangulation and one private inward triangular port for each selected face cost O(b). A spanning tree in the dual of S has bounded degree. Give each selected inner port a private short leaf spur in its own face chart. A regular neighbourhood of this tree-with-spurs is a disk; its contour visits the private tips in some rooted order, with O(b) chart size. The contour may be geometrically long, but it has only O(b) cells. It need not be moved through a fixed chart to a separately prescribed numerical order.

Extend the short port fingers to this contour in their private charts. Build a registered proper-arc matching on a standard disk rim in the inherited order. Start with one constant-size one-arc bank per pair and merge the banks in a balanced binary tree, using at each node the restriction of the desired endpoint order to its descendant pairs. The [registered bank merge](entropy-priced-recursive-merging-of-registered-tangle-banks.md) costs linearly in that node's endpoints and retains their actual pairing. Each endpoint occurs at O(log(r+1)) nodes, giving O(r log(r+1)) cells. In particular the required rim order is part of the construction and its cost.

Identify that rim with the contour just constructed, preserving its order. The disk-chart transition and the remainder of the boundary collar cost O(b+r): after matching the rim subdivisions, the transition is a disk product whose boundary chart is the sum of the two charts. There is no arbitrary interior-port permutation in this collar. The prescribed matching is carried by the paid permutation port. Cap the remaining boundary using a ball collar and a cone. This produces a ball with proper disjoint arcs ending at the specified outer facet ports.

The arcs can be made into disjoint dual paths at the same order of cost. The permutation/cup construction has bounded local passage types. At its interface with the boundary collar, use disjoint triangular tubes and private terminal triangles. A fixed relative triangulation turns each passage into a dual path. Keep each outer S triangle whole, with its single adjacent tetrahedron as the corresponding boundary passage. All local changes take place inside the ball, so an outside tetrahedron attached to an S face remains unchanged. Equivalently apply the finite dual-routing templates from the [Euler-pattern construction](every-matching-is-a-pattern-of-a-sphere-euler-tour.md) relative to these boundary facets. The paths have no common internal tetrahedron.

## Simultaneous pruning theorem

Let T be a triangulated S³. Let W be a connected closed dual trail, with a specified transition at every repeated visit, and select n marked tetrahedra on W. Assume W uses all four half-edges at every marked tetrahedron. Let B_1,...,B_s be chamber subcomplexes whose closures are embedded PL balls, whose interiors are pairwise disjoint, and none of which contains a marked tetrahedron. Their boundaries use actual triangular face occurrences of T.

Write b_i for the number of boundary triangles of B_i and 2r_i for the number crossed by W. Let k be the number of old tetrahedra outside the patch interiors. Then there is an S³ with the SAME marked Euler restriction pattern and at most

    k + C sum_i [b_i + r_i log(r_i+1)]                 (1)

tetrahedra. Patches may share boundary faces or lower-dimensional boundary cells: their relative replacements leave those actual charts fixed.

To prove this, the trail's successive passages through B_i pair its used boundary facets. Since every dual edge of a trail is used at most once, these are distinct facet occurrences. Replace B_i by the relative pairing ball above. Its new paths have precisely the same exterior endpoint pairing. Composing the unchanged outside passages with these pairings therefore gives the same one closed trail, with the same visits to the marked tetrahedra in the same order. Old knots and the ordering of unused interior cells are irrelevant to that assertion. Each replacement is a ball-to-ball replacement relative to the whole boundary, so the ambient manifold remains S³.

Finally extend the new closed trail to an Euler circuit of the whole dual graph. Its unused graph has even degrees. Every nonempty unused component meets the trail at an unmarked vertex, by connectedness and because the marked vertices are saturated. Splice in its Euler circuit there. The marked restriction is unchanged. This proves (1) with an actual sphere certificate and an exact pattern readout.

One can always apply the theorem to an already completed Euler tour; then 2r_i=b_i. The potentially sharper application keeps only the guest's prescribed closed subtrail, so r_i may be much smaller than b_i.

## A distributed-host target that would suffice

Suppose a family F_n of n-chord words is first routed in any sphere hosts, of any preliminary size. For each word, supply actual unmarked ball patches as above with

    k + sum_i [b_i + r_i log(r_i+1)] <= f(n).

After pruning, the [exact matching inverse](euler-support-recursions-and-the-smoothing-threshold.md) gives

    |F_n| <= sum_(M=n)^(C f(n)) binom(M,n) a_M,
    a_M = (2M-1)!! q_M.

In particular, for a factorial-entropy source, a boundary/port budget o(n log n) would prove the requested superexponential sphere count. This criterion allows the initial universal circuit to be large: it is the retained tetrahedra and the actual patch-boundary costs that must be small. The host and its patch decomposition may depend on the source. It does not require retaining the source tangle's old knotting or a complete interior bridge-disk system.

An intermediate-scale network would meet this target if most of its long routing volume lay in genuine ball patches with few boundary ports, and the routing choices changed those pairings at the paid local cost. A graph partition alone does not supply the ball certificate. Nor can arbitrary partner choices be placed at a high-valence junction without paying its registered pairing ball.

## Scope relative to the existing expanding host

Direct pruning of the fixed uniformly expanding host cannot make (1) sublinear in its old volume. For a patch containing v_i tetrahedra with v_i at most half the host size, its boundary has b_i at least h v_i, where h is the dual edge-expansion constant. Thus the sum of boundary terms already controls the total removed volume. At most one patch can exceed half the volume; its existence as an unmarked embedded ball with small complement and cheap trace pairing would be new geometric information, not a consequence of expansion or of the minor model.

For that exceptional large patch, the guest centres all lie in its small complement, so its actual boundary pairing carries the remaining source information. The r_i log(r_i+1) term is still charged. The argument does not exclude a source-dependent construction that makes this interface cheap; it identifies the interface rather than assuming it away.

The existing [shared prefix dictionaries](shared-prefix-dictionaries-for-nonidentical-permutation-rows.md), [adaptive sparse catalogues](adaptive-routing-of-sparse-catalogue-supports.md), and [recursive bank merges](entropy-priced-recursive-merging-of-registered-tangle-banks.md) already retain their endpoint registrations at costs matching their available entropy. The new pruning statement supplies a different legal simplification for Euler-pattern sources: replace whole unmarked balls and keep only the exterior passage pairing. No subentropy ball decomposition for a factorial source has yet been proved.

## One simultaneous physical interface can carry linearly many exceptional seams

There is no topological obstruction to supplying linearly many real exceptional edges in a single interface. The following construction distinguishes those edges from a material encoding of their long images.

Let D be any connected quartic graph with n vertices, so its cycle rank is n+1. Choose a simplicial two-sphere S with an even number b of triangles, where n+2 <= b <= n+5. Such spheres exist by starting with the tetrahedral boundary and successively subdividing a face, adding two triangles each time. The suspension of S is an actual S³ with 2b tetrahedra. It is the union of the two cones on S, both balls. Its dual H consists of two copies of the connected cubic dual of S, joined by b distinct matching edges, one per triangular interface face.

Fix a basepoint in D and a fundamental cycle basis gamma_1,...,gamma_(n+1). Map every vertex of H to that basepoint and every edge internal to either cone to the constant walk. Map n+1 interface edges to the respective gamma_j, and at least one spare interface edge to the constant walk. Orient the interface edges consistently between the two sides. For each nonconstant seam, an internal path on each side joins its ends to the spare seam. The resulting closed cycle of H maps to gamma_j. Thus the graph map H -> D is surjective on H₁, all non-interface edges have zero image length, and only n+1 independently counted physical seams have nonconstant images. With a spanning-tree basis in D, each image can have length O(n).

This is a linear-size sphere scaffold with a single simultaneous interface for all the exceptional seams. It does not yet carry D as an Euler deletion pattern. The words gamma_j are external labels on the graph map, not disjoint paths in the sphere's dual and not intrinsically recoverable data in its triangulation. Choosing them differently leaves the same sphere. Making those word images into registered material passages remains the cost that a positive distributed construction must reduce.

For comparison, the native meridian inequality for an H₁-surjective map rho from a homology-sphere dual H is

    beta(D) - dim span{simple cycles of length < r}
        <= 3 sum_(e in E(H)) min(1, length(rho(e))/r).

Each physical dual edge occurs three times in the full native meridian list. Images of that list span H₁(D); images shorter than r lie in the displayed short-cycle span. Applying min(1,sum x_j) <= sum min(1,x_j) to the remaining meridian lengths proves the bound. If the short-cycle span has dimension o(n), r is of order log n, and the total image length off an exceptional edge set is o(n log n), at least n/3-o(n) exceptional physical edges are necessary. The suspension construction supplies n+1 such edges in O(n) cells and shows that this necessary seam count alone does not obstruct one cheap simultaneous interface. It gives no unpriced long-word readout.

## Independent geometry audit

Words independently checked the relative pairing ball and the simultaneous pruning. The outer b triangles remain whole in their collar prisms; all tree-contour refinements occur on the inward copy. The disk-product transition uses the sum of its prescribed top, bottom and side boundary charts, without an unpriced overlay. The trail is edge-simple, so each used gate is a distinct facet occurrence and only its pairing must be retained. Internally vertex-disjoint dual routing preserves the one global trail, and residual Euler splicing cannot touch the saturated marked tetrahedra. The proof requires neither old tangle isotopy nor labels standing in for a geometric readout.
