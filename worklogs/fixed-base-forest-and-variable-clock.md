# The lower family can share one fixed forest of base intervals

Let B=2^h and n=Bh. Use either the unrestricted complementary family, of size M=(h!)^(B/2), or one of its equal/opposite spatial-sibling restrictions, of size M=(h!)^(B/4). All arrays in the chosen family have the same probability. The [first-hit argument](complementary-base-interval-traffic.md) applies in each case.

For every base b, form its ordered binary query tree T_b on its h slots. A node is the first selected slot of its current surviving interval; its left and right subtrees contain the two remaining subintervals. Suppress rounds whose pivot is in another base. Since the original slots have a fixed linear order, an ordered tree shape determines every node's slot label and its interval. No additional permutation of the h labels is possible.

There are at most Catalan(h)<=4^h such shapes per base, hence at most 4^n complete labelled-base profiles F=(T_1,...,T_B).

Both the linear interval traffic Q=sum L(b,x) and the logarithmic inventory P=sum log(2+L(b,x)) depend only on this profile, not on the inter-base scheduling. Their proved expectations satisfy E Q=O(n log h) and E P=O(n). The union bound and Markov's inequality retain at least half the pivot arrays with Q<=4 E Q and P<=4 E P.

Pigeonhole this inexpensive set by its at most 4^n profiles. There exists ONE profile F_h such that

    Q(F_h)=O(n log h),   P(F_h)=O(n),

and at least M/(2*4^n) distinct complementary pivot arrays have exactly that profile. The logarithmic count in either family is still Omega(n log h). The existing matching inverse distinguishes all these arrays. Its exponential loss for forgetting the external frames does not change this order of growth.

Thus one may fix in advance every local base interval and every parent/child relation for the entire counted family. A local geometric repair need not discover or build an unknown base query tree online. This is an existence statement with a finite exhaustive selection rule if an explicit profile is needed; it does not assert that every base can be assigned the same balanced shape.

## A height clock already distinguishes the arrays

For each original slot record only the spatial height j at which it is selected. This entire height assignment determines the pivot array. Induct on j. The earlier heights have already reconstructed every child packet and its chronological address. In each left incoming packet exactly one live slot carries height j, and its position is the pivot k. The right packet verifies the complementary position. Splitting and concatenating the known packets reconstructs the next level. No separately recorded temporal-prefix address is required.

Consequently the fixed forest F_h supports exp(Omega(n log h)) distinct valid height assignments in {1,...,h} to its nodes. Heights increase strictly along each ancestor chain. Additional compatibility between bases is supplied by membership in the complementary family; arbitrary order-preserving height assignments need not be valid.

This isolates the information that a sphere carrier must keep: which height consumes each node of a fixed base forest. The forest shapes themselves have only exponential multiplicity. The proposed linear relative-fan budget would price a fixed laminar local repair library, while the actual clock-to-base incidences must retain the variable information. A carrier that remembers only the fixed forest, or forgets those incidences during the resets, cannot establish the lower bound.
