# Two direct strips give a primitive page for transverse paired banks

Let k=2n with n≥2. Let P, α and β be fixed-point-free involutions on
the k active tags. Assume that each of the two-coloured unions α∪P
and β∪P is one alternating Hamiltonian cycle. Let Y be ANY full
k-cycle satisfying Y^n=P. The two-wall cheap handlebody then has an
actual primitive boundary face obtained using only two direct
inactive strips. Its chart and the entire marked handlebody have
O(k) cells.

The construction retains one g band per P-pair on each time end and
deletes one f band on each end. This distribution is different from
keeping all f bands and deleting two g bands. Both end portions of
the new face are connected and have free rank n; joining them by the
two strips gives the required rank k+1. No assertion that either
portion is planar, or that its registered sphere host is free, is
used.

## The physical bands and the selection

Use the no-spare paired-bank construction and its
[actual common-wall spine](paired-four-cycle-banks-and-a-factorial-projective-sum-family.md#the-groupoid-spine-including-its-cap-obstruction).
There is one end vertex for each α-pair and β-pair, a common hub O,
spokes a_x:A_[x]→O and b_x:B_[x]→O, and one loop t at O. Its rank
is k+1. The boundary paths in this physical frame are

    f_x       = a_x b_x^(-1),
    g_x       = a_x t b_(Px)^(-1),
    f′_x      = a_(Yx) b_x^(-1),
    g′_(Yx)   = a_(Yx) t b_(Px)^(-1).

Every stationary end disk comes from one four-cycle. The inactive
exterior E rail on the A side and the reflected inactive X rail on
the B side join that disk to its corresponding disk at the other
time end, with zero co-core word. The strips are parts of the actual
boundary chart; they are unaffected by the separate E-wall rotation.

Set

    S={0,Y0,…,Y^(n−1)0},       x_*=Y^(n−1)0.

Thus S is a transversal of the P-pairs, Px_*=Y^(-1)0, and
Yx_*=P0. Keep:

* every bottom f_x except f_(P0);
* every top f′_x except f′_0;
* bottom g_x and top g′_(Yx) for every x∈S;
* the inactive strip at A_[0] and the inactive strip at B_[0].

Retain all end disks. A regular neighbourhood in ∂W of these actual
bands, disks and strips is the desired face F. The two strips lie in
different halves and have disjoint interiors. Their foot intervals
can be separated from adjacent selected bands within the existing
end-disk collars. Each four-cycle disk has boundedly many such feet,
so the simultaneous collar refinement costs O(k) in total. No new
matching of feet is specified.

## Connectivity and the rank without hidden end-disk loss

Split the band paths at central access points O_x on the bottom and
O′_x on the top. Folding coincident initial or final spoke segments
gives the following useful description of each selected graph.

The bottom has every b_x spoke, every a_x except a_(P0), and one
oriented t edge O_x→O_(Px) for x∈S. Its b-spokes and t edges form
the β∪P Hamiltonian circle after suppressing the B end vertices.
They connect all its central access points. The A disk whose
a_(P0) spoke was omitted still has a_(αP0); every other A disk
retains both spokes. Thus the bottom is connected and no A or B
end disk disappears.

The top has every a_(Yx) spoke, every b_x except b_0, and one
t edge O′_x→O′_(Px) for x∈S. Its a-spokes and t edges form the
Hamiltonian circle for

    α′=Y^(-1)αY,       P.

This circle is the Y^(-1)-image of α∪P, since Y commutes with P.
The B disk missing b_0 remains attached by b_(β0), and all other
end disks retain their spokes. The top is consequently connected
as well.

Each portion has k end disks and k+n−1 selected bands, hence free
rank n. The two actual strips join the portions and add one more
independent cycle. Therefore

    rank π₁(F)=n+n+1=k+1.

Equivalently the complete graph has 2k end vertices and 3k edges.
This calculation uses the actual boundary bands before the spoke
folds; those folds are only a way to inspect the inclusion map.

## A fold proof of the primitive property

First use the B strip. For every tag x with both b_x copies present,
an identified B end disk folds its equal b_x spokes and gives

    B_x: O_x=O′_x.

The chosen strip starts this at x=β0, whose b copies are present.
The selected t edges have the SAME orientation on both pages.
Thus B_x propagates to B_(Px), using the positive t edges if x∈S
and their inverses if x∉S. Equal b spokes propagate it across every
β edge except the edge {0,β0}, where the top b_0 is absent. The
β∪P Hamiltonian circle with that single β edge deleted is a
connected spanning path. Hence B_x holds for EVERY tag x,
including 0 by propagation along its P edge.

Now use the A strip and write

    A_x: O_(Yx)=O′_x.

It starts at x=Y^(-1)0=Px_*, using the two a_0 spokes. Propagation
across α′ is available except on its edge incident with x_*: the
sole absent bottom a-spoke is a_(P0)=a_(Yx_*). To propagate A_x
across P, compare the bottom t edge at Yx with the top t edge at x.
Their orientations agree exactly when x and Yx are both in S or
both outside S. In the first case fold positive t edges; in the
second case fold their inverses. Membership changes only at x_*
and Px_*, so the only unavailable P edge is {x_*,Px_*}.

The available α′ and P propagations therefore contain the
Hamiltonian α′∪P circle with the vertex x_* deleted. This is a
connected path containing the starting tag Px_*. It follows that
A_x holds for all x≠x_*.

Combining the A and B relations gives O_x=O_(Yx) for every
x≠x_*. These are all the edges of the full Y cycle except one,
so all bottom and top central access points merge. Every ambient
spoke is still represented: a_(P0) is present on top, b_0 is
present on the bottom, and all other a and b labels occur on both
pages. The t label occurs as well. Equal spokes then fold the two
copies of each end vertex, and the final labelled graph is exactly
the ambient common-wall spine.

Thus π₁(F)→π₁(W) is onto. Both are free groups of rank k+1, so it
is an isomorphism. The already established
[boundary-product recognition](a-boundary-product-and-sphere-fillings-for-fixed-power-roots.md)
applies to this ACTUAL boundary subsurface. Hence W is a product
on F, with the complementary page and vertical cuff collars. No
algebraic basis change is being substituted for an embedded page.

Two direct strips are minimal in this setup: the
[end-disk criterion](which-end-disks-must-be-connected-in-a-primitive-page.md)
requires one in the sole A orbit class and one in the sole B orbit
class. The two Hamiltonian hypotheses imply precisely those two
transitivity statements. The theorem attains that lower bound with
the correct free rank, not merely with a surjective larger page.

## A factorial source and the remaining host charge

There is a fixed-bank factorial family. Take n odd, number the tags
modulo 2n, and set

    α=(0 1)(2 3)…(2n−2 2n−1),
    β=(1 2)(3 4)…(2n−1 0),
    P(x)=x+n.

Both α∪P and β∪P are Hamiltonian, as checked in the
[antipodal stationary-bank construction](one-connector-surjection-for-paired-stationary-banks.md#an-explicit-factorial-family-with-fixed-stationary-banks-and-wall-rotation).
The number of full roots Y^n=P is

    2^(n−1)(n−1)!.

All of them now have the two-strip primitive face above in their
linear-size marked W. The old bottom α/β clock and the actual D_X
perimeter still read Y, with only O(k) clock symmetries and a fixed
finite role palette. Selecting F does not delete any old source
cells: the omitted bands are omitted only from F.

For any actual S³ host of the registered ribbon surface F, of size
H(F), double W across its complementary page and substitute that
double for the hosted regular neighbourhood of F. Matching the
named band rectangles, end disks and cuff collars costs the sum
of the two supplied charts. This gives an actual sphere containing
the original root record at cost

    O(k+H(F)).

The improvement proved here is the two-strip primitive boundary
certificate for the entire factorial source. The two selected end
portions have rank n and retain their literal ribbon orders. A
uniform subentropy bound for H(F), or a large fibre of a genuinely
fixed inexpensive registered F, is still required for a
superexponential sphere lower bound. Neither follows merely from
the number of connectors.
