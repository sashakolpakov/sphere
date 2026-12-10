# A marked solid torus for the off-diagonal splice

The three successful phase tuples of the six-cube splice give a replacement
homeomorphic to the original relative to its entire torus boundary. This
transfers the sphere certificate to every host with the same marked
two-hexagon cut, independently of the ambient knot type.
[Splice conventions](unknotted-constituents-of-sphere-dipoles.md)

## The cut

In a sphere dipole, bisect the long rank-$03$ edge of each cube at its
midpoint. Each of its six monotone tetrahedra splits into two. Their
middle triangles form a hexagonal disk $Q_c$ with one central vertex.
The six boundary edges of the abstract hexagon are the six rank-$12$
edges, one per coordinate order. The boundary can acquire identifications
in the quotient. All lower half-cubes together form a ball, the cone
from the lower pole on its link with each facial triangle hexagonally
subdivided. The upper halves form the analogous ball. Each registration
pairs one entire hexagonal face of one ball with a face of the other.

For two distinct marked host cubes $i,j$, open all six triangle pairings
in each of $Q_i,Q_j$, keeping every other pairing. Combinatorially this
means taking the quotient again from the tetrahedra with only the
remaining pairings. A vertex or an edge may therefore split. It would
give a different operation to keep all the old edge and vertex IDs by
hand. The unopened part is the **exterior** $X$. Write $(c,h,t)$ for
its 24 exposed triangles, where $c=0,1$ stands for $i,j$, $h=0,1$
means lower or upper, and $t=0,\ldots,5$ indexes the step orders
$(012,021,102,120,201,210)$. Each triangle has one rank-1 corner, one
rank-2 corner, and one hexagon center.

The sufficient hypothesis is that $X$ is a compact orientable
3-manifold, its whole boundary consists of the 24 named triangles, and
their named triangle maps give a boundary triangulation isomorphism
with the cut of cubes 0 and 1 in the six-cube seed. One may choose a
permutation of the three axes at each host cube before applying this test.
This marking respects all triangle incidences, including any repeated
ambient IDs. Equivalently, for a genuine boundary surface one can test its
following edge pairs. The radial edges inside each of the four hexagons
are naturally paired within that disk. For the outer rank-$12$ sides,
use the following table.

| Step indices of the first and second hexagons | Pair of exposed triangles on that side |
|---|---|
| $(1,0),(2,4),(3,5),(5,3)$ | For each pair $(t,u)$ and each $h$, pair $(0,h,t)$ with $(1,h,u)$ |
| $t=0,4$ | Pair $(0,0,t)$ with $(0,1,t)$ |
| $u=1,2$ | Pair $(1,0,u)$ with $(1,1,u)$ |

The endpoints are fixed by their ranks. This describes every edge
pairing of the entire cut surface and hence its vertex identifications.
Using the edge cells avoids merging distinct edges sharing endpoints.
The two marked seed hexagons are embedded and intersect along two
disjoint intervals of one and three edges. The side labels supply
additional data beyond these interval lengths.

## Relative replacement

The off-diagonal splice opens the corresponding two seed hexagons as
well. The four resulting host faces are matched to the four seed faces.
The lower-to-lower and upper-to-upper identifications produce the two
link connected sums. The remaining two identifications are the crossed
orphan registrations. All surviving registrations remain in place.
Gluing individual triangular faces in this way can identify new edges
on the seam. For the relative comparison, insert a collar of the marked
boundary between these gluings and the exterior $X$.

Let $P$ be the collar with the original opposite halves restored along
its far end. Let $P_\sigma$ instead be the collar with the cut seed
attached along its far end by the off-diagonal prescription. Each
leaves the near end of the same marked collar untouched. The original
host is $X\cup P$ and the modified host is $X\cup P_\sigma$, with exactly
the same attaching map from $X$. This follows from the collar theorem,
or by shrinking the inserted product collar inside $X$.

**Theorem.** For the phase tuples
$(0,1,1,1)$, $(1,2,0,0)$ and $(2,0,2,2)$, the identity between these
marked near ends extends to a homeomorphism $P_\sigma\to P$. In
particular the modification preserves the homeomorphism type of every
host satisfying the cut hypothesis. Its cube count increases by four.

**Proof.** On the seed boundary, construct each collar by triangulating
the 24 triangular prisms in common rank order. For $P$ restore the six
triangle gluings per port. For $P_\sigma$ attach the cut seed using its
native facet charts. With $j$ a host axis, $s=(s_0,s_1)$ the orphan
phases, $h_A,h_B$ the link-sum phases, and $q_0=1,q_1=2$ the original
seed port phases, the four host-to-seed axis maps are as follows. The
expressions are modulo three.

| Host face | Seed face | Image of $j$ |
|---|---|---|
| $(0,0)$ | $(0,0)$ | $h_A-j$ |
| $(1,1)$ | $(1,1)$ | $2q_1-h_B-j$ |
| $(1,0)$ | $(0,1)$ | $q_0-s_0+j$ |
| $(0,1)$ | $(1,0)$ | $s_1-q_0+j$ |

At the upper pole the oriented native facet coordinate of axis $j$ at
port $c$ is $q_c-j$, which gives the change of charts in the table.
Rank 1, rank 2, and the center are matched to their respective types in
each central triangle.

The finite calculations are recorded in the
[native plug verifier](verify_marked_hexagon_replacement.py). The
original cut seed, $P$, and all three $P_\sigma$ are compact, orientable
solid tori. The verifier uses Regina's solid-torus recognition and checks
that the entire boundary in each case is a torus with 24 triangles. For
each $\sigma$ it glues $P$ to $P_\sigma$ along the identity in the near
collar markings and computes the integral first homology of the closed
result. It is $\mathbb Z$ in each case.

For two solid tori glued along a marked torus $T$, Mayer–Vietoris gives
$H_1(T;\mathbb Z)/\langle\mu,\mu_\sigma\rangle$, where the two meridians
are primitive. Rank one therefore gives $\mu_\sigma=\pm\mu$. A boundary
homeomorphism preserving the unoriented meridian extends over a solid
torus. To see this, extend first over meridian disks, cut along the
disks, and extend the resulting sphere homeomorphism over a ball. Thus
the given identity marking extends. Gluing this extension to the
identity on $X$ proves the claim.

## Which original middle edges split

The homeomorphism relative to the collar controls the ambient
3-manifold. The original cube cells have additional information.
Write $A,B,C,D$ for the four common rank-$12$ sides in the order
$(1,0),(2,4),(3,5),(5,3)$ in the boundary table. The following
transitions give their true edge classes in the modified cubulation.

| Phase tuple | Shared host edges whose two cut pieces stay distinct |
|---|---|
| $(0,1,1,1)$ | $A,B$ |
| $(1,2,0,0)$ | $B,D$ |
| $(2,0,2,2)$ | $A,D$ |

Each remaining shared edge rejoins to one edge. No distinct original
host edges merge. To verify this, take the 24 named host triangle sides
and the edge pairing on the marked boundary. Across the inserted seed,
the second pairing is the seed boundary pairing pulled back by the four
phase maps. The orbits generated by the two pairings are exactly the
host-side incidences of new true edges. In all three rows there are ten
orbits. Each contains one old edge label, and the two orbits for every
split label are distinguished by $h$. The verifier computes these
orbits directly.

The hypothesis specifies the original hexagons after regluing as well.
They each have six distinct middle vertices. Together with the distinct
extreme vertices this forces both marked host cubes to be embedded.
In an ordinary chain of the six-cube seeds only the two terminal cubes
are embedded, so the criterion has at most one unordered candidate pair
there.
