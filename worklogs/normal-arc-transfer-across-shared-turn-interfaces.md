# Conditional normal-arc transfer across a shared turn

Assume an identity graph has already been embedded on the genuine
red/blue interface surface of a mixed-row triangulation. This
surface has one separating quadrilateral in each mixed tetrahedron;
the role-preserving facet maps glue their normal sides. Include
specified bounded surface charts in the fixed stock wherever the
ordinary interface has boundary. Fix the cells containing source
and branch junction patches. Away from those patches, the graph
is a disjoint system of arcs and curves in normal position on a
fixed triangulation of these quadrilaterals.

These are substantive hypotheses. In particular, this note does
not push the equatorial chord systems through the blue vertex
collars or establish an initial simultaneous surface embedding.
It only gives a quantitative transfer once that embedding exists.

## A path stack has a constant-size end-routing region

Write its old parameter support as P*I, where P is a red path and
I=(a,v,c) the two-edge blue interval. The old interface patch is
the rectangle P times I, divided into two columns. After the
standard shared-turn exchange, its new interface is

    (P times f) union (E times I) union (E times f),

where f=ac and E is the red closing edge. The first part is the
one-column strip P times f. The remaining three quadrilaterals
form the helper annulus E times (I union f). The full new patch
is a once-punctured torus, not a disk. Thus no relative surface
homeomorphism from the old rectangle is being asserted.

First send the arc system in the old rectangle to the one-column
strip by the order-preserving rescaling I to f. This fixes the
two long boundary sides P times {a,c}. It maps each old short-end
port on I to an ordered port on the corresponding f side. An old
normal segment crosses only a bounded number of triangles in the
new strip: the red subdivision P is unchanged and only two blue
columns have become one.

Reconnect the short-end ports to their OLD physical boundary
positions using the helper annulus. At either end of E, use a
small collar of its boundary circle I union f. Join a port x of
I to its assigned port y of f by going through the a side of
that collar. The two port lists have matching interval order,
so these routes are nested and disjoint. For two matched pairs,
their cyclic endpoint order on I union f is x,x',y',y; this is
the noncrossing pairing. The two ends of E use disjoint collars.

Each route visits at most the three helper quadrilaterals, with
boundedly many triangle crossings in each. It does not traverse
the length of P. This gives an embedded graph on the new patch
with exactly the original boundary-port pairing. Its connectivity
agrees with the original graph, even though the complements of
the graph in the two surface patches can have different topology.
The routes are prescribed by order; no permutation is supplied
as extra data.

## Closed stacks and simultaneous moves

For a closed red path C, the old interface is the annulus C times
I and the new interface is C times f. The same blue rescaling is
a relative annulus homeomorphism and needs no helper end routing.
Source and branch patches are outside the selected support by
the fixed-stock hypothesis.

Different selected stacks have disjoint surface-patch interiors.
Every boundary port keeps its original occurrence and position
after the path end-routing. Hence these graph transfers glue
across the old exterior maps. All fixed junctions and all global
source components are preserved. There is no appeal to a count
of arbitrary three-dimensional tangles.

Let W be the total normal-piece count, including ends at the
fixed junction charts. The strip maps and helper routes give

    W_next <= C_0 W

for an absolute constant C_0. Normalizing away local backtracks
does not increase this count or alter source connectivity.
Unmarked closed components may be dropped if only source
components are decoded. The carrier still has only a bounded
number of triangles per resulting tetrahedron.

## Consequence and its precise limitation

If an initial carrier has W_0=O(m polylog(g+1)), then a fixed
T=O(log log(g+4)) rounds give

    W_T <= C_0^T W_0 = O(m polylog(g+1)).

Together with the proved O(m log log(g+4)) geometric row bound,
normal coordinates on this actual surface would fit the integer
decoration budget. Normal arc counts in triangulated surface
triangles determine their ordered edge gluings and connectivity;
fixed junction charts supply the bounded branching data.

This implication still requires the initial carrier, its bounded
local charts, and the initial weight estimate. A collection of
noncrossing chords separately drawn in wall disks does not by
itself supply such a simultaneous surface system at shared blue
vertices. Nor does this note authorize a free change of carrier
triangulation depending on the hidden source word.

## Independent receipts review

The new path-support surface is correctly a strip attached by
its two short f sides to the two boundary circles of the helper
annulus. Its Euler characteristic is -1 and it has one boundary
circle. The stated once-punctured-torus topology is therefore
correct; no disk homeomorphism is being used.

At either helper end, I and f traverse the boundary circle in
opposite orders. The paired ports have cyclic order x,x',y',y,
so the prescribed collar routes are nested and disjoint. The
two ends use disjoint collars, and each route crosses only the
three helper quads, with bounded crossings of their diagonals.
Thus the local weight charge is independent of the length of P.

The genuine-interface hypothesis resolves the many-page issue:
the intermediate red pages are INTERNAL divisions of one surface
rectangle, and their strands undergo the same strip rescaling.
Only its two actual end boundaries need helper reconnection.
This is not a justification for gluing unrelated equatorial-disk
port lists whose common-edge order has never been realized on
that surface. Under the surface and fixed-junction hypotheses,
the displayed exchange preserves the full boundary pairing and
therefore the source components. The initial simultaneous
embedding and its small weight remain separate requirements.

## Independent routing review

The local transfer passes with the stated genuine-surface hypothesis.
At an end of P, the old two-edge port interval I and new interval f
are complementary arcs on ONE helper boundary circle. Reversing the
boundary orientation on f gives the nested endpoint order stated
above. A finite family of nested collar arcs can be chosen disjoint
from the two corner points a,c, so it does not move or obstruct the
unchanged long-side ports. The two helper-end collars are disjoint.
Each collar arc crosses a bounded number of the three quadrilateral
charts regardless of how many other arcs are nested inside it.

The rectangle rescaling and these collar arcs therefore preserve
the entire occurrence-level exterior pairing, not merely the number
of ends on each side. The resulting graph can have a different
surface-complement type, which is harmless for decoding identity
components. This is a graph transfer, not a homeomorphism between
the disk and the punctured torus. The closed-stack annulus case is
a relative homeomorphism because there are no short-end ports.

Consequently an absolute multiplicative normal-weight bound per
round follows. The unresolved stable-shuffle issue from
`ordered-normal-carrier-audit-for-identity-chords.md` concerns making
the INITIAL identity graph lie on this surface with affordable
weight. It is not a counterexample to this conditional transfer:
the transfer starts with all its ordered surface-port pairings
already material and specified.
