# Fixed fine-core rows in clone-first pooling

Use [clone-first shadow pooling](cloned-shadow-tree-pooling-with-clean-edge-stars.md) on the completed extraction BEFORE exports. Pool bins in decreasing label order. Every current live A-link has exactly the initial table. Fine vertex names never merge.

There is an actual linear row and interface inventory for all deposited cells except the working-edge cap families. This is not yet a full compression certificate.

## The initial A-corner types

Up to the fixed initial root end frames, the moving A-corner cells are:

1. A U_v x y, with x,y fine;
2. A U_v T_v x, with T_v the visit archive and x a coarse fine station;
3. A U_parent U_child x, one cap at each endpoint x=l,r of the visit interval.

All other A-corner cells are static. The original root end frames A W B l/r have the second form with the fixed B in the archive role. There are O(m) initial cells, fine edges and archive-to-fine spokes.

Cloning A-U replaces a cell of the first two types by its A-corner child and one deposited cell:

    U_old U_new x y,
    U_old U_new T_v x.

Declare the original physical xy or T_vx to be its red core, respectively. The opposite old/new working edge is blue. Every blue edge has two non-fine endpoints, whereas every declared red core contains a fine endpoint. Consequently no blue edge can be a red core, even after T_v has acquired a bin name that appears as blue elsewhere.

A shadow-tree contraction never deletes these deposited cells: each has one old shadow tip, one fresh live tip, and its retained fine/archive corners, rather than two old shadow tips. Its old shadow tip is simply renamed by the prescribed forest contraction. Archive owner mergers never identify the physical red cores: their selected directions issue from a fresh live pole and have no fine endpoint.

## One consecutive row per original cell

Fix one initial moving cell of the first or second type. On each visit to its working node, the new deposited cell attaches to its predecessor along the actual face consisting of the fixed red core and the old working tip. This is the face opposite A in the preceding live A-corner cell. Midpoint subdivision retains this physical face and its map. Thus all deposited cells form one literal edge-join row, not just a list of cells with the same endpoints.

After later shadow unions, its blue station sequence is the chronological sequence of bin names visiting this node, followed by its final fresh live tip. In decreasing-bin order these bin names are distinct. A working node created at label c has no descendant label below c, so it is never visited after its own bin c has been pooled. This also prevents an already frozen archive from being a later target at that node.

The resulting blue path is edge-simple and has physical multiplicity D=1. Its red endpoint T_v may eventually have the same TRUE name as a blue station. That does not identify their physical edges: the blue edges contain no fine corner. Parameter occurrences are kept separate, as in the existing mixed-row theorem.

An archive owner merger can open the one-red bank face of the final own-bin sector. Moreover, after its own bin c is pooled, T_v=R_c and this blue station lies in the final own-bin sector AND its immediate predecessor. Keep the last TWO deposited sectors of each type-II row fixed (or all sectors if fewer), together with the new owner cells. Then no remaining active blue station has the true name of its red archive endpoint. The total number of these terminal sectors and helpers is O(m). Initial and final row ends also meet only O(m) original/static A-corner stock. The remaining interiors are O(m) actual mixed rows.

## Literal long-bank matches outside the working-edge caps

For a type-II cell A U T x, the A-U-T face is paired with the matching cell A U T y on the other endpoint of that retired coarse interval. Whenever U is cloned, both cells are cloned simultaneously. Their deposited cells pair along the same T-U_old-U_new face. Therefore the red Tx and Ty rows match at their T banks on the entire common cohort word.

The A-U-x face of that type-II cell is paired with an adjacent type-I fine cell of the SAME working U. Their deposited x-U_old-U_new faces consequently match on the same whole cohort word. Type-I/type-I adjacency within a working interval has the same property.

These pairings use the literal initial face table and its preserved corner maps. Their count is O(m), one per corresponding initial interface, with O(m) terminal exceptions. No source-index permutation or abstract equality of station names is used.

The only unpriced changing-cohort interfaces are those involving type III, where two different live working nodes occur in the initial A-corner cap. This isolates the remaining geometric issue to the original working-tree edges.

## What the paired cap family supplies, and what it does not

For an original working edge e with fixed fine endpoints l,r, every cap contribution occurs as two actual cones l*Delta and r*Delta on the SAME blue triangle Delta, with their bases paired. If an edge-connected collection of these triangles is a parameter disk F with the inherited two-sided gluing, its suspension can be replaced by

    [l,r] * boundary(F)

with exactly the old boundary maps. This produces one physical red lr core for that disk. Its interior may be fresh even if another edge already has the same true endpoints.

The difficulty is that the whole chronological cap stock need not remain one such disk. A one-endpoint clone appends a triangle to the blue cap disk. A later both-endpoint shadow collapse removes the two triangles incident to the old working edge XY. Previously deposited one-endpoint history can split off into a separate blue disk, meeting the new live disk only at the new true bin tip. Taking one lr axis for each resulting disk can therefore charge the number of membership runs of C_child inside C_parent.

To get one or boundedly many red rows per original working edge, one needs a literal regrouping through these shared-tip interfaces, for example a fully matched vertical-wall construction with its end charts. Endpoint equality l,r alone does not identify the separate physical axes. The inventory and long-bank matching proved above do not settle this cap-wall step.

## Independent word-agent audit and colour-role qualification

The deposited type-I and type-II cells survive every shadow
flattening. At the moment of a batch, an older deposited cell has
at most one current shadow tip; the newly deposited cell has one
old shadow tip and one fresh live tip. Neither can be one of the
two-shadow-tip cells removed from a clean working-edge star.

More specifically, the continuation face on an original red core
has two surviving deposited neighbours after the next clone.
It therefore cannot also be a boundary flank of a removed shadow
star. Its literal face pairing survives. A shadow flattening
identifies radial edges issuing from its two old working tips;
neither endpoint of an original fine/fine or archive/fine core is
such a working tip. It retains the physical boundary-cycle edges
of its clean star. The archive owner move identifies only its
specified fresh-live directions, neither of which has a fine
endpoint. These are physical-edge reasons why the original row
cores remain distinct; endpoint-name equality is not used.

If a node is visited by bins b_1>...>b_k, its final sector word is

    R_(b_1), R_(b_2), ..., R_(b_k), U_final.

All these station names are distinct. Hence its sector edges are
distinct physical edges and D=1. For a type-II row belonging to
visit label c, its last visited bin is c. Once its archive becomes
R_c, that name occurs in the last sector and, when present, the
penultimate sector. It occurs in no earlier sector. Fixing exactly
these final two sectors therefore removes the local archive/blue
name coincidence. The chosen owner face is in this terminal
stock. Together with the O(m) owner helpers, this is an O(m) fixed
cost. Every remaining bank has distinct physical face occurrences:
its blue edge occurs only once on the row, and its red endpoint
is different from every active blue station on that row.

This does not give a global vertex colouring. A permanent bin
may still be a red archive endpoint in one row and a blue station
in another. The applicable sufficient version of shared-turn is
the local-role lemma in local-corner-roles-in-shared-turn-shortening.md.
It requires the literal active facet maps to preserve their red
and blue corner roles as well as disjoint physical core/sector
edge sets. The listed fixed-fine interfaces satisfy that condition:
type-I banks have a distinguished fine red corner; a type-II fine
bank meets the matching fine bank; and its archive bank meets the
other endpoint row of the same retired coarse interval with that
same archive corner and the same cohort word. Their deposited
cells survive together, so shadow flattenings do not insert a
different mate into the archive-bank face. The terminal owner
opening has already been fixed.

Thus the fixed-fine subinventory and its listed matches pass the
audit. The unresolved working-edge cap regions still need their
own actual rows, role-preserving bank maps and O(m) total interface
count before one can invoke a global shortening bound.
