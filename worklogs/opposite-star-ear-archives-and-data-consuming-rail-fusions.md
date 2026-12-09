# Opposite-star ear archives admit actual rail fusions that spend their data edges

The proposed opposite-star construction has a genuine negative move. It
does restore the UV rail, but the elementary folds erase the corresponding
archive incidences. This note gives the actual edge stars and the precise
scope of that conclusion.

Start with one physical UV rail. Insert a fresh anchor a by a single-face
pillow at a dummy face UVy_0. Read r-1 other distinct sites y_i by ordinary
pair pillows at current UV daughters, always selecting a and y_i. Include
y_0 in the list and suppose r>=3. The edge Ua is still one physical edge;
its 2r-sector link alternates the selected y sites and occurrences V_i of
the true vertex V. There are r UV daughters.

## What the opposite slit actually separates

Slit the full r-leaf star on the actual Va edge, using all y_i, with fresh
receipt w. Its faces Va y_i omit U. Thus every old tetrahedron in the Ua
star remains literally present. There are now r distinct physical aV
directions. In the Ua contour, the V_i adjacent to different angular gaps
use these distinct aV directions. The single physical Vw is shared by the
two caps at every selected leaf.

The initial dummy must be included to get this exact r-direction statement.
Omitting it leaves one gap with two old U sectors; that is a separate
exception, not r fully separated directions.

## Archive the Ua star with ears

In its parameter contour disk D put the r ear triangles

    V_i y_i V_(i+1),

and triangulate the central polygon on the V_i arbitrarily. Replace the
parameter edge-star `Ua * boundary(D)` by `U*D union a*D`, copying every
actual boundary map, including its identifications. Each V_i denotes a
separate parameter occurrence. They all become the same true V, so the
new diagonals V_i V_j are genuine physical loops. Equality of their true
names does not identify those loop edges or the UV and aV directions.

For each i, the actual a-y_i edge has exactly these three tetrahedra:

    a V_i V_(i+1) y_i,
    a V_i y_i w,
    a V_(i+1) y_i w.

The last two are its opposite-star caps. Their shared Vwy_i face is an
actual boundary identification of this three-tetrahedron parameter ball.
The 3-to-2 move at a-y_i is valid, with output

    a V_i V_(i+1) w,
    y_i V_i V_(i+1) w.

Different i use disjoint tetrahedron interiors. The relative replacement
therefore works simultaneously. Its new triangle includes the private
ear loop V_i V_(i+1) and did not previously exist.

The second output tetrahedron is folded: its two faces V_i w y_i and
V_(i+1) w y_i are paired. Hence w-y_i has degree **one**, with both ends
distinct. The ear loop itself has degree **five**, not two. A diagonal
strictly inside the central V polygon has degree four. Thus the suggested
direct degree-two flattening of the V loops is unavailable at this stage.

## The actual negative fold and its payload

There is a native 2-to-1 move at the w end of the degree-one w-y_i edge.
Its adjacent second tetrahedron, across the face opposite w, is the U-ear

    U V_i V_(i+1) y_i.

The move is legal exactly while the two displayed UV directions are
distinct. It merges those directions and replaces these two tetrahedra
by a folded tetrahedron on U,w,V_i,V_(i+1). In particular **y_i disappears
from this whole added support**, and the edge w-y_i is deleted. The two
old UVy_i banks are rejoined with their original face map. Every original
tetrahedron and face at y_i is restored literally; no added tetrahedron
contains that selected site any longer.

Regard the r UV daughters as the vertices of the contour cycle, with the
i-th fold joining V_i to V_(i+1). Any proper subset of its edges is a
forest. The folds along that forest are legal in any order: their endpoints
are still in different direction components when processed. After s folds
there are exactly r-s UV directions and r-s remaining direct w-to-site
archive edges. Choosing r-1 folds restores one full UV rail and retains
only the one unspent archive edge. The last cyclic fold is illegal because
its two UV directions have already coalesced.

This is a conclusion about this explicit sequence. It does not exclude a
different archive with a separately retained passage to y_i, a replacement
using a larger support, or a different inverse.

## Costs and independent checks

Relative to the initial sphere, the anchor and reads add 2r tetrahedra,
the opposite star adds 2r, the Ua archive adds 2r-4, and the r edge flips
remove r. The folded-ear state therefore costs 5r-4 extra tetrahedra. The
r-1 rail fusions leave 4r-3 extra tetrahedra.

[The native verifier](verify_opposite_star_ear_archive.py) copies the full
boundary table for the arbitrary ear disk, checks the physical aV and UV
directions, and performs Regina's 3-to-2 and 2-to-1 moves. The completed
3-, 4-, and 6-leaf cases verify all degree statements, the full forest
fusion, rejection of the final cycle fold, and sphere recognition. They
also verify exact restoration of every original face map at each erased
target and the absence of that target from every added tetrahedron.
[Results](opposite-star-ear-archive-verification.json).

The native checks confirm the local templates; the edge-star descriptions
and the forest criterion give the all-size statements.

## Fresh proxy pages: the proxy survives the ear flips

Before the Va slit, insert a fresh h_i by a single-face pillow at each
Va y_i. This does not change the Ua star. Select one y_i occurrence and
h_i in the subsequent Va star. There are now 2r aV directions, of which
r have no U sector. Each of those empty directions has degree three,
with link triangle y_i,h_i,w.

The following actual 3-to-2 sequence keeps the path w-h_i-y_i:

1. Flip the r empty aV directions.
2. Flip all a-h_i, now of degree three.
3. Flip all a-y_i, now of degree three.
4. Flip all w-y_i, now of degree three.

After the first two stages, the private h_i pair is precisely a
single-face pillow separating the two Vwy_i banks that would otherwise
have been identified in the plain construction. After the last two
stages the local payload is the two folded tetrahedra

    w h_i V_i V_(i+1),
    y_i h_i V_i V_(i+1).

Thus both edges of the retained proxy w-h_i-y_i have degree one. The
second tetrahedron still faces the U-ear. A U-side 2-to-1 fusion would
delete h_i-y_i and break the proxy. Folding at the other end instead
transfers its archive endpoint from w to a and merges an aV direction;
it does not merge UV. This establishes a valid proxy-preserving ear
reduction, not a proxy-preserving full rail reset.

The verifier checks all four flip stages, all physical degrees, retention
of both proxy edges, and S3 in the 3-, 4-, and 6-leaf cases.

## Old indexed proxies: the exterior page is real, but adds one fold stage

There is a materially different initializer. Take disjoint neighbouring
old rim pairs y_i,h_i in the indexed join. After each primary a-to-y_i
read, pillow on the actual V-y_i edge between its new a page and the
original V-y_i-h_i face. This creates a-h_i and a Va h_i lookup without
changing Ua, UV, or the opposite index chart. Now slit Va on **only**
the h_i. There are r aV directions; no extra empty directions are needed.

After the same Ua ear archive, each a-y_i has degree three. Flipping
those edges makes a-h_i degree three, so these too can be flipped.
The resulting payload is

    w h_i V_i V_(i+1),
    y_i h_i V_i V_(i+1),

but the second tetrahedron now has genuine old exterior banks at
V-y_i-h_i. The old h_i-y_i edge is not degree one. This distinction is
visible in the full table, not just in the corner names.

The first 2-to-1 fold, at the w end of w-h_i, absorbs the second
tetrahedron. It merges the two V-y_i directions created by the secondary
pillow and replaces the archive edge w-h_i by a degree-one w-y_i. The
number of UV directions is still r. The remaining local state is the
plain folded ear from above. Its next U-side 2-to-1 merges UV and deletes
w-y_i.

Hence the indexed proxy does supply genuine outside custody during the
ear reduction. In this explicit folding sequence its record is then
transferred from h_i to y_i before being spent by the UV fusion. This
does not rule out a different replacement retaining that exterior page.
The native verifier includes the old indexed construction, both flip
stages, and the first folds, with the unchanged UV direction count
checked in all three fixture sizes.
