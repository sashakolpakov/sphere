# Synchronized full pooling coalesces the physical cohort edges

Use the actual extracted working tree T, preconvert every back cap,
and visit ALL working nodes in each bin batch: S_b=T. Clone all
selected A-radials before collapsing the old working-tree edges.
Delete every resulting degree-two old wall row before merging the
selected archives. The bin order may be arbitrary; write its distinct
permanent names R_1,...,R_g in processing order.

After batch g, the ordinary deposited sectors between consecutive
permanent bins use just ONE physical edge E_i from R_i to R_(i+1)
for each 1<=i<g, over the ENTIRE working tree. This is physical
edge equality, not equality of endpoint names. Their union is a
simple path. Final live tails, initial archive edges and owner/end
helpers have a separate O(m+|T|) inventory. This statement does not
claim that every edge with two bin endpoints belongs to the path.

## The local equality is delayed by one batch

After batch i, denote the fresh live tip at node v by U_v^i.
Its new cohort edge is

    c_v^i = R_i U_v^i.

These edges at different nodes are DISTINCT: their fresh live tips
are distinct. At working edge e=(p,v), the active wall has actual
blue cycle (R_i,U_p^i,U_v^i), with c_p^i and c_v^i as its two side
edges. They are also the same physical edges used by the deposited
non-wall rows at those nodes. This follows from the common initial
A U_v x faces and their literal two-child subdivision maps.

In batch i+1, first clone all live tips. The old shadow edge on e
has link (fresh-first-tip,l,r), so its triangular-bipyramid collapse
does not involve R_i. In particular it does NOT yet identify the
two R_i-side cohort edges. After contracting the shadow tree, all
their old live endpoints have name R_(i+1), and the old wall is a
degree-two row with the two still distinct blue edges c_p^i,c_v^i.
Its 2-to-0 deletion identifies precisely those two physical edges.
This is the old-row deletion in
`preconverted-wall-fusion-and-trivial-row-deletion.md`.

## The local identifications propagate along the whole tree

Before these degree-two deletions, the c_v^i edges are distinct.
Their endpoints were distinct before the shadow contractions, and
no shadow star contains R_i. If a subset of old wall rows has been
deleted, the resulting cohort edge classes are exactly the vertex
components of that subset of edges in T. Since T is a tree, the
two ends of any remaining tree edge lie in different components.
Its two opposite blue edges therefore remain distinct, so the
next degree-two deletion is legal and joins those two classes.

Other deletions cannot change an internal face of this row: their
flank faces have one fine and two non-fine corners, whereas its
internal faces have two distinct fine corners and one non-fine
corner. No fine vertex is identified. The two wall tetrahedra
remain, and physical opposite-edge distinctness excludes a flank
self-identification. Thus the standard two-sector deletion applies
in any tree order. At the end all c_v^i are one edge E_i.

Later batches neither select an endpoint of E_i as a live working
tip nor put E_i in a working-edge star. They preserve this edge.
Different E_i have different unordered pairs of permanent endpoints,
so the completed transitions form the asserted physical path.

## Archive mergers and the initial and final ends

An archive owner move at v uses fresh pole U_v^i and the old shadow
R_i and unpooled archive T_v. Its two selected radial directions
are U_v^i R_i and U_v^i T_v. Hence it can identify an archive
direction with the CURRENT tail c_v^i, but it does not split that
tail or a previously coalesced E_j. Its helper tetrahedra remain
outside all two-live-tip shadow stars. In the next batch its tail
therefore participates in the same common-edge identification.
The chosen owner face contains no fine corner and cannot open a
wall's fine bank or internal two-fine face.

At the very first full batch, an initial wall has blue cycle
(Q_e,U_p^0,U_v^0), where Q_e is the child archive. Its trivial old
row deletion coalesces Q_e U_p^0 and Q_e U_v^0. These are INITIAL
archive edges, not c_p^1 or c_v^1. They can later have bin endpoints
or become loops when Q_e is pooled, but there are only O(|T|) such
cap directions and O(m) initial archive incidences. Delete these
first rows before any own-bin archive merger so Q_e and R_1 are
still distinct at deletion. Different initial Q_e are distinct
archive names, so these deletions introduce no competing cohort
edge cycle.

The final tails R_g U_v^g are still distinct after the last real
batch. They and their final A-corner/end stock have O(m+|T|) size;
they are not part of the ordinary between-bin sector inventory.
Owner helpers and the sectors next to each archive's own-bin
occurrence also have O(m) total size. Fixing these exceptions does
not require fixing a sector at every node for every batch.

This proves a bound of g-1 ordinary physical opposite blue edges
plus O(m+|T|) exceptional stock. It does not on its own justify
contracting the path: its vertices are precisely the source bins,
so a subsequent operation still needs its own source inverse and
mixed-role legality argument.

## Native check of the delayed equality

`verify_synchronized_cohort_edge_identity.py` starts with the actual
open-strip wall fixture and runs three successive full updates.
It retains actual active-wall edge occurrences for both fresh tails
after each batch. They are distinct immediately, and become equal
after the next shadow collapse and trivial-row deletion. The test
does this with the child archive merged in batch 1, in batch 2,
or left unmerged. Every local mutation is checked legal and every
result is recognized as a sphere. The parameter/tree argument above
supplies the arbitrary-tree conclusion; the fixture is only a check
on the local physical-edge and owner timing claims.
