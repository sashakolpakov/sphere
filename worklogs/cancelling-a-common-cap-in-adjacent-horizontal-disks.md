# Cancelling an actual common cap in adjacent horizontal disks

This supplies a geometric cancellation for the adjacent-time disk
system. It removes a shared class prefix, not every class between
the two requested leaves. The resulting interval still needs a
cheaper joint treatment for a lower-bound gain.

## A product-cap cancellation

Suppose two proper disks D_0,D_1 in a three-manifold contain
corresponding boundary-attached subdisks L_0,L_1. Assume there is
an embedded product L x [0,1] between these subdisks. Write
boundary(L)=J union lambda, with J and lambda arcs meeting at
their two ends. Require J x [0,1] to lie in the ambient boundary,
and the interior of lambda x [0,1] to lie in the interior.
Suppose D_i minus int(L_i) is a disk F_i attached along lambda_i.

Band D_0 to D_1 using a narrow rectangle in J x [0,1]. The two
L caps together with that band form a disk parallel, in L x I,
to the other disk on the boundary of the product ball. Push
across this ball. The remaining pieces of J x I lie on the
ambient boundary and can be removed by the corresponding
boundary isotopy. The resulting proper disk is

    F_0 union (lambda x I) union F_1,

with small collars at its two joins. Its relative class is
[D_0]-[D_1] for the coherent orientation convention. Thus the
common cap has really been cancelled. This conclusion requires
the embedded product and its actual boundary arc J; opposite
formal boundary words alone do not supply it.

If other disks avoid this product region and the two chosen
horizontal copies, the cancellation preserves their disjointness.
In the adjacent-time construction the relevant product regions
have disjoint open time intervals.

## The common prefix between two consecutive requests

Order the leaves by their planar order after opening at the rear
root arc. Choose the same-side horizontal disks throughout, as
in the adjacent-time construction. Let consecutive request runs
have labels j and k, and let a=min(j,k). Between their selected
midpoint copies the only active supports are those of j and k,
with the small transition isotopy contained in their union.

Take a slightly rounded common left-prefix region L. Its fixed
boundary arc J follows the outer rim, the unchanged class banks
for h<a, and the shared root-prefix bank. Its remaining arc
lambda follows just to the left of the a-only support corridor,
ending on the unchanged outward portion of delta_a beyond the
leaf pad. The planar tree order puts the other selected support
on the other side of L. In particular the a-only support-side
bank belongs to lambda, not to J: it is not asserted to remain
on the boundary after the switch.

Use small product collars at both endpoints of lambda, and
shrink its interior slightly into the common remainder. This
puts its open part in the interior at both endpoint times,
while its two end rails remain on the fixed boundary banks.
The remaining part of J still has the stated unchanged banks.

The class indentations with h<a make no holes in L; it is a
disk contained in both chosen horizontal component disks and
attached to their boundaries along J. None of those classes is
requested during the interval. Therefore L x I lies in the
actual remainder, misses both supports and every class ball,
and J x I lies literally on its boundary. The endpoint on the
a-strip is beyond the leaf pad so its changing inner notch
does not enter this product. The little endpoint collars are
part of the product construction, not a missing bank map.

The rear band is contained in J x I. The product-cap cancellation
removes every class-bank excursion with h<a from the adjacent
difference disk. What remains can run around the class strips
between j and k, inclusive, and along the two selected support
corridors. Those unmatched class intervals are not cancelled.

## Compatible class charts and remaining inventory

Choose a strip mesh on each notched disk A_h instead of an
arbitrary central fan. The notches have fixed depth. A line
at that depth, together with the horizontal lines through
the notch ends, divides A_h into O(b_h+1) rectangles and
bounded-size polygons. Triangulate them and take the usual
disk-product neighbourhood. Its feet, stationary segments and
outer frame still have O(b_h+1) total mesh, with absolute
constants, as required by the class-ball construction.

A horizontal arc in an unselected period now meets only O(1)
chart pieces of that class strip. Thus the remaining CLASS
inventory of one adjacent difference disk is O(1+|j-k|), with
the actual j and k notch ends included. The support-corridor
and rear-track portions have their separate inherited charts;
they are not silently identified with this class count.

The final retained horizontal root disk still has O(g) class
inventory. Summing the displayed contribution gives

    O(g + b + sum_(t<b) |j_(t+1)-j_t|).

This is an actual interval reduction of the class-bank problem.
For arbitrary words the sum can still be of order bg. A short
support-tree path does not replace this class interval. Nor is
an interval-library pointer a simultaneous physical bank map.
The full boundary intersection count, single-disk multiplicity,
and a rich family with a sublogarithmic final cost remain to be
proved.

## Independent routing review

The routing agent checked the product region against the support and
class-pad conventions. The left component of the a crosscut contains
only leaves below a in the opened planar order. The other active
root-to-leaf support therefore lies on its other side, except for the
common prefix. Rounding inside this component gives the same physical
L throughout the intervening two-support slab. The a-only bank must,
as stated, be part of lambda; only the unchanged common-prefix bank
can be put into J. Moving the lambda endpoints to the fixed outward
and prefix collars avoids both changing leaf-notch corners.

All h<a class strips are unchanged during this adjacent interval, so
their indented boundary chain supplies the literal J x I boundary
product. The product-ball push consequently cancels their two copies
without passing through a stationary arc or class foot. The disjoint
time supports retain disjointness of the full difference-disk system.
The proposed notch-strip mesh has O(b_h+1) cells and bounded horizontal
crossing count during each unselected interval. It proves the displayed
class inventory, while leaving the two corridor sides and the final
global disk to their stated separate accounting. In particular this
review does not convert an interval of many classes into a short
hierarchy route.
