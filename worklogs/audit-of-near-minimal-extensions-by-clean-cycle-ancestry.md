# Near-minimal extensions: clean ancestry and bounded-genus chord codes

This independently audits the near-minimal extension theorem for the
trivalent involutive source. It concerns original inputs admitting an
extension of a specified slot budget, not an upper bound on arbitrary
sphere triangulations.

Let H be a trivalent orientable one-face map of genus g, with m=12g-6
darts, e=6g-3 edges, and v=4g-2 vertices. Use its suspension source on
2m slots: initial u=A^-1 D cycles have length two and initial v=B^-1 D
cycles have length three. Suppose a sphere extension preserving the
separate first returns of A,B,D uses t=2g+k auxiliary slots.

The argument below gives at most C^g (g+1)^(64k) rooted original inputs,
for an absolute C. The exponent is a coarse convenient constant; the
relevant conclusion is C^g g^{O(k)} for g>=2.

## 1. Good and bad steps

Peel auxiliary slots in any order, taking separate first returns, and
reverse that order to obtain single-slot insertions. The
[single-slot presentation calculation](normal-generators-lost-on-deleting-auxiliary-slots.md)
shows that an insertion decreases mod-two first Betti number by at most
one. Call it good if the decrease is one, and bad otherwise. A bad step
has decrease at most zero. The initial and final values are 2g and zero,
so the number b of bad steps is at most k.

Every good step moves the new slot in all three rows and splits one old
u-cycle and one old v-cycle. No claim about its anchor surgery on an
original bank is needed here. In an arbitrary insertion, a return family
either gains a singleton, inserts into one old cycle, or performs the
usual join/split involving at most two old cycles. When the rows move,

    u'=(a z)u(d z),   v'=(b z)v(d z).

Thus a bad step affects at most two old cycles in each family.

## 2. Mark whole cycle ancestors, including ghost descendants

Label every INITIAL u-cycle and INITIAL v-cycle. Every split child
inherits its parent's whole ancestor set, including children containing
no original slots. A join inherits the union. A cycle born without a
parent has empty original ancestry. Declare all cycles participating in
a bad operation dirty, including newly born cycles; descendants retain
dirtiness.

At each bad event mark every initial ancestor of its affected old u- and
v-cycles. Previously dirty cycles have only previously marked ancestors.
An untouched cycle descends by pure splits from one initial cycle, or
has empty ancestry. Hence an event marks at most two new initial
u-cycles and two new initial v-cycles.

Let Z contain every original H edge incident to an original slot in a
marked initial cycle. Remove the ENTIRE edge if any of its four original
suspension slots is marked. An initial u transposition consists of the
two darts of ONE H edge on one bank; an initial v triple meets at most
three H edges. Thus, writing zeta=|Z|,

    zeta <= (2+2*3)b = 8b.                                         (1)

Counting slots instead gives the weaker valid 10b bound. Marking only
current active operand slots would not justify either the ancestry
argument or the clean reduction below.

## 3. The clean D pairing survives

An untouched initial u transposition has one active transposition
descendant; all other descendants are singletons. For active pair (d,p),
a good split has two possibilities:

* a=d: d becomes a singleton and (z,p) is active. Transfer the original
  token at d to z.
* a=p: the old pair remains and z is a singleton.

A split of a u-singleton makes two singletons. In the first case z is
inserted immediately after d in the SAME D-cycle, so erasing singleton
letters preserves its D word. In both cases the active v lists split
into inherited cyclic subwords, with the same token order.

Before the first bad event affecting an original H edge e, every slot
in either original D-pair descendant belongs to a u-descendant of e.
Good steps preserve this: a D insertion after such a slot is governed
by the same u-cycle, and transfers a token or creates a singleton of
that ancestry. A bad event modifying this D cycle touches that u
descendant and marks e. Consequently a surviving edge outside Z has
NO bad modification of either original D-cycle descendant.

An auxiliary-only D cycle is born at a bad step and has dirty or empty
u ancestry. Good splits cannot manufacture a clean transposition from
its descendants. A bad merge importing a clean ancestor marks it and
removes its H edge. Similarly a token cannot enter dirty v ancestry
without a bad event marking its original v ancestor. The d-to-z token
transfer follows a split of the v-cycle containing d, so preserves its
original vertex and bank.

After removing Z, each surviving original D pair therefore has its two
active tokens, with only erased u-singletons between them. The u and D
relations identify them with the original common signed edge variable
on both banks. This is a literal variable identification, not a freely
chosen permutation of the edge names.

## 4. Actual planar clean refinements and their rank budget

Put G0=H minus Z, retaining all original vertices, and let c0 count its
components, including isolated vertices. Its cycle-space dimension is

    beta0=2g-zeta+c0-1.

Delete all but the clean active tokens from the final planar (u,v)
ribbon map. This is ordinary edge deletion in the actual cyclic orders
and preserves planarity. Suppressing the clean degree-two u vertices
leaves two inherited vertex refinements G_+,G_- of G0, one per bank.

Kill the erased letters in the full trivial presentation, then eliminate
the clean D and u pairs. The resulting quotient is still trivial and
has the vertex words of G_+,G_- in the SAME edge variables. Therefore,
in V0=Z_1(G0;F_2),

    Z_1(G_+) intersect Z_1(G_-)=0.                                  (2)

Degrees remain at most three. Let S_s be the remaining edges incident
to singleton blocks on side s. The
[subcubic endpoint lemma](subcubic-refinements-force-a-two-page-cotree.md)
gives Z_1(G_s)=Z_1(G0 minus S_s). Let r_s be the rank on V0 of the
corresponding edge-coordinate functionals, equivalently the codimension
of the refined cycle space.

Each good v split on clean tokens adds at most one independent equation
on one bank. Its u token transfer adds no extra equation in the fixed
common variables. Bad operations have no surviving tokens in their
affected v-cycle ancestors, so make no change to either clean partition.
Thus

    r_++r_- <= number of good steps = 2g+k-b.                        (3)

This is a historical rank charge, not merely a count of final singleton
blocks.

## 5. Basis deletions preserve the inherited planar rotations

Choose P_s contained in S_s whose coordinates form a basis of their span
on V0. Then |P_s|=r_s. Deleting P_s does not increase c0: for P in G0
the coordinate rank is |P|+c0-c(G0 minus P).

The graphs G0 minus P_s and G0 minus S_s have the same cycle space.
Every restored edge in S_s minus P_s is therefore a bridge of G0 minus
P_s. The inherited ribbon subgraph G0 minus S_s is literally the planar
refinement after singleton-edge deletion, apart from isolated vertices.
Restoring only bridges preserves genus. Consequently H minus (Z union
P_s) is planar with its inherited rotations and has c0 components.

By (2), deleting Z union P_+ union P_- leaves a forest. The bases P_+
and P_- need not be disjoint; disjointness is not used.

## 6. Exact chord-genus accounting

Use the original face disk as the vertex disk of the dual one-vertex
ribbon graph. Retain precisely the bands for

    E_s=Z union P_s,   d_s=|E_s|=zeta+r_s.

Let gamma_s be this chord diagram's genus and B_s its number of boundary
components. Its characteristic is 1-d_s. The complementary regular
neighbourhood is the planar map H minus E_s, with c0 components and
the same B_s boundary circles. Hence

    1-d_s = 2-2gamma_s-B_s,
    1-2g+d_s = 2c0-B_s,

so the exact genus is

    gamma_s=d_s-g-c0+1.                                            (4)

In particular r_s>=g+c0-1-zeta. More usefully, sum (4) and apply (1),(3):

    gamma_++gamma_-
      =2zeta+r_++r_- -2g-2c0+2
      <=k-b+2zeta-2c0+2
      <=k+15b <=16k.                                               (5)

The total genus, not only each individual genus, is controlled. The
original proposed 21k individual bound remains valid.

## 7. Elementary bounded-genus chord enumeration

Rooted d-chord diagrams of genus h number at most

    C0^d (d+1)^(4h),                                               (6)

for an absolute C0. Dualize to a rooted one-face map and contract a
chosen spanning tree. The core has one vertex and 2h edges. Encode an
arbitrary pairing of its 4h face flags at cost (4h)! <= (2d)^(4h),
discarding invalid cores. Face order and pairing determine the vertex
rotation. Expand that vertex to its plane tree, attaching temporary
leaves at the 4h ports in the known rotation order. The tree then has
d-2h+4h=d+2h<=2d edges. Plane-tree shape, finite marks distinguishing
port leaves, and root choices cost C1^d. There is no factorial port
assignment. For h=0 the map itself is a plane tree. Absorb 2^(4h)
and polynomial root factors into the exponential constant to obtain (6).

Choose the two flag subsets in the original fixed order of 12g-6 flags;
this costs exp(O(g)). Both diagrams have at most 6g-3 chords. Applying
(6) and (5), summing over their possible genera, costs at most

    C2^g (g+1)^(4(gamma_++gamma_-))
      <= C2^g (g+1)^(64k).

Overlapping pairings must agree, which can only reduce the count. No
separate labels for Z are necessary to reconstruct their union.

## 8. The forest remainder has an exponential completion code

The union of the recorded pairings gives a known dual chord
neighbourhood N. Its boundary has known cyclic orders of all remaining
flags. Since the original primal edge complement is a forest, the
complement of N in the closed source surface is a union of disks, one
per forest component. The missing dual edge bands are disjoint arcs
in those disks. Thus their endpoints pair within each known boundary
circle and noncrossingly in its known order.

The completion count is a product of Catalan numbers, at most
4^(6g-3). Boundaries with no remaining flags have one empty completion.
No permutation of boundary components or unrecorded boundary order is
introduced. The two partial diagrams and this completion determine the
entire original edge involution in the fixed face order, hence H.

## Audit status and scope

The words agent independently checked the ancestry, ghost, and D-token
arguments. Planarity here comes from literal ribbon subgraphs and bridge
restoration, not from abstract cycle-space equality. The chord codes and
their disk completions retain all original pairings.

The result limits sources with additive excess k over the minimum 2g
auxiliary slots. It leaves open the desired sub-g-log-g extension cost
on a superexponential source family and does not imply an exponential
bound on unrestricted sphere triangulations.

## Independent check of the primary 26k sharpening

The stronger bound C^g(12g)^(26k) in
[the primary excess theorem](subgroup-count-with-excess-sphere-extension-slots.md)
also passes. Here are the extra points beyond the coarser audit above.

At each step put epsilon=1+beta_new-beta_old. The deletion lemma gives
epsilon>=0, and summing over all steps gives t-2g<=k. When D moves the
new slot w, change mod-two coordinates to y_d=x_d+x_w. The D-family
has exactly its old row span. A split in either relative family replaces
one old row by two whose sum is the old row, hence increases the row
span by at most one. A join replaces two rows by their sum. A one-row
extension has exactly the old row after this coordinate substitution.
Thus if s relative families split, epsilon>=2-s. When D fixes w, its
singleton row kills x_w and all other rows reduce to their old values,
so epsilon=1 exactly.

Charge only nonsplit relative families when D moves w. Each such family
touches at most two previous cycles, costing at most six original H
edges in the original-ancestor accounting. There are 2-s such families,
so the cost is at most 6 epsilon. When D fixes w, each relative family
touches at most one old cycle. Together these cost at most five raw
original slots, and hence at most five original H edges, for its one
defect unit. Consequently zeta<=6k.

The token proof needs splits, not Betti decrease. An uncharged lineage
at a D-moving step is untouched or undergoes the same audited split,
even if the other relative family is charged. At D-fixed steps both
operand families are charged. Ghost cycles cannot import a clean
original token under these rules. The D pairing and inherited v-bank
refinements therefore survive with this finer Z as well.

Each insertion still contributes at most one independent v-partition
equation on one bank. Use r_++r_-<=t rather than the stronger good-step
bound specific to the coarse marking rule. Formula (4), summed over
both sides, then gives

    gamma_++gamma_- <=2zeta+k<=13k.

Finally replace the overcount (4h)! in (6) by the actual number of
pairings (4h-1)!! <=(2d)^(2h). The same ordered plane-tree expansion
proves C0^d(d+1)^(2h), after adjusting the exponential constant.
The two total genera therefore cost exponent at most 26k. The forest
completion proof is unchanged. All genus pairs and flag subsets cost
only exp(O(g)); neither step introduces a factor depending factorially
on the component count or on the source labels.

This proof also covers budget AT MOST 2g+k: the actual defect sum is
t-2g<=k, and all its certificates are included in the same genus-bounded
code. No padding of the extension is necessary.
