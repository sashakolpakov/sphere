# Selecting one-sided sparse tethers without losing their clock entropy

Use the [fixed disjoint bounded parent/leaf pairs](sparse-antichain-clocks-for-the-gaussian-program.md). There are q>=c n pairs on one fixed query forest, and the complete clock family has at least h^Q exp(-C n) records. A geometric order choice at each temporal prefix is proposed to decide which child-side source is processed first.

Here is the precise counting implication. Suppose a table of such order choices has at most O(n) bits and can be applied to every input clock program in the family. For each fixed input, suppose a uniformly sampled table makes a particular parent/leaf pair usable with probability at least alpha>0. The intended case is alpha=1/4: the tether leaves its parent on a first-live bank and reaches its queried leaf on a first-live bank, governed by independent fresh choices at two distinct prefixes. The availability of those choices in the actual material program is an assumption, not a consequence of the following argument.

Let X be the number of usable pairs. Linearity gives E X>=alpha q, with no independence between different pairs required. Since 0<=X<=q,

    Pr[X >= alpha q/2] >= alpha/(2-alpha).

For alpha=1/4 this is at least 1/7, with at least q/8 usable pairs. Retain these (program, order-table) pairs. Pigeonhole by the table and the exact usable mask, of which there are at most 2^q masks. One fixed table and mask A, with |A|>=alpha q/2, support at least h^Q exp(-C' n) programs. With a fixed common set of uniformly sampled tables their number cancels from the pigeonhole; allowing a separately charged O(n)-bit table is harmless too.

Now fix every query depth outside A. There are at most h^(Q-|A|) such complementary records. The surviving family has at least

    h^|A| exp(-C' n)

different selected-leaf clock records, with all selected parent clocks fixed. The one-use parent/leaf intervals remain disjoint and bounded. The same argument works with any uniform positive success probability, not just 1/4.

## The material conditions still required

The first/second spatial order must actually be freely selectable at each required prefix while preserving the semantic data program, or a proved child-swap coupling must give the stated per-input success probabilities. If a later prefix depends on previous choices, its local bit must still be fresh when exposed; distinct depth alone does not prove this coupling. No independence of numerical offsets, clocks conditioned on packets, or different tethers is asserted.

For each usable pair the actual first-live source and archive occurrences must support a bounded reference path through the parent's split and the leaf's later split. All intervening guard cuts must miss that path or have a paid, correctly paired inverse. Its event core and archive order must remain readable. In particular the existing first-receipt scheme must handle both the original station source and any pending dummy reference in the same physical chart without an unrecorded choice of cohort.

If these conditions give O(n) total geometry and only exponential ambiguity, the displayed surviving count is superexponential by tetrahedron size. The selection lemma removes the requirement to solve both source-bank directions at every query. It does not supply the remaining relative chart or its source-custody induction.

The [clean-node geometric assignment](first-live-mask-at-clean-data-queries.md) now proves the required independent endpoint bits and semantic compatibility for the two genuine data-query endpoints, after excluding O(B) exterior exceptions. The remaining custody hypothesis is substantive: the original reference can still cross the parent-adjacent reserved dummy station when its arm leaves a dirty run for a clean child.
