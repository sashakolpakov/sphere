# Keeping the prefix bank matches inside the support union

The inside of the rooted point-push support union has a coherent
fan mesh with O(m) actual red cores and O(m) internal bank matches.
Its O(m) exposed polygon fans still have to be attached to the
stationary-strand exterior. This statement does not price that
exterior or imply the global shared-turn hypotheses.

## Obtaining simultaneous relative charts

Choose the planar tree with a short initial stem, so every route
leaves the fixed root pad through the same port. Use disjoint
vertex pads and edge rectangles as in the topology note. For a
fixed leaf j, its possible proper common-prefix disks are nested.
Each ends at the outgoing edge-rectangle port of one ancestor
branch pad. These ports are pairwise disjoint proper crosscuts
of the leaf corridor, occurring in root-to-leaf order.

Consequently the long middle of D_j has a product parameterization
phi_j:[0,L_j] x [-1,1] -> D_j minus its end pads, carrying every
one of these crosscuts to a level u=ell. Construct it successively
between consecutive crosscuts: each intervening piece is a disk
with two distinguished disjoint port intervals, hence a rectangle
with its two remaining boundary chains. The maps agree on the
ports. All station vertices on those chains are retained. The
number L_j can be chosen comparable to their total count.

If j and k diverge at a branch, their common-prefix DISK is the
same physical disk. Its crosscut in the j corridor is that branch's
j-side exit port; its crosscut in the k corridor is the k-side
exit port. These are different arcs of the same prefix boundary.
No equality of the two parameter rectangles is required. Choose
one physical fan chart on the common disk and use its pullback
in both product charts. Thus matching the prefix does not assume
an unprovided identification of the two exit arcs.

Use phi_j times the original time coordinate inside its box.
Choose the outward and return tracks at

    (v,t)=(1/2,1/3), (-1/2,2/3).

Their common transverse line gamma ends on the SPATIAL side
walls at (1,1/6) and (-1,5/6). It misses the bottom and top time
faces. Therefore its longitudinal rectangle introduces no extra,
potentially incompatible cut on a shared time-interface fan.
The local end-pad templates join these tracks to the mobile
endpoints and make the positive circuit about the stationary
leaf strand. These choices remain inside D_j, which contains no
other stationary puncture. They are choices of the original
point-push chart, not a later isotopy through marked strands.

The stationary strand is confined to the fixed leaf pad. If two
successive letters agree, that entire pad has the same constant
time-face chart on both boxes. Otherwise its exposed end is
retained for the actual stationary segment in the exterior. The
root-pad time chart is always the same. Thus the corridor product,
all required prefix faces, the two-track rectangle, and the marked
stationary and mobile endpoints are simultaneous constructions.

## Why adjacent supports do not force all earlier cut depths

Use the rooted planar-tree supports of
[the topology note](rooted-support-boxes-and-their-marked-exterior.md).
Separate the fixed root and leaf pads from each long corridor.
Parameterize the remaining middle as [0,L_i] x Q by the preceding
construction, with its two moving-strand tracks longitudinal.
The two time faces are opposite sides of Q. Boundary chains have
O(L_i+1) stations. The parameter L_i measures chain length; its
geometric realization can bend along the planar tree.

The lower support overlap is a prefix ending at depth ell_-,
and the upper overlap is a prefix ending at ell_+. The terminal
branch pad at an overlap is part of the shared physical disk;
its two possible exit corners use only a bounded local chart.
The other branch pads merely contribute boundedly many vertices
to the long boundary chains.

Inside this box cut by the sloping cross-section

    u = (1-t) ell_- + t ell_+.

Here t is the original time coordinate. The root-side piece has
exactly the required shared prefix on each time face. The other
piece has the exposed tail on those faces. In particular, a cut
depth needed on the lower face is not propagated unchanged to
the upper face or to later boxes. Degenerate empty pieces when
a depth is zero or the whole middle are omitted; the root and
leaf pads supply the corresponding constant end charts.

The two moving tracks meet this cross-section at most once each.
Keep the resulting O(1) new strand vertices. Also cut by their
common longitudinal rectangle. This divides the middle into a
bounded number of convex parameter pieces: the two half-spaces
of the sloping cut and the two sides of the longitudinal rectangle.
Subdivide the rectangle at the tracks as in the local construction.

All pieces have a bounded number of coarse polygon faces. Their
boundary chains have total length O(L_i+1). A sloping cut creates
one new long edge on each outer wall, not a separate face at
every old longitudinal station: those station positions were
boundary vertices, not pre-existing transverse walls.

## Literal matching fans on the time interfaces

For each common-prefix disk between successive boxes, choose
one physical chart. Its root pad has the fixed small chart; its
long prefix polygon has a fresh red face centre and the fan over
its actual blue boundary chain. The terminal branch-pad chart
is included. Use precisely this chart on both incident boxes.
Thus the root-side pieces match along the whole chosen fan;
there is no overlay of independently chosen fans.

Each exposed tail polygon and every remaining coarse polygon
face receives its own red face centre and boundary fan. Shared
internal faces use the same centre and fan. Colour all polygon
boundary vertices blue. Cone each parameter volume piece from
one fresh red volume centre. The fixed end pads retain the
stationary-puncture segment and the mobile turning arcs.

Every ordinary tetrahedron is again E_F times a blue boundary
edge, with E_F joining one volume centre to one face centre.
The total number of these physical red edges is O(m), not
O(sum L_i). All original row rims are edge-simple with D=1.
The total ordinary sector count is O(sum_i (L_i+1)).

At a time interface the two ordinary banks match over their
whole prefix polygon fan. Within a volume, two incident coarse
faces match along an entire coarse edge chain. There are only
O(1) such pairs per box, since the sloping cut and strand split
introduce only boundedly many pieces. Consequently the actual
INTERNAL one-red face maps have O(m) compatible interval runs.
Constant pad cells and a retained sector at each marked strand
piece contribute O(m) fixed stock and O(m) additional endpoints.

The outside boundary of V is consequently presented as O(m)
polygon fans, with total boundary size O(sum_i (L_i+1)), plus
the constant pad charts. No class identity is recovered merely
from this boundary: the stationary leaf segments are still joined
through the external marked handlebody.

## Scope of this gain

This construction retains all actual consecutive-time support
boxes. It does not collapse idle time separately along each
tree edge. Hence the predecessor-in-a-subtree registration never
appears in its INTERNAL interface certificate. It can still
appear when filling or simplifying the exterior.

For depth O(log g), the inside has O(m) rows, fixed stock and
internal runs, with O(m log g) sectors. The unmatched outside
banks are long. Declaring a separate exterior tetrahedron at
each of their triangles would restore O(m log g) fixed stock.
The required next step is a relative filling of the marked
exterior that preserves long compatible runs across these whole
polygon fans, or a suitably short simultaneous complementary
disk system. No superexponential count follows before that step.
