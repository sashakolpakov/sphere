# A one-face sphere seed with sparse dual port interlacing

There is a genus-h sphere Heegaard diagram with h alpha and h beta
curves, 2h-1 crossings and one complementary disk, in which selected
segment-side pairs on that disk's boundary each interlace at most
three other selected pairs. One may select one segment of every alpha
and every beta curve. This is stock for the proposed two-lane
enrichment, not a factorial family or a repeated-enrichment theorem.

## An alternating chain, with equally sparse inverse

Index the curves from 1 to h. Let A have one nonzero entry for each
edge of the path on these indices: its row is the odd endpoint and
its column the even endpoint. The entries may be either sign. All
other entries vanish. In particular A^2=0. Set

    M=I+A,                 M^{-1}=I-A.

Both matrices have h diagonal and h-1 off-diagonal entries. Every row
and column has at most three nonzero entries. A consistently directed
upper triangular chain would not have this property: its inverse can
be dense. The alternating orientation is essential here.

Construct the diagram by plumbing oriented annuli, one for each alpha
and beta curve. Plumb one crossing rectangle for every nonzero entry
of M. Rectangles on the same annulus are disjoint. Curves of the same
family do not meet. The bipartite incidence graph has 2h vertices and
2h-1 edges and is a tree: contracting its h diagonal edges gives the
path on h indices. Hence the plumbing is connected. Orient each beta
to make its diagonal crossing positive; the remaining signs give the
entries of A above.

The regular neighbourhood N of the core drawing has Euler
characteristic -(2h-1). Equivalently, start with the 2h annuli and
subtract one for each disk plumbing. Its core curves have intersection
matrix

    J = [ 0    M  ]
        [-M^T  0  ],

which has rank 2h and determinant one. Thus N has genus at least h.
Its nonempty boundary and Euler characteristic imply genus at most h.
Consequently it has genus h and exactly one boundary component.
Capping that component gives the promised one-face diagram. There are
2h-1 crossings, so its entire marked diagram has linear size.

Each curve family is a complete meridian system: the nondegenerate
pairing with the other family proves independence of its h homology
classes, and h disjoint independent curves on a genus-h surface cut
it to a connected planar surface. The Heegaard gluing specified by
the two systems is S^3. Indeed beta_j for odd j meets only alpha_j,
once. Slide any other beta curves off alpha_j using this primitive
pair and cancel it. These slides introduce no crossings with other
alpha curves because beta_j has none. After all odd pairs are
cancelled, each remaining even beta meets just its matching even
alpha once. Cancelling these gives the genus-zero sphere splitting.
This supplies a sphere certificate without assuming that determinant
one alone recognizes the sphere.

## The actual segment-side chord diagram

Choose one open graph edge on each alpha and on each beta curve, away
from crossings. A curve meeting only one opposite curve has a loop
edge, which is allowed. In the complementary disk each chosen edge
has two distinct side occurrences. Mark corresponding interior points
on those two sides and join them by a chord in a convex model of the
disk. Closing the chord through a small collar of its chosen edge
gives a simple dual curve. The collars for different selected edges
are disjoint.

Order the primal curves as alpha, then beta, and orient each dual
curve to intersect its own primal curve positively. It meets that
primal curve exactly once and no other primal curve. Thus the pairing
between the primal basis and these dual curves is the identity. If
C expresses the dual basis in the primal basis, J C=I, so the dual
intersection matrix is

    C^T J C = -J^{-1}.

Here these algebraic entries determine genuine endpoint interlacing.
Two straight chords meet at most once, and their collars are disjoint.
Therefore they meet exactly when their two endpoint pairs alternate;
in that case their algebraic intersection is +1 or -1. They have no
other intersections that could cancel it. The off-diagonal blocks of
-J^{-1} are, up to sign, M^{-1} and its transpose. Hence every selected
side pair interlaces at most three others. Side pairs of the same
family never interlace, and every side pair interlaces at least one
of the opposite family because the dual intersection matrix is
nondegenerate.

For completeness, the primal curves form an integral basis of the
drawing's cycle group. The connected drawing has cycle rank 2h and
retracts from N; capping its single boundary does not change H_1.
The unimodular J gives the integral basis assertion. Each selected
graph edge belongs to just its own primal curve. Deleting all 2h
selected edges therefore kills every graph cycle and leaves a
spanning tree. This is another way to see why these selected side
pairs give a full dual basis rather than arbitrary redundant ports.

## A short pair is available in either family

The selected alpha side pairs form a noncrossing matching on their
own endpoint set. Choose an innermost pair, with one interval between
its endpoints containing no other alpha endpoints. A beta pair
cannot lie completely inside this interval: it would interlace no
alpha pair, contradicting the nondegeneracy just proved. Thus every
beta endpoint inside the interval is from a pair crossing this alpha
pair. There are at most three of them. The same argument interchanging
alpha and beta gives a pair with at most three intervening selected
endpoints in either family.

This conclusion concerns the initial seed. Deleting or modifying
pairs can destroy the nondegeneracy used in this argument, so it is
not automatically an all-stage greedy selection theorem.

## Obligation for the proposed enrichment

The two-lane construction must identify its outer flags at a doubled
segment with these two actual side occurrences. If that identification
holds, the seed controls interlacing with all other selected ports.
It does not yet control which full port pairs move to separate faces
after a surgery, guarantee the required genus after arbitrary later
pairings, or complete the group certificate after discarding sites.
In particular the current paired-relator sphere certificate requires
its stated full matching; partial matching entropy alone cannot
replace missing relations.

Root proved the seed, the dual-basis calculation and the short-pair
observation. The static diagram agent independently audited all three
and checked that the two outside lane flags of a doubled selected
segment are exactly its old two side occurrences. This confirms the
port identification for the twin-insertion model. It does not prove
that the twin selector has a large admissible family; that separate
face-cycle question is treated in
[the twin-insertion note](opposite-signed-twin-insertions-on-a-one-face-seed.md).
