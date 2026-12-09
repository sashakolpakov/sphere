# A material chord survives, but its access reset leaves a meridian

Start with C4*C_(2m), with the C4 vertices ordered U,A,V,B and the other
cycle ordered k_i,t_i. This is the ordered-site sphere used in
[the tree receipt construction](receipt-writes-along-trees-in-a-single-vertex-link.md).
Choose distinct k_i,k_j that are not adjacent in the original cycle.
Cut the working U link along k_i--A--k_j. This adds four tetrahedra and
gives a fresh receipt w. The two new physical UA directions are denoted
A_L,A_R in lk(U); their true endpoint name is still A. The V-star and
all its indexed face maps remain untouched in every operation below.

## Two elementary ways to materialize k_i k_j

First, on the common wA edge use the actual wAk_i and wAk_j faces for
a 0-to-2 move. The two new tetrahedra have corners w,A,k_i,k_j and
omit U. They contain a new physical k_i k_j edge. The wA edge has
split into two degree-three daughters. Either daughter is collapsible
in this local template. After that collapse, k_i k_j survives in one
U-free tetrahedron and has degree one. The two physical UA edges do
NOT coalesce. In particular, identifying the true names w and A does
not restore universal UA access.

Second, use the two-cone archive on the quadrilateral

    k_i, A_L, k_j, A_R,

with diagonal k_i k_j. Its four cells are two U-side and two w-side
tetrahedra. This supplies one physical chord, of degree four, and no
Uw edge. The unique wA edge has degree two and is collapsible. That
collapse consumes the two w-side cells; the chord then lies in the
two U-side cells, and the two UA directions still do not coalesce.
Flattening this remaining degree-two chord would erase the proposed
material decoder itself.

## The transition tetrahedron exposes the actual meridian

Instead keep the archived w and perform the legal 2-to-3 move on the
shared U k_i k_j face of the U-side cells. There are now two U-side
cells and the transition cell

    [A_L, A_R, k_i, k_j].

Their new degree-three edge e=A_L A_R is a true loop at A. The real
chord k_i k_j is now entirely outside U, in the transition cell and
the two retained w-side cells.

The physical face identifications matter. In the face A_L A_R k_i,
the two A-to-k_i sides are the SAME physical old Ak_i edge. Thus this
face is a monogon disk D_i with boundary e and centre k_i. The analogous
face is a disk D_j centred at k_j. Their interiors are disjoint, and
their union is an embedded two-sphere. At A its link is the four-edge
circle through the two ends of e and the distinct Ak_i,Ak_j directions;
there is no pinching at the repeated A name.

The three U-free tetrahedra just described form a ball Q bounded by
D_i union D_j. The chord k_i k_j is a proper arc through Q, with one
endpoint in the interior of each of these boundary disks. The old
two-edge path k_i--V--k_j lies outside Q except at its endpoints.
Consequently it closes the chord to an embedded protected cycle C.

The new loop e has linking number +/-1 with C, and hence mod-two
linking one. Indeed push D_i slightly into Q, and push its boundary
by the same small collar. The resulting spanning disk intersects the
chord once near k_i and misses the exterior V path. Its boundary is
isotopic to e in the complement of C. This proves the claim directly,
without a numerical linking computation.

Therefore a spanning-disk crush disjoint from BOTH the material chord
and the unchanged opposite source chart cannot remove this loop.
A crush through the chord must account for that intersection and for
how the same two source endpoints remain registered afterwards. The
linking statement does not rule out a different paid relative move;
it identifies the precise datum that the suggested empty-disk reset
would discard.

## Native verification

[verify_material_chord_reset.py](verify_material_chord_reset.py) performs
these templates in C4*C12. It verifies the actual 0-to-2 and collapse
predicates, S^3 after every move, and both distinct UA edges. After
the 2-to-3 it checks equality of the two Ak_i sides and of the two
Ak_j sides, inequality of the two UA sides, and the three U-free
chord tetrahedra. Their induced face table is independently recognized
as a ball with exactly two boundary triangles; the chord is an interior
edge whose endpoints lie on its boundary. Every indexed adjacency
and corner permutation in the old V-link table is unchanged.

The native check verifies the local occurrence table. The ball and
linking argument above applies to arbitrary exterior interval lengths
and source positions with this same attachment chart.
