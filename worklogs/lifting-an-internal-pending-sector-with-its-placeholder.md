# Lifting one internal pending sector leaves its paired placeholder

Let K be a tetrahedron ACxy representing one marked sector of a
physical AC circle. Use its actual ACx and ACy face occurrences.
Assume they are distinct and admit the two-triangle pillow, with
distinct end directions x,y. An ordinary first pending marker with
distinct spent witnesses is a candidate; later enriched applications
must check the actual faces. A 0→2 on AC at these consecutive
directions splits the single K interval from the rest in two cells.

Write P,Q for the added tetrahedra, each with labels ACxy. They share
Axy and Cxy, giving a NEW physical degree-two xy edge incident to
exactly P,Q. On the inside lip K and P share their ACx and ACy facets.
Their new AC circle has exactly these two sectors. On the outside
lip Q occupies the previous position of K in the continuing circle.
All other sectors of that circle remain, in the same cyclic order.
The two copies of the new core xy are one physical edge, distinct
from the old xy in K. Thus Q is an actual placeholder for K. Its
degree-two core identifies its mate P, whose private AC edge leads
to K, at bounded ambiguity. Neither a retirement ordinal nor a
pairing list between independent flags is supplied. The two new
cells have the original true endpoints. The restored outer ACx and
ACy faces use their original Ax,Cx and Ay,Cy rays respectively.

This also applies to successive distinct K on the same large
circle, including neighboring sectors when the specified pillows
are still admissible. Each new operation replaces just its K.
All older little circles and old core stars are disjoint from
the two cut facets in their interiors. The positive orientation of
the continuing circle still gives the original order of all the
literal markers and placeholders. If that continuing word is
subsequently transported by the ordinary pending forest, Q can
therefore be assigned the birth index previously read at K.
Separately check this later transport and preservation of the
two marked tets under any enriched recurrences.

The [occurrence verifier](verify_paired_single_sector_lift.py)
performs all seven lifts, including shared-boundary neighbors, in
the join of a 5-cycle and a 7-cycle. The output is a 49-tetrahedron
sphere, from 35 initially. It checks every original sector in the
order on the large rail, all seven private two-sector AC circles,
and the seven distinct degree-two xy cores back to those circles.

Root independently read the face-pairing argument and the occurrence
verifier, then replayed all seven adjacent lifts to the same 49-cell
sphere. This checks the local extraction and pairing, not future enriched
transport or an independently recoverable retirement time.

## The unrecorded time

An untouched private circle has no inherent temporal address. In
particular, if other operations avoid its sector and preserve all
its incident faces, merely changing the step at which this local
pillow is installed does not provide an archive of that step.
A complete inverse still needs an actual association of retired
K (or Q) to a recoverable current temporal batch. This operation
solves the local extraction and birth-index part only.

## Information in a restricted retirement schedule

Start L initial ordered singleton slots on a pending spine. At
round j (starting at zero), at most L/2^j active bundles remain,
each supported on at most 2^j original slots. Retiring some
members only decreases these individual support sizes. Suppose
there are at most c contiguous retirement runs per current bundle
and all other choices are determined by adjacency pooling and
the ordinary unmatched end escape. There are at most
(2^j+1)^(2c) choices of the intervals in each ordered support:
specify its start and end cuts, allow empty intervals as padding.
The logarithm of the number of complete schedules is bounded by

    2c L ∑_{j≥0} 2^(−j) log(2^j+1) = O(cL).

The same estimate holds on a collection of spines by summing
their initial stocks. It concerns this constrained retirement
channel with known initial order. Thus O(1) end pieces per current
bundle cannot by themselves encode h^q independent birth-associated
timestamps on O(q) initial slots. No such entropy bound is claimed
for arbitrary many isolated single-sector lifts, other available
records, or a newly seeded schedule with independently chosen
positions.
