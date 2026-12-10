# Different four-cycle banks: compatible walls and a factorial closed family

The two cheap excursion halves can use DIFFERENT pairings of their
stationary sheets. Their common wall charts still agree literally.
This produces factorially many registered linear-size handlebodies
whose two end pages have genus one. A particular wall rotation makes
both pages planar, so they can actually be capped at linear cost. The
resulting closed manifolds are

    #^(k/2-1)(S^1 x S^2) # RP^3,

not spheres. Thus the registration is real, but this direct cap leaves
a precisely identified nonabelian defect.

The geometric input is the literal outer-bridge chart of
[the cheap halves](two-cheap-braid-halves-have-a-wall-reflection-kernel.md),
including its signed reflection and minimal-word co-cores. We keep its
actual wall slots. No primitive-page assertion is used.

## Two different stationary permutations

Let k=2n. On a tagged set of k sites choose fixed-point-free involutions
alpha,beta such that their two-coloured union is one alternating
Hamilton cycle. The two-edge cycle is allowed when k=2. Introduce
sheet names X_x,E_x and define

    C_i(E_x)=X_x,     C_i(X_x)=E_(i x),    i=alpha,beta.       (1)

Each C_i consists of n alternating four-cycles. Let Y be any full
k-cycle on the X tags, extended by the identity on E. Write W_E for
the corresponding permutation of E, fixing X. Then, for BOTH i,

    C_i W_E = Y C_i.                                        (2)

This follows separately on X and E from (1). In particular it does
not require alpha=beta or a stationary full cycle. The cheap
excursions have terminal permutations

    A'=Y^-1 C_alpha Y,
    B'=W_E C_beta W_E^-1,

and (2) gives A'B'=C_alpha C_beta. The entry-to-exit correspondence
is C_i^-1(X_x)=E_x on either side. Consequently the X wall has its
same Y^-1 boundary order, the E wall its same Y order, and the two
halves glue by the original bottom and top tags. Merely matching the
numbers of wall components would not establish this assertion.

Use a minimal transposition word for Y, for example a star word. Its
k-1 lifted bridge co-cores cut each half into the n initial balls.
The incidence graph is the transposition tree with sites identified
in alpha-pairs or beta-pairs. It is connected, with n vertices and
k-1 edges, hence has rank n. Each half is therefore a genus-n
handlebody. The literal outer bridges and their cut-ball charts have
O(k) cells in total. Gluing the two halves along their two wall disks
D_X,D_E yields a genus-(k+1) handlebody.

## End-page graphs and a factorial connected-top subfamily

There is one initial end disk for each alpha-pair on the A side and
one for each beta-pair on the B side. The bottom f_x and g_x bands
both join the alpha-block of x to the beta-block of x. The page graph
is thus the doubled alternating clock. It is connected, with k
vertices and 2k edges.

Without a wall rotation, C_alpha C_beta restricts to beta on X and
alpha on E. It has k boundary cycles. The bottom page has Euler
characteristic -k and hence genus one, with k cuffs.

At the top, f'_x joins the alpha-block of Yx to the beta-block of x.
The band g'_(Yx) has the same endpoints. Thus the top is connected
exactly when the pairings Y^-1 alpha Y and beta have connected union.
If connected, it too has genus one and k cuffs. If that union has h
components, its doubled-cycle components each have genus one.

An explicit large family avoids a connectivity selection: among the
FULL k-cycles Y, impose

    Y^n=alpha.                                              (3)

Every such Y commutes with alpha, so the top clock stays connected.
Fullness is an explicit hypothesis: the power equation alone does
not imply it (alpha itself is another root when n is odd). The number
of FULL roots is exactly

    2^(n-1) (n-1)! .                                        (4)

To count them, cyclically order the n alpha-orbits and choose the
binary transitions between successive orbits. Their total parity
must be odd; this leaves 2^(n-1) choices for each of (n-1)! orbit
orders. Conversely the resulting full cycle has nth power alpha.

Retain the actual bottom two-coloured clock and the marked D_X disk.
Its slot perimeter reads Y relative to that clock. The clock has
only O(k) colour-preserving dihedral symmetries, so (4) gives
exp(Theta(k log k)) distinct registered outputs up to an O(k) loss.
The roles are a fixed finite palette on O(k) cells; numerical site
names are not required. This is a statement about the marked objects,
not about an unmarked handlebody homeomorphism type.

## The groupoid spine, including its cap obstruction

The [bottom-disk/wall product proof](bottom-disk-wall-products-in-the-cheap-halves.md)
extends to these multiple end disks. Put

    Sigma_A = D_X union (all A bottom disks).

Every bridge co-core intersects Sigma_A in its single D_X chord.
Cutting the chords gives k slot regions, each containing one bottom
slot. The two regions belonging to an alpha-pair join its end disk;
the result is n disks, one in each cut ball. Reversing the handles
proves the regular-neighbourhood/product description of this pair.
The B side is identical.

Choose the same fan in D_X for the two halves. After collapsing the
fan to one hub, their union has the following genuine graph spine:
one vertex for every A or B bottom disk, a common hub, and spokes
A_x,B_x from the hub to the indicated end disk. There are k end
vertices and 2k spokes, so this graph has rank k. The other disk
gluing D_E adds one handle, with a letter t after choosing its legs.
The signed reflected wall chart identifies the E access groupoid
paths with the corresponding X paths. Hence, up to reversing all
path conventions consistently, the bottom bands are

    f_x = A_x^-1 B_x,
    g_x = A_x^-1 t B_(P x),                                 (5)

when D_E is rotated by P. The displayed A_x,B_x are actual spokes
with different endpoints, not independent based loops. Formula (5)
is a graph-of-spaces/groupoid formula.

For P=id, each doubled bigon is a conjugate of the SAME stable wall
letter t. The remaining clock cycle uses each alpha-pair loop and
each beta-pair loop once in the common-hub spine. This word is
primitive (a letter occurring once can be solved for), and is
independent of t. The bottom page therefore has H_1 image of rank
exactly two, although it and the ambient handlebody both have group
rank k+1. Normally killing that entire page gives F_(k-1).

More generally, assume the bottom page is connected. Coning its
whole graph makes all end vertices one vertex. Its f relations
identify A_x=B_x. Put u_x=A_x^-1=B_x^-1 after choosing a base path
between the hub and the cone vertex. The g relations then become

    u_(P x)=u_x t,     u_0=1.                               (6)

The normalization u_0=1 is a spanning-tree gauge between the hub and
the cone vertex. It is not a further relation. If P has d cycles of
lengths l_1,...,l_d, propagation around those cycles gives

    pi_1(W) / <<image pi_1(F_bottom)>>
        = F_(d-1) * C_gcd(l_1,...,l_d).                     (7)

There is no residual alpha/beta relation: their original role was to
specify which spokes had common end vertices, and those end vertices
were all coned. Connectivity is essential to this statement.

## A constructive planar closure at P=alpha

Keep (3), and rotate D_E by P=alpha=Y^n. On sheets let sigma act by P
on E and trivially on X. The incoming branch factors are

    C_alpha, sigma^-1 C_beta sigma.

Their product restricts to P^-1 beta on X and alpha P on E.
At P=alpha the E restriction is the identity, and alpha beta has
exactly two cycles because the alpha/beta clock is Hamiltonian.
The boundary therefore has k+2 circles. The bottom f-bands already
form the connected clock, so the bottom page is connected. With
Euler characteristic -k it is PLANAR.

P commutes with Y. Directly on X and E, the outgoing factors

    Y^-1 C_alpha Y,
    sigma^-1 W_E C_beta W_E^-1 sigma

have the SAME product. The top f'-bands are connected because Y
commutes with alpha. Thus the top page too is planar, with k+2 cuffs.
These calculations retain the entire bottom and top station tables.

The planar-page cap has a literal linear triangulation. Cap each
boundary circle of the already triangulated F_bottom by a private
disk, then cone the resulting triangulated sphere to obtain a ball
B. The sum of the cuff lengths and the size of F_bottom are O(k),
so this costs O(k). Glue the F_bottom portion of boundary B to W
using its EXISTING face maps. The exposed cap disks join through the
side annuli to cap F_top, leaving one sphere boundary. Cone that
sphere with another ball. This is a closed orientable O(k)-cell
manifold, retaining all marked source material. No permutation of
cuff labels is selected or supplied for free.

Van Kampen gives exactly (7), since the first ball kills the incoming
image and the last sphere cap adds no group relation. Here P has n
two-cycles, so the closed group is F_(n-1)*C_2. Prime decomposition,
the Poincare theorem and the spherical classification identify the
closed manifold as

    #^(n-1)(S^1 x S^2) # RP^3.

The requisite group-to-prime facts are summarized in
[Aschenbrenner--Friedl--Wilton, 3-Manifold Groups](https://friedl.app.uni-regensburg.de/papers/3-manifold-groups-v3.pdf).
This special group has no lens-space ambiguity: the only orientable
spherical manifold with group C_2 is RP^3.

Thus factorial registration and cheap complete boundary charts coexist
here. The failure of the direct cap is a free rank n-1 plus one order-2
factor, not an unpriced permutation in these particular caps. Removing
that defect while retaining the clock/Y inverse is a separate task.

## Counting ordinary triangulations of the closed manifold

The caps embed the old charts. Before coning, take one centre vertex
in each bottom A or B disk and draw the cores of the f-bands between
these centres, marking their crossing vertices on the perimeter of
D_X. The arcs in each end disk form a star. These choices and a
compatible triangulation cost O(k) in total. In the resulting closed
table use four vertex roles (ordinary, A-centre, B-centre, slot), one
edge bit for the f-cores and one triangle bit for D_X.

The f-paths through the slots recover the sites. Two sites sharing an
A-centre are alpha-partners, and sharing a B-centre gives beta-partners.
Following the marked disk boundary gives the cyclic successor Y or
its inverse. A chosen site determines an isomorphism of the recovered
two-coloured alternating clock with the fixed clock, since its two
incident colours are distinguished. Thus a valid decoration has at
most 2k input roots. No site carries a numerical label.

A closed table with N tetrahedra has at most 4N vertices, 6N edges
and 2N triangles. There are at most 2^(16N) decorations of the types
above. Fix an absolute C so that all the constructions have N <= Ck.
At each n, the number of pairwise non-isomorphic uncoloured
triangulations of the **same** closed manifold M_n with at most Ck
tetrahedra is consequently at least

    2^(n-1) (n-1)! / (2k * 2^(16Ck)) = exp(n log n - O(n)).

Some single tetrahedron count in this range achieves this bound up to
another factor Ck. The homeomorphism type M_n varies with n.

## Optional common spare

A singleton wall can be retained by inserting one common spare o just
AFTER a chosen X site in one C_alpha cycle and in one C_beta cycle.
Leave every C_i(E_x)=X_x unchanged. Both Y and W_E fix o, so (2) and
the common entry/exit labels still hold. The spare is in an actual
chosen end disk on each side and supplies an inactive connector.
It is not an independent new stationary cycle.

Without rotation this adds a third wall disk and one bottom graph
edge: W has genus k+2, while each connected end page has genus two
and k-1 cuffs. The clean planar closure above uses NO spare. A spare
inserted elsewhere, or a different placement after wall rotation,
requires its own boundary-cycle calculation.

## Verification scope

[The permutation verifier](verify_paired_four_cycle_banks.py) checks
the two-sided wall identity, the literal incoming and outgoing
products, actual ribbon-map components and boundary cycles, the root
count (4), and the planar P=alpha specialization. Its free-group
propagation check verifies (6) and the residual cyclic relations.
It does not replace the relative co-core proof or run a 3-manifold
census. [Recorded output](paired-four-cycle-bank-verification.json)
