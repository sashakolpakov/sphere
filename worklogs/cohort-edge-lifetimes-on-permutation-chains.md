# Physical cohort edges on a chain of deletions

Use a chain of working nodes for each permutation block. Within a block retire the sources from left to right, one per visit. This is a choice of extraction order independent of the order used for subsequent bin pooling. Each surviving nonempty interval has a single nonempty child. Fixed separators between the blocks can first be removed in a common extraction visit. Write g for the number of ordinary labels per block and r for the number of blocks.

Use rooted connectors, the preconverted back caps and immediate deletion of trivial closed wall rows. Keep archive names private for the physical edge count below. Let W_v be the bin processing order restricted to the labels remaining at v. The sequence of words down a block chain starts with the common g-letter order and deletes precisely one letter at each step. Its order of deletions is the source permutation. Fixing the first block leaves (g!)^(r-1) different partitions of the indexed sources.

## A shared adjacency has one physical edge throughout its lifetime

Suppose a and b are consecutive in W_p, both belong to W_v, and v is a child of p. On the working edge pv both events are full. Between them the edge sees no event. The a batch produces a tail to each of the two fresh live tips. The b batch first coalesces the old shadow tips and then removes the old two-sector wall. That removal identifies the two actual cohort edges from the permanent tip of a to the permanent tip of b. The proof uses the local full-update table in the synchronized pooling note. Activity in other branches during the gap leaves this wall's cells in place.

For a given ordered pair, the equalities required at any one batch are indexed by a subforest of the original working tree. Before joining these tail classes the b shadow stars contain only their fresh first tip and their two guards in their links. They therefore preserve the separate old a-side directions. The two-sector removals join components along this subforest and retain distinct opposite edges until each join. A partial update fuses guard axes. Private archive names add no cross-node cohort identifications. This proves physical equality for any connected chain of overlapping adjacency occurrences. An upper bound on the resulting edge count only needs these equalities.

Once a pair becomes consecutive down a block chain, it remains consecutive until one endpoint is deleted. Each pair therefore has one lifetime interval. Starting with g-1 adjacent pairs, deletion of an interior letter creates at most one new pair. Deleting one of the two extreme letters creates none. Across a whole block there are at most 2g-3 nonempty lifetimes for g>=2. Each lifetime contributes at most one physical blue edge to the between-bin non-wall sectors. This gives O(rg) such physical edges, despite Theta(rg^2) sector occurrences on the long chains. Initial archive spokes and final live tails are separate end data.

There is a planar representation of the substitutions. Put the g labels on the boundary of a convex polygon in processing order and adjoin a fixed exterior vertex to close the boundary. When deleting a letter, connect its two remaining neighbours using the exterior vertex at an end. The ear triangles have disjoint interiors. Every new internal cohort adjacency is a side of one such triangle. For a single chain edge, the deleted letter is its only possible parent-only event. It creates at most one nontrivial closed wall of degree three and all other completed walls are trivial. At most one trailing partial event remains on that edge's live row. These bounds concern the physical cap stock of this chain schedule.

The outerplanar picture captures adjacency lifetimes. Distinct shelling orders of the same polygon can have different indexed source partitions. Recovering those partitions still requires a material source-to-bin association. Also, O(rg) opposite edges controls a surcharge in a forest contraction only after the selected forest, its coverage and the marked readout have been verified. The number of tetrahedra retaining that readout below entropy scale remains open here.

## Independent routing audit and endpoint refinements

The lifetime argument passes at the level of physical edges. For an
adjacency a,b shared by a parent and child, the completed a-to-b
wall has no intervening local event. Its old two-sector deletion
therefore makes the actual two deposited cohort edges equal. A
partial update joins guard axes rather than these cohort edges.
Initial cap deletions have a private archive endpoint, so do not
create an extra between-bin identification. These are the required
physical distinctions behind the local forest-of-joins argument.

For g=1 there are no between-bin adjacency edges. For g>=2 the
2g-3 per-block bound is correct: g-1 initial pairs and at most
g-2 interior-deletion births. Final live tails and initial archive
directions are not included in that count and remain O(rg+r)
end stock. If all block chains attach to one common full-cohort
root as described, the original g-1 adjacencies coalesce across
ALL blocks. Hence a sharper global upper bound is

    (g-1) + r(g-2),       g>=2,

before the separate end stock. Births with the same pair of true
bin names in different blocks need not coalesce; the upper bound
keeps their physical copies separate.

The polygon description requires one endpoint convention: use
ordinary ear triangles while at least three polygon vertices
remain, and count the last genuine triangle only once. The final
deletion from the exterior vertex and one remaining label creates
no triangle and no cohort adjacency. This removes the apparent
degenerate ear at the very end without affecting any count.

The source-proxy write is not being inferred from this counting
argument. A later local write may use these equalities only after
its working-cap and real-cohort-tail custody is checked, as for
the specific private proxy in the separate completion audit.
