# The all-cap forest baseline and the scope of the new split

The all-cap cost bound below is a specialization of the EXISTING
arbitrary-owner-forest theorem. Root initially proposed a more
complicated two-case bulk policy to obtain it, then checked that
ordinary whole-owner mergers already give exactly this bound.
There is no new asymptotic saving in choosing this forest.

## The baseline forest

Use the minimal separated original-leaf family, B=2^h,
K=2h+2 and n=(3h+2)B. Include both original spokes l_i--c_i
and c_i--r_i of every cap triple, and all within-cap-band rank
edges. Do not include any original-leaf rank edge.

All triples have disjoint original vertices. Contracting each
triple leaves B-1 disjoint cap-band paths. The triples use 2hB
of the (2h+2)B original-leaf entries, leaving 2B singleton
entries. The complete conceptual forest has 3B-1 components.
Every occupied subset is a forest, so each scheduled actual
whole-owner merger has distinct true endpoints. No empty
conceptual edge needs to be materialized.

At c_i whole-merge both occupied donors L_i and C_(i-1) into
its fresh owner. At r_i whole-merge the far c_i occurrence into
the fresh r_i owner. Any independent original-leaf rank donor
at r_i is handled by ordinary individual peels. The standard
whole-owner rule preserves all other radials and restores the
full-successor logical lists after every query. No temporary
wrapper, interior split or comparison of successive r_i values
is needed for this policy.

The existing [arbitrary-forest reconstruction](logarithmic-owner-cycle-integral.md)
therefore gives directly

    N = O(n + Lambda + sum_(e in original-leaf rank bands) log(1+w_e)).

Before logarithmic reconstruction its raw bound uses w_e in
place of log(1+w_e). This leaves intact-chunk leaf-rank transfers
paid, as well as the designated leaf gaps. It does not improve
the optimized original maximum-forest cost: that optimum is
at most the cost for this particular forest. The specialization
can help identify a sufficient target, but is not itself progress
past the established entropy-scale estimate.

The inverse agent independently checked the forest, the occupied
subsets and the 3B-1 component count. Root verified its application
to the ordinary merger rule and explicitly withdrew the claim
that a new bulk policy was needed to obtain this bound.

## The independently verified new local primitive

An actual far L occurrence can be split at an INTERIOR child b
by a 0-to-2 move between VCL and VLb. Retaining BOTH copies of
the incoming VCL page leaves two distinct physical VL radials,
carrying the two complementary ordered child groups. The child
b is promoted directly to C. This costs two cells, independently
of the group sizes.

If true L and C are distinct, merge the low radial into C.
The high radial remains physically distinct although its true
L tip now equals C. At a subsequent transfer to a fresh R,
one can peel that high wrapper with equal true middle and child
names: the two V radials are distinct and the new opposite
edge R--L has distinct endpoints. It can then be whole-merged
into R. This verifies more than the ordinary endpoint peel.

Root read and independently replayed
[the native checker](verify_interior_radial_owner_split.py) to
exit zero: both incoming pages stay active after the split;
the next peel has the asserted true-name equality and distinct
physical radials; all future target routes, original station
matching and sphere recognition pass, with 520 tetrahedra.

A two-case cap policy can use this primitive when r_i rises,
and merge C into R before L into R when it falls. Its chosen
triple trees together with cap-rank chains are still a forest.
However this has the SAME cost objective as the simpler baseline
above. To produce a new lower-bound improvement, the primitive
must enable additional compatible leaf-rank compression or a
cheaper retained-block policy. Neither follows from the local
certificate or from the small number of forest components.
