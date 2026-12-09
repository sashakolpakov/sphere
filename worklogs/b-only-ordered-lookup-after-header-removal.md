# Ordered lookup using only b directions after every write

Make the usual fan and requested chords on the selected simple return
in the guarded native bank. On each chosen bank attach intervals to the
fresh owner as in the forward routing. Now remove the three fresh
non-b lookup stations, from deepest upward: G_far, M, G_near. For
each remove all its occupied structural children by successive adjacent
peels. No fresh station carries a native payload, and each unspent
native target and source stays on its appropriate old b radial.

There are two native endpoint attachments per bank, at most two new
attachments per requested interior chord, and the two bridge steps
through M. Each live attached subtree crosses at most three fresh
stations. The added transfer count is therefore O(1+s) for a write
with s interior chords, with no dependence on the degrees of the old
subtrees. Start with b alone; immediately after every removal all
lookup stations again have true name b. The
[loop shortcut](blue-loop-lookups-and-retained-native-payloads.md)
uses distinct physical Vb directions even when the two true child
names agree. It preserves the native station-ray readout, the
entire protected aperture and the sphere. All extra cells can be
counted as fixed. If the ordinary fan archive is subsequently
shortened, the following ordinary-row argument supplies its hypotheses.

## Logarithmic price of the actual ordinary rows

Use the ordinary colouring with V red and all path stations blue. Every
ordinary tree-interior side is now a previously issued physical bb
shortcut. At its birth there is just one tree face using that edge.
Along the route of each individual future target, later forward writes
retain only a subsequence of its old physical blue-edge word, and
header peels delete old steps and add fresh edges. No peel identifies
old blue edges. The shortcut therefore occurs at most once in a
subsequent ordinary row. Its two closing native sides are incident to
the fresh owner; allowing both to use one old label still gives the
uniform bound D≤2. Previous helpers do not open any unspent owner's
native station area.

Every ordinary row begins with a simple cycle of physical V-link
directions, distinct one-red faces, and separate sector occurrences on
each bank. Header peels open existing one-red faces and identify no
previously different one-red faces. Ordinary later cuts also only open
these faces. Treat every chord pillow and every header-transfer cell
as fixed. A chord interrupts a two-red circular row only at its
affected sector boundaries, contributing O(1) open ends. The surviving
ordinary central red edges remain distinct and valid, including their
two parameter end germs at V. Thus each open or closed active end rim
remains edge-simple at completion.

In the final V-link sphere draw the wedges' rim edges, their end
spokes, and the edges of fixed corner triangles. Its regions are the
wedge sectors with their internal spokes suppressed, and fixed corner
triangles. An unflagged degree-one rim end would repeat an edge in
the boundary of a single wedge, contrary to edge-simplicity. The
number of regions, fixed incidences, open ends and isolated circle
components is O(k+S). Euler's formula bounds the total branching
degree by the same order. On each intervening segment the two incident
wedges and their paired corner maps continue coherently. This is the
[ordinary-row interface proof](spent-owner-far-frame-merges.md) on the
actual final link with the new helpers included in its fixed sector
count. The closed-stack shared-turn theorem consequently gives a
sphere with the native station readout and

    O((k+S)[1+log(2+Q/(k+S))])

tetrahedra, where Q is the sum of ordinary fan lengths on the given
lookup policy. In particular S=O(k) and Q=k^(1+o(1)) on an
entropy-rich family of permutations would suffice. The count on the
unmarked uniform rule below shows why an estimate on Q is essential.

## Exact transition without interior marks

Let v0,...,vd be the old path, rooted at v0, and suppose d>0.
Copy it onto its two banks, distributing off-path children and
native target intervals by the comparison to the queried key q. On
each bank keep the old prefix v0,...,v(d−1) after pruning; detach
the terminal vd. The new root is near-v0. Its additional children
are the nonempty near-vd, far-vd and far-v0, in their spatial order.
For d=0 there is only one copy per bank; attach the nonempty far-v0
once below the near root. For one-sided far routing, retain the
entire near path and attach only the far terminal and far root.
There is no new incidence among the old off-path subtrees.

Every nonempty native payload is the first slot in its node's own
spatially ordered list. This holds initially, filtering preserves it,
the terminal's near residual has no structural children, and its far
residual precedes all of that node's old children. Additional
attachments to the surviving root lie after its own remaining payload.
This also proves that for the endpoint-detached two-bank rule
far-v0 has exactly the pending keys strictly above the entire old
terminal subtree (when d>0).

The root can gain at most three direct child slots per unmarked write.
An old off-path root slot leaves into the far root just once per slot
lifetime. The only other possible inherited structural slot of a new
far-root family is the selected forward continuation. Thus the sum of
direct structural slot counts of newborn nonworking root-far families
is O(k) on k writes. A terminal copy already belonged to an older
nonworking family and receives no outside slots. With s far-only
interior marks, at most s additional attachments to the working root
are issued. The same counting gives O(k+S) birth slots for S total
far-only marks. This is a count of birth slots, not subsequent
visits to their unary descendants.

[The reference model and physical replay](b_only_header_normalization.py)
test the unmarked rule on eight native writes: 26 ordinary fan sectors,
20 child peels and 358 final tetrahedra. The tree is identified by actual
radial and facet occurrences after every transfer. All protected
native station pairs and sphere components survive to completion.

Root independently read the exact recurrence and reran the full native
normalization after each of the eight writes, obtaining the same 26
fan sectors, 20 peels and 358-cell sphere. The leftmost-payload induction
and root-slot lifetime count were independently checked as statements
about the unjoined rule.

## The unmarked two-bank rule has quadratic mean traffic

Let the keys 0,...,k−1 arrive in a uniform random permutation.
Take 0<x<y−1 and y<k−1. Consider the relative order on five keys
in which 0 comes first, then y−1 and y+1 in either order, then x,
then y. Its probability is 1/60. The root has no native payload after
0 is consumed and never gains one. The later of the two adjacent
neighbors of y belongs to the same then-unspent native gap as y. Its
query detaches a singleton y terminal directly to the root. All proper
ancestors of this terminal are now empty of native payload.

Until y's own query, an ordinary query strictly smaller than y cannot
be at this singleton or below it, since all its structural descendants
are larger. It cannot be at a proper ancestor, which has no payload.
By interval order y then lies strictly above the complete queried
terminal subtree. The new far-v0 contains it and the old path survives
below that new root child. Thus its depth increases by one; the new
proper ancestor has empty payload. For a strictly larger query, the
singleton y neither belongs to its payload nor lies above its child
slots. The near path containing y survives, with no increase or loss
of its proper ancestral payloads. These observations maintain the
empty-proper-ancestor invariant and retain the charge for x.

For each fixed y all qualifying earlier smaller x add separate units
to its final depth. By linearity of expectation over the pairs, the
expected sum of ordinary depths is Ω(k²). It is O(k²), since each
individual write increases any persisting target depth by at most one.
For middle or upper values of y the individual expected depth is Ω(k);
as depths are at most k, a constant chance of depth Ω(k) also follows.
In particular the expected sum of logarithms of row lengths is
Ω(k log k). These conclusions concern this specific endpoint-detached
rule and the uniform input law. They give no lower bound on the
minimum triangulation size of the same records.

Root derived the singleton-gap obstruction and the crossings agent
independently checked the event with probability 1/60. Root then audited
the permanence of its empty-payload ancestors, the distinct charge for
each qualifying lower query, and the bound depth<=k. The resulting
expected logarithmic row sum is already of order k log k, so the
unmarked uniform policy does not supply the desired subentropy estimate
merely by applying logarithmic row shortening. Other input subfamilies
or additional paid anchors are not excluded by this calculation.

## Optional far-side sibling attachment

When both far copies are nonempty, their fresh G_far parent permits a
single extra move: open its two child pages around its radial. Keep the
G_far-to-terminal-far page on the incoming bank and the new
terminal-far-to-root-far Vbb shortcut. Remove the old direct
G_far-to-root-far attachment. The older root-far subtree now hangs
below the old terminal's far copy. The fresh headers can be suppressed
as before. This operation expands the supported interval of that
terminal's old copy, unlike the unjoined rule. The root-far portion
can still contain long chains of copied old ancestors with no
payload. Identifying its real payload order with a Cartesian order
does not price those chains.

## Deterministic traffic with a full set of anchors

For this comparison, use both-bank anchors at every visited station
and the unjoined header normalization. Number the old path v0,...,vd;
write m_i for its current pending-target mass. For i<d the two copies
of v_i receive total mass m_i−m_(i+1) in their off-path subtrees and
their own unqueried payload. The old forward child is detached on
both banks. At vd the corresponding total is m_d−1. The nonroot
copies are separately attached to the working root when occupied.
The root's surviving near copy is the exception because it also
receives all these attachments.

For any fixed 0<α<1 give every nonroot current direction of mass m
potential m^α. Previously off-path directions retain their entire
subtrees, so their potential is unchanged. The possible new far root
contributes at most k^α. For an internal nonroot path station the sum
of the two new potentials is at most

    2^(1−α) (m_i−m_(i+1))^α.

Use c=1−2^(−2/α). If m_(i+1)≥c m_i, the right-hand side is at most
m_i^α/2. The drop therefore pays a fixed fraction of one visit even
when m_i=1. For the remaining stations their successive old masses
decrease by at least a factor c along the path (list just the
exceptions). Hence the sum of their old masses to the power α is at
most k^α/(1−c^α), bounding both their count and their total positive
potential change up to a constant. The terminal and root cost
O(k^α) per write. Starting with no nonroot potential and summing
proves for all permutations

    Q = O_α(k^(1+α)).

Thus Q=k^(1+o(1)) for fully marked unjoined routing. This statement
allows the mark count S to be as large as Q. It does not establish a
subentropy mesh for that policy. Sparse anchors retaining this
traffic estimate with sufficiently few purchased cells remain open.

## Input count under complete detachment

For the full both-bank policy the number of orders with at most
s purchased anchors is at most exp(O(k+s)). The same argument applies
to any implementation producing the identical occupied lists with
O(k+s) total new root-slot incidences. This qualification allows
omitting marks on wholly pruned intervals. It requires the actual
root-slot incidence bound for the modified implementation.

Start a lineage at each birth of a nonempty far copy of the old
working root. Other nonworking lists are daughters of such lineages,
including terminal copies detached to the root. At its birth regard
each entire structural child of the lineage as one item and each key
of its native gap as one item, all in their rank order. A structural
item is visited only when the write passes through it. The full
detachment then removes its forward edge from both daughters of
the lineage. An unvisited structural item stays intact on one side.
A native item disappears at its own query. Thus an occupied copy
carries the items of a contiguous sublist, and its first visit leaves
the two sublists on either side of the chosen item. All items
eventually receive their visits. The ordered binary tree on this
birth list records every choice at the lineage, regardless of how its
two daughters' visits are interleaved.

Across all births there are O(k+s) structural items. At full
detachment a far root takes only old working-root children lying
entirely on the larger side. Each one is demoted once during that
working-root slot's lifetime. The root gains O(1) slots per native
write and O(1) per internal anchor. A native key leaves the working
root at most once and subsequently stays in the lineage of its
nonworking native payload. Hence the sum of native birth items is
at most k. The sum of all Cartesian shape code lengths is O(k+s).

First encode the Cartesian shape of the whole query permutation
on the original keys. It determines the next native key whenever
the current working root's native gap is chosen. At each write give
one bit for the native-gap or structural-child case. In the latter
case give the selected root child's index from the greater end in
unary. Every skipped greater child goes to the far root on this
write; their total is bounded by the same root-slot turnover. Once
the selected nonworking slot is entered, decode its Cartesian
choice, and at each subordinate list repeat until the actual target
key is known. After the update append the shape for the newborn
far root, whose birth list is now known. This reconstructs the
permutation with O(k+s) bits. It follows that an entropy-rich
family of size exp(Ω(k log k)) cannot have s=o(k log k) throughout
under complete detachment with this root-slot budget. The proof is
the b-only counterpart of the [full suffix sweep
decoder](sentinel-spine-sweep.md). Sparse rules retaining a visited
structural item in a daughter do not satisfy this decoder's
single-consumption premise.
