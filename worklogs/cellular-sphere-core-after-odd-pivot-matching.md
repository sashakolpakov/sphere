# An actual cellular sphere core after the odd-pivot matching

Start with the disjoint punctured tori and their capped decorated
Heegaard diagram in [the matching theorem](odd-pivot-matching-with-long-opposite-returns.md).
One can return its output to a genuine four-colour sphere chart with O(N)
flags, without introducing an alpha name. Every surviving alpha has
length at most 50 times its input length. The relative reconstruction
cost is exp(O(N)) including the entire old decorated diagram. This does
not keep the original set of allowed short lengths.

## Disk systems and crossing load

Carry all surviving alpha boundaries and all old beta boundaries as in
the cap-grid construction. The latter are disjoint after capping. Their
passages can be obtained by sliding the meridian strands off the
cancelled torus on their own handlebody side. The joint disk system
chosen before cancellation consists of the selected duals (removed
now) and old beta disks. In particular the surviving blue tracks
include a complete meridian system of the new beta handlebody. The
supplementary old blue boundaries can likewise be taken meridional:
do the simultaneous disk slides of the entire old disjoint family
along the same cancellation disks, retaining parallel strands in their
boundary order. Any closed removed parallel tracks are confined to the
old marked torus patches. An inessential surviving blue boundary may
bound a boundary-parallel disk. Disjoint meridian boundaries can be
given disjoint disk interiors by innermost-circle removal. Adding such
disks to a complete system cuts its ball components into balls.

Let A be an individual surviving alpha, originally of length d. A cap
meets A only through its chosen dual blue core; A misses the red core
and the parallel of its wave. At each of the distinct donor rows B
the number of such passages is at most the number of A's old crossings
with B. Summed over the caps it is at most d. Each resulting passage
crosses at most four old blue tracks, since those cross the pivot red
core and it had length at most four. Outside the caps at most d of A's
old crossings remain. Thus A has at most 5d crossings with all blue
tracks, independent of the width of any donor.

The original alpha-side handlebody is cut along the selected disks.
The surviving disks still cut it into the original two balls, with every
remaining co-core joining them: these complementary pieces can be seen
by cutting the original handlebody along the selected and then the other
alpha disks. Disk capping on the boundary gives exactly those remaining
alpha traces up to isotopy. If k-r<=1 the genus-zero decorated output
already has an exponential planar dictionary and can be terminal. Assume
k-r>=2 below, so every surviving alpha gives a nonzero independent class
individually. It meets some complete-system beta by the sphere pairing.
Conversely every member of a complete beta basis has some surviving alpha
intersection. Drop every blue trace that has no red crossing from the
new defining system and retain it as a decoration. This drops no disk of
the chosen complete beta system.

Replace EACH remaining disjoint blue circle by two closely parallel
copies. Every mixed region lies in a planar beta region: before doubling,
its system contains a complete system; doubling simply inserts annuli.
The beta complementary regions have a checkerboard (all the narrow
annuli on one side, all the remaining pieces on the other). The red
complement already has its two checkerboard regions. These multicurves
are actual Heegaard disk systems with ball complements for the same
sphere. The blue family cuts to balls also after parallel doubling.
Every defining red and blue circle now has a crossing, so every boundary
component of each mixed region contains both red and blue segments.
Red length is at most 10d at this stage. Preserve the complete old
decorated map, with cap boundaries and dropped old curves, as an overlay.
Parallel copies introduce O(N) overlay incidences by small push-offs
at old crossings and by marking coincident tracks.

## Choosing cellular repairs while keeping the old markings affordable

In each mixed planar region of b>=2 boundary circles, use the previous
path-of-fingers repair. It is important here to choose its b-1 disjoint
arcs with linear TOTAL crossing cost against the extra overlay, not
merely with correct endpoints. Triangulate the region together with its
overlay using O(c) cells, where c counts its graph occurrences and
boundary sizes, including one unit per isolated component. This can be
done by cutting nondisk complementary regions along a disjoint set of
proper arcs and triangulating the resulting polygons. Summed over all
regions c=O(N), since the pre-cap decorations, the cap grids and the
doubled defining curves all have linear overlay complexity.

In the connected triangle dual, take a tree with one extra leaf touching
each of the b boundary circles exactly once, and no other boundary
contacts. Use a subtree spanning these leaves. A thin regular
neighbourhood is a disk touching the b different boundaries in small
intervals. The portions of its contour between successive leaf contacts
give b disjoint arcs in their cyclic leaf order. Delete one arc, giving a
path with one visit per boundary circle. The whole contour has O(c)
pieces against the triangulation, since it follows each dual-tree edge
on two sides. Adjust the one or two arc endpoints on each boundary circle
so that each arc starts on a blue segment and ends on a red segment.
There is no cyclic order constraint on two points; a thin boundary
collar can accomplish this using at most two tracks round each boundary.
Thus the added crossings with the old overlay still total O(c). Pick
distinct endpoints throughout and make the final extensions past each
red target in disjoint tiny disks. The finger moves across this path
cut the region into a disk, as in [the uncontracted-core repair](keeping-the-uncontracted-beta-side-of-a-sphere-core.md).
On adjacent regions the small transverse end pockets remain disjoint.
Only two new red/blue crossings are created per finger. Each old boundary
occurrence on a red segment is used for at most one target per side.
Hence red lengths increase by a factor at most five, giving the stated
50d bound. These isotopies preserve both disk systems and the sphere.

The result is a cellular checkerboard diagram. Its crossings and
alternating curve arcs give the native four-colour chart, including
all cyclic incidences. Its three-colour components cap off the boundary
regions of the true complementary vertex balls. Its flag count is O(N).
To recover the input, overlay the old supplementary drawing and its
marks on this final true cellular chart. Their number of intersections,
subsegments and isolated components is O(N) by the chosen routes. Cut
along the final chart into its actual disk faces. In each face the old
overlay has an exponential-size local planar-map code in its augmented
size (join components with marked tree edges and include the ordered
boundary). Allocate all local entries by a composition across the
canonically rooted output faces; the total is O(N) bits. Along each
common edge, transverse endpoints match in their known linear order,
so no boundary permutation is supplied. Coincident tracks can be
pushed off and marked, or marked directly at their ordered incidences.
This recovers the entire decorated reduced diagram. Its marked torus
patch inverse recovers the original four-colour graph within exp(O(N))
choices.

The output still has exactly the surviving alpha names and the two
alpha vertex balls. The move is linear in original flag complexity and
assigns a uniform multiplicative bound to the length of each surviving
alpha. After several passes that bound can grow with the number of
passes. This argument does not prove the positive density of further
two- or four-flag pivots or summability of the subsequent inverse costs.

## The inherited blue checkerboard avoids parallel doubling

The optional parallel copies above can all be omitted, improving 50d
to 25d in the four-flag case. Work over F2. Every original native blue
curve together is the boundary of a union of checkerboard regions, so
the sum of its classes is zero in the original Heegaard surface.

For simultaneous disjoint punctured-torus removals, the map on homology
obtained by retaining each trace on the complement and closing it across
the caps is linear. Concretely, collapse each old punctured torus to a
separate point: the quotient is the complement with each boundary circle
collapsed, a model of the capped surface. An old torus segment is
constant in that quotient, so every cap routing of its ends gives
exactly its projected class. Old circles confined to a removed torus
project to zero. Equivalently this map kills the symplectic summands
carried by the removed torus handles. The sum of the surviving blue
trace classes after capping is therefore zero as well.

Each red-disjoint blue trace is individually zero in surface mod-two
homology. Its beta disk puts its class in the beta meridian Lagrangian;
disjointness from the complete red system makes it orthogonal to that
Lagrangian's red counterpart, hence in the red meridian Lagrangian too.
The two meridian Lagrangians are transverse for a sphere. Thus dropping
every such trace preserves the zero total class. For any disjoint
embedded multicurve of zero total mod-two class, parity of crossing
that union from a fixed point gives a well-defined checkerboard of the
complement. This supplies the required native blue sides without adding
any curve; each defining beta still bounds a disk, and a complete system
remains. The path-finger repair and planar-overlay inverse go through
unchanged. In particular no unchanged alpha needs new intersections
merely to restore the checkerboard.

## Full rank and the all-alpha relation remove both repairs

For k-r>=2 the post-cap drawing, after dropping the red-disjoint blue
traces, is already cellular. No parallel copies or fingers are required.
This gives the sharper red length bound 5d in the four-flag case and
7d in the six-flag case. The genus-zero terminal has its planar code.

In the capped surface the surviving red meridians have exactly one
linear dependence over F2, supported on them all. Their two vertex
balls give the relation by taking the boundary of either complementary
planar region. Omitting any one leaves a complete meridian disk system.
Their classes span the red meridian Lagrangian. The retained blue
curves include a complete blue disk system and span the transverse
blue Lagrangian. All retained curves have an opposite crossing.

In a graph component C of the union, the sum of its red classes pairs
trivially with every blue. For a blue in C this follows from the full
red relation because that blue meets no red outside C. A blue outside
C meets no red in C. This partial sum is red, and its pairing against
a complete blue system is nonsingular for the sphere, so it vanishes.
Every component contains a red curve. Uniqueness of the red relation
forces C to contain them all; the union is connected.

A connected regular neighbourhood of the drawing has intersection
rank at least 2g', since it contains complete red and blue bases
with nonsingular cross-pairing. Its genus is at least g'. The whole
surface genus is the sum of its neighbourhood and complementary
genera plus the first Betti number of the boundary incidence graph.
Thus all complementary components are planar and the incidence graph
is a tree. With only one neighbourhood vertex every complementary
component has just one boundary circle. All faces are disks.

The preceding mod-two projection gives beta checkerboarding without
parallel doubling. The already cellular crossing graph therefore
gives the true native sphere chart directly. Restricting the old
supplementary cap drawing to its disk faces gives local rooted
planar-map codes of total O(N) bits. The relative native inverse and
the cyclic orders before each torus replacement are thereby retained.
No surviving red is lengthened except by actual cap passages.

## Independent reviews

Root first audited the old meridian traces, the complete surviving
systems, the projected blue mod-two class and the argument that a
red-disjoint blue class vanishes. It also checked the contour-tree
repair as a separate linear-overlay construction. Root then
independently checked the component red sum, the unique proper-subset
dependence argument and the full-rank ribbon-neighbourhood genus
calculation above. This removes the need for the auxiliary repairs
for these sphere cores. The fractional genus reduction is real and
the new chart has its actual remaining alpha names. Neither continued
eligibility of those rows nor a summable many-stage reconstruction
tariff follows from the one-step crossing bound.
