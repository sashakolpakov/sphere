# Linked knot tags have quadratic load in a common register

There is a quantitative obstruction to installing the cheap Farey level
link as protected source tags in the two-hub lookup register. It is an
initializer obstruction, before any reset is attempted. Its scope is
the simultaneous linked tags and their actual geometric traces; it
does not prohibit a different tagging construction or independent
changes of the linking between its components.

## The disk pages of the register

Use the notation of the [opposite-edge register](opposite-edge-subset-registers.md).
The four distinct true vertices K,z,U,b have the common radial edges
KU,Uz,Kb,bz. For every slot e_i from K to z, the actual faces
KzU and Kzb form an embedded two-triangle disk D_i. All these disks
have boundary

    B = K--U--z--b--K.

Their interiors are pairwise disjoint. These are actual disks in the
three-sphere, not disks inferred from equal vertex names. Two pages
form an embedded two-sphere. The disk pages occur in the cyclic order
of the register, and the chambers between consecutive pages are
three-balls.

One can identify this finite page system with pages of the ordinary
disk open book of an unknot. For example, cut along two pages, giving
two balls; inside either ball the remaining pages are disjoint
properly embedded disks with the same prescribed boundary subdivision.
Successive disk cuts give balls, and relative ball homeomorphisms
identify the chamber sectors with the standard ones. Thus the
complement of B has a continuous circle-valued angular coordinate,
with the specified pages as angle fibres. No quantitative triangulation
claim is needed for this coordinate.

Choose p distinct designated source pages. Reparameterize angle so
they have coordinates 0,1,...,p-1 in the circle of circumference p.
Other pages may lie between them.

## Pairwise linking forces quadratic total angular range

Let C_0,...,C_(p-1) be pairwise disjoint embedded closed curves,
disjoint from B, such that C_i meets designated page i. Assume

    linking(C_i,C_j) != 0 for every i != j.

Write I_i for the angular image of C_i. It is a closed connected arc,
or the entire circle. Write ell_i for its angular length, using p for
the entire circle. If I_i and I_j were disjoint, two pages between
them would form a splitting sphere for the two curves. Their linking
number would then be zero. Hence all the I_i intersect pairwise.

For each pair choose a common angle. Going from i and j to that angle
inside their respective arcs proves

    dist_cyclic(i,j) <= ell_i + ell_j.

The sum of the circular distances over unordered pairs is
p^3/8 for even p, and p(p^2-1)/8 for odd p. Therefore

    sum_i ell_i >= p^2/8.                                    (1)

The slightly stronger exact expression follows by dividing the
distance sum by p-1; the weaker uniform bound is enough here.

Put the curves in general position with respect to the page interiors.
An arc of angular length ell_i contains at least ell_i-1 designated
integer angles. For each such angle there is an actual intersection
with that page. Consequently the total number J of page intersections
satisfies

    J >= p^2/8 - p.                                          (2)

If the designated contact was initially a tangency or a short arc in
a page, a small generic displacement can keep the contact in an
arbitrarily small angular interval about that page. This changes the
linear error in (2), not its quadratic term. The same proof also
applies to curves whose prescribed contacts lie in such small intervals.

## Why the positive Farey level link is covered

The product-level version of the [Farey sphere](../farey-sphere-presentations.md)
keeps its level tori disjoint. Choose one positively oriented slope
loop on each of p successive positive levels, and move it a small
distance within that level if necessary. These are disjoint curves
at linear total mesh cost. Their pairwise linking numbers are nonzero.

Indeed cap the inner end of the product with a solid torus having
meridian u, and the outer end with meridian v. For an inner curve of
slope a u+b v and an outer curve of slope c u+d v, its inner homology
class is b times the inner core. The outer curve links that core c
times, up to the common orientation convention. The linking number
is therefore +/-bc. The positive Farey slopes have b,c>0.

Any simultaneous ambient transport of this linked family into the
common lookup register, making its i-th component a source contact at
the i-th designated page, must obey (2). The earlier linear-size
carrier does not furnish a linear-size register-compatible trace.

For a finite-colour triangulated realization in which the disk pages
are subcomplexes and the marker link is an edge subcomplex transverse
to their interiors, each crossing requires its own vertex away from
B. Distinct pages meet only on B and the link is disjoint from B,
so a crossing vertex cannot account for different pages. An embedded
link also cannot visit that vertex repeatedly. Hence O(N) vertices
allow only O(N) such crossings in an N-tetrahedron mesh, and (2)
forces N=Omega(p^2). Equivalently, a bounded number of ordinary normal
marker segments per parameter cell gives the same bound.

Arbitrary large normal weights, unrecorded smoothings through a shared
vertex, or a free choice of the pairing of loop germs are not finite
marks of this kind. They need their own inverse accounting. The result
also does not apply after changing the mutual linking numbers while
preserving only the individual knot types. Such a change is a different
geometric construction whose cost has not been supplied.

This leaves the [anonymous higher-arity bucket target](unordered-receipt-buckets-and-the-startup-threshold.md)
open. It explains why simply importing the existing linked Farey
markers does not complete the eight-tetrahedron receipt inverse.

## Independent review

The words agent independently checked the angular-image argument,
including whole-circle images, the cyclic-distance sum, the generic
crossing count, and the exclusion of curves through the binding without
paid smoothing data. The review confirms the simultaneous linked-tag
scope; it does not extend the result to individually knotted loops
meeting a common vertex.
