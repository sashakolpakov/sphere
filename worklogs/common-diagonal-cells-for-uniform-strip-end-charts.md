# A linear three-dimensional change between uniform strip charts

For the balanced shared-grid word source, the central ball can expose
full vertical level lines on selected front strips and full horizontal
level lines on selected back strips at linear cost. Their quadratic
intersection count in a common planar refinement need not be paid.
The event points are paired exactly with their own occurrences.

This changes the central ball mesh while retaining literal straight
event arcs. It does not change any event incidence or free-group word.
It does not route the variable matching in a hub or ordinary handle.

## One unit cell

Fix 0<a_1<...<a_r<1 and let p_i=(a_i,a_i) in Q=[0,1]^2.
Let gamma be the diagonal from (0,0) to (1,1). The vertical lines
x=a_i together with gamma cut Q into O(r+1) polygons of bounded
size: gamma meets each level line only at p_i. Triangulate these
polygons to obtain a chart V of size O(r+1). Similarly, the
horizontal lines y=a_i together with the SAME gamma have a chart
H of size O(r+1). Both induced diagonal charts have exactly the
same ordered vertices p_i and the two corner ends.

In the actual cube Q x [0,1], retain the proper rectangle
gamma x [0,1]. Divide it by the r literal vertical arcs
p_i x [0,1] and triangulate its r+1 subrectangles. Put V on the
bottom face and H on the top face. On each of the four physical
side panels, triangulate the polygon with its prescribed bottom
and top subdivisions, retaining its two literal corner rails.
All four panels together have O(r+1) triangles and match the
end charts on the SAME physical square edges.

The proper rectangle cuts the cube into two triangular prisms.
Each is a convex ball with a triangulated boundary of O(r+1)
triangles. Cone these boundaries from separate interior points.
Their meshes agree on gamma x [0,1]. This gives O(r+1)
tetrahedra in the original cube, with the prescribed V and H end
charts, actual side panels, and identity occurrence pairing by
the r straight event edges. There is no rotated rim identification,
side-panel permutation, or unspecified boundary isotopy.

Root supplied this direct common-diagonal construction in the
independent audit. The routing agent checked the induced diagonal
meshes, the same-edge side panels, the two convex halves, and the
fact that every event arc stays interior except at its two ends.

## Assembling the central ball

In the shared square grid, keep unit event cells separated by the
existing corridors. In an active cell put r diagonal mesh points
p_i with the chosen common values a_i. Some may be unused dummy
vertices. Use the preceding cell filling there. Other cells can
retain a fixed mesh. Split the corridors into coarse rectangular
prisms using the grid lines. Match the refined rectangular side
charts of adjacent cell fillings literally.

On a front corridor face, any required vertical level lines form
parallel arcs. On a back corridor face the required horizontal
level lines are also parallel. There is no common planar refinement
of those two faces: they are different faces of a three-ball.
Triangulate all six boundary faces of each corridor prism with the
required subdivisions and cone the boundary from an interior
vertex. Each refined edge has only boundedly many neighbouring
coarse pieces. The total cost is therefore the sum of the actual
cell and corridor boundary inventories. It is linear in the number
of inserted level points, plus O(q^2) for a q-by-q coarse grid.

Every cell filling and corridor prism is a ball occupying its old
rectangular position with the specified boundary map. Their union
is the original central three-ball. The event strands in different
cells are disjoint; in each cell they connect exactly the same
diagonal occurrence indices as before. Thus all handle pairings
can be retained unchanged. Only the central event tangles and
their end triangulations have been replaced.

## Uniform full-grid and balanced-hub consequences

For the full uniform transition family, make all q^2 cells active.
The front ports then have full vertical r-level strip charts, and
the back ports have full horizontal r-level strip charts, at cost
O(q^2(r+1)). With q=g+1 and m=g^2 r this is O(m+g^2), with an
absolute coefficient. Cells with fewer events use dummy points;
there is no missing-occurrence identification.

For the balanced hub source k=gr, only the hub row and hub column
need be active, including their anchor and central intersection
cells. There are O(g) such cells. The entire front hub port has
its vertical r-level chart and the entire back hub port has its
horizontal r-level chart. Every leaf port has just one occupied
cell, carrying the corresponding local V or H chart. The remaining
leaf-port regions can be triangulated with O(r+q) flags per affected
port while retaining their fixed outside rims. The full hub levels
subdivide its two terminal rim intervals; these O(r) refinements
are included and absorbed in relative outside collars at linear
cost, not identified with an unchanged rim for free. The central ball
therefore costs O(gr+g^2)=O(k)+B_g.

The fixed leaf matching still has linear relative cost. Use its
fixed product tube and the same common-diagonal cell construction
to match V and H while retaining the ordered occurrence pairing.
Its now-refined lateral annulus has O(r+1) flags. A collar in the
fixed tube complement absorbs these into the fixed outer handle
chart at O(r)+B_g cost. Sum over the leaves. The anchor is one
strand with the other diagonal mesh points unused, again a linear
relative cell problem. Thus the entire fixed outside of the hub
still costs O(k)+B_g with an absolute coefficient on k.

This provides a new concrete hub boundary convention: both strips
have complete uniform transverse level lines, at the same linear
outside cost as the earlier fan-and-diagonal convention. The hub
pairing itself is still the variable datum. It may be selected up
to the permitted simultaneous parallel-transition relabellings,
but its actual relative three-dimensional mesh must be supplied.
No sublogarithmic coefficient for that remaining piece is proved
here.

Root independently audited the assembly and hub cost. Each actual
grid edge belongs to only boundedly many coarse prisms, so matching
the side panels propagates O(r) flags to a bounded neighbourhood of
an active cell. Front vertical and back horizontal lines are meshed
on different boundary faces. The common diagonal alone carries the
identity event pairing, and its product splits the cell into the
two balls used in the proof. Activating only the hub row and column
therefore costs O(gr+g^2), including the affected leaf charts. The
new hub rim subdivisions and leaf-tube annuli require the stated
linear collars; they are not treated as unchanged boundary charts.
