# A point-push corridor with a constant number of actual fan rows

The long middle of one point-push admits a concrete mixed-row mesh.
It need not have a different red core at every crossed triangle.
The exposed long banks must still be glued to actual neighbours;
their total interface count in a many-letter construction is open.

## The relative corridor

Take a rectangular ball I x Q, with I longitudinal and Q a fixed
transverse square. Retain two straight strands I x {p_1} and
I x {p_2}. Its longitudinal end disks have constant-sized charts.
The four long outer panels have prescribed boundary chains with
L total longitudinal subdivisions. No old interior triangulation
of those long panels is declared fixed.

Choose a straight transverse interval gamma through p_1,p_2,
ending on the square boundary. The proper rectangle I x gamma
contains both strands and splits into three bands along them.
It cuts the corridor into two convex balls. Their coarse polygon
faces are bounded in number; only the outer boundary chains have
length depending on L.

Colour every coarse polygon boundary vertex blue. Each strand
is one unsubdivided blue edge. Put a fresh red face centre in
each polygon and fan its blue boundary to that centre, using
the same fan on both sides of a shared face. Put a fresh red
volume centre in each ball and cone its boundary mesh.
Every tetrahedron is

    [red volume centre, red face centre, b_i, b_(i+1)].

For each face F these tetrahedra are the actual mixed row
E_F * C_F, where E_F joins its volume and face centres and C_F
is the blue polygon boundary. There are O(1) rows, all with
edge-simple banks. A physical blue edge occurs at most once in
each original row. Total sector count is O(L+1). This is a mesh
in the original corridor, retaining both interior strand edges.

At a shared rectangle band, the two incident volume-centre rows
have a whole-circle bank match. Within one volume, adjacent
polygon faces give one compatible bank interval along each
subdivided coarse edge. Thus all INTERNAL matches have an
O(1)-run certificate independent of L. The outside-facing banks
are the supplied red-centre fans on the outer panels; they have
not been charged as separately fixed exterior triangles.

Freeze one incident sector of each strand edge to protect it.
This adds O(1) fixed cells and opens O(1) row pieces and runs.
Constant end data are protected similarly. The local inventory
therefore has bounded h, row count and internal interface count,
physical multiplicity D=1, and O(L+1) sectors. It does not include
unknown external bank matches.

## The fixed point-push ends

Let P be a simple corridor from a moving base puncture to one
stationary puncture, missing the others. Its regular neighbourhood
is a disk containing exactly those two punctures. Separate fixed
small end pads from its long rectangular middle.

Send the moving strand outward on one middle track and back on
the other. In the selected-end pad join these tracks by a fixed
positive circuit around the retained stationary vertical strand.
In the base-end pad join the moving bottom endpoint to the
outward track and the return track to the moving top endpoint.
These fixed proper tangle templates have fixed finite relative
meshes. The stationary strand is retained, not filled by a cone.

The middle template supplies O(1) red cores for the long part.
The moving projection is the out-and-back route and one positive
circuit about the selected puncture. A geometric bend of the
corridor transports the mesh and its panels, preserving the
actual station identities on its long boundary chains.

## Remaining simultaneous assembly obligation

The long top and bottom panels now carry fans adapted to this
corridor. They have not been identified freely with the old
triangulation of the whole punctured disk. If each long triangle
meets a retained exterior tetrahedron, fixed stock is O(L), and
the constant local row count gives no saving. Replacing the fans
by a ladder through a different red core at each station similarly
restores O(L) rows.

A many-letter construction therefore needs an actual assembly
of the exposed fans, including changes of support between letters.
A shared geometric prefix does not certify a matched bank run:
the previous visit to a subtree may differ from the previous
visit to its parent. No O(m) total fixed stock or compatible-run
count is asserted for m requests.

If those global inventories were O(m+g), the existing shared-turn
theorem on length-O(log g) corridors would yield size
O((m+g)(1+log log(g+4))). The present lemma supplies the actual
local rows, bounded multiplicity, retained puncture ends and
protected strand sectors for that implication. Its global
interface hypothesis and a superexponential bound remain open.

Root independently checked the local row decomposition. The
separating rectangle has only three bands even when its outside
rails are subdivided. Face-centre fans followed by volume cones
give literal two-red/two-blue tetrahedra, one physical red core
per coarse face, and distinct blue boundary edges within each
row. Internal face matches are the whole shared band or one
coarse edge chain. Each unsubdivided strand has boundedly many
incident sectors, so protecting it costs only a constant number
of cells and run interruptions. This review does not supply the
unknown matches on the long external panels.
