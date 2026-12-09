# Bounded degrees on both sides of a meridian diagram

Let a complete Heegaard diagram have genus g, I crossings, and at most three crossings on each blue curve. There is a geometric stabilization to a diagram of the same closed manifold in which every red and every blue curve has at most three crossings. It has

    g′ = g + k,     I′ = I + 2k,
    k = sum_red max(0, degree(red) − 3) ≤ I.

The original diagram is recovered by marking the new blue curves with one extra role and undoing their degree-two forests. No unbounded curve names are needed. In particular this is a linear-size, exponentially recoverable normalization of the native diagram obtained from primal-edge meridians and triangular face attaching curves. This convention has short BLUE curves. The dual stacked-ball convention instead has short RED curves, and its special three-turn cuts cannot automatically be used after exchanging the two systems.

## Splitting one red disk

Regard a red meridian disk D with d≥4 crossing occurrences as a polygon with one boundary side per occurrence, in its actual cyclic order. Choose a proper arc α in D with endpoints in gaps between the occurrences. Its two sides must each contain at least two old occurrences. Transfer a small regular neighbourhood of α from the red handlebody to the blue handlebody. The arc is boundary parallel: either of its complementary subdisks in D supplies the parallelism to an arc in the Heegaard surface. Removing its neighbourhood therefore increases the genus of the red handlebody by one, while adding it is a one-handle on the blue handlebody. This is a Heegaard stabilization of the same manifold.

The two pieces of D, pushed off the transferred tube, replace D in the complete red disk system. The new blue co-core meets each of these disks once. Every old blue crossing stays on its assigned side of D, with its old sign and cyclic order on that blue curve. The remaining meridian disks are untouched. Conversely the new blue disk has degree two with distinct red neighbours; its disk band sum and cancellation recover D and exactly its old occurrence order. This is the geometric inverse of the transposed [degree-two forest operation](bigon-minimal-diagonal-sphere-compression.md#two-geometric-forest-batches).

Triangulate the abstract d-gon by a fan. Each of its d−3 diagonals is one such inverse operation, applied in a leaf-to-root dissection order. The d−2 triangular regions become red disks of degree three. Each diagonal becomes a new blue curve of degree two. The dual graph of this polygon dissection is a path; the new blue curves thus form a forest on the red disks. The procedure adds d−3 to the genus and 2(d−3) crossings. It also covers repeated true blue labels: polygon sides are individual crossing occurrences. Disks of degree at most three are left unchanged. Summing over the original red disks proves the formulas.

Marking only the added blue curves identifies all the forest edges in the final diagram. Contracting those trees recovers the old red disks and their cyclic lists. The signed matrix remains nonsingular whenever the original one was, since each step is a geometric stabilization. The construction and inverse retain actual curves, rather than just row operations on their matrix.

## What this buys for planar cuts

Cut along the normalized red system. Its known turn map is planar and subcubic: each spot has the degree of its red curve. It has O(g+I) ports. A planar vertex separator of size O(√m) in a subproblem with m spots therefore meets only O(√m) turn edges. Assign the separator vertices to one side and group the remaining components into balanced sides; with the usual constant-size base cases this yields a balanced hierarchy whose original turn-edge cuts have size O(√m). Disconnected components can be handled separately. Only the existence of a planar separator is used here, not a sphere-recognition or disk-simplification claim.

An arithmetic observation distinguishes two possible costs in such a hierarchy. If each cut of size m creates O(√m) genuinely new records, each follows O(1) descendant chains for O(log m) levels, and each visit is specified in O(log m) bits, their total cost is O(n), not O(n log n). Charge O(√m log²(2+m)) at its birth and group nodes by size; the resulting geometric series is bounded by a constant times n. These hypotheses require actual local records. They do not establish that unknown external red mates or arbitrary other occurrences of a blue circuit admit such a description.

In particular, at a recursion step there are three relevant regions: two children and their exterior. A blue curve of length three can visit all three, switching regions only through red mates and using no original turn edge across a separator. Such a curve is not automatically an inherited separator-port record. The normalization provides short curves and inexpensive planar cuts; it does not yet give a linear-bit recursion for all sphere diagrams.
