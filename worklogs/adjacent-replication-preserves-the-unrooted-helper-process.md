# Adjacent replication preserves the unrooted helper process

This concerns the retained plane helper tree in
[the unrooted partition construction](unrooted-partition-writes-without-archiving.md).
It does not restrict routes using other edges of the full working link.
There are two exact distinctions: adjacent copies of individual colour
occurrences preserve the entire helper process, whereas global periodic
copies force every nonempty batch through the latest fan root.

## Individual adjacent copies

Start with m cyclically ordered source leaves at one helper star. Each
colour occurs at least twice. For every original occurrence i, choose an
integer r_i>=1 and replace that leaf by r_i consecutive leaves of the
same colour. Process all leaves of one colour in a batch, using the
minimal unrooted subtree, and prune helper leaves recursively. Use any
batch order, including an order chosen after seeing the input.

After every batch, delete all but one unused leaf from each replicated
bundle. The resulting plane helper tree is exactly the unreplicated
state. Its helper vertices, sector copies, fresh fan and cyclic orders
correspond. No degree-two helper is suppressed in this comparison.

Indeed every unused bundle stays consecutive at one copy of its original
star vertex. A selected subtree cannot cut between two unused bundle
edges: it contains neither of them. Selecting a colour includes all the
edges of each of its bundles. The minimal subtree contains the same helper
vertices and helper edges as the unreplicated subtree. At a selected bundle,
the extra consecutive leaf edges create only empty intermediate sectors.
The two outside sectors are exactly the original ones. Thus the list of
nonempty sectors, and hence the fresh fan order and all helper-to-helper
edges, are identical. Unselected bundles remain consecutive at their
corresponding sector copy. This proves the induction.

Pruning agrees as well. If at least two original leaves remain, deleting
redundant bundle leaves cannot create a helper leaf: a helper adjacent to
an unused bundle also has its connection to the rest of the tree. Every
other helper has the same degree in the two states. When no colour remains,
both trees are empty. The assumption of at least two original occurrences
per colour excludes an intermediate one-original-leaf state; this is the
only small exceptional case requiring a separate terminal convention.

If s_j is the original subtree size and s'_j the replicated size, then

    s'_j = s_j + sum_(i in batch j) (r_i-1).

Consequently the total route cost increases by exactly

    Delta = sum_i (r_i-1).

For the literal C4*C_m initializer and bare-slit receipts, the final
tetrahedron count increases by exactly 6 Delta: four per extra initial
site and two for its selected leaf edge. The identity holds for every
batch order, so it also holds after minimizing over all batch orders.

Twins can change how the same cost is classified. A selected occurrence
at a star fragment may become two selected leaf directions, turning an
old passage into a branching use. But the helper skeleton and every later
route are unchanged. Adjacent monochromatic replication therefore cannot
create a lower entropy-to-cost ratio within this exact strategy.

## Global periodic copies

Now repeat the entire coloured cyclic source word R times, with R>=2, and
process whole colours. Rotation by one copy is an order-R automorphism of
the initial plane star. The minimal selected subtree is invariant under
that rotation. Sector splitting and fan creation are equivariant, so this
symmetry persists after every batch.

A nonidentity automorphism of a plane tree that preserves the cyclic
orders cannot fix a directed edge: the rotation at its endpoint then
forces all incident edges to be fixed, and propagation fixes the whole
tree. Consequently, at a fixed vertex, all incident directions have
orbits of length R. The latest fresh fan is fixed. Unless the process has
finished, it has a positive multiple of R incident directions and is not
pruned. Each invariant nonempty selected subtree contains that fixed fan
and uses a positive multiple of R directions there. For R>=3 it is a
branching use; for R=2 it may be a two-direction passage.

Thus global periodic replication does not give an example that escapes
the latest-root condition. Every subsequent batch already includes the
latest fan. It remains within the rooted/all-origin script setting, even
though it can saturate that particular fan when R>=3. The argument does
not say that all older fan fragments are saturated: their copies are
permuted by the symmetry and need not have an internal periodic symmetry.

## A gap test also covers independently permuted repeated blocks

After a minimal subtree write on a selected set S, every component of the
new helper tree minus its fresh fan has all its source leaves in one
cyclic gap between consecutive members of S. Each such component is one
old off-tree sector, possibly containing several old off-tree branches.
Its attachment lies in a single gap of the selected tree contour. That
contour inherits the original source-leaf order, so all its leaves lie
between the same two consecutive selected leaves.

Consequently, if the next set S' is not contained in one cyclic S-gap,
its minimal connecting subtree contains the new fan. This also ensures
the fan survived pruning. The condition is sufficient; a single S-gap
can contain more than one separate fan-child component.

For example, divide the source circle into at least three nonempty
contiguous blocks, and assume every colour occurs in every block. A gap
between consecutive occurrences of one colour meets at most two of the
blocks, since every intervening block would contain another occurrence.
The next colour meets all three or more blocks and cannot fit in that
gap. Therefore every batch order includes the latest fan at every step.
The entries in the blocks can be independently permuted; no global
periodic symmetry is required. This natural repeated-block source also
lies within the latest-root script class.

Two blocks are a real boundary of this argument. A cyclic gap can meet
both of them, so a two-bank permutation matching is not forced into the
latest-root class by this test.

## What these statements leave open

Adjacent copies may remove original-star passage counts but do not protect
later fan origins. For an explicit example, take a colour a whose occurrences
separate q nonempty gaps, and place colour b in exactly two of those gaps.
Duplicate every individual occurrence adjacently, and let all other colours
also have at least two occurrences. After processing a, the new fan has q
nonempty gap children. The b batch meets exactly two of them, so this fan
is a passage of degree q, however large q is. The adjacent twins within
each gap do not create extra fan-child directions.

The two theorems do not cover replication of mixed-colour subwords inside
a nonperiodic global source, or a retained auxiliary connection that changes
the helper skeleton. A locally attached plane subtree has a distinguished
parent port; an order-preserving automorphism fixing that port is trivial,
so the global rotation argument cannot simply be applied independently
inside each such subtree. Any positive use of local repeated groups must
supply the actual new registration at these attachment ports, or exploit
full-link edges omitted by the retained helper tree.
