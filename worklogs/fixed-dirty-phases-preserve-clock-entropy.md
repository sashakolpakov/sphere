# Fixed dirty phases preserve the abstract clock entropy

This is a statement about the counted packet programs. Implementing
each phase with the actual source, shield and pending-marker tables
is a separate geometric requirement.

At a dirty node whose old arms are (F_0,F_1),(F_2,F_3),..., fix a
bit sigma at that node. Its dirty semantic child receives

    (F_(4i+sigma), F_(4i+2+sigma)),

and its clean semantic child receives the other parity, in the
same packet order. The clean-node rule remains unchanged. This
changes the program when sigma changes; it is not a claim that
dirty phases are free symmetries of the original semantic words.
Fix the entire phase table BEFORE counting offsets.

The same argument allows a separately fixed bit sigma_(t,j) for
each OLD dirty packet j: each child receives exactly one of its
two arms, and arms from consecutive old packets 2i,2i+1 are paired
in the fixed output order. Such a table has O(Bh) bits, still an
exponential-in-n cost. Known reversals of whole registers or arms
are also permitted. They do not change widths or spatial support;
the replay tracks their fixed orientations in the original slots.
These per-packet choices need not be genuine seam toggles in an
existing material table, so this extension is strictly combinatorial.

## Uniform fixed-phase count

The [independent-offset Gaussian proof](gaussian-clock-entropy-and-cheap-fixed-forest.md)
works for every such fixed table with the same absolute constants.
Every dirty output takes whole arms from two distinct old packets.
Along a temporal branch these source packets have disjoint spatial
ancestries, and two halves of one clean input packet cannot reunite
after that clean query has put them in different temporal children.
Thus every current packet still consists of two intact halves from
different packets at its most recent clean ancestor.

Unfolding the mean-of-two-widths recurrence gives

    r_v = 8h + A_v xi + epsilon_v,
    ||A_v||_2^2 <= 4,  ||A_v||_1 <= h+1,
    -(h+1) <= epsilon_v <= 0.

The fixed phase table changes the identities and signs in A_v;
it does not change the disjointness or the bounds. There are still
O(Bh) rows. The clean-state packet-weight recurrence is unchanged:
clean nodes have two dirty children; dirty nodes have one clean
and one dirty child, each with half their packet weight. Therefore
M=Bh/3+O(B) and Q=M+O(B) as before.

The same simultaneous Gaussian slabs and coordinate bounds have
probability exp(-O(Bh)). Rounding gives valid widths in [5h,10h]
and at least

    h^M exp(-O(Bh))

distinct programs. The phase table is supplied to the replay.
Original-slot depth assignments then still determine the clean
pivots and every prescribed dirty output. Whole-arm moves preserve
each original-base query interval until a data query divides it,
so the original-base query forests and the 5^(8Bh) profile bound
remain valid. One fixed profile supports the same entropy up to
exp(O(Bh)) loss, with sum_v log(1+L_v)=O(Bh).

There are only O(B) temporal nodes and hence exp(O(B)) phase
tables. If a sufficiently large good subfamily of joint phase/
offset programs is proved by another argument, fixing the phase
table costs only exp(O(B)). This does not prove that the proposed
all-readable subfamily is large.

## Two selection cautions

Uniform Gaussian validity for each fixed phase does not imply
independence between readability and validity in a joint random
experiment. Both could depend on the phases and offsets. Moreover,
the [adaptive-contact countermodel](adaptive-contact-selection-needs-a-counterfactual-bound.md)
rules out selecting a short-contact mask after seeing the phase
table and then applying a fixed-list 2^(-K) probability claim.

For comparison, uniformly bounded offsets of size h^alpha with
fixed alpha<1/2 do give joint validity with probability 1-o(1):
conditional on any phase table, Hoeffding gives failure at one row
at most 2 exp(-c h^(2-2alpha)), and the O(Bh) union is negligible.
This weaker alphabet supplies only alpha M log h entropy. Fixing
arbitrary complementary ORIGINAL SLOT CLOCKS still costs up to
(Q-q) log h, so the earlier arbitrary linear sparse-mask extraction
does not follow at that entropy coefficient. Switching to small
offsets is not by itself a repair of the selection gap.

Root derived the fixed-phase extension from the actual source
index and width recurrence. The inverse agent independently agreed
with the uniform fixed-phase Gaussian argument and emphasized the
two separate joint-selection obligations above.

The inverse agent also independently checked the per-old-packet
extension and fixed reversals. Each output still uses one arm from
each of two disjoint old spatial blocks; original-base intervals
stay laminar, and known orientations suffice for the depth replay.

## A fixed finite ensemble can share the same valid offsets

Preselect L complete phase/orientation tables. Index the offset
coordinates by clean semantic prefix and packet, which are the
same coordinate set for every table. For each table take ALL of
its formal width rows. Impose their Gaussian slabs simultaneously,
along with the one common set of coordinate bounds. The variance
bound is uniform, so the same symmetric Gaussian rectangle
inequality gives probability at least exp(-C L n), for an absolute
C and L>=1. Every resulting integer rounding cube is valid for
every table. The common set of offsets has cardinality at least

    h^M exp(-C' L n).

Thus for constant L this is still the near-full entropy needed by
the sparse clock reduction. Choosing an offset from this common
set and then choosing an ensemble table independently avoids the
specific validity-conditioning problem above. It does not avoid
the adaptive-contact or future-dependent-candidate problems.

For example, if each phase location has a fixed color from an
R-element palette, include all 2^R color-bit tables. Conditional
on any common valid offset vector, the R color bits are genuinely
fair and independent. A report that tests at most K distinct
colors on its all-favorable run, with each requirement determined
before its bit and a successful stop by K, has probability at
least 2^(-K). Distinct colors and the stopping rule are additional
geometric hypotheses; a bound on observed contact counts does
not supply them. An actual future first child must not be chosen
by inspecting the very future bits used in this probability claim.

For growing ensembles the entropy loss is O(Ln). A retained mask
of size q needs q log h to dominate this loss as well as ordinary
exponential marking costs. In particular merely increasing the
number of available tables without accounting for L is not free.
The inverse agent proposed the common-slab construction; root
checked the common coordinate set, variance, rounding and count.
