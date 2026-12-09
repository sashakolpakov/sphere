# A weighted-median tree on a newborn far list

Use [b-only header normalization](b-only-ordered-lookup-after-header-removal.md)
on both banks with no internal chords. Fix rank zero as the first
write and leave its singleton root-child list alone. All (k−1)!
orders of the other keys are allowed. The working root now has no
native payload and never acquires one. A later nonempty far copy F of
the old working root has only structural children. The operation below
replaces F by one root slot whose children still serve exactly the
same ordered targets. The whole schedule adds O(k) fixed cells.

## Rerooting one list at any specified child

Let R be the parent of a payload-free list F. Its actual child
directions, in the order from one flank of its incoming RF page to
the other, are C_1,...,C_d. These symbols refer to blue endpoints
of separate physical V-radials. Every symbol may have the same true
name b. Write an edge of this link without its common V when naming
lookup pages. Choose C=C_i. Keep the whole old subtree at C including
its payload, if present.

Cut the old RF and FC pages by a radial 0→2 at VF. The two parameter
tetrahedra have corners V,R,F,C. They share the VRC and RFC faces,
creating the RC lookup page and a fresh degree-two blue edge. The
two old RF flank copies lead to the lower and upper F lists. Select
each RF copy whose side contains other children. When only one side
is occupied this is the [extreme-child peel](radial_branch_transfer.py),
and when both are occupied it is the [two-bank interior
split](verify_interior_radial_owner_split.py). For d=1 retain only RC.
The exterior of the split is the old pillow boundary with its actual
corner maps; different V-radials may end at a repeated true blue
vertex by the [blue-loop lemma](blue-loop-lookups-and-retained-native-payloads.md).

For each occupied side transfer its F daughter underneath C. At the
current VR use a second radial 0→2 on the RC page and that RF flank.
The angle between them consists of one of the new V,R,F,C
tetrahedra. It contains no old lookup page or native source port.
The new common page VCF joins C to this F daughter. Retain RC on
the exterior R bank and VCF, and drop the old RF attachment for that
side. All previous children or native payload pages of R use the
exterior bank. The empty small copy of VR is outside the working
tree. If both sides are occupied, the other RF flank still bounds
the original second pillow sector at the exterior VR, next to its
retained RC page. Use that sector for the other transfer. In
particular the two operations do not require searching across an
old sector of the parent. This also applies when R is the actual
working root with unused source pages.

At VC the original split expanded its old incoming CF page into
two flanks with the new CR page between. The two subsequent
transfers insert their CF-side pages next to CR on their respective
flanks. The old slot order of C therefore forms one consecutive
block between the newly attached lower and upper F lists. This
block includes every original native gap page at VC, wherever the
gap occurs among C's original children. The true vertex C and the
physical VC direction are uncut by the three moves. At the small
R bank of each last transfer the only old sector is the freshly
added one; around VC the inserted CF direction is on the same
side of CR as that sector. Thus rank order holds even when both
new side lists surround an old payload. At a recursive application
the parent R may likewise carry a payload of its own.

The resulting tree has the single external slot R→C. Previously
included children other than C occur in order under the two
residual lists. Each off-list target keeps its old route, with only
the surviving parent radial chosen if VR split. Each on-list
target keeps its old route inside its original C_j subtree. The
replaced prefix consists of the inherited route to R and new
lookup faces, plus the inherited F-side-to-C_j face when j≠i.
Hence a target retains a subsequence of its old physical blue-edge
word and gains fresh shortcut labels. No move identifies old blue
edges or old one-red faces. All operations use distinct parameter
edges at their V corner; true b–b loops follow the same local face
tables. In particular no new old radial is presumed to coincide
with a previously different one. The native matching edges and
unopened tip apertures survive.

## Consolidation and its cost

Give a child C_j its current positive number m_j of pending keys;
M is their sum. Select an index whose strictly earlier and strictly
later total weights are each at most M/2. Reroot at that index.
Recurse on each of the nonempty residual F-side lists, keeping
the old C_j subtrees opaque throughout. Each call selects one
original child once, with at most three pillows per call, including
the one-child case. The final ordered binary tree is on the *old
child roots*. It preserves the old children of each such root as
one block and may put one new child on each side. All temporary
F-side directions are omitted from the final lookup. The target
sets, branch order, source and scope of the old F slot remain the
same. Even for d=1 the redundant F is suppressed.

Count ancestors contributed to an original child C_j by *other*
original children inside the new group. Each recursive descent
halves the total available mass, and C_j still has mass m_j when
chosen. Its number of such ancestors is therefore at most
floor(log_2(M/m_j)). This is a bound at this consolidation. Its
subsequent query path can change, and its supporting interval can
expand at a later reroot.

For the aggregate cost let r and r' be the working root's
structural degree just before and after a write, including its
consolidation. Off-path old root children greater than the selected
root slot transfer to the initial far copy F. If their number is
a, then d≤a+1; the only other possible child of F is the far
continuation along the selected path. The old root has no payload
after the first write. Its near copy retains at most r−a old or
continuation slots, and gets at most three further slots from the
header normalization. Consolidation still uses exactly one external
slot for F. Consequently

    r' ≤ r − a + 3,
    d ≤ a+1.

Use d=0 for an empty F. Telescoping the first inequality from
the post-initial root gives sum a=O(k) and hence sum d=O(k).
Equivalently the losses (d−1) at nonempty groups are paid by the
root-degree decrease and O(1) fresh slots per write. This ledger
allows later internal imports and counts single-child consolidations.

With at most six tetrahedra per old child, the consolidation adds
O(k) fixed tetrahedra. Header normalization adds O(k) more. The
interim physical b–b edge labels inserted by a consolidation occur
at most once per target route, and the per-target old-label
subsequence property persists at each write and every reroot.
Active simple tree paths have the ordinary two native ends. The
ordinary-row rim and interface argument in the b-only normalization
therefore still gives

    N = O(k [1+log(2+Q/k)]).

Here Q is the actual subsequent sum of ordinary lookup lengths in
this new policy. The older leftmost-payload and singleton-growth
arguments for the unjoined policy do not apply: a child selected
as median can acquire occupied slots on either side of its
payload. A global estimate for Q or for the entropy of inputs with
short resulting rows is still required.

## Localized depth account

Just before consolidation, temporarily promote every child of the
newborn F directly to the root in the *accounting partition*. This
partition describes the old child blocks that the median tree is
about to use; those unpaid individual promotions are not material
operations. In it every old root-child slot other than the one
containing the query is intact. The queried slot is replaced by at
most four nonempty pieces: the old first-step direction on either
bank, and the detached old terminal on either bank. If first step
and terminal coincide there are at most two. The native key itself
has been removed. The depths of surviving targets in this comparison
partition do not exceed their old depths. On the off-terminal banks
the old first-step path is still present; on a detached terminal the
old prefix to that terminal is shortened to one edge.

For a surviving y let s be its old root-slot mass, m its slot mass
in this partition, and s' its final root-slot mass after consolidation.
Then m=s unless q was in y's old slot. Writing D,D' for its actual
depths before and after the write, the median property gives

    D' − D ≤ log_2(s'/m)
           = log_2(s'/s) + log_2(s/m).

Indeed a slot outside F keeps its old comparison depth; a slot
inside F gains just the chain of other medians between it and the
new external slot. Its denominator is its complete old child mass
even when the child contains several pending native or structural
slots. Thus between successive hits on y's current root slot all
depth increases telescope against its log mass. Only the splits
of that actual slot contribute new shrink factors. The sum of
those terms along y's lifetime has no estimate here. In particular
one cannot telescope a local shrink against the original mass of
an interior descendant that was later grouped into a larger union.

The [physical verifier](weighted_median_b_only_routing.py) runs 18
writes. It checks the single intervening tetrahedron before each
side attachment, identifies every post-transfer target path with
the predicted physical tree, and checks the protected gap and
native matching. The fixture uses 64 ordinary sectors and 28 median
pillows for a sum of 18 newborn-list children. Three medians have
an old native payload and both new side lists. All 18 matches and
the resulting 904-cell sphere pass. These values exercise the local
invariants and do not measure the asymptotic depth account.

Root independently read the local construction, the degree telescope,
and the verifier's face-selection and tree-update code, and replayed
that physical fixture to completion with the same totals. In particular
the side transfer checks the unique common tetrahedron of its two
selected pages before performing the move, and the post-transfer tree
is checked against the physical target paths. This review does not
supply the still-missing global estimate for Q.
