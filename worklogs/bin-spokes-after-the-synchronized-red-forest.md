# Bin spokes after the synchronized red forest

Contract the physical red rim path P and choose exactly one of the
two proxy edges T_i-z_i at every source. Denote the resulting red
vertex by H. This note tracks the actual radial face pairings; it
does not infer edge equality from the common endpoint names H,R_j.

The answer is negative in general: sources assigned the same bin
need not use one physical H-R_j edge. Earlier detached sources
separate their directions. Collapsing the common blue path then
identifies directions belonging to different bins as well.

## What the source zipper identifies

Before detachment, the two sides of the source history can have
different physical T_i-to-cohort directions. At a forward zipper
step the old source leg has two tetrahedra. Its 2-to-0 deletion
identifies their opposite edges, namely the two directions from
T_i to the NEXT cohort station. This is a physical edge merger.

The initial T_i-to-old-working-tip direction is already common.
Thus, for a source detached at bin c_i, the zipper has coalesced
the two T_i-R_j directions for every j<=c_i. At j=c_i the selected
R_j-s_i collapse uses that common direction and the old source
spoke T_i-s_i. The source spoke becomes that same T_i-R_j edge.

For j>c_i there is no further source zipper. The two physical proxy
cores carry the two future sides separately. Contracting the chosen
T_i-z_i core identifies z_i-R_j with ONE of the T_i-R_j directions.
It does not identify the two T_i-R_j directions with one another.
The unchosen proxy core becomes a red loop retaining this distinction.

## The ordinary radial graph at a fixed bin

At R_j, each selected rim-path edge supplies the ordinary triangular
page pairing its two red-to-R_j directions. Adjacent fine/guard
pieces share their actual R_j direction by the initial A-link maps.
At archive T_i the two rim-path sides share that direction exactly
when j<=c_i, by the zipper calculation above. For j>c_i they are the
two separate proxy sides. The selected proxy edge adds a branch
on one side; it does not reconnect the gap.

Therefore the ordinary selected-red radial graph is the ordered
rim path CUT at every source i with c_i<j, with private branches
from the selected proxy edges. Its components are the remaining
source intervals. Contracting these radial trees gives one physical
H-R_j spoke per such component. In particular two j-sources are
joined by the prescribed pairings precisely when no earlier-target
source lies between them. A pattern j,k,j with k<j is the simplest
failure of global same-bin edge equality.

This is the equality produced by the ordinary face table. A native
legality repair that stars some of these pages can split a component
further. Such a repair cannot be silently assumed to restore the
missing cross-gap identifications. One may preserve these ordinary
radial trees when choosing cycle-breaking pages, but any additional
identifications through exceptional stock require their own table.

Thus these spokes at best recover the local bin groups separated
by earlier targets, which are the recursive-minimum extraction
groups. They do not themselves supply equality between all local
groups of one global bin.

## Collapsing a blue transition merges the two sides of a new gap

At the birth of one proxy, let R=R_(c_i) and R'=R_(c_i+1). After
contracting one proxy core there is one physical spoke h=H-R,
but two physical spokes h_left,h_right from H to R'. The remaining
loop row supplies TWO distinct actual pages on the common blue
edge E_(c_i)=R R':

    (h, E_(c_i), h_left),   (h, E_(c_i), h_right).

The radial graph for collapsing E_(c_i) is the fork

    h_left -- h -- h_right.

It is a tree, so the ordinary radial acyclicity test does not remove
it. The collapse identifies all three physical spokes. Thus it
merges the future sides of an earlier-source barrier and identifies
directions at DIFFERENT bin levels. As the level increases, these
forks are exactly the refinements obtained by cutting the source
interval at newly detached sites. Ordinary path flattening contracts
that refinement information instead of preserving bin equality.

The existing native proxy probe, run with --collapse-proxy and one
further clone, verifies the fork directly: one T-R edge, two T-R'
edges, one R-R' transition, and two triangles respectively using
the common first edge and the two different second edges. In that
run the edge indices were 58, {57,69}, and 9; the two actual faces
were 73 and 96. The conclusion uses their incidence, not the numbers.

A specially chosen repair might retain selected old directions by
breaking these pages, but it must specify which directions, how
source flags attach to them, and how global same-bin groups are
recovered. Merely marking the final H-to-collapsed-blue-vertex edge
does not read the old bin partition. The ordinary red-then-blue
forest contractions therefore do not yet provide the needed inverse.
