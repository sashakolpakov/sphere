# A linear first disk system for every doubled leaf matching

Let T be a fixed plane trivalent tree with 2g leaves. At each leaf retain
two consecutive free dart slots. Choose an arbitrary perfect matching M
of the leaves; join each matched pair by two parallel edges a_i,b_i in
the same local slot order at both ends. Denote the resulting ribbon graph
by H_M. Its graph is cubic, with 4g-2 vertices and 6g-3 edges.

Every M gives a one-face map of genus g. Contract the tree to its disk
neighbourhood. A matched pair adds two orientable bands at two consecutive
slots at either end. Starting with one boundary component, adding this
pair adds one handle and leaves one boundary component. The unused slots
remain consecutive at their own leaves, so the argument iterates in any
order. Thus H_M has one face and genus g, independently of the matching.

There are (2g-1)!! inputs, with logarithm g log g+O(g). The parallel pairs
recover M and their deletion recovers T. A root and plane orientation
name its leaves; forgetting that root costs only O(g) readings. These are
therefore a factorial supply of the cubic sources in
[the optimal-slot note](optimal-slot-extensions-of-cubic-modular-subgroups.md).

## Actual simultaneous compression at linear cost

For each matched leaf pair, let c_i be the two-edge circle a_i followed
backwards along b_i. These g circles are embedded and mutually disjoint:
different pairs have different endpoint vertices. Their small annular
neighbourhoods in the ribbon surface are disjoint, and their total mesh
length is O(g), even for an arbitrary M.

Contract T only to describe homology. The individual old edges a_i,b_i,
closed through T, give a basis of H_1 of the genus-g surface with one
boundary component. The classes

    x_i=[a_i]-[b_i],       y_i=[a_i]

are another integral basis. The x_i are precisely the classes of c_i.
They are independent and span a primitive sublattice. Consequently their
disjoint union is nonseparating: a disconnected cut surface would give
a nonempty signed sum of their classes equal to zero. Cutting along all
g circles gives a connected genus-zero surface. On the closed source
surface, capping the new boundary curves gives a sphere.

Start with the product of the closed source surface and an interval.
Attach the g two-handles along these circles on one end and cap its
resulting sphere by a ball. This is a genus-g handlebody, with the other
source surface still its marked boundary. Its group is F_g. It costs
O(g) tetrahedra relative to the source: the product, disjoint length-two
curve collars, two-handle products and final sphere cap all have linear
boundary inventory and can be meshed by fixed local subdivisions and
cones. The untouched boundary still carries the original matching map.

Thus one WHOLE side of the desired Heegaard filling is uniformly linear
for the factorial family. No generic g log g estimate is needed for that
side, and this assertion is geometric, not merely a homology computation.

## The remaining intersection matrix has a linear signed circuit

Orient a_i,b_i from the earlier to the later leaf in the rooted cyclic
order. Up to one global intersection-sign convention,

    x_i dot x_j=0,       x_i dot y_j=delta_ij,
    y_i dot y_j=K_ij.

For different pairs, the intersections of a_i with a_j or b_j, and of
b_i with a_j or b_j, are the same signed chord crossing. They cancel
in x_i. At its own pair the two consecutive bands cross once, giving
the displayed unit pairing. The full integral intersection matrix is

    [ 0   I ]
    [-I   K ].

Let p_i<q_i be the two leaf positions of pair i. At a first endpoint
put +e_i and at a second endpoint put -e_i. Define the prefix vector

    P(r)=sum_(s<r) epsilon_s e_(i(s)).

Then the entire ith row of K is exactly

    K_i=P(q_i)-P(p_i)-e_i.                                (1)

Two interlaced pairs contribute +1 or -1 according to their order;
nested or separated pairs contribute zero. Formula (1) includes the
zero diagonal. Equivalently, if B is the signed pair-endpoint incidence
matrix and U is the strictly upper triangular all-ones matrix, then

    K=B U B^T + I.

In particular K times an arbitrary vector can be evaluated with O(g)
scalar additions and subtractions: scan the 2g endpoint occurrences,
keep their signed prefix sum, and take the two prefix values belonging
to each matched pair. All accesses are either along the fixed station
order or along one existing pair. A dense K does not itself force a
quadratic arithmetic description.

## What this supplies for a positive continuation

The geometry now asks for a complementary disjoint disk system for this
explicit linear-size handlebody while retaining its leaf matching. In
homology one can write dual isotropic classes as y_i plus combinations
of the x_j; an integral triangular half of K supplies such combinations.
That algebraic choice is not yet a collection of short disjoint curves.
In particular, the linear circuit for K does not automatically give a
linear circuit for its triangular half, an embedded carrier for the
prefix registers, or a compatible system of handle slides.

A concrete remaining opportunity is to realize the signed prefix scan
by reversible handle additions along the marked station circuit. It
would use the existing pair strips for its two endpoint accesses and
must carry the actual disjoint complementary curves, rather than just
the matrix values. A linear or sublogarithmic amortized realization of
that step would apply to the whole factorial source. No such geometric
realization is asserted here.

## A quantified medium-entropy family with complete sphere fillings

Take an even k dividing 2g and choose T with 2g/k consecutive leaf
subtrees, each having k leaves and height O(log k). Restrict M to match
only within each such subtree. The number of marked sources is exactly

    ((k-1)!!)^(2g/k),

whose logarithm is g log k-O(g). Each block is a one-face map of genus
k/2 and O(k) size. Realize its CLOSED surface in a sphere using the
[surface-map Heegaard construction](../surface-map-heegaard-embedding-cost.md),
at O(k log(k+1)) cost. Join these standard splittings along the intervening
plane-tree scaffold by connected sums at small face disks. The connecting
tree edges are bridges; in each connected-sum annulus a bridge leaves one
complementary face. Both the ambient manifolds and the surface genera
compose as prescribed. The added scaffold costs O(g).

This gives the complete marked closed-source embedding, hence the sphere
lift through the surface/extension correspondence, at

    O(g log(k+1)) total size.

It is also possible to realize H_M directly as a sphere fibre page:
add the first member of each parallel pair by a Hopf stabilization along
its path in T, then the second along the first edge. The
[short-edge insertion theorem](ribbon-expander-hopf-pages.md) gives the same
O(g log(k+1)) size, since every matching path remains inside one block.
This second construction is a PAGE construction; capping its binding by
a disk is not being assumed. The preceding connected-sum construction
is the one establishing the closed-source statement.

Choosing k near log g gives exp(Theta(g log log g)) recoverable inputs
with O(g log log g) sphere cost, strictly below the generic g log g
cost. It still gives only exponential growth in the resulting size.
The quantified target is therefore clear: retain this g log k entropy
while improving the complementary marked filling to o(g log k). The
uniform linear first disk system and the signed prefix circuit above
remain valid throughout these subfamilies.
