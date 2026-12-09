# An actual horizontal disk basis after the class cuts

Let K be the connected genus-b handlebody left by the rear cut
and the class-ball removals in
[the class-disk construction](linear-class-disks-in-the-point-push-exterior.md).
The b request runs are maximal, and the initial and final idle
slabs are retained. There is an explicit complete disk system:
at one interior time of each run, choose either one of the two
horizontal component disks. All b choices together cut K to a
ball.

This is a topological and incidence statement. It does not claim
short boundary words or bounded intersections with fixed spine
cuffs.

## The two horizontal disks

At an interior time of a run requesting leaf j, the removed
support disk follows the root-to-j tree path. Together with the
rear strip delta_0 and the outward strip delta_j it forms a
thickened proper crosscut of the base disk D. Its two outside
endpoints are distinct. The complement therefore consists of
two disks.

Each other outward class strip is a slit with one outside foot
and one free interior tip at its own leaf. It misses that
crosscut and the other strips. Removing such strips only adds
boundary indentations and leaves both components disks. With
the actual small neighbourhoods and corner rounding of the
class construction, the closures are two proper embedded disks
E_t^+ and E_t^- in K, at the chosen run time. Disks at distinct
run times are disjoint.

## A geometric dual loop for each run

Consider a run t requesting j. Immediately outside the two
banks of delta_j, choose two vertical legs extending through
this run, just beyond the fixed leaf-pad boundary. During the
run the legs lie on opposite sides of the proper crosscut, so
one passes through E_t^+ and the other through E_t^-.

Just before and just after this maximal run, the active support
is either an idle root pad or the support of another leaf. Such
a support misses the entire small pad at q_j. Consequently the
two legs can be joined there by a short arc around the free
inner tip of the C_j strip. These joining arcs lie in the actual
remainder K and miss every other class strip. This gives a
closed loop gamma_t in K. It surrounds the run's class-ball
notch; it does not identify the two banks of that notch.

Choose the lower joining arc after the preceding run's selected
time and the upper joining arc before the following run's
selected time. The idle end slabs provide the corresponding
collars for the first and last runs. Thus gamma_t misses every
other selected horizontal slice. It intersects each of E_t^+
and E_t^- once, with opposite signs after coherent orientation.

Choose D_t to be either E_t^+ or E_t^- independently for every
run. Orient the loops so their algebraic intersections satisfy

    gamma_t . D_u = 1 if t=u, and 0 otherwise.

This is an actual diagonal intersection matrix in K. In
particular the b relative classes [D_t] are independent in
H_2(K, boundary K; Z).

## Completeness

Cutting a handlebody along disjoint proper disks gives a union
of handlebodies. In this case the cut complement is connected.
Otherwise, the oriented boundary of a nonempty proper union
of cut components would express a nontrivial signed sum of the
[D_t] as zero in relative homology. Equivalently a nontrivial
cut in the disk-dual graph would give such a relation. This
contradicts the diagonal intersection matrix.

Cutting each proper disk increases Euler characteristic by one.
Since K has genus b, cutting all b disks leaves a connected
handlebody of Euler characteristic (1-b)+b=1, hence a ball.
For b=0 the empty system already has this property.

## The useful freedom and the unpriced part

These disks give a genuine geometric basis from which disk
slides may start. For example, a proposed change involving
classes [D_t]-[D_parent(t)] now refers to an existing complete
disk system, rather than merely to formal cycles of a spine.
It must still be implemented by simultaneous embedded bands
with their actual boundary charts and cost. In particular a
rear boundary rectangle is not automatically an empty band
patch: intervening disk boundaries may cross it. After cutting
to the ball one must locate the actual disk feet and supply
an empty patch for the chosen bands.

Adding the two disks from the SAME time is different: their
coherent sum is separating and has zero relative homology
class. Useful combinations must mix different run times or
otherwise retain the b independent classes.

A horizontal disk can run around O(g) outward class strips and
an O(g) portion of the outer coarse chart. Its whole boundary
is therefore not priced by the O(log g) support-tree depth.
Using the unmodified horizontal system directly permits an
O(bg) class-boundary inventory, before any further meshing
needed by finer charts. The diagonal intersections proved here
are with the local loops gamma_t; they are not a bound on
intersections with physical spine edges. Pricing a better
boundary representative or a different simultaneous disk
basis, including bank simplicity, remains the geometric task.

The word agent supplied the dual-loop and completeness argument.
The routing agent checked the actual notch geometry: the two
legs can be placed beyond the leaf pad, the neighbouring
supports leave the inner tip free, and the endpoint collars
can avoid every other chosen run midpoint.
The routing agent then independently read the completed proof:
the nonselected class slits preserve disk cross-sections, the
dual loops give the claimed integral diagonal matrix, and a
disconnected disk cut would give a nonzero relative-homology
relation. Thus the system is complete. The O(bg) statement is
only the displayed coarse class-arc inventory, not a bound on
crossings with the finer triangulation or with physical spine
cuffs.
