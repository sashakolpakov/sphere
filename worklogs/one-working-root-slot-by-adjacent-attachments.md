# Consolidating every exposed piece into one working-root slot

Keep the empty working root after the fixed first rank-zero write
as in the [far-list construction](weighted-median-consolidation-of-the-newborn-far-list.md).
Require it to have exactly one child while any targets remain.
After an unmarked ordinary write and b-only header normalization, a
nonempty far root can have only one direct child: there were no
untouched working-root siblings, and there is at most the old
first-step continuation. Suppress that empty-payload unary list by
one ordinary peel. Now the exposed pieces are the first-step bank
copies and terminal bank copies. There are at most four, each with
its original target subtree intact. Any previously interior chain
still in a first-step piece remains part of that piece.

## The exterior interval at the working direction

Work in the cyclic link of the physical working direction VR.
The first-block native source pages form a reserved interval. If
the tips' common active radial also equals VR, reserve the unopened
tip interval as well. The sole old target child is attached by a
single page. At the ordinary write the only tree cut at VR is that
one page; the other cut is the current native source face at an end
of the source interval. The surviving VR has one old cyclic sector
between these cuts. Every unopened source page stays in that
sector. If the active tip interval also stays at this VR it too
lies in that sector: neither cut passes through its interior.
The other bank has its own copy of the complementary old sector.
In particular a cut-off tip interval on the other bank is not
silently identified with the sources.

The occupied root spokes on the surviving VR consist of the old
first-step flank, if retained, and the new attachment pages between
the two cut flanks. Suppressing a header child inserts its spoke in
the angle occupied by that header, without changing the old native
interval. Suppressing the possible unary far root inserts its child
in the former far-root attachment there. Thus in the cyclic order
of retained slots the new root pieces form one ordered list, with
all retained source and tip material at VR on its outside. The
order is the two-bank interval order: lower off-path pieces precede
the lower terminal, followed by the upper terminal and upper
off-path pieces. Empty chunks are omitted and the cyclic list can be
read in either orientation starting from its external sector.

This statement uses the actual one-child source state. With several
old root slots on arbitrary sides of a protected interval one must
first check the appropriate exterior sector. A change of orientation
in the description of a meridian does not change which daughter
contains the surviving source pages.

## Joining adjacent root slots

For consecutive pieces C,F, take the interval from RC to RF that
contains no other slot and no reserved page. Perform a 0→2 on
these two faces at VR. Keep the *exterior* copy of RC and the new
VCF shortcut; omit RF. This puts F underneath C, while every
other root slot and every future source page stays at the exterior
working radial. No old tetrahedron is removed. The cost is two
tetrahedra even if the empty-of-ports sector contains many
tetrahedron corners. At VC the new slot is placed adjacent to the
old incoming RC direction on the side of F. The other C children
and its native gap keep their physical spokes in order. Both true
blue tips may be b, as in the [blue-loop lookup lemma](blue-loop-lookups-and-retained-native-payloads.md).

Applying this operation bottom-up realizes an ordered binary
weighted-median tree on the exposed pieces. First gather each
consecutive lower and upper sublist at its median; their respective
representatives are next to the chosen overall median on the root
list and can be attached there. This needs at most t−1 pillows for
t pieces. The last surviving slot at the root is the required one
for the next write. Its full accounted degree after this operation
is one. The native matches and protected apertures are retained.
The total number of extra fixed cells is O(k), and the same
per-target old-label subsequence and ordinary-row interface argument
give N=O(k[1+log(2+Q/k)]).

There is a simpler star form. Choose a heaviest root piece C.
Attach the other slots directly under C, on each side starting at
its nearest remaining neighbour. Each later attachment is again at
the extremity of C's existing child order on that side, so all old
pieces remain ordered around its original native payload and
subtree. All t−1 new edges join a piece of at most half the new
complete C mass to C. In the comparison partition a key in a
losing piece increases its depth by exactly one and a key in C
keeps its depth. The conclusion concerns the moment of the join:
later restrictions can turn a formerly light edge into a heavy one.

The same port order and O(t) joining ledger work with s internal
two-bank chord anchors. The old path is still cut just once at
the sole root child; subdividing the fresh fan sectors adds
attachment pages within the new side of VR. The intervening
anchored chunks occur in rank order on each bank, with the upper
chunks taken in reverse path order. There are at most 2s+4 exposed
pieces and at most one child of the empty-payload far root. The
fixed-cell bound becomes O(k+S) for S total internal anchors. No
global estimate for the resulting ordinary depth sum follows from
the existence of the one-slot update.

The [material replay](single_root_slot_median.py) exercises the
unmarked binary-median form on nine writes. Before every attachment
it traces both actual cyclic intervals, checks the source and
remaining root ports and, on the common tip rail, all unopened tip
faces. It then retains the specified old RC flank and checks all
target paths. The replay has a two-sided median with an existing
native payload, 31 ordinary sectors, six consolidation pillows,
nine read-back matches, and a final 417-cell sphere.

## Lifting a dominant structural child within an exposed piece

Let A be one of the exposed root pieces, of mass m, with material
incoming RA page. In the native state its own unspent keys, if any,
are a single interval of pages at VA. If a structural child J has
mass h>m/2, it is unique. Promote J by the interior split on RA and
AJ and attach the two possible residual lists below J, just as in
the [far-list reroot](weighted-median-consolidation-of-the-newborn-far-list.md).
Here A itself may carry a native gap. All its native keys are strictly
on one side of J's target interval; in the local cyclic slot order
their consecutive pages likewise belong to one of the two arcs
between RA and AJ. Assign that entire gap to the corresponding A
daughter, together with its surviving structural children. Keep an
RA flank for that daughter even when this native payload is its
only slot. Omit the RA flank only for an entirely empty side.
The other A daughter cannot receive a second copy of the native
gap. The projected A sides are now adjacent to RJ across the two
fresh one-tetrahedron angles. Subordinate each occupied side to
J as before. The changes at VJ are adjacent to its old incoming
sector and preserve its old native payload and child spokes. When
the active tip rail is VA, the old RA and AJ pages are in its one
permitted gap. Cutting them keeps all unopened tips on one daughter;
their interval is untouched by both fresh-angle transfers.

This is still one exposed root piece, of the same mass m. The
operation costs at most three pillows and introduces no unpriced
movement of old child lists. On the h targets of J the local
depth change is exactly −1. A target outside J formerly entered A
and now enters J followed by its own A-side copy, so its change is
+1. The change in the sum of depths is

    (m−h)−h = m−2h < 0.

Carry out this optional lift once on each exposed piece admitting
it, before the global heaviest-piece star. For a losing lifted piece
the net change from these two operations is zero on J and +2 on
the remaining m−h < m/2 targets. For a winning lifted piece it is
−1 on J and +1 on the rest. In particular an entirely empty unary
prefix is removed at cost one before the global join. A piece
without a dominant structural child is left as it stands; a
dominant native payload is an allowed terminal and needs separate
accounting. With geometric or other s interior anchors this adds
O(1+s) fixed cells in the write. These comparisons use the
post-split exposed partition and do not include the separate
prefix savings of the ordinary split itself. A global bound on
the remaining shallow light-piece gains is open.

Root independently reviewed the cyclic-sector proof, the actual
outside-flank traversal in the verifier, and the O(k+S) piece ledger,
and replayed the nine-write material fixture with these totals. The
replay covers the unmarked binary-median policy. The version with
internal anchors is supported by the stated port-order induction;
it has not been independently replayed here.

## Why the unmarked join needs more than a light-edge argument

Root derived the following exact obstruction to a generic access
lemma, and the geometry agent independently checked it. This concerns
a different permitted initial lookup shape, not the initial single
native gap used in the main candidate construction.

Start with one purely structural root child containing all k targets.
Place each target in its own singleton native gap at a leaf; all
internal nodes have no native payload. The initial tree may be
balanced. Use no internal anchors, and consolidate the whole root
after each query by the binary-median or heaviest-piece join, without
the optional dominant-child lift.

Every queried terminal has mass one, so no terminal copy survives.
After header and far-wrapper removal the only possible pieces are
the two first-step bank copies. Both have empty native payload.
Joining them cannot turn a native payload leaf into an internal
node. These properties therefore persist for the entire sequence.
Before the join every surviving target has exactly its old depth:
copying and restricting the old path prunes only branches that do
not contain it. With n pending targets and q the next query's rank
among them, the two pieces have masses q and n-1-q. Both the binary
median rule and the heaviest-star rule attach the smaller under
the larger. Thus, for Phi equal to total pending depth,

    Phi_after - Phi_before = -D_q + min(q,n-1-q),

and consequently

    sum D_q = Phi_start + sum min(q,n-1-q).

For a uniform permutation, q is conditionally uniform on 0,...,n-1.
The conditional expected minimum is (n-2)/4 for even n, and
(n-1)^2/(4n) for odd n. Summing over n gives expected total traffic
Theta(k^2), even from the balanced initial shape. Formerly light
edges can lose their outside mass while their empty ancestor
copies persist.

This calculation does not settle the single-gap initialization.
It shows that a proof for the unmarked policy must use an additional
invariant of that initialization. It also gives a reason to analyze
the geometrically anchored variant: an internal anchor can shorten
routes to many branches even when the queried terminal is a
singleton leaf. No upper bound on sphere enumeration is involved.

## Young paths over a consecutive interval of writes

Consider the unmarked one-slot gather, after the working native gap has emptied. Omit dominant lifts. For a pending target y record only the structural path below the sole working-root edge, omitting the final native page to y. Date a blue edge by its creation, retaining this date on its ordinary copies. In addition to these dates, keep the material lookup page occurrences in the current tree.

A single write separates all remaining targets into at most four rank intervals. On each bank the terminal's residual subtree is the piece nearest the cut, and the remaining off-path material is the first-step piece on its outer side. Starting from one root child leaves no other root siblings. Empty pieces disappear. For a target in a first-step piece, the old path below the sole root edge is carried to its bank. For a target in a terminal piece, remove the same entire old prefix through the terminal's incoming page and carry the suffix from the terminal, possibly empty. If the old terminal was already the first step there is no internal prefix to remove. These statements refer to the ordered bank daughters and their actual page maps. A cut page has its two page occurrences distinguished on the two banks.

After the header peels and the peel of the far copy of the working root, every exposed piece has a newly created root shortcut, except that the near first-step piece can keep the near occurrence of the old sole root edge. An adjacent attachment drops the losing piece's incoming page and gives it a fresh edge to its new parent. In the binary median gather, apply the same fact bottom up. Any retained root spoke at an intermediate gather either stays the final sole root spoke or is subsequently dropped when its piece is subordinated. Thus, below the output sole root edge, each of the four pieces receives a common prefix of boundedly many new edges followed by its specified old suffix. No older edge is introduced from another piece. The surviving old root spoke is an important exception at the root itself. This argument uses exactly one input root slot and the fresh shortcuts produced by the peels.

In particular the structural blue-edge dates below the root edge are nonincreasing toward each target. Fix a snapshot just before any H consecutive writes. At their end, start below the current root edge and follow the route for y up to, but excluding, its first edge present at the snapshot. Equivalently take the word of current page occurrences whose blue-edge dates are after that snapshot. Across all still-pending ranks there is a partition into at most **1+3H consecutive rank cells** on each of which this young word is identical. Consecutiveness is in the current unspent order.

At the snapshot every young word is empty. Deleting the current target cannot increase the number of rank cells. Superposing the at most four nonempty new piece intervals introduces at most three additional rank boundaries. On any resulting intersection the fresh prefix is common. Removing the same old route prefix either deletes the entire previous young prefix or takes the same suffix of it before the first old edge. Nonincreasing dates exclude the reappearance of young edges after that old edge. When two targets have the same old young page and the same bank, they get the same daughter occurrence there. If that page was off the search path its old occurrence survives. This proves equality on the new cells for actual young paths in the material tree, without a future randomness assumption.

The trie formed by the young prefixes at the epoch endpoint consequently has O(1+H) stopping vertices and branching vertices after suppressing unmarked degree-two passages. Mark a vertex where any young prefix terminates even when others continue beyond it. Such an exit includes the first pre-snapshot child or the native payload. Between marked vertices a strict interior has no payload, older side exit or other live child. This explains why the [intact-interval lifetime replacement](online-rectangle-shortcut-hubs.md#all-descendants-of-one-intact-interval-under-the-one-slot-rule) is applicable on a later first complete traversal of such a passage, subject to its actual row and flank requirements.

There is a quantitative limitation. Using all nodes of a balanced g-ary decomposition of the write times gives O(k) potential corridor words per level and O(k log_g k) over all levels. A path can meet words from up to (g−1) earlier sibling time blocks at each level. The interval count alone bounds neither its reduced depth within those blocks nor the sum of the logarithmic costs of their historical rows. Stacks sold at two levels can overlap and require a sequential construction before their costs can be added. No total sphere size estimate follows from counting the distinct rank cells alone.

Root independently checked the young-prefix rank-cell induction. The
one input root slot is essential: its surviving old spoke either stays
the excluded sole root spoke or is dropped, whereas a general multiroot
gather could import an old spoke into another target's path. Each of
the at most four pieces has one common fresh prefix and one fixed
old-prefix deletion, so intersecting with the previous rank cells adds
at most three boundaries. The nonincreasing edge dates ensure that
deleting past the first pre-epoch edge cannot expose a younger edge
farther down. This proves the stated 1+3H bound, without bounding the
lengths of the words or the cost of a hierarchy of overlapping stacks.
