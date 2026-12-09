# A whole source archive remains in a quadrilateral backing-link disk

Consider one original owned chip J=[x,y] in the
[persistent two-bank source construction](distributed-source-fans-through-a-temporal-graft.md),
before temporal redistribution of its descendants. Initially the two
working tips are U+ and U-, the backing pole is B, and the chip owner
is m. Assume the initial Bm and endpoint seams are actually shared by
the two banks, as in the fresh chip insertion. The B-link contribution
of the chip's four cap tetrahedra is

    R = U+*(x--m--y) union U-*(x--m--y).

This is a disk with boundary x--U+--y--U---x. Include in this disk
every B-link triangle arising from subsequent source-tree splits of
the chip, including their archive cells. Then R stays an embedded
disk in lk(B) with that same four-edge boundary, however deep or
unbalanced the source tree becomes.

## The local disk substitution

At a split of the current owner a on [l,r] with pivot z and fresh
children a_L,a_R, fix one bank with tip U. In lk(B) its old working
caps are the two triangles

    U a l, U a r.

Write C for the four-edge path l--a_L--z--a_R--r. After the twelve-cell
split these two triangles have been replaced by the eight triangles

    U*C union a*C.

The two fans meet exactly along C. Their union is a disk with the
same boundary U--l--a--r--U as the old two triangles. The U fan is
the new working cap list; the a fan consists of the four archive
tetrahedra containing B on that bank. This replacement adds six
B-link triangles per bank, accounting for all twelve new tetrahedra.

The statement uses actual link directions. If the two physical Ba
edges already differ between banks, use the corresponding distinct
a directions. Each two-triangle support is still a disk and fixes
its own boundary. The two substitutions have disjoint triangle
interiors. Induction therefore preserves the whole original disk R,
even though a proper descendant chip need not itself give a common
two-bank disk. This last distinction is essential.

## Constant-cost extraction with all records retained

Apply the [relative backing-pole replacement](private-poles-from-double-fans.md)
to the entire cone B*R. A fresh pole B' receives every selected
working and archive tetrahedron; the four boundary edges add four
collar tetrahedra. The usual collar flip exposes the portal without
changing this surplus. If an actual B--B' recording core is wanted,
the retained-core version costs six instead of four.

Every semantic source-tree edge a--a_L or a--a_R and every pivot
edge a--z has neither endpoint B. An occurrence in a selected
tetrahedron therefore lies in its base face in R; occurrences in
unselected tetrahedra lie in the fixed exterior. Both are fixed by
the relative replacement. The same physical record edges, with
their marked incidences and source-tree inverse, survive. The new
pole replaces B only in the selected cone cells. Original chip
width and number of archived splits do not enter the surcharge.

In a generalized triangulation, distinct vertices or edges in the
link disk can project to the same non-B vertex or edge of the
ambient triangulation. This happens for the upper and lower
occurrences of an ancestral record. Work first in the parameter
cone and retain these quotient identifications on its base R and
outer boundary. Since R is embedded in the vertex link, the open
cone incidences are the actual selected star incidences. All
remaining identifications are on the parameter boundary. The
relative homeomorphism fixes that boundary and descends to the
original quotient. It does not replace the source tree by two
independently named copies or infer an identification from endpoint
names alone.

## Scope for the clock construction

This gives a constant-cost operation for the whole original source
interval and its archive. It can also apply to a current region
whenever that region independently supplies the same actual disk
hypothesis. A region selected only by its current fine endpoints
does not automatically do so. Its two banks may be separated by
old archive cells, and reaching a common boundary can involve
ancestor directions outside the region.

Consequently this theorem does not yet privatize every temporal
class or every chosen spatial interval at constant cost. The next
target is a simultaneous partition or replacement of the archive
with a sufficiently small total boundary cost. Counting the four
outer edges of the whole disk cannot be used as that missing bound.

Root derived the exact two-to-eight link-disk substitution. The
geometry agent independently checked its boundary, iteration with
distinct bank directions, and preservation of semantic base records
under the parameter-relative extraction.

The [occurrence-level verifier](verify_whole_source_archive_clone.py)
performs the initial chip insertion and four source splits on a complete
sphere, then clones the entire selected B cone. The 50-cell initializer
has 102 cells after the insertion and splits, and 106 after the clone.
The selected cone has 52 tetrahedra and 16 base-face pairs whose two
tetrahedra are both selected. The checker preserves those base maps
literally, verifies all twelve parent-child and pivot edges by their
same tetrahedron-corner occurrences and unchanged degrees, and checks
all current fine fans and sphere topology. These values certify the
local replacements and their boundary quotient; they estimate no
asymptotic spatial cost.
