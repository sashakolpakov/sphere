# Direct mirror slits and a persistent edge carrying their receipts

In the four-coloured initial join in
[the polygonal slit construction](polygonal-link-slits.md), U is the
working true vertex, V is the fixed readout vertex of the same colour,
and K,H are the two true vertices of the other suspension colour.
The ordered eligible stations have colour zero. Their original
K-link occurrences also lie in the V reference chart.

## The temporary working-pole switches can cancel exactly

Consider a write whose two old station representatives in the K-link
each have just one triangular KU contact. The four-cell digon along
their two-edge path in that link, followed by its immediate refund,
switches the two old contact face pairings. In fact the two cones,
once flattened, join each old flank of one contact to a flank of the
other; the bipartition specifies the crosswise reconnection.
All four old tetrahedra are retained.

The middle split in the U-link cuts only the old flanks of the chosen
exterior path eta. It uses neither of the switched K-contact faces.
The joined station in the K-link has precisely the two switched
KU contacts. The middle split places them at different U daughters.
The [final refunded digon](refunded-digon-hub-mergers.md) must switch
these two face pairings back. Thus the only changed old adjacencies in
the final table are the cuts along eta. The new two U cones, on the
same cap triangulation, attach to its same two banks.

Equivalently one can perform the old endpoint-merging slit at U along
the OPEN path eta directly. Its endpoints have distinct true names
before the write; its two cones join them and give the indicated
single physical U-to-station contact. The intermediate physical
directions split as prescribed by that slit. This direct construction
also applies without a preliminary template at K. If eta avoids K,
it leaves the old K-link face pairings intact, hence retains one old
KU contact per original station representative when that invariant
holds initially. For a fixed actual eta and cap, choosing a different
K-side representative with the same physical U contact conveys no
additional information in the resulting face table.

## A rooted sequence with a second physical receipt edge

Fix one original eligible station R as a growing destination class.
Merge previously untouched stations y into it, in any chosen order.
Use the two-edge slit at U on the path R--H_i--y, where H_i is
the daughter of the original UH direction incident to y. Fill with
the two balanced triangles on the digon, with one fresh vertex s_y
in their common interior. The four new cone cells have the old
three colours of U,H,R and the new vertex's fourth colour. Keep
these cells. Each write costs four tetrahedra.

Here R always denotes the same physical destination direction in
the U-link. Fix the original physical edge e=RH in the ambient
three-sphere. Initially the indicated UH direction admits a
triangle URH using e. Maintain such an actual triangle for every
current H_i that is needed by an untouched station. Use it as the
first flank of eta. Each daughter of H_i again has a triangle URH
on e: they are the corresponding side triangles of the two new
cones on the same boundary edge of the digon. The two cone bases
are paired, so their copies of that edge are the same physical e
and not two equal-name spokes. Other H directions keep their
selected flanks. Every untouched y on the cut H_i still has its
triangle at one daughter. The stationary UR direction remains a
single physical contact after the endpoint merger. This proves
the all-size induction, independent of the query order.

The two base triangles of the digon have distinct RH edges.
One uses e, and the other uses the old physical edge e_y from y
to H. Their triangle tips have the SAME freshly created true
name s_y. The original VHy occurrence on e_y is untouched.
No later step uses e_y as its R-side flank: that choice always
uses e. Later targets are fresh so their other edges are distinct
from e_y as well. Thus the fixed V-chart occurrence identifies
e_y and a marked R H s_y triangle there; the same s_y has its
other R H s_y triangle on e. The two base-face roles and the
protected source flags use a finite palette. No y-to-receipt
permutation needs to be supplied. The analogous UR s_y faces
are also based at the common UR direction.

In the link circle of e each write replaces its chosen U occurrence
by U--s_y--U. Existing receipt occurrences on e stay passive.
Consequently its final word is the inorder word of the repeated
splits of available U occurrences. This is a linear material
source-to-receipt export on one fixed edge, in this single
destination family. The V true-name partition simply has one
growing class. Neither a chronological order of visits nor
arbitrary independent bin names follow from the receipt word.

## Independent review of the exact direct move

Root independently checked that both temporary switches open the
same two K-contact faces, the middle cap misses them, and the
last switch restores their original colour-preserving pairings.
The only surviving old cuts are consequently eta's U faces.
The native comparison in
[the refunded-write verifier](verify_refunded_hub_write.py), with
--direct-compare, constructs both versions through nine crossing
and shared-class writes. It checks equality of EVERY indexed
tetrahedron adjacency and corner permutation after every write;
the two final 192-cell tables agree literally, beyond merely
having the same isomorphism type or source partition.

For terminal grouping in the standard four-coloured initializer,
the direct path may also use a current K direction. The general
polygonal slit theorem only needs a simple path with distinct
same-colour true endpoints in the working U-link. Every new or
opened face misses V, which has U's colour and is a different
true vertex. Thus the fixed V readout survives even when the
K chart is altered. Other original station names are retained
and still have U-direction representatives. A cost argument may
therefore choose paths in the full U-link and among available
representatives, rather than requiring one common KU edge.
This observation applies to that coloured initializer; a different
uncoloured register with protected source interfaces requires
its own support and inverse check.

## Materializing the common bin after a batch

After k fresh sources have been written, the degree of e is its
initial degree plus 2k. Indeed the only mutation of its circle in
each write is the displayed three-direction substitution, adding
two sectors. Stellarly subdivide e at a fresh vertex c. This costs
exactly its degree in additional tetrahedra, since every incident
tetrahedron contains this one physical edge just once. The true
spokes c--s_y now record all k memberships in a common bin. The
base triangle on the other physical edge e_y does not meet e as
an edge. Its incidence with s_y and its source VHy port survive.
Consequently every original selected source has a material route
via e_y and s_y to c, and this batch no longer needs the equality
of the old true station names for its own readout.

This snapshot consumes e. In particular it does not reunite the
different physical UH directions created during the batch. An
iterative construction would have to restore suitable access for
the remaining sources while preserving the c--s_y spokes and the
old-source-side incidences, or price their alternative readout.

## Ordinary pickup disks at the separately indexed receipts

Instead of subdividing the common e to make a bin vertex, keep e
as the proposed passive clock binding, with A=R and C=H.
For each receipt s_y the actual ACs_y base face on e has two
distinct incident tetrahedra, one on each cone bank. Their opposite
tips have the same true name U, but the two tetrahedra and their
U-to-s_y directions are distinct. Stellar-subdivide each of these
two tetrahedra at its own private D. Their shared old face ACs_y is
still there with those two different D tips. Stellar-subdivide that
face at a private H_y. On each bank this creates precisely

    D H_y A C,   D H_y A s_y,   D H_y C s_y.

The three faces meeting H_y make the ordinary source disk bounded
by AC, Cs_y and s_y A. All AC H_y pickup faces use the same e.
The two cell stars cost six additional tetrahedra and the face
star four. Different y use disjoint cells and different old
face occurrences. None of these changes opens the other base
face on e_y: its s_y corner and its physical identification with
the old VHy source edge persist. Thus the six-cell passive
source chart and the independent initial indexing genuinely coexist
at each station at a total surcharge of ten per receipt.

This operation does not install the two full active sheets.
Before the stellars, the link of s_y is the suspension of the
two-edge RH digon by two different U directions, both named U.
Its RH edges represent e and e_y. Using e_y's cone cells as
working flanks would give a different backing edge at each site.
In the ordinary complete transverse five-cycle joined to an
interval, the link of each interior data station is already a
whole sphere. One cannot simply graft that whole chart at s_y and
also retain an unrelated e_y sector outside its link.

There is a local relative model for the missing flanks at ONE
site. The other two receipt tetrahedra form the parameter ball
e_y*J_y, where J_y is the path from one U bank to the other
through s_y. Replace its transverse edge by the four-edge path
P_y=(R,W_+,B_y,W_-,H) with fresh interior vertices. Take a
polygonal disk D spanning P_y together with e_y, triangulated as
a fan from B_y, so it has a triangle R H B_y on e_y. The union
of P_y*J_y and the two cones on D from the endpoints of J_y is
a ball: the two cones form a ball and they attach to P_y*J_y on
the suspension of the interval P_y, a boundary disk. Its boundary
is exactly the original two RH end triangles and the R and H
cones on J_y. Use the original end occurrences when they have
the same true U. All replacement cells have distinct corners.

The new cells supply two complete working sheets over J_y.
The private B_y is incident both to s_y and to the old e_y, so
the old V-side port reads s_y through this new backing vertex.
The passive six-cell disk on e is on the other side and survives.
Distinct such replacements have disjoint interiors and fixed end
faces. Their three interior poles are PRIVATE TO EACH SITE.
In particular this produces no single working R-to-W_+ or
H-to-W_- edge across neighbouring sites. A coherent long-strip
construction preserving the stable source readout, and its
custody as clock gates are applied, remain separate requirements.

Root independently checked the relative ball calculation and its
exact size. The path P_y has four edges and J_y has two, so
P_y*J_y has eight tetrahedra. The pentagon fan D has three
triangles; its two cones have six tetrahedra. Their common
boundary disk is P_y*boundary(J_y). After gluing, the remaining
boundary is boundary(e_y)*J_y together with e_y*boundary(J_y),
exactly the boundary of the old two-cell ball e_y*J_y. Thus the
active replacement costs twelve additional tetrahedra per site,
or twenty-two including the passive pickup refinement. This is
a parameter-ball replacement even when the two end occurrences
of J_y have the same ambient true name U; their prescribed
boundary occurrence maps are retained separately.

In the fan from B_y, the triangle e_y*B_y survives on the same
old indexed physical e_y, and the join P_y*J_y contains the actual
edge B_y--s_y. These give a finite-role source-to-receipt readout
at this initialization stage. They do not prove that the readout
survives later gate operations, or that the private working poles
already form a shared transverse strip.
