# Recovering the actual route triangles from a marked sphere

In the [two-pole construction](matching-writes-along-two-face-bridges.md), the
final tetrahedron table determines the entire sequence of chosen bridge
triangles up to isomorphism after marking a constant number of corner roles
per cell. In particular two routes which pass through the same older
receipts in the same order can still give different recoverable histories.
This applies when the active pole changes and when a material receipt occurs
at several distinct edge directions on one route.

Retain the existing two station-path colours and their marked starts. In
each tetrahedron introduced by a write, mark its new receipt corner and
its active-pole corner, and mark whether its old triangle lies on a bridge.
There are two poles and all relevant triangles have three distinct material
vertices. These flags range over an absolute finite palette. Sheet labels,
triangle numbers, write times, hop positions and pointers to earlier cells
are unnecessary.

## Removing the last write

All receipt vertices remain distinct. Their material neighbours identify
one station on each path. Reading the first path identifies the latest
receipt `R` among those still present. The tetrahedra whose marked birth
corner equals `R` are precisely the cells to remove. A tetrahedron written
later can contain an older receipt as a bridge tip, which is why the birth
corner is marked.

Pair the cells to be removed across the facet opposite their marked active
corner. The relative cap glues the two original banks of *each individual
cut triangle* across this facet. Its two direct-guard switches act on
facets opposite `R`, so this bank pairing is still present.

Consider one such pair and inspect its two facets opposite `R`.

* If they meet two exterior facets, delete the pair's cells and glue the
  exterior facets together. The three original corner materials on these
  facets are distinct. Match equal materials, which uniquely specifies the
  face map including its orientation.
* If the two facets meet each other, leave the exterior pairing alone. This
  occurs only at a switched direct guard. Before the switch the two cap
  cells each met an old facet. Cutting both joins and making the crosswise
  switch paired the two cap facets together and the two old facets
  together. The old-old glueing already matches the three original corner
  materials.

The first case also covers a guard switch interchanging the two exterior
neighbours. Identifying their original material corner names gives the
same preceding face map. The two guard pairs use distinct private station
triangles, and their switches preserve the interior pairing of every
bridge pair. Carry out all deletions and all exterior gluings together.
There is no choice of a crosswise orientation left to resolve. The result
is exactly the preceding triangulation, with all its surviving marks.

The bridge pairs are always in the first case. Consequently their old
tetrahedron facets give the individual chosen triangles in the preceding
table, including which of several parallel triangles was selected.
The cut graph in the active vertex link gives their order. Its bridge
is the unique simple path from one station triangle to the other, and the
two station colours specify the orientation. A material helper can repeat
along this path: its occurrences are distinguished by the actual link
vertices and triangle flags. The prescribed virgin tetrahedra of the two
stations give the direct guards. Repeating the deletion in decreasing
source order recovers each step.

## Counting histories

For any stock family with these station marks, cap marks and prescribed
read order, histories are counted up to isomorphism of the marked stock.
In the stock above the two paths distinguish all station positions. An
isomorphism of a connected face pairing is determined by the image and
local vertex permutation of one tetrahedron, so at most `24 N₀` initially
numbered descriptions represent the same unnumbered history on a stock of
size `N₀`. A fixed construction applied equivariantly to the same preceding
route introduces no extra indexing choices. If cells of a cap are indexed
in a verifier, relabellings of these new cells are counted only once.

Let `H` count the inequivalent histories ending at size at most `M`.
Some `N ≤ M` has at least `H / ((M+1) C^M)` unmarked spheres, for an
absolute `C`. The finite palette gives the exponential divisor; the
`M+1` is the pigeonhole factor for size. Thus the entropy of choices of
specific true triangles contributes alongside that of the station
permutation. Histories which have identical chosen facet sets at each
step and differ only in the order in which a search algorithm lists them
are the same history.

The [Regina regression](verify_reversing_two_pole_route_histories.py)
performs the inverse on a single-pole schedule and an alternating schedule.
At every deletion it compares the recovered set of bridge triangles and
the *complete labelled face table*, including every gluing permutation,
with the saved input to that write. The saved table and triangle list are
used only for comparison after the inverse. The birth-cell detection uses
the actual marked corner and the named station neighbour. In the test
layout the detected cells happen to form the final interval of tetrahedron
indices, which allows deletion without reindexing the older comparison
flags.
