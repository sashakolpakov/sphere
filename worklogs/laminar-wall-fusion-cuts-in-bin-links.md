# The available wall-fusion cuts form a laminar family

Use the guarded initializer and preconverted wall updates. Retain
ALL intermediate closed rows during pooling, including degree-two
rows, and perform no guard-axis contractions yet. This keeps the
original guard names distinct. The following gives the cut charts
and their dual tree; it does not compress that tree's source-free
degree-two stretches or supply an identity decoder after deleting
its bridges.

## Keep the actual fusion bigons until postprocessing

For one original working edge, each full visit creates one new
physical axis and an actual fusion bigon between the old and new
axes at that bin station. Partial updates fuse only the current
axis with its newly deposited continuation. Regard the successive
full-visit axes as vertices of a chronological path; its edges
are these distinguished full-visit bigons.

Once created, the two station faces of a bigon survive pooling.
A later partial update changes the live working end, not an old
permanent-bin station. A later full update removes only the sector
on its two live working tips. It does not remove a sector adjacent
to an earlier permanent-bin station. Archive owner moves open
one-live/two-nonfine faces, whereas these wall station faces have
two fine guards. Their actual fine radial directions survive the
owner move even when a true archive name becomes a bin name.

Keeping degree-two rows is necessary here: deleting such a row
would remove its two station faces. With them retained, every
chronological path edge still has its two actual faces and common
guard directions at the end of pooling. This uses physical face
occurrences, including when the initial cap archive later acquires
the same true name as another station of its row.

Fusing other edges of the chronological axis path cannot identify
the two axes of a remaining path edge: contracting edges of a path
leaves the endpoints of each uncontracted edge distinct. Therefore
the opposite-axis distinction needed by its degree-two flattening
continues to hold.

## Noncrossing in each actual bin link

Fix an original bin b. It has at most one full-visit bigon for each
original working edge. Each bigon is an embedded two-edge circle
in the sphere link of R_b, with vertices the actual directions to
that edge's two guards.

The original guard-pair graph is a forest. Two different working
edges therefore have different guard pairs and share at most one
guard. Their bigons share no link edge and at most one link vertex.
This remains true if a guard has several distinct physical radial
directions: equality of a direction can only reduce these possible
intersections, not add a second common guard.

Two embedded circles on a sphere which meet in at most one point
cannot cross transversely at that point. A crossing would change
sides once, contradicting the even intersection parity of closed
curves on the sphere. At a shared link vertex their two pairs of
edge germs therefore do not alternate. The full family is mutually
noncrossing, with possible tangencies at those vertices.

Split R_b along any one bigon. Every other bigon lies entirely on
one of its closed sides. If it shares a link vertex, both of its
incident edge germs go to the same daughter copy of that radial
direction. Hence it remains a literal two-edge circle in one
daughter's sphere link. Repetition proves availability of every
remaining cut, in any order.

The subsequent bridge flattening changes only the chosen wall's
two-guard station faces and fuses axes of that same guard pair.
It does not open another bigon's faces. Fusions at a different
bin also open only faces of that other bin, and the chronological
path argument keeps each remaining opposite-axis pair distinct.
Thus these cuts and fusions can be performed after pooling without
assuming that arbitrary postponed cuts survive.

## The cut-dual tree and the remaining geometric target

One may first perform all the vertex splits and retain their new
degree-two bridge edges. A later split uses old wall faces with a
different guard pair, so does not open an earlier bridge's cells.
Its bridge direction is non-fine and lies off the new cut. Each
earlier bridge retains one endpoint on the appropriate daughter.

For each original bin the bridge graph is consequently an actual
tree: splitting a vertex of a tree, distributing its incident edges
between two daughters and adding the new bridge preserves that
property. Its vertices carry precisely the source spokes placed in
their link regions. Flattening a bridge fuses its two wall axes but
DELETES that identity edge, so the full tree is not automatically
retained in the final triangulation.

Prune source-free terminal branches in this dual tree. Their cuts
can be fused without separating any source set. In the remaining
minimal subtree joining the source-bearing vertices, the number
of source-bearing and branching vertices is O(s_b), where s_b is
the number of sources in bin b. Its remaining long stretches have
source-free vertices of degree two. Summed over bins, there are
O(m) maximal stretches, although their total subdivision count
can be much larger.

Geometrically a source-free degree-two region in the ORIGINAL bin
link lies between two noncrossing cut circles. After giving tangent
circles disjoint small parameter collars, that region is an annulus.
Concatenating a maximal stretch in this original parameter sphere,
and ignoring its pruned source-free side cuts, again gives an annulus
with the two end cut circles. Retain its original parameter-region
maps and the inherited row sectors and bank maps throughout the
history. They specify the annular guide precisely.

After actual splits and bridge flattenings, the relevant sectors may
lie in several different daughter links. A free fusion does not glue
those daughter links back together. Thus the annular guide is not
already a single current three-dimensional relative exchange support.
Realizing it by actual current collars or another paid reconstruction
is part of the next geometric obligation. No triangulated collar is
priced here, and none of the inherited geometry is discarded.

In particular the O(m) number of maximal annuli is not a bound on
their total cells. A relative annular replacement preserving a
short same-bin witness, the non-wall interfaces and the source
decoder is still needed before these stretches can be charged
linearly. Adjacent identity bridges generally lie on different
wall axes, so the existing two-sector-turn replacement does not
automatically apply to them. Declining all source-separating cuts
would leave the stretches intact and has no such linear count.

Root independently checked the noncrossing parity argument, continued
bigon availability, chronological-axis distinction, and the material
cut-dual tree. The distinction between the original parameter annulus
and a current three-dimensional exchange support was made explicit
following that review.

## Independent root review

Root checked station-face custody with intermediate trivial rows retained.
Later live-end updates and non-fine archive-owner faces do not open these
two-guard faces. Distinct guard-forest pairs give at most one common actual
radial direction in each bin link; parity on the sphere excludes alternating
germs there. Both germs of another bigon go to one daughter. Earlier bridge
directions are non-fine, so lie off later two-guard cuts and retain one
daughter endpoint. The material cut-dual graph is a tree by vertex-splitting
induction. The chronological axis path separately ensures that a remaining
bridge has distinct opposite axes when flattened.

The terminal/branch count is a tree count, not a mesh estimate. The annulus
is initially an ORIGINAL-LINK parameter region, including pruned side-cut
regions before their split/fusion identifications. Separate daughter links
are not automatically one literal current annulus. A reconstruction must
retain the parameter-region maps and construct an actual relative
three-dimensional support. This audit does not supply that support or
its cost, nor a short witness for a long terminal-tree stretch.
