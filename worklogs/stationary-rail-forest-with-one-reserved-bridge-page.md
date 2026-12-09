# Stationary rails as the selected class forest

This refines the bridge-disk forest target. A stationary arc is a
boundary arc of its bridge disk, so it has one marked radial page,
rather than the two sides required by a tree in the disk interior.
The topological freedom and local join chart below are distinct
from the still-unproved global mixed mesh.

## A boundary-arc contraction preserves the inverse

Keep O, K and the full disjoint bridge disks S_j. In every q_j choose
a small initial idle segment before any request, with its lower
endpoint at boundary(O), and leave that segment uncontracted. The
rest of q_j is a path whose only point in O is its other endpoint.
One may instead retain additional small endpoint collars. The union
of the remaining selected path pieces is a forest; different j give
disjoint components with distinct endpoints on O.

Topologically, collapsing a boundary subinterval of S_j, while
leaving a nonempty q_j segment and both fixed outside endpoint
locations distinct, leaves S_j a disk and q_j a proper arc. The
stationary paths may be shortened in this way without identifying
any two K-intersection points: those lie in int(S_j), away from q_j.
The same finite signed crossing sequence survives. The local model
is a half-disk neighbourhood of the selected boundary interval,
thickened to a three-ball neighbourhood. At an O endpoint use the
corresponding relative half-ball chart. This is a topological pair
statement, not permission to use an arbitrary native flattening.

The fixed initial idle segment can be arbitrarily short inside the
common initial idle slab. It need not contain the entire long wait
before the first request for j. Thus traffic during such a wait is
not automatically assigned to an uncontracted edge.

## The class ball has a rail-based relative spine

The boundary of the notched disk A_j alternates between its free
stationary segments and its foot arcs. Remove the interior of a tiny
subinterval of its initial free segment. The rest of boundary(A_j)
is one arc containing all foot arcs. A disk collapses onto this
boundary arc relative to those foot arcs; an ordinary fan gives an
explicit O(b_j+1)-triangle certificate. Thickening gives a tree
through all the actual feet of C_j, with its original cyclic foot
order. This replaces the class star by a rail-based tree without
changing the relative class ball.

Inside the retained run pads, the foot arcs and the stationary pad
segments cobound the already retained local pieces of S_j. Replacing
one by the other is a local spine choice in that fixed pad template.
Its interaction with the single K crossing must remain recorded;
the bridge disk is not discarded in this replacement. There are
only O(m) such local templates. The resulting whole stationary rail,
broken at the fixed idle gap, is the intended selected forest.

Long class paths may traverse many rail edges in this spine. That
alone is harmless for the proposed forest contraction if all those
physical rail edges are selected. Traffic on any additional edge,
in particular an outer-foot or O stem, is NOT covered by this
observation and must be accounted for separately.

## The exact one-page local chart

Let e be a nonloop edge on q_j, with distinct endpoint names. A
standard edge star has form e*C, where C is its actual link circle.
Suppose the bridge disk meets this star in one radial page e*z,
with z a vertex of C; all other marked disks and K avoid the open
star. The two tetrahedra beside that page can be exceptional. Every
other sector e*f, for an edge f of C, is an ordinary mixed cell
after colouring the ends of e one colour and the link vertices the
other. An arbitrarily long opposite angular interval therefore
adds ordinary sectors without adding marked pages.

This is the natural local shape for a beta excursion that goes
around the free stationary side of the class strip: S_j stops at q_j
and the excursion turns around its other angular side. A second
marked page on the opposite side of e is not forced by the bridge
disk. If S_j has been triangulated with several pages at a selected
edge, their actual number, not their names, must be charged.

Before a native flattening, the marked page must be repaired as in
the independent audit below: introduce a private interior face
vertex, retain the two surviving marked triangles, and check the
actual marked flank maps. Without that repair even a one-page disk
can disappear. In the repaired clean chart the restriction is a
boundary-edge contraction of the marked disk. Native flattening
still requires its actual radial and flank tests. Neither ambient
legality nor the general forest repair theorem alone proves this
marked-pair assertion for an arbitrary supplied surface.

## Remaining global obligations

An application must supply all of the following in one ordinary
triangulation:

* the actual selected stationary-rail forest and an idle gap whose
  surviving marked arc and outside endpoints remain distinct;
* O(m+g) marked bridge pages, pad templates and other exceptional
  cells, with no hidden high-degree collar charged as one cell;
* ordinary mixed rows carrying all of the long class traffic on
  those selected physical edges;
* the exact native marked-pair maps at the rail vertices and run
  pads, retaining O, K and the completed S_j;
* a bound for all nonselected traffic, especially the outer-foot/O
  vertex links and any protected stems;
* the physical opposite-core and compatible bank-run inventories.

The local join model does not establish these simultaneous charts.
In particular it is not yet proved that choosing the rail spine
prevents the old class registration from reappearing at the outer
foot or at the O vertex link. No improved cap size follows yet.

## Independent word-agent audit

The topological inverse statement checks. The selected part of
each q_j meets O in at most its final endpoint; its initial gap
retains the other endpoint separately. A small half-disk collar
of the selected boundary path in S_j misses all interior marked
K crossings. Contracting that boundary path in the marked pair
therefore leaves a disk with the same signed crossings and a
proper remaining q_j arc. At the O endpoint this is the stated
relative half-ball construction. The components for different
j are disjoint. No contraction of the outside arc eta_j is part
of this argument.

The relative class-spine statement also checks: a disk with one
open boundary interval omitted collapses onto the remaining
boundary arc, keeping the entire complement of that interval
in its boundary fixed. A fan supplies a linear certificate. The
chosen omitted interval is free, so all actual foot arcs remain
fixed. After the local pad completions this tree includes the
outside arc as well as the stationary rail with its gap removed.
The outside portion is not silently a selected rail edge; its
traffic remains among the listed global obligations.

The one-page model needs the native marked-pair qualification in
the text. Ambient legality alone is insufficient. For example,
let the entire marked bridge disk be the triangle uvz, with uv
the selected stationary boundary edge, uz the retained gap, and
vz the outside boundary arc. An ambient native flattening at uv
can remove that sole marked face and identify uz with vz. This
is not the topological boundary-arc contraction of the marked
disk, even though its initial edge intersection was one page.

There is a constant local repair in a genuine one-page chart.
Stellar-subdivide the marked triangle uvz at a private interior
disk vertex w, using the same subdivision on both incident
tetrahedra. The selected edge still has one marked page uvw.
Flattening removes that page and identifies uw with vw; the
other two marked triangles survive. The old boundary edges uz
and vz remain distinct physical edges. More generally, when
the full intersection of the selected edge star with the marked
disk is this private-centred page and no other marked piece is
identified by its flank maps, the restriction is the usual
boundary-edge contraction of a disk. Its only identified disk
edges are the two interior spokes to w, so a retained outside
arc cannot be confused with a retained stationary gap.

Each such page subdivision has constant cost and can be included
in exceptional stock. This is a local sufficient repair, not a
proof that all current rail stars simultaneously retain that
marked-pair pattern through an entire forest contraction. The
actual rail-vertex, run-pad and outside-foot maps must supply
that compatibility. Nor does the repair build the global
ordinary mixed mesh, bound the nonselected O/stem traffic, or
give the opposite-core and bank-run inventories. Those remain
conditional in this refinement.
