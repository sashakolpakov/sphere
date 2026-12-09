# Cartesian disk slides through nested prefix caps

This is a proposed simultaneous geometric extension of the actual
adjacent-time disk slides. It is written for independent review. It
constructs the minimum-Cartesian difference basis; it does not yet
shorten its class intervals or establish a sublogarithmic cap cost.

## Fixed nested caps in the planar chart

Open the planar leaf order at the rear root arc. Retain the full fixed
outward strips from every leaf to the outside, including the parts
which are absorbed by a selected support. For each a, the left
component of the a crosscut is a disk with the lower-index class
strips as indentations. Every root-to-leaf support of index at least
a misses its interior: such paths are on the other side of the a
crosscut, except for their common prefix.

These left regions are nested in increasing a. Shared portions of
their support banks can be replaced by narrow parallel lanes. There
are only finitely many leaves. Choose the lanes in their planar order
and round them successively, obtaining disks L_a with nested interiors
and pairwise disjoint interior frontier arcs lambda_a. Write

    boundary(L_a) = J_a union lambda_a.

Here J_a uses the outer rim, the unchanged banks of classes h<a, a
fixed outward portion of the a strip beyond its leaf pad, and the
fixed rear/root-stem bank. All bank portions that can cease to be
boundary when the active support changes are assigned to lambda_a.
Its two endpoints have the product collars used in the common-cap
lemma. The open lambda_a is pushed into the common left region, and
J_a remains on the actual boundary.

This can equivalently be obtained from the leftmost component outside
the union of all suffix supports with labels at least a. The left
frontier is the a corridor; the additional suffix branches lie on its
other side. Nesting is a statement about these fixed planar regions,
not about identifying different selected support-side banks.

On a time interval whose requested labels are all at least a, no
class below a is selected. The master full strips therefore agree
with the actual class neighbourhoods wherever L_a meets them.
Consequently L_a times that interval is an actual product in the
remainder, with J_a times the interval on its boundary. Inward
collars of the distinct lambda_a may be chosen disjoint. These are
geometric guides, not an assertion that all g collars have been
meshed throughout every time slab at fixed-g cost.

## The tree and the copies

Let D_t be the same-side horizontal disk at the chosen time of run t,
with label j_t. Choose any deterministic tie-breaking convention and
form the minimum Cartesian tree of the sequence (j_1,...,j_b).
Each subtree is a contiguous time interval and its root has a
minimum label on that interval. If p is the parent of t, then
j_p<=j_t and every run between their two times lies in t's subtree.

At each run use a central parallel copy of D_t for its incoming
tree edge, or retain it as the root disk. If t has a left child,
take one further copy just below its central time. If it has a
right child, take one just above. All copies remain within the
original run. Thus every old disk is used at most three times.

For edge p to t, remove the common cap L_(j_p) from the child's
central copy and from the appropriate lower or upper parent copy.
The two residual surfaces are disks whose new boundary arcs are
the corresponding copies of lambda_(j_p). The parent residual
has no lower-class prefix: its label is exactly j_p.

## Actual connector rectangles

In the inward collar of lambda_a, use coordinates (s,u,t), where
s runs along lambda_a, u is the inward normal in L_a, and t is
time. For each tree edge with parent label a, join its two chosen
times by an arc gamma in the inward (u,t) half-strip. Use the
rectangle

    lambda_a times gamma.

Its endpoint rails lie on the actual J_a boundary collars. Its
interior lies in the common-cap product. Gluing it to the two
residual disks gives a proper embedded disk F_t.

The Cartesian tree has an outerplanar drawing above its ordered
vertex times: edge intervals are nested or disjoint, allowing
shared endpoints. Separate these endpoints using the chosen
parallel copies. For every fixed parent label a, choose the
gamma arcs as a disjoint nested arc family in its half-strip.
The families for different a use disjoint lambda collars.

## Why intervening residual disks do not obstruct the connectors

Consider a connector for p to t. Any nonendpoint run u between
their times is a descendant of t. The parent of u is either t or
another vertex in that subtree. Therefore

    j_parent(u) >= j_t >= j_p.

The residual central disk at u has had L_(j_parent(u)) removed.
The outgoing residual parent copies at u have had L_(j_u)
removed. All these removed caps contain L_(j_p). Thus those
residual disks miss the inward connector collar in L_(j_p).
This uses nested physical caps, not a formal order of boundary
words.

At a connector's own parent time, the outgoing left copy is below
the central disk and the outgoing right copy is above it. Their
connector intervals therefore miss that central disk. At a child
time, an incoming connector can pass the nearby outgoing copies,
but those have the larger L_(j_t) removed, so the same cap
containment excludes an intersection. Small endpoint templates
separate the incident rectangles according to the outerplanar
ordering. This also handles equal labels, whose open rectangles
lie strictly inside L_a while residual surfaces lie outside it.

It follows that all F_t, together with the retained central root
disk, are disjoint. Their relative classes are

    [F_t] = [D_t] - [D_parent(t)]

for nonroot vertices, with the root class unchanged. The incidence
matrix of a rooted tree, completed by its root vector, is unimodular.
Hence these b classes are independent. Cutting a genus-b handlebody
along the b disjoint disks leaves a connected genus-zero handlebody,
by the same relative-homology and Euler-characteristic argument as
for the horizontal basis. Thus this is a complete disk system.

## What is and is not priced

There are O(b) physical copied disks and connector rectangles.
The fixed-label nested arc family has a planar mesh linear in its
own endpoints, before registering it to the residual boundary
charts. No arbitrary nonadjacent empty rear patch is invoked.

For an edge p to t, the direct remaining class inventory is still
O(1+j_t-j_p), using the notch-strip class charts. The parent copy
has only its endpoint-class collar, and the child residual retains
the unmatched interval. The selected support corridors and the
connector-registration charts have their separate costs. The
sum of the displayed class gaps may be large. This note does not
claim a total physical intersection bound, bounded per-cuff disk
multiplicity, or an improved number of tetrahedra.

The next possible gain would have to treat several of these actual
residual intervals together, or choose another actual disk system;
the existence of the Cartesian basis alone does not supply it.

## Independent word-agent review

The nested-cap statement can be read in the fixed planar disk cut
along the rear arc and the full outward class strips. The a support
and its outward strip give a proper ordered crosscut. The left
regions of these crosscuts are nested; their only coincidences are
along shared support prefixes or along the fixed boundary. Replace
the coincident support portions by ordered parallel arcs on their
left side, and separate their endpoints on the fixed rear bank.
At the other end use the outer, unchanged part of the a class bank.
The finite family of resulting proper frontier arcs is disjoint.
Their sufficiently small inward collars are disjoint as well. This
is a choice of fixed geometric guides and does not mesh their
time-products at no cost. On a minimum-a interval, precisely the
lower class banks needed by J_a are unchanged, so the cap really
has the stated boundary product throughout that interval.

For the simultaneous intersection check, first expand every time
site into its lower, central and upper slots. An edge ending at a
left child uses the parent's lower slot; one ending at a right
child uses its upper slot. These intervals are nested or disjoint
with distinct endpoints. At a child site an incoming edge can span
an outgoing slot, but the latter residual has L_(j_child) removed,
which contains the incoming connector's cap. At the parent site
the outgoing edge stays on its assigned side of the central slot.
For a nonincident spanned vertex, the Cartesian subtree property
gives exactly the cap containment stated in the proof. Thus no
residual is an unaccounted obstruction. Equal-label connectors
are the disjoint nested matching in one half-strip; distinct-label
connectors use the disjoint fixed collars. The endpoint collars
keep their rails on the actual boundary. This verifies the
simultaneous disks and their tree-incidence classes, including
ties. Independence of all b classes gives completeness as in the
horizontal-basis lemma.

The review does not replace the unmatched class interval by a
short support-tree route, nor certify the final boundary-chart
intersection count or per-disk cuff multiplicity.

## A separate bound on temporal spans

Fix leftmost-minimum tie breaking. In a tied-minimum visit interval
I, let u_1<...<u_c be all its minimum-label sites. The ordinary
Cartesian tree connects consecutive u_i in a right-child chain.
Each nonempty gap has its own Cartesian root; the prefix gap joins
u_1, an interior gap joins its right minimum site, and the suffix
gap joins u_c. These are all edges introduced by that visit.

The chain's total time span is at most the width of I. The gaps
are disjoint, and each gap-root attachment lies within its gap
plus its endpoint collar, so their total span is at most the
width of I plus O(c+1). Consequently the total parent-edge span
over the full Cartesian tree is bounded by

    2 sum_visits width(I) + O(m).

Use original source-position units for width, even when equal
consecutive requests have first been merged into runs. A position
belongs to exactly its successive tied-minimum ancestor intervals.
Hence sum_visits width(I) is at most the sum of source depths in
the tied-minimum extraction tree, and is in particular at most
Q_0 from logarithmic-depth-in-the-bin-extraction-tree.md. The rich
half-family there therefore has total temporal span O(m log(g+1)).
Expanding tied minima into a chain does not require a logarithmic
depth bound for that expanded tree; only the displayed sum of
edge spans is used.

This estimate may pay a chart that charges traversed time sites.
It does not pay the different, still potentially large, class-rank
gaps or historical refinements of those sites.

Routing checked the separate temporal-span count. Under leftmost tie
breaking, an interior gap attaches to the minimum immediately to its
right, while the prefix and suffix attach to their adjacent end minima.
Thus every attachment interval stays within that gap and one endpoint
collar. The tied-minimum chain telescopes, and every source is removed
at exactly one visit, so the accumulated O(c+1) terms are O(m). Counting
the visit intervals containing each source gives the stated extraction
depth sum. This validates the temporal estimate separately from the
remaining class-bank and historical-mesh inventories.
