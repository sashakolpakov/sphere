# A linear common wall chart for literal nonminimal cheap excursions

The paired stationary-bank construction admits a common marked mesh
for an arbitrary transposition word, not only a shortest word. For the
literal opposite outer-bridge choices below, the two systems of wall
co-core traces intersect once at each wall branch value and nowhere
else. Consequently the two halves and their ACTUAL wall identification
have total size O(n+L), where n is the number of active sites and L is
the word length. Positive-genus walls are allowed.

This is a statement about these two cheap outer-excursion halves. It
does not replace the original split/fuse half by a product or allow
an arbitrary wall mapping class for free. For α=id and β a partial
matching, the last section also identifies the particular planar-cap
closure by cutting it into sphere cobordisms.

## The exact matching of entry and exit values

Use physical sheet names X_x,E_x, with x in an n-element set. For
stationary permutations α,β put

    C_i(E_x)=X_x,       C_i(X_x)=E_(i x),       i=α,β.

Write Y_X for Y on X, fixing E, and W_Y for Y on E, fixing X. At a
word prefix Y the two stationary branch monodromies are

    a_Y=Y_X^(-1) C_α Y_X,
    b_Y=W_Y C_β W_Y^(-1).

For EVERY x, regardless of α and β,

    a_Y^(-1)(X_x)=b_Y^(-1)(X_x)=E_(Yx).                  (1)

For the next transposition t on X, both cheap excursions therefore
have the same wall entry t and wall exit

    w=a_Y^(-1)t a_Y=b_Y^(-1)t b_Y=W_Y t W_Y^(-1).       (2)

Choose the positive full twist in the two oppositely ordered branch
pairs (a_Y,t) and (t,b_Y). The new stationary monodromies are
respectively t a_Y t and w b_Y w^(-1),
which are exactly a_(Yt), b_(Yt). Thus successive events on both
sides give the SAME branched wall cover, with its literal vertical
sheet intervals, bottom and top slots, and event branch values. This
does not identify only their abstract surface types.

One can check the directions in the convention
H(r,s)=(s,s^(-1)rs). Applied twice to (a_Y,t), it gives
(t a_Y t,w), because t and w have disjoint X/E supports and commute.
Applied twice to (t,b_Y), it gives (w,w b_Y w). The moving strand
is on opposite sides of the stationary strand in these two ordered
pairs. These are exactly the two outer excursions just specified.

The construction uses disjoint time slabs, one per event. Inside each
slab there are two wall branch values, entry and exit. The branch arc
in either half is the usual outer excursion about that half's fixed
strand, pushed to the outer boundary by a bridge disk avoiding the
fixed strand. These are precisely the outer-bridge charts of
[the cheap-half construction](a-disk-wall-and-one-linear-handlebody-for-transposition-words.md#A-relative-linear-mesh-on-side-A).

## The common wall trace, including conjugated endpoints

View δ from its left endpoint e₀ to its right endpoint e₁, with A
above it and B below it. For the same positive, counterclockwise
full twist, the A moving point starts below its stationary point:
its outer trace goes entry→e₁, then along the upper semicircle
e₁→e₀, then e₀→exit. The B moving point starts above its stationary
point: its trace goes entry→e₀, along the lower semicircle e₀→e₁,
then e₁→exit. Each exterior semicircle is traversed within the
event's time slab. Thus the table is

                   entry ray       exit ray
    A half            e₁              e₀
    B half            e₀              e₁.

Each half uses DIFFERENT δ endpoints at entry and exit. Neither
half is assigned one endpoint for both rays. Reversing all planar
orientations swaps the table without changing the conclusion.

At each branch value take the two wall portions to be the two halves
of one transverse interval across δ×I. Distinct such intervals have
distinct time coordinates. The active two-sheet lift of a half
interval is a proper co-core arc in the lifted wall: its two lifts
join at the ramification point. In the local model z↦z², the lifts
of the two opposite half intervals are transverse arcs crossing
exactly once. They have no other intersection. At different branch
values the base intervals are disjoint, so their lifts are disjoint.

Hence the complete A and B co-core trace systems have exactly 2L
transverse intersections in the entire wall, one at each simple
wall branch value. Each individual system is disjoint. Ordinary
unramified lifts of the cut rays need not be retained as extra data.

The endpoints on the B vertical rails can involve the current
prefix transport. They are the endpoints obtained by lifting the
actual ray in the common cover, not freely chosen numerical names.
Equation (2) verifies that it lands on the required event's active
two sheets. No path along a growing sequence of stationary slots is
inserted to realize a conjugation: the conjugated labels specify
the endpoints of this one lifted base ray.

## The complete mesh count

Cut the wall along ALL A trace arcs. On the base this cuts every
simple branch value to the A side. The completed cover is then its
2n separate sheet disks, with the prescribed cut banks. Thus the A
arcs form a complete cutting system even when their incidence graph
has cycles and the original wall has positive genus.

After this cut, each B trace is divided at its one intersection with
the corresponding A trace. Their union with the old slot intervals
therefore gives a cell decomposition of the wall with O(n+L) cells.
Complementary regions are disks, because the A cuts already gave
disks. Triangulate these regions and make the two sides of each cut
bank agree. This constructs ONE actual wall triangulation, retaining
both systems and all original wall boundary maps, of size O(n+L).

In either three-dimensional half, the L active two-sheet lifts of
the bridge disks are disjoint proper co-cores. Cutting all of them
undoes the simple branch arcs. What remains is the cover of the
ball with only its stationary vertical branch strand, hence one
ball for every cycle of C_α or C_β. The sum of the lengths of these
cycles is 2n. This is a literal cut-ball description, not an
inference from a homology calculation.

The chosen common wall chart adds only a bounded number of subdivision
points to each co-core's wall portions. Its other boundary portions
lie in its own two exterior-strip lifts and have bounded local chart
size. Install one matching triangulation on each co-core disk and
its two cut copies. The two time-end disk charts, all exterior strips,
co-core feet, and wall pieces now have aggregate size O(n+L). Each
cut ball has a triangulated sphere boundary; cone it and reglue the
co-core copies. The total cost is O(n+L) on each side, and their wall
triangulations are already identical. Gluing them costs no further
registration.

This estimate permits boundary monodromies with several cycles and
disconnected cut pieces. It retains the time-end pages and their
station strips, and can retain the bounded local event marks. It
does not install a full 2n-sheet time slice at every event.

## Consequence for a matching-first word

For α=id, a partial matching β with m transpositions, and a full
target cycle Y, use the word beginning with β and followed by a
shortest word for βY. Its length is

    L=m+n-c(βY)≤m+n-1=O(n).

The incoming and outgoing page components are the same planar
components as in the commuting-bank construction; their chart
sizes are O(n+L). The literal planar caps therefore give a closed
marked manifold at O(n) cost. Its m initial paired blocks can be
retired by the relative-ball operation in
[the matching-first prefix note](matching-first-prefixes-have-removable-local-handle-summands.md),
also at O(n) cost. The clock and partial matching remain recoverable
by the finite local graph templates described there.

The clock remains literal although the X wall is no longer a disk.
Follow its marked boundary and read only the bottom X slot intervals,
skipping the vertical rails and top slots. From bottom slot x a
vertical rail reaches the top matching, which returns along the rail
of Y^(-1)x (or Yx in the reverse boundary orientation). This uses
only the two time-end tables and does not depend on the interior
genus. Full Y gives one boundary circle, whose bottom-slot order
therefore reads Y up to root and direction. Finite roles distinguish
these slots from the E slots. Vertical rails are subdivided only at
their used event contacts, giving O(n+L) total boundary stock. The
bounded clock portions inside retired prefix pieces are included in
their replacement graph templates, preserving the global continuation
and paired-slot decoder.

## Exact topology from capped time slices

For this last specialization there is a separate topological
calculation that does not straighten a positive-genus wall. At a
prefix Y_j, a_Yj pairs X_x with E_(Y_j x), whereas the b_Yj cycles
are indexed by β-orbits and use precisely their X tags and the
corresponding E_(Y_j x) tags. Every regular time page therefore has
c₀=n-m connected planar components, one per β-orbit. A singleton
gives an annulus and a matched pair gives a pair of pants.

The outer boundary permutation is fixed: a_Yj b_Yj acts as β on
X and as the identity on E. Its cuff annuli over the whole time
interval are consequently actual fixed covering cylinders. Fill
each of them with D²×I, matching its literal boundary chart. Every
regular time page is now a disjoint union of c₀ spheres. At the two
ends attach the usual sphere balls. This is the same planar-page
closure as before; only the order of installing its cuff collars
and end caps has changed.

A single event t=(u v) touches at most the two β-orbits containing
u,v and the E images of those sites and their β-partners. This is
at most four X tags and four E tags. The other capped components
are unchanged sphere cylinders. There are two local cases.

* If u,v belong to the same β-pair, the event is the bounded
  two-site piece of the prefix note. After filling the cuff
  cylinders it is S¹×S² with two open balls removed.
* If u,v belong to different β-orbits, let s∈{2,3,4} be their
  total number of X tags. Cutting the A bridge leaves s stationary
  balls, and restoring it joins two: the A half has s-1 ball
  components. The B bridge joins its two stationary balls, so
  the B half is one ball. There are 2s-2 disk walls. Their dual
  graph is a doubled-edge star, with one A vertex for {u,v},
  singleton A vertices for the other tags, and the B hub. It has
  free rank s-1. Each incoming planar page contains the doubled
  f_x/g_x loop which kills the corresponding X/E parallel-edge
  difference; u and v give the same difference and all other
  differences occur as well. Capping the two incoming pages
  therefore kills the entire fundamental group. Its boundary is
  two spheres, so it is S³ minus two balls. Removing those two
  incoming cap balls identifies the event cobordism as S³ with
  four open balls removed.

For the second case, simply connectedness plus the two sphere
boundaries suffices: cap them, apply Poincaré, and then remove the
disjoint cap balls. No handlebody-complement premise is used.

Let a be the number of events joining different β-blocks and b the
number within a block, so L=a+b. Compress the untouched sphere
cylinders between consecutive affected events. The resulting graph
of punctured-sphere pieces has c₀ lower cap vertices, c₀ upper cap
vertices, and L event vertices. It has c₀+2a+b edges and
2c₀+a+b vertices. It is connected whenever the full transposition
word is transitive, in particular when Y is full. Its cycle rank is
a-c₀+1. Each within-block event contributes its one additional
S¹×S² summand. Gluing along a tree of boundary spheres adds no
handle, and each remaining sphere gluing adds S¹×S². Consequently

    M ≅ #^(L-c₀+1)(S¹×S²)
      = #^(L-n+m+1)(S¹×S²).                             (3)

For the matching-first word (1), this is #^(m+2g)(S¹×S²).
Retiring its m disjoint initial pieces gives the proved residual

    M_ret ≅ #^(2g)(S¹×S²).                              (4)

There is also a direct sparse mesh for this calculation. Each active
event uses only the bounded set of tags just listed. Each stationary
β-block carries at most four physical sheets. A maximal interval
during which that block is untouched is a literal cylinder with
unchanged slot maps, and has a fixed-size product chart; it need not
be repeated at every other event's time. Every event cuts only
boundedly many such intervals and cuff cylinders. Hence all active
blocks, unused intervals, cuff fillings and end caps have total
size O(n+L). Their clock, wall-boundary and matching port graphs are
retained in these charts. This gives a second proof of the linear
cost in this specialization, without assuming a free common-wall
reparametrization.

Thus arbitrary partial matchings have a linear-size marked realization
in #^(2g)(S¹×S²), with the exact genus defect in (1), after an actual
linear-size local retirement. When g=0 the output is a sphere. The
general lower-bound problem still requires removing the remaining
2g handles at a sufficiently low cost. No superexponential sphere
count follows from (4) alone.

Words independently checked the capped-time event proof, including
the s-1 A balls, single B ball, 2s-2 disk walls, every normal-generator
kill in the doubled star, and the four-holed sphere conclusion. A
separate exact arithmetic check tested the state, exit conjugation,
and unchanged-outside-support identities in 32,716 cases (all
involutions, prefixes and next transpositions through n=5). That
finite check concerns the sheet frames; the topology and cost claims
above use the all-size geometric arguments.

## What a cut at the existing sphere interfaces retains

Suppose the remaining cycles are removed solely by cutting at the bounded
regular-time sphere frontiers, capping each exposed end with an independent
bounded template, and treating any internal handle inside its bounded event
piece. A connected sphere assembled this way has a tree of \(O(n+L)\)
bounded pieces. Marked triangulations obtainable by this particular repair
have at most \(\exp(O(n+L))\) types, even allowing every choice of the cuts.

Indeed root the tree, order the children, and record the block type, chosen
local ports, finite-role marks and sphere gluing at each incidence. There
are finitely many of each since all block and frontier charts are bounded.
There are exponentially many ordered trees with the given number of nodes.
These records reconstruct every resulting marked sphere; several records
may give the same one. Consequently a repair that preserves more than
exponential matching data must retain some geometry beyond these
independently capped local frontiers. In particular, knowing which two
ports were cut together in the construction history does not install that
identification in the resulting triangulation.
