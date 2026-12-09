# Open alternating components are exactly planar face forests

Let G be a connected oriented plane map with m edges, dart rotation A,
and dart-reversal involution U. Let T be an involution on its 2m darts,
allowing fixed darts, and put C=UT, composing right to left. Suppose
every component of the two-coloured U/T graph is a path: after
contracting its U-edges, the nontrivial T-pairs form a forest of paths,
with no loops or cycles.

Then (A,C) is connected and planar **if and only if** the T-pairs can
be drawn as disjoint arcs in the original faces of the subdivided
plane map (A,U), using the prescribed white-vertex corners.
Consequently there are at most 3^(2m) possible T for this fixed G.
This statement does not apply to closed alternating components.

## Corner convention and actual ribbon operation

View (A,U) as a bipartite map. Its black vertices have rotation A^{-1};
each U-pair is one white vertex of degree two with rotation U; its
2m edges are the darts. With this convention face corners have
successor F=A^{-1}U. Corner i at a white vertex means the corner
immediately after dart i and before U(i).

For a T-transposition (i j), attach a ribbon edge at white corners i,j.
Contracting it replaces i->U(i), j->U(j) by i->U(j), j->U(i):
the white rotation is multiplied on the right by (i j). Contracting
the complete new forest therefore gives C=UT. A planar family of
these arcs produces the planar second map (A,C).

Conversely, start with a plane embedding of (A,C). At each C-vertex,
the corresponding forest component is a path of U-vertices. Give
these old vertices their degree-two rotations and insert T-edges in
the designated corners. Its ribbon neighbourhood is a disk. Its
boundary order on old dart attachments is C: after old dart i, a
bridge at i leads to the opposite endpoint T(i), followed by its
old successor U(T(i)); at a fixed dart it is simply U(i).
Replace the C-vertex disk by this ribbon tree, matching every old
dart attachment.

The expanded embedded graph contains the literal old (A,U) map.
Deleting the T-forest leaves its old rotations, not a freely
re-embedded chart with a new registration. Thus each T-edge lies in
one original face, and within each face the arcs are noncrossing.

## Independent Euler proof

Let r be the number of T-transpositions and let f=c(F). The path
hypothesis gives c(C)=m-r, one C-cycle for every forest component.
It also makes (A,C) connected: both darts of each U-edge belong to
the same C-cycle, and (A,U) is connected. Therefore

\[
\chi(A,C)=c(A)+c(C)+c(A^{-1}C)-2m
         =2-r+c(FT)-c(F).
\]

Multiplying a permutation by r transpositions increases its cycle
count by at most r. Equality holds precisely when the disjoint
transposition chords have their two ends in one original F-cycle
and are noncrossing within each such cycle. Indeed a noncrossing
chord splits its face; conversely equality forces every chord to
split in any chosen insertion order, excluding a chord between old
faces and excluding either endpoint alternation.

This gives the same exact planar criterion without relying on the
ribbon expansion picture.

## Native sphere consequence and counting

In the native table (1,A,U,C), the mixed return U^{-1}C=T is an
involution. In the alternating-component presentation a path
contributes no surviving signed variable. Thus every planar second
map in this all-path sector has trivial remaining group and gives
S^3 by the truncated-manifold criterion.

Equivalently, build the family by joining two different current white
components across an empty face arc. Every prefix remains planar
and every alternating component remains open. These are actual
native sphere-preserving registrations at the unchanged table size.

If an original face has d designated corner occurrences, its arcs
form a noncrossing partial matching on d cyclic sites. Choose one
fixed cyclic origin for coding; their number is at most 3^d by the
Motzkin-path encoding. Repeated physical vertices and edge sides are
separate corner occurrences. There are 2m corners altogether, so
the product bound is 3^(2m). Requiring a forest only removes choices.

For a closed alternating component the same ribbon expansion is an
annulus, not a vertex disk. That is precisely where the converse
above stops. Any gain from large paired-star orders must retain
and analyse these annuli.

## Finite verification

[verify_open_alternating_face_forests.py](verify_open_alternating_face_forests.py)
independently compares the U/T forest test, the second-map Euler and
connectivity test, and noncrossing chords in the original F-face
cycles. It exhausts all connected plane A on the fixed U through
three edges and adds larger path, star, cycle and tetrahedral fixtures.
The verifier does not use its face-matching test to build the
candidate T; it enumerates every involution before checking.

The run completed with 92,943 open-component candidates, 7,751 planar
successes, and zero disagreements. The exhaustive first three sizes
have respectively 2, 18 and 432 connected plane charts; the added
tetrahedral chart has 62,701 open-component candidates and 237 successes.
