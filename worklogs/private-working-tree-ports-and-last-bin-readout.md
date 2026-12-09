# Private working-tree ports read the blocks without the passive register

Use the fixed binary permutation-block extraction, its common sentinel
parent, rooted connector pooling and decreasing bin order. No archive
owner merger is needed. The final working tree and one last-bin tag
per node give an O(m+g) finite-marked readout of the ordered blocks.
Source proxies, source zippers and passive AB source order are not
needed for its meaning; they may still help remove other geometry.

## Actual tree ports and rotation

Every node v has its own final fresh tip U_v, distinct from all other
final working tips, permanent bins and private archives. For working
edge p--v the final A-caps are A U_p U_v l and A U_p U_v r, paired
along the ACTUAL face A U_p U_v. In link(A) this is an edge joining
the physical AU_p and AU_v directions. Mark these tree faces and the
artificial-root direction. They give the original private tree.

Each clone keeps exactly one A-corner child per old A-corner cell,
with the same link table. Back-cap conversions, shadow collapses and
trivial wall deletions omit A. The entire final A-star therefore has
the initial O(m+g) size and can be retained as fixed stock.

At extraction, replacing a child interval [l,r] changes its parent's
AU-link subpath l--(fine interior)--r into l--U_child--r. These are
the two old-parent A-caps; all other sectors and endpoint germs are
fixed. Children from disjoint intervals consequently occur in literal
fine order in the parent's radial link.

At the sentinel, each block-root face A U_s U_block occurs once in
the circle link of AU_s. The incoming artificial-root face cuts the
circle, and one oriented flag sets its direction. Its marked child
faces recover the ORDERED block sequence, avoiding a block-permutation
loss. The whole AU_s star has O(r) cells for r blocks. At a singleton
node, cut its radial rotation at the incoming tree face to order its
two children; alternatively mark the two child faces left/right with
finite bits. Every junction uses the same actual AU_v direction.

## One constant tag per node

The node's own label is min C_v, so it is v's LAST visit. Write R_v
for that permanent bin. Choose one guard/archive cell A U_old T_v a_v
from its singleton packet. The final clone deposits

    R_v U_v T_v a_v.

It contains the real final cohort tail e_v=R_v U_v. This cell survives
shadow contractions: it has one old tip and one fresh tip, not two
current shadow tips. Later ancestor-only updates omit it. No archive
owner merger is used, and a source zipper on T_v-s_v does not touch
this guard-side cell.

Its actual U_v T_v a_v face is paired to the final live A-cell
A U_v T_v a_v. Mark this pairing and the two cells' corner roles.
It identifies R_v with the intended private AU_v port by face
incidence, not merely by the true name U_v. Even a later alias of
working names would not erase this correspondence if the marked
A-star and tag pairing stay literal.

The same physical e_v is the child closing edge of the incoming
terminal wall and the parent final-tail edge of both outgoing walls.
Thus the parent-child connection is the actual three-edge path

    R_p -- U_p -- U_v -- R_v,

using e_p, the final working edge and e_v. No separate matching of
incoming and outgoing node occurrences is supplied as data.

## Optional bounded terminal collars

If the last two ordinary letters of a parent's allocation have
opposite child types, its child minima are those last two bins
before its own minimum. After the last full visit, one child wall
has two more parent-only updates and the other has one. Their
terminal blue cycles therefore have five and four sectors:

    (R_child,R_other,R_parent,U_parent,U_child),
    (R_child,R_parent,U_parent,U_child).

The whole rows and their A-caps cost O(1) per edge, also at the small
binary nodes. Sentinel-to-block walls likewise have bounded trailing
updates since every block contains all ordinary bins. These retained
rows supply a small incident collar. The basic decoder does not need
this end restriction: its A-caps and last-bin tags are already small.

## Decoder and preservation obligation

Read the marked working tree in link(A), order the block roots by
the sentinel radial circle, and order the two child ports. Read each
node's bin corner from its marked last-bin tag. Inorder traversal
recovers the block permutation. Fix one canonical reference block;
its ordered nodes register all bin names. Equality of the actual
bin vertices on the other tag corners gives their labelings.

The fixed stock and role marks cost O(m+g). No numerical time labels,
passive AB source order or external correspondence list is required.

A later operation must preserve the actual A-star tree/rotation
charts, the tag pairings, and the equality partition of their BIN
corners. Fixed cell names alone do not prevent an outside native
contraction from merging different bin vertices. Keeping the bins
outside the selected forest, or a relative replacement fixing them,
suffices. Any source-history cleanup must also preserve the chosen
guard-side tag cells and the A-tree faces. This proves the inverse
chart, not a cheap filling for the remaining long wall disks.

## Smaller protected support for a red-forest contraction

The whole-A-star option above is a convenient relative-exchange
boundary, not a claim that native red contractions leave every
A-corner cell intact. A red core can lie in such a cell. There is
a smaller sufficient readout for the repaired colour-forest move.

Assume A, every U_v and every R_v are outside the selected red
forest. Mark the actual tail edges U_v R_v, the working edges
U_p U_v, the tree faces A U_p U_v and their incident caps. A tree
cap has only its one fine guard as a possible selected-red corner,
so contains no selected edge and cannot be removed. The tree face
has no selected endpoint and cannot be a selected-cell flank.
The repaired contraction does not identify two opposite blue edges;
its flank-cycle repair ensures their physical survival. In particular
the marked tails and working edges survive. Their U_v and R_v
vertices stay distinct because only red vertices are contracted.
Their graph incidences therefore suffice without retaining every
original last-tag tetrahedron.

Around AU_v, a selected red edge xy can affect its circular link
only through a cell A U_v x y. The contraction removes that link
sector and joins its red endpoint directions. The marked child
and parent directions are unselected and are never such endpoints.
Repair subdivisions insert sectors without changing their cyclic
order. Thus the restricted rotation of the marked tree faces stays
literal, including the block order at the sentinel. This checks the
root-order support under the repaired red-forest contraction itself.

The assertion is specific to a forest avoiding the working and bin
vertices. Collapsing a common BLUE bin path would identify the R_v
and invalidate this decoder unless further inverse data were supplied.
