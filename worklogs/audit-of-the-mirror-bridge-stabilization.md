# Mirror-bridge stabilization: actual boundary and full face-order inverse

This audits a positive transfer from a marked ribbon host to a genuine
closed-source sphere extension. It avoids any requirement that the
ribbon surface's boundary knot bound a disk in the host.

## Forward construction

Let H be a rooted trivalent one-face map of genus g. Suppose a
triangulated S3 with t tetrahedra contains its embedded oriented ribbon
neighbourhood U, with the graph and its original vertices finitely
marked. A derived regular neighbourhood can make U a subcomplex with
linear total cost. U has genus g and one boundary component.

Its three-dimensional regular neighbourhood is the product U times I,
with rounded boundary. This follows from orientability and the normal
line orientation in the oriented ambient three-manifold. Its boundary
is a closed embedded surface of genus 2g, regardless of how U is knotted.
The boundary contains one copy of H on each horizontal sheet. The two
rotations are opposite when read using the boundary orientation.

The complement of H on each horizontal U sheet is its characteristic
face annulus. The two face annuli join through boundary(U) times I.
Their union is one actual annulus, with boundary walks on the two H
copies. To avoid singular boundary-walk language, first take small
regular neighbourhoods of these two copies in the closed surface.
The intervening complement is an ordinary embedded annulus. Restore
the short edge collars after drawing the arc below.

Subdivide the same chosen rooted edge once on each copy. Join these
midpoints by a simple arc across the annulus, using the chosen root-side
corner at each end. A proper crosscut between the two annulus boundary
components cuts it to a disk. The resulting map Hhat consists precisely
of H, its mirror, and this single bridge, with the two root edges
subdivided at the bridge ends. Its complement is one disk.

For V(H)=4g-2 and E(H)=6g-3,

    V(Hhat)=2V(H)+2=8g-2,
    E(Hhat)=2E(H)+3=12g-3.

It is trivalent and has one face on genus 2g, exactly the corresponding
modular source stratum. The new bridge rotation is determined by the
root-side corner, not by an unpriced choice at a distant endpoint.

## Cost and the true source completion

A fixed derived neighbourhood construction costs O(t). The annulus has
an O(t+g) characteristic chart, and a crosscut can be drawn and meshed
at O(t+g) cost. Thus the closed surface and its marked Hhat subdivision
are physically present in S3 at O(t+g) total size.

Replace its disk face chart by the canonical fan chart if needed. The
old and new characteristic disks, and their possibly different boundary
subdivisions, are bridged by the disk-times-interval construction on
both sides. Its cost is linear in their sizes; no common overlay of
all diagonals is required. The source edge-midpoint and face-fan
three-colouring can therefore be installed at the same cost.

The [closed-surface/separate-return construction](universal-involution-first-return-sphere-extensions.md)
now applies: extend the surface colouring, cone the surrounding cell
boundaries to the fourth colour, and connect the full anchor by its
marked-return-preserving dipole cancellations. This gives a TRUE sphere
extension of the stabilized source, of size O(t+g). The complementary
pieces of the closed surface need not both be handlebodies. No such
extra hypothesis is used by the surface-to-extension construction.

## Recovering H from the stabilized source

Mark the new bridge and one of its sides. Delete the bridge, retain the
chosen component, and suppress its degree-two midpoint. The original H
and its rooted edge are recovered. A direction or root-side convention
uses only a finite flag.

Even if the bridge is not explicitly marked, there are only O(g) edge
choices in Hhat and two component choices after deleting a candidate
bridge. Each valid choice determines at most finitely many rooted
oriented readings of H. Therefore this stabilization has polynomial,
not factorial, multiplicity on the original rooted source maps.

On an uncoloured extension, the usual finite colour choices, retained
slot subset and root flag cost exp(O(t+g)). No historical map or edge
permutation is needed in addition.

## Reverse transfer to a ball tangle, preserving FULL face order

Start instead with an extension of the stabilized source. The audited
extension-to-ambient-surface construction gives a closed embedded surface
carrying Hhat, with linear overhead in the extension size. Select one
half H as above and take its surface regular neighbourhood U. This is
an embedded genus-g surface with one boundary circle, carrying H and
its original rotations, at linear cost.

There are two versions of the subsequent tangle inverse, and their
endpoint orders must be distinguished.

If one first contracts a spanning tree T in H, its core B has 2g edges.
Drawing the dual of B and drilling its vertex disk gives the cotree
matching in the face order of H WITH THE TREE DARTS ERASED. A plane-tree
expansion code recovers H with exp(O(g)) ambiguity, so this is adequate
when that additional code is allowed. It is not literally the full
original edge pairing.

For the full pairing, skip tree contraction. Draw the ordinary
one-vertex cellular dual H* directly in U. Its vertex lies in the
annular characteristic face. Draw a fan to every original edge-side
port in that boundary order, leaving the annulus hole in a single fan
sector. Cross each original edge once to connect its two dual legs.
This is the usual dual drawing with its puncture placed off the graph.
Its one vertex has cyclic order exactly the FULL face order of H,
and its edges pair exactly the two occurrences of every original edge.
The graph need not be a spine of U: it has the additional disk faces
corresponding to the old vertices, which cause no difficulty.

The fan and all crossings have O(t+g) total chart complexity. Insert a
fresh product collar of the marked surface and take a small ball
neighbourhood of the dual vertex disk. Its complement in S3 is a ball.
The trimmed dual edges are disjoint proper arcs in that ball; their
endpoints lie on the charged circle in the full prescribed order.
This is precisely the
[disk-neighbourhood ball-tangle construction](two-bank-matching-hosts-without-a-ribbon-cap.md),
applied to H* rather than to an assumed planar picture of the pairing.

Thus the stabilization has a linear geometric inverse to a ball tangle
carrying the complete source pairing. The only choice affecting the
numbering is the usual cyclic root and orientation, at most linear
in the number of original darts. Knotting of the proper arcs is allowed.

## What this establishes

A cheap marked ribbon host for H gives a cheap genuine separate-return
extension for the explicit doubled-genus source Hhat, and such an
extension returns a cheap ordered ball tangle for H. All the transfers
retain actual endpoint orders at linear cost and exponential-or-smaller
marking ambiguity. The construction does not itself improve the cost
of finding the initial ribbon host, so a superexponential lower-bound
gain still requires that geometric saving.
