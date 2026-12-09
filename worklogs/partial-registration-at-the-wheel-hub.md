# Partial registration at the wheel hub

The direct K-group version of the
[common-hub family](factorial-short-presentations-and-their-planar-euler-registration.md)
has an exact contour restriction. For one long permutation cycle, every
group must occupy one cyclic interval. Trivial auxiliary generators do
not remove it: their singleton meridians cancel geometrically and
restore the original planar chart. These are restrictions on the
specified constructions, not on all sphere diagrams.

## A genuine grouped presentation

Put n=r-1 and partition indices 1,...,n into K nonempty named groups.
Write c(i) for the group of i. Let sigma fix 0 and be one cycle on the
other indices. Introduce h_1,...,h_K into the common-hub presentation,
replace its long relators by

    t_i = x_i y_i z_sigma(i) h_c(i),  i != 0,

and add h_a w_0^{-1} for each group a. Keep p_i=x_i y_i,
q_i=y_i z_i, r_i=z_i w_i and y_0. There are 4r+K generators and
relators, with total length 10r-3+2K. Eliminate p,q,r, use
h_a=w_0=y_0, and the t relations kill all y_sigma(i). Thus the
group is trivial and the exponent matrix is unimodular. Only the
h_a and w_0 have large degree; their total occurrence is O(r+K).
Genuine occurrence splitting would make every ordinary belt cubic
at linear cost once the diagram is geometric.

The mixed-sign equality h_a w_0^{-1} gives edges h_a- -- w_0-
in A and h_a+ -- w_0+ in B. The A component is a depth-two star
from w_0- through the group vertices to the z_sigma(i)+ leaves,
with its old pendant paths and doubled pendant edges. Its simple
support is a tree and accepts every prescribed opposite rotation.

After suppressing bounded subdivisions and pendant leaves, B is the
sigma cycle on its U,V rim, the spokes U_i--h_c(i)+, and the K
edges h_a+--w_0+. The index-zero part is a pendant attachment.

## Exact one-cycle contour test

In a plane embedding the sigma rim is a Jordan circle. The connected
tree of internal vertices w_0+,h_1+,...,h_K+ is disjoint from that
circle, so it lies entirely on one side. Its spokes give a plane
tree in that disk with all U_i leaves on the boundary.

The boundary order of the leaves of a plane tree is its contour
order. Rooting at w_0+, the leaves below each child h_a+ therefore
form one cyclic interval. Thus c(i), read around sigma, has exactly
one run per group. This is stronger than an arbitrary noncrossing
partition: the material edges from the group vertices to their
common hub must also fit in the same disk.

Conversely, for cyclic group intervals draw the depth-two tree with
that leaf order. This embeds B; embed A with opposite matched
rotations. The complete-disk and normal-generation argument gives
an actual S^3 diagram at O(r+K) cost. Hence this grouped construction
is geometric exactly for cyclic concatenations of K constant blocks.

For balanced sizes s=n/K, unrestricted directed coloured cycles
have at least n!/[n(s!)^K] distinct words: cyclic rotation identifies
at most n linear words. Their logarithm is
n log K-O(K log(n+1))-O(log n). The literal grouped chart admits
only (K-1)! such cyclic words at this histogram. That is insufficient
in the proposed slowly growing K regime with entropy of order
n log K. This comparison even grants the group names in advance;
it charges no additional cost for registering their names elsewhere.

There is a weaker but more robust restriction if the common hub edges
are removed. Suppose the plane chart still contains the rim and one
membership spoke from each rim occurrence to one of K actual group
vertices. Its rooted plane-map code has size O(n+K). Giving the group
vertices their registered names costs at most K! possibilities. Thus
such charts realize at most exp(O(n+K log(K+1))) coloured cycle words.
This permits group centres on both sides of the rim and arbitrary
noncrossing arrangements there. It still falls short of exp(c n log K)
when K tends to infinity slowly and K log K=o(n log K). Killing group
generators by a more complicated fixed module does not evade this
count if the membership stars themselves remain in this plane chart.

## Singleton auxiliary stars cannot hide a matching

Replace some q_i=y_i z_i by q_i=y_i a z_i and add the relator a.
In B the old y_i+--z_i- edges become two stars, with centres a-
and a+. Ignoring their mate map appears to allow a new registration.

In a genuine geometric diagram the relator a is an actual edge
joining a+ to a-. A regular neighbourhood of these two spot disks
and the joining edge strip is a disk. The relator-a germs root both
spots. The true spot identification reverses circular order, so
cutting at those germs puts the q_i germs in opposite linear orders
on the two banks of this disk. Corresponding germs can be joined by
nested disjoint arcs through the disk.

Delete the two auxiliary spots and their joining edge and install
these arcs. Every q_i becomes exactly its old y_i+--z_i- turn; all
other old turns remain. Thus a plane chart for the organized diagram
gives a plane chart for the original one. Topologically this is the
once-over alpha_a/beta_a cancellation, sliding the q_i curves over
its disk. It creates no extra old-generator crossings and costs
linearly in the a occurrences.

For K auxiliaries with singleton relators a_j, these disk
neighbourhoods are disjoint. Perform all cancellations simultaneously
at linear total cost. Splitting the matching into K trivial stars
therefore cannot repair a nonplanar original registration. The
freedom from their separate planarity is removed by the actual
auxiliary mate maps.

## A quantitative bound for K auxiliary handles

Singleton meridians are unnecessary for the following code. Suppose
the I-correspondences of the fixed-P construction are replaced by
marked q paths y_i W_i(a_1,...,a_K) z_i, where W_i are arbitrary
words in K auxiliary handles. Additional auxiliary-only relators
may be nontriangular. Suppose all turns lie in a finite-marked plane
chart of material size L, including every occurrence, and the two
old t-matching roles and bounded root/end flags remain recognizable.

The plane-map code has exp(O(L)) possibilities. Selecting and pairing
the 2K auxiliary spots, then specifying their reversing circular
offsets, costs at most (2K)! L^K additional choices. Selecting spots
and finite turn roles is included in the map marks. Since K<=L,
this extra code is exp(O(K log L)).

The supplied mate maps recover every I-correspondence. Start at an
old y endpoint, follow its q turn, and cross the known mate whenever
an auxiliary spot is reached. For an actual source this reaches
exactly its old z endpoint. Negative letters and repeated visits
cause no ambiguity. A purported code entering an auxiliary-only
cycle is not a valid source record. No unresolved ordinary old mate
is crossed in this reconstruction.

The recovered I pairs and the retained t-matching roles, bounded
end completions and root then recover P and sigma. Thus this
organizer realizes at most exp(O(L+K log L)) source orders, with
constants independent of K. It remains true without singleton
auxiliary relators, and when query paths visit the same auxiliaries
many times.

For K tending to infinity with K=o(r), size L=o(r log K) therefore
cannot retain exp(c r log K) balanced group words. One may assume
r<=L<=r log K. Then K log L=o(r log K): for K<=sqrt(r), use
K log r/r tending to zero; for K>sqrt(r), use log r/log K<=2
and K/r tending to zero. This restricts the K-auxiliary mechanism,
not diagrams whose paths cross many unresolved ordinary pairs.

## A possible structural escape

The first proof needs the membership spokes and the tree joining all
group centres to occur in the same plane chart as the permutation
rim. A different construction could retain membership in a genuinely
three-dimensional marked object instead. It must recover the same
group at every occurrence; anonymous labels from a growing palette
lose precisely the K^n entropy when forgotten.

Nontriangular auxiliary meridians need not admit the singleton local
erasure, but the K-mate-map code still applies when the transport
stays within those K handles. A different organizer must retain
unresolved ordinary registrations in its query paths, or use another
three-dimensional carrier. It needs an actual sphere certificate
whose group identifications depend on that global registration.
No cheap K-way membership transfer of this kind is proved here.

## Independent routing audit

Routing checked the contour theorem and singleton smoothing. The
common hub and group centres lie in one component of the Jordan rim
complement, so their tree contour gives the cyclic intervals. The
singleton relator strip joins the two spots into one disk and roots
both lists. Its actual reversing mate map makes the q reconnections
noncrossing and restores exactly the original I turns, without new
old-generator crossings. Distinct singleton neighbourhoods can be
chosen disjoint. This audit precedes the quantitative K-mate-map
section, whose coding argument is stated separately.
