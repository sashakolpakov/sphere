# Two-bank matching hosts without capping the combined ribbon surface

This is a positive construction for a marked matching, not a claim that the
entire closed modular source surface embeds in the resulting sphere.

Let a matching of (2m) ordered points on a circle be partitioned into two
banks. For each bank attach orientable bands for its pairs to a disk with the
same ordered rim, and let (h_+,h_-) be the genera of these two ribbon
surfaces. There is a triangulated (S^3) with the rim circle and all matching
arcs as a finitely coloured edge subcomplex, of size
\[
 O\bigl(m+h_+\log(h_++1)+h_-\log(h_-+1)\bigr).
\]
The interiors of the two banks lie in opposite balls. No knot type of the
arcs is prescribed. Forgetting the bounded colours costs exponentially in
the output size, and the recovered cyclic matching loses at most (4m)
numberings.

## One bank as an actual ball tangle

Start with its parameter disk (D) and attached band rectangles. Cap every
boundary component of the resulting surface in its characteristic disk.
The resulting closed genus-(h) surface has a cellulation of size (O(m)).
Include the full original (D), its rim, and each band core as marked
subcomplexes after a bounded subdivision. Empty feet belonging to the other
bank remain marked rim sites and add only (O(m)) cells.

Apply the proved [surface-map Heegaard embedding construction](../surface-map-heegaard-embedding-cost.md)
to this entire surface map. It gives an actual (S^3), with this surface
and all marks embedded, using (O(m+h\log(h+1))) tetrahedra. The mapping
class used to place the surface need not preserve either of the reference
handlebodies; this is harmless because both sides of the new surface chart
are supplied by that construction.

Insert a fresh product collar of the final marked surface, triangulating
each prism by a bounded template. This costs (O(m)) because the final
surface chart has (O(m)) triangles, independently of the degrees of its
edges in the older layered three-dimensional chart. Take a small closed
regular neighbourhood of the *original disk* (D), not of the whole
ribbon surface, inside this new product collar. It is a ball, and its complementary closure is a ball
by PL Schoenflies. Near the rim the neighbourhood has the local chart of
a rounded (D\times[-1,1]). The band cores exit through the middle circle
of its lateral annulus, in precisely the original cyclic order. The
trimmed cores are disjoint proper arcs in the complementary ball.

A fixed derived subdivision, with the middle circle included in the
rim chart, makes this neighbourhood and complementary ball subcomplexes.
The total size remains linear in the existing triangulation. There is no
search for a normal separating sphere: the sphere is the explicitly
constructed boundary of a regular neighbourhood of the already marked
disk. Its chart has (O(m)) triangles because (D) does. This also gives
two boundary disks separated by the required marked circle.

## Gluing the two banks

Both ball boundaries carry the same (2m)-site cyclic circle, but their
two disk charts can differ. On each disk attach a product transition from
its actual triangulation to the same cone fan on its rim. One can realize
this transition by coning the boundary of the parameter disk times an
interval; its size is linear in the two disk charts. Gluing at the marked
circle respects the actual product side chart. Hence the two balls have
matching triangulated sphere boundaries at (O(m)) additional cost.

Glue them by an orientation-reversing boundary homeomorphism matching the
ordered rim sites. The result is (S^3). Every matching endpoint belongs
to exactly one bank, so the two arc systems remain disjoint, and their
union with the circle recovers the entire matching. If the bank label is
irrelevant it can be forgotten as well.

## Scope of the construction

The combined disk-and-band surface may have a knotted boundary. Nothing
in the construction caps that boundary by an embedded disk, so it does
not establish a sphere extension of the prescribed closed three-colour
surface or preserve its separate first returns. Its positive output is
the marked cyclic matching itself, which already suffices for a sphere
count if a family has entropy larger than the displayed cost.

For the unrestricted fixed-genus bank families, tree--cotree encoding
gives at most
\[
 \exp O\bigl(m+h_+\log(h_++1)+h_-\log(h_-+1)\bigr)
\]
matching types. Thus this construction does not by itself give a
superexponential lower bound. A useful next improvement would have to
share geometric work between the two bank fillings or exploit a richer
mark that does not force an equally expensive independent bank chart.

The construction uses the already audited surface-map embedding theorem;
its modular flip input is Disarlo--Parlier, [Theorems 4.3 and 4.11](https://arxiv.org/pdf/1411.4285v1).
It is independent of the proposed cap for the combined ribbon boundary.
