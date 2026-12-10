# Quadratically many pairs admit a sphere-preserving attachment

For every even \(p\ge6\) there is a sphere dipole on \(p\) cubes with
\(p(p-4)/4\) unordered pairs of cubes having the marked torus boundary
required by the two-triangle attachment. Every such pair admits three
phases of the attachment preserving \(S^3\) at a cost of four cubes.
This counts permissible pairs in an actual sphere. Counting unmarked
outputs after many attachments requires control of the pairs surviving
each attachment. [Marked replacement and meridian test](marked-solid-torus-for-the-off-diagonal-splice.md)

## The host and its marked cuts

Label the cubes by \(c\in\mathbb Z/p\), and identify axes without
permuting them across faces. Let \(S\) exchange \(2j,2j+1\) and \(T\)
exchange \(2j+1,2j+2\). Across the faces
\[
                       x=0,\quad x=1,\quad y=0
\]
go to cube \(S(c)\); across each other face go to \(T(c)\). For
\(p=4\) this is the double of the ball made from two cubes joined
along the three displayed faces, which form a disk. An identity-axis
connected sum at one cube with a fresh four-cube block replaces a
vertex of the alternating cycle of adjacencies by a path of three
vertices. The two alternating pairings persist, up to renumbering.
This gives the displayed sphere for all even \(p\ge4\). All cubes
embed. Each corner is incident to faces of both sorts, so the eight
coordinate vertices give the eight distinct true vertices.

The middle hexagon of a cube has one side for each order \(a,b,c\)
of its three axes. That side varies axis \(b\) with \(a=1,c=0\).
Four of the six sides are at intersections of faces of different
sorts. The orbit of each of those sides therefore uses both \(S,T\);
it gives one actual edge shared by all \(p\) cubes, in cyclic order
around that edge. The other sides have orders 021 and 102. Their
identifications are just the pairs of \(S\) and of \(T\), respectively.

Choose non-neighbours of opposite parity. Their hexagons have precisely
the four common sides and all six middle vertices in common. The two
missing sides have one intervening edge on one side of the hexagon and
three on the other. Thus the intersection consists of two disjoint
intervals, one with one edge and one with three. Opening the
hexagons leaves a compact 3-manifold. At a shared vertex the traces
of the two disks in the sphere link are two arcs with disjoint
interiors sharing at least one endpoint, since every shared vertex
is on a shared edge. Their union is connected, so cutting the sphere
link along it gives disks. At an interior point of a selected side
the cyclic edge link cuts into intervals. The remaining local models
are those of cutting along an embedded disk. These checks also show
that the exposed triangles give the whole boundary.

At a common side cut the cycle of cubes at the two selected cubes.
Each of the resulting intervals pairs the same half (lower with
lower or upper with upper) at both ends: on a fixed side one incident
face is lower, one upper, and the order of the two face sorts reverses
at every step of the cycle. At each nonshared side the lower copy
pairs with its own upper copy. Relabel the first cube axes by
\((0,2,1)\) in image-list notation and keep the second chart fixed.
On the four common sides the two step indices then become
\((1,0),(2,4),(3,5),(5,3)\), in the lexicographic step conventions
of the marked plug theorem. All radial edges are paired within their
hexagon. This is the entire marked boundary of the solid-torus
replacement, including the incidence on the two sides of each edge.
The argument is independent of the distance between the selected cubes.
There are \(p/2\) choices for the even cube and \(p/2-2\) for the odd one.

The verifier constructs the actual linked cube tables, compares the
boundary at every pair for \(p=6,8,12\), performs the attachment using
both triangular link sums, and independently recognizes the resulting
spheres for each of the three phases at a selected pair in each size.
[Native face tables and verification](verify_dipole_bank_moves.py)

## Which old pairs remain usable

For these three attachments no two distinct old middle edges merge.
Exactly two of the four shared edges split into their two cyclic
intervals. The other two rejoin. In this host all four common edges
carried the same cyclic order up to reversal. Two untouched cubes
with alternating endpoints relative to the first selected pair now lie
in opposite intervals on the two split edges. They have lost those two
shared sides and cannot have the same marked cut type: non-neighbours
had only the original four common sides and no new edge merger
can supply a replacement. On each unsplit side the old cyclic order
of untouched incidences is preserved up to reversal. With two cuts
there are just two directed intervals to rejoin; orienting the middle
edge and the ambient manifold orients its link. These observations
explain why an initial quadratic count cannot simply be multiplied
at every subsequent size.

The double-counting recurrence loses only one linear factor per
attachment. It asks for a mean sphere-success fraction asymptotically
larger than \(1/p\) by an unbounded factor (or the logarithmic-average
version). The first-step family above meets that scale. Its subsequent
success fraction over the recursively reached hosts has not been
established. [Precisely rooted count and inverse](high-genus-normalizations-in-sphere-dipoles.md#a-success-fraction-sufficient-for-superexponential-growth)

There is a sharper criterion if the search follows a distinguished
cube from one move to the next. Require this cube to be one of the
two input slots. Put the next distinguishing flag in one of the six
output cubes that contain a facet of the attached block. On reversing
the move, its connected six-cube record now contains a *specified*
cube. There are only constantly many such sets in the degree-six dual
graph, as well as constantly many charts and choices of the former
input flag in the reconstructed pair. Thus the inverse multiplicity is
bounded by an absolute constant at every step. Erasing the single
final flag and the ranks costs \(O(p)\) once, for the whole history.
If the mean number of successful partner choices in this flagged
experiment is \(b_p\), the growth test becomes divergence of the prefix
averages of \(\log b_p\) along a subsequence. The starting cycle has
\(p/2-2\) certified partners even for a prescribed starting cube.
Sustaining unbounded branching for this moving flag is open.
