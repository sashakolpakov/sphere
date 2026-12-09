# The subgroup count with k slots above the homological minimum

Let H be a trivalent one-face modular map of genus g>=1, with m=12g-6
darts, edge involution pi, and vertex rotation R pi. Let L(pi) be the
minimum total identity slots in a separate-first-return sphere extension.
For every k>=0 the number of subgroup conjugacy classes satisfying

    L(pi) <= 2m + 2g + k

is at most C^g (12g)^(26k) for an absolute C. The first argument gives
the exponent 84k, and the last section pays both chord genera together.
The bound allows arbitrary auxiliary assignments, new cycles in the individual matching rows, and
arbitrary extension histories. In particular a budget excess O(g/log g)
still gives only exponentially many classes. For any fixed theta<1/13,
the proportion of all classes admitting excess at most theta*g is at
most exp(-(2-26 theta)g log g+O(g)). The [unfiltered count](trivalent-one-face-universality-and-modular-subgroup-classes.md)
is exp(2g log g+O(g)). This does not rule out factorially many classes
at a larger linear budget.

## Tracking the exceptional original edges

Fix a successful extension with t<=2g+k extra slots. Insert them into
the three rows in any order by taking the intermediate separate first
returns. At every stage use the formal positive group with cycle
relators of D, u=A^-1 D and v=B^-1 D. It is legitimate to use this
presentation even if an intermediate anchor has multiple components:
only the input and endpoint require their topological identification.
The mod-two first Betti number of this presentation starts at 2g and
ends at zero by the connected planar endpoint anchor.

Call an insertion good if it drops this dimension by one. No insertion
drops it by more than one, by the [single-slot calculation](normal-generators-lost-on-deleting-auxiliary-slots.md).
Consequently there are at most k other insertions. Every good insertion
moves the fresh slot in all three named rows and splits one cycle in
each of u and v. No delta condition is needed in this argument.

Trace ancestors of the cycles in each relative row u and v. At a split
both children retain the parent ancestry. A join takes the union. An
insertion into just one cycle preserves its ancestry, and a purely new
singleton starts with no original ancestors. At every exceptional
insertion charge all initial ancestors of the affected old cycles,
whether or not an actual join occurs. At most two old cycles per row
are affected: inserting into both individual rows swaps successors at
two corners, a one-row insertion extends a single cycle, and fixing
the new letter in both produces an isolated singleton. At most two
previously uncharged initial ancestors per relative row can be newly
charged in a step. Any cycle already containing two distinct ancestors
required a prior join, at which both lineages were charged. Thus at
most 2k initial u-cycles and 2k initial v-cycles are charged in total.

Delete from H every edge having any raw slot on either shore in one
of those original cycles. Call this set Z and its size z. Initial
u-cycles have length two and initial v-cycles length three. Each raw
slot belongs to exactly one original H edge, hence z<=10k. Each edge
of H has four raw slots in total: two halfedges at its subdividing
midpoint on each shore. An edge kept in H0=H minus Z keeps all four.

## Planar refinements on the clean edges

In every uncharged initial u-transposition one distinguished descendant
transposition carries its two old slot labels. All other descendants
are singletons. To verify this, at a good step insert the new slot w
after a,b,d in A,B,D. Then u'=(a w)u(d w). In an affected transposition
the possibilities are a=d and a=u(d). In the first case old d becomes
a singleton and w takes its place in the old transposition; transfer
the old label of d to w. In the second case w is a singleton and the
old labels stay put. Acting on a singleton gives only singletons.
Exceptional insertions never act on a retained u-lineage. The marked
active labels transfer at most from d to its immediately adjacent
successor w in the enlarged D word. Erasing everything except the
four active tokens per retained H edge therefore leaves exactly the
original D-pairs and u-pairs on those tokens.

The v cycles on these same tokens give vertex partitions of H0,
independently at each original vertex on each bank. At a good insertion
v'=(b w)v(d w): one old cyclic list splits into two intervals, one
containing d and the other w. If the active label stays at d, erasing
w just gives the two inherited parts. If the label moves to w, it moves
from the end of one interval to the adjacent end of the other. This
also partitions the old cyclic list into two cyclically ordered parts.
Empty parts are discarded. Other active labels keep their order.
A bad step touches no v ancestor of a retained token; its affected
cycles have no retained tokens. A good step on a cycle carrying no
retained token makes none. Thus in both banks together at most t
two-part splits of nonempty visible lists have occurred. The banks
remain distinct on retained tokens because joins never mix an
uncharged v ancestor with another ancestor.

The full (A,B,D) residue is planar at the successful endpoint. Its
bipartite ribbon map has edge slots and vertex rotations u,v with
one of the two orientations reversed. Delete every edge except the
active tokens. Edge deletion keeps precisely the cyclic orders just
tracked, with isolated vertices immaterial. Suppress the bivalent
midpoints. This gives a planar ribbon refinement of H0 on each bank
in the inherited rotations, up to reversal on one entire bank.
There is a compatible algebraic operation: quotient the full
presentation by setting every erased slot generator to the identity.
The D and u pairs then give one variable per edge of H0 and the two
systems of refined vertex equations give all remaining mod-two
relations. Since the full group was trivial this quotient has zero
mod-two character space.

## Dual chord diagrams of controlled genus

Let V be the binary cycle space of H0. For each bank s let S_s
consist of edges incident to singleton vertex parts in its refinement.
As in the [optimal-budget proof](optimal-slot-extensions-of-cubic-modular-subgroups.md),
the refined cycle space is exactly the subspace V_s where all edge
coordinates on S_s vanish. This uses degree at most three, also
valid at vertices of H0 where deletions lowered the degree. The
old vertex sum together with the singleton equations enforces the
remaining part. The common character calculation gives
V_+ intersect V_- = 0. If r_s is the codimension of V_s in V,
the partition history gives r_+ + r_- <= t: a single two-part
partition adds at most one independent scalar equation beyond its
old sum, and affects just one bank.

Choose P_s inside S_s whose r_s edge evaluations form a basis
of the annihilator of V_s in V. Then H0 minus S_s is planar with
its original rotations: deleting the singleton edges from the
planar refinement leaves at most one nonisolated part at each old
vertex. H0 minus P_s has the same cycle space. Each edge of S_s
minus P_s is therefore a bridge in H0 minus P_s. Adding these
bridges to the appropriate corners between components preserves
ribbon planarity. Let W_s=Z union P_s. We have proved that H minus
W_s is planar, including any isolated vertices.

Every single edge deletion lowers total ribbon genus by at most one
(including disconnected subgraphs). Consequently z+r_s>=g on
either bank. Combining the two lower bounds with r_++r_-<=2g+k
gives |W_s|<=g+k+2z. Consider the chord diagram on the positions
of the sides of W_s in the original, known one-face boundary order.
It is the subgraph of the dual bouquet formed by precisely the edges
dual to W_s. Its regular neighbourhood is connected. Its complement
is a regular neighbourhood of H minus W_s, with c components,
including the disks of isolated vertices. Denote the genus of the
chord neighbourhood by h. Its boundary count is 1+|W_s|-2h.
The genus of the complement is zero. Gluing the two neighbourhoods
along their common boundary gives, by Euler characteristic,

    h = |W_s| - g - c + 1 <= k+2z <= 21k.

A pairing of 2l specified positions with chord genus at most h
has at most C^l (2l+2)^(2h) possibilities when h<=l, or the
same bound with the exact applicable smaller upper genus. To see
this, use the dual one-face map and contract a spanning tree. At
genus j this leaves a bouquet with 2j edges and at most
(4j-1)!! <= (2l)^(2j) pairings. Its plane spanning tree and the
allocation of the 4j darts to its corners cost C^l. Handle an
empty pairing or tree separately. Summing over genus j<=h and
restoring a root costs only a further exponential factor. Here
2l<=12g-6, so each bank costs C^g (12g)^(42k), including a
subset mark on the original m positions.

Both marked systems recover the actual edge pairs in W_+ union W_-.
The rest form a forest, since a cycle there would give a nonzero
element of V_+ intersect V_-. For completeness let I be the
remaining dart positions, let kappa be the known edge pairing
outside I extended by the identity on I, and let sigma be the
first return of R kappa to I. If p is the unknown matching on I,
the restricted forest's vertex rotation is sigma p: traverse its
unknown first partner, then skip the deleted positions in R kappa.
Its face rotation is thus sigma. Each nonempty forest component
has one face; within each known face cycle the edges pair in a
noncrossing matching. At most 2^|I| choices remain, including
one if I is empty. The displayed two-bank estimate follows.

## Sharpening the exponent to 26k

Both chord genera can be paid for together. Write h_s=|W_s|-g-c_s+1
using the exact formula above, where c_s>=1. Then

    h_+ + h_- <= 2z + r_+ + r_- - 2g <= 2z+k.

There is also a finer exceptional-ancestor budget z<=6k. At a step
where D inserts w after d, use old coordinates y_d=x_d+x_w over
F_2 and y_i=x_i otherwise. The D rows have the old span. In each of
u,v a split adds at most one row beyond its old span because its
two new sums add to the old row; a join only replaces two rows by
their sum; and if that fixed colour fixes w the old word survives
in the y coordinates. Thus if s families split, the defect
1+beta_new-beta_old is at least 2-s. At steps where D fixes w the
new singleton kills x_w and the old relations agree after its removal,
so that defect is one. Summing the defects gives at most k.

When D moves w, charge only the nonsplit relative families (at most
two old operand cycles each). Each such family costs at most six
original H edges: at most two previously untouched ancestors with
at most three original slots apiece. If D fixes w, charge both
families for that one defect unit. Each then affects at most one
old cycle since it merely extends that cycle or births a singleton;
both together touch at most five original slots. The same ancestry
argument gives z<=6k. With this finer choice of Z, the clean-token
proof still holds. Any retained u- or v-lineage at a D-moving step
is either untouched or performs precisely the audited split,
regardless of the behaviour in the other relative family. At
D-fixed steps the operands of both families are charged.

Consequently h_++h_-<=13k. Count the two subsets and their pairings
at their two actual genera, then sum over at most O(g^2) genus pairs.
This gives the sharper bound C^g (12g)^(26k). Every fixed theta<1/13
gives an upper fraction exp(-(2-26 theta)g log g+O(g)) at excess at
most theta*g. The coefficient of k and this threshold may improve.

## An explicit linear lower bound on excess

In the [antipodal tree expansion](optimal-slot-extensions-of-cubic-modular-subgroups.md#explicit-obstructions-in-every-genus-at-least-three)
there are g disjoint parallel edge pairs, and all 2g of their edges
alternate pairwise in the unique face. The complement of W_+ union W_-
is a forest, so choose one edge of each parallel pair in this union
and assign it to a bank that contains it. Write l_+,l_- for the counts,
with l_++l_-=g. The chord diagram of the chosen l_s edges on each
bank has genus floor(l_s/2): every position is paired with its
antipode on the resulting 2l_s positions, and the boundary count
follows by the rotation step l_s+1 modulo 2l_s (an empty diagram
has genus zero). Deleting other bands cannot increase ribbon genus.
Consequently h_++h_- >= floor(l_+/2)+floor(l_-/2) >= (g-2)/2.
The clean-edge bound h_++h_-<=13k gives k>=(g-2)/26. This lower
bound concerns every spherical extension of these explicit classes.

## Independent words-agent audit

The arbitrary-extension proof and the 26k sharpening pass independently.
The local rank estimate covers auxiliary-only row cycles: if D fixes
the newborn slot its singleton relation removes that variable and leaves
the old relations. Otherwise y_d=x_d+x_w makes each joined row the sum
of two old rows, each one-row insertion an old row, and each split at
most one extra row. Thus the defect accounting applies to arbitrary
insertion orders.

Charging entire original cycle ancestors is essential. A ghost singleton
has no original ancestor and pure splits cannot turn it into an original
clean transposition. A join or growth importing an original lineage
charges that lineage. Excluding all four source tokens of a charged
H-edge then preserves the original D-pairs on every retained edge.
At a token transfer d to w, the clean v-list is cut immediately before
d instead of immediately after it; this remains an inherited interval
partition. An uncharged family can undergo this split even when the
other family is charged, so the finer z<=6k convention is valid.

The planar refinements are literal subgraphs of the FINAL planar pair
map. No original chart is assumed to survive erasure of auxiliary marks.
A common clean flow gives an actual endpoint mod-two character by
assigning zero elsewhere, verifying zero intersection. The coordinate-
basis restoration uses only bridges in inherited rotations. The
complementary-neighbourhood Euler identity includes isolated vertices
and gives exactly h=|W_s|-g-c_s+1.

Finally h_++h_-<=2z+k pays for both partial chord diagrams at once.
The supplied partial matching determines the residual face permutation
sigma, whose cycles specify all forest components. The final Catalan
filling therefore hides no permutation of component names. These checks
verify C^g(12g)^(26k), not merely the zero-excess specialization. This
audit concerns the counting theorem; the separate explicit antipodal
lower-bound paragraph above is not needed for that theorem.

## What adding separate handles can change

Define d(H) as the least |W_+|+|W_-|-2g such that the two edge
deletions give planar inherited ribbon subgraphs and their joint
deletion leaves a forest. It is nonnegative, and the preceding
proof gives d(H)<=13k for every successful extension of excess k.
Conversely the two chord diagram and forest count bounds the number
of classes with d(H)<=q by C^g (12g)^(2q), without assuming any
extension. Thus for every fixed epsilon>0 almost every unfiltered
modular class satisfies d(H)>(1-epsilon)g.

This integer is additive for a bridge joining two maps. To keep the
maps cubic, subdivide an edge in each and join the subdivision points.
The two one-face pieces have one face together and their genera add.
Restrict a pair of witness deletions for the result to each piece.
An original edge is deleted if either of its halves was deleted;
discarding a dangling half or suppressing an intact subdivision
preserves the planar and forest conditions. This gives the additive
lower bound. Conversely lift optimal systems on both pieces by deleting
one chosen half whenever a subdivided edge was deleted. The remaining
half is a leaf, and the new bridge preserves planarity of the separated
pieces and foresthood of their joint remainder. This gives equality.

Thus adding handles by independent bridge attachments does not remove
the inherited lower bound d(H)/13 on excess, even if the extension
is rebuilt from scratch. Stabilizations that change old edge routes
are outside this argument.

A second [independent audit](audit-of-near-minimal-extensions-by-clean-cycle-ancestry.md)
checks the arbitrary-cycle cases and the exponent 26k.
