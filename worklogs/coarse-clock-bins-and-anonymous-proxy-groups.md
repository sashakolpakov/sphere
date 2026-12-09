# Coarse depth bins suffice for the sparse parent inverse

Write B=2^h and n=Bh. Use the fixed query forest, the mask of q≥a n
immediate child roots of known parents, and the common complementary
depths from the [binary-parent mask](binary-parent-masks-remove-the-handedness-selection-gap.md).
There are at least h^q exp(−C n) distinct complete programs, for an
absolute C and a>0. The mask fixes which original child root w belongs
to a given masked parent once that parent event is replayed. It does
not specify the event's position in an unrelated physical output list.

Assume the counted construction and its finite marks have the following
properties. At a known parent event in causal replay, the output admits
a correct bounded-ambiguity lookup of that event's proxy. The ordinary
birth-batch order, subset masks and [paired pending placeholders](lifting-an-internal-pending-sector-with-its-placeholder.md)
are possible ingredients; their joint material custody remains a
requirement. A recognized group of proxies carries the same true-clock
BIN for all its members. Its age vertex can be entirely anonymous.
Obtaining membership from the output, or encoding all membership
ambiguity in the allowed total inverse cost, is essential. An arbitrary
grouping of individually named proxies is not free.

Partition the h possible depths into g consecutive bins for 2≤g≤h,
of cardinality at most ceil(h/g). Supply one bin label for each
nonempty recognized group. In causal replay, retrieve the group at
the known parent, then try every depth in that bin for its designated
child w. Pick the correct possibility on one branch. Complementary
depths and all previously recovered child depths give the usual replay
until the next known parent event. A selected child always follows
its own parent, so each supplemental choice can be made in time.
Equivalently, use the bounded number of candidate choices as a
separate transcript on a full correct replay. Wrong transcripts can
be discarded. The total added ambiguity is at most ceil(h/g)^q,
even when which physical report the decoder looks up next depends on
earlier transcript entries. Neither the full temporal prefix of w nor
a geometric edge to a vertex naming its exact query time is required.

## Pricing a cohort of anonymous groups

Suppose each group is contained in one birth batch and the output
material supplies its member incidences. Choose a canonical member;
the existing birth inverse then assigns the batch. A canonical marked
enumeration of the groups (or any already priced finite role order)
allows one independent label of ceil(log₂ g) bits per group. Root and
finite-marked-map ambiguities belong to the overall inverse budget.
No additional global vertex name per group is needed.

For instance, at a depth-d temporal node there are O(B/2^d) births.
If there are at most h^c nonempty readable groups at each
node, for fixed c, then in the whole hierarchy their number is at most

    ∑_{d=0}^{h} 2^d min(h^c, O(B/2^d)) = O_c(B log(2+h)).

Before the last O_c(log h) depths the geometric sum is O(B);
each remaining depth contributes O(B). Even exact depth labels on
these groups would use O_c(B log²(2+h)) bits, which is o(n).
With at most F(g) groups per node a simpler upper bound is
O(B F(g) log(2+g)) bits. For g growing sufficiently slowly this is
O(n). This label estimate does not construct any nontrivial grouping.

## Sufficient uniform cost

One concrete remaining target is a reusable g-bin selector at each
birth node. Allow arbitrary finite initialization cost F(g) there
and charge an **absolute constant independent of g** per proxy.
Require a uniform output bound N≤C₀ n+B F(g), and all other inverse
choices, including memberships or their reconstruction, to have
exp(O(N+n)) possibilities with uniform constants. Choose g=g(h)→∞
slowly enough that F(g) log(2+g)≤h and g≤h. This also prices the
labels if at most F(g) groups are needed per birth node.

Up to a factor polynomial in N for the size, the resulting unmarked
output count at sizes ≤O(n) would be at least

    h^q exp(−O(n)) / ceil(h/g)^q ≥ (g/2)^q exp(−O(n)).

Its logarithm divided by O(n) tends to infinity. The same conditional
conclusion holds with per-proxy cost C(g)=o(log g) if all construction
and inverse costs are priced at that scale and g grows slowly enough
to absorb startup. Merely obtaining some per-proxy constant for each
fixed g is insufficient: if C(g) is of order log g, the lower rate
from this calculation need not diverge.

The reduction permits choosing and labeling buckets before future
archive vertices exist. It does not supply a reusable selector acting
on an arbitrary interleaving of the ordered proxy leaves, or an
all-stage physical pairing with the birth placeholders.

## A selector on its own would suffice

The same local goal has a direct formulation needing no clock program.
Take one initialized batch of m ordered native proxy positions, with
their indices recoverable up to exp(O(N)) ambiguity from a completed
sphere of N tetrahedra. Mark the first g positions as seeds and
require them to belong to g distinct anonymous groups. Prescribe an
arbitrary one of those groups for each of the other m−g positions.
The resulting g^(m−g) set partitions are distinct: the seed inside
each block names its bin. This does not require naming g particular
vertices in advance. The geometric output must recover the completed
partition with uniformly exp(O(N)) total ambiguity, including any
finite marks or archive grouping.

If this can be realized for every g with N≤C m+F(g), where C is an
absolute constant and F(g) finite, take m≥g²+F(g) and let g grow.
After size pigeonholing and the inverse allowance, the lower
logarithmic count is at least (m−g) log g−O(N)−O(log(2+N)).
Dividing by the largest permitted size gives an unbounded rate.
A per-position C(g)=o(log g) would also suffice at the corresponding
uniform reconstruction cost. This is a target and deduction, not a
constructed family of such spheres.

## Independent review and the one-sided target

Root independently checked the adaptive inverse: branch only when the
already reconstructed parent event is reached, read its actual group's
bin, and supply one of at most ceil(h/g) candidate depths. This works
even though subsequent report locations depend on earlier choices. The
sum of the support bounds over temporal nodes is O_c(B log(2+h)), and
the corresponding exact-depth labels cost o(Bh). The uniformity of C_0
is essential when g tends to infinity. No material membership or source
identity is furnished by this counting argument.

For a batch of m proxies, process its nonempty bins in order, permanently
retiring each selected subset. At a stage selecting k>0 currently active
positions, the number of maximal selected runs is at most k, and the
number of switches between selected and surviving positions is at most
2k. Summing these counts over all bins gives O(m), with at most g
additional stage endpoints. Thus an actual ONE-SIDED selector costing
O(k+1) per stage, retaining a reusable survivor register and readable
birth stubs plus a common anonymous bin group for all selected members,
would meet the required uniform cost. The selected side need never
support later queries. This is a specific geometric target, not a
consequence of the run count.

In particular, deleting a passive station p from an AC strip via

    ACup + ACpv -> ACuv + Apuv + Cpuv

when that parameter two-to-three replacement is admissible only retains
an ear attached to its former neighbors. It supplies no common bin
identity. Likewise the existing batched-hub estimate charges remaining
runs in the original fixed order, whose sum is not bounded by the
selected-run calculation. The new target must both reconsolidate the
survivors cheaply and preserve the selected membership incidences.
