# A complete row certificate after the uncontracted wall exchange

Use uncontracted-shadow-forests-and-monotone-wall-disks.md with
root-path connectors and the guarded source initializer. For every
original working edge e=(p,v), replace its paired cones on the
actual parameter disk F_e by

    d_e * boundary(F_e),

where d_e is a fresh physical red edge between its two fine guard
endpoints. Restore the entire old boundary face table. This is a
relative three-ball exchange in the supplied sphere.

The resulting sphere has O(m) fixed cells, O(m) actual mixed row
pieces and O(m) compatible bank runs, with bounded multiplicity
(indeed D=1 on the separated pieces), and O(m log(g+1)) sectors
on the established rich family. This certificate concerns the
ordinary triangulation and its finite marks. The exchange deletes
the material identity rungs. Keeping them as recorded equatorial
chords does NOT yet prove that subsequent shortening transports
that additional inverse data at an affordable cost.

## Rows and fixed stock

Each initial type-I or type-II A-corner cell supplies its literal
deposited row on the original fine/fine or archive/fine core.
The physical core and its two-red continuations survive in the
uncontracted model. Each wall supplies the single new row d_e.
Different walls use different fresh physical edges, regardless
of any endpoint-name coincidence with an old edge.

For a type-II row, fix the at most two sectors incident to its
own-bin cohort station, and the constant owner helpers. This
leaves at most two active intervals. Apply the packet note's
bounded initial split to the two history arcs on one source
spoke. These operations have total O(m) cost. Fix the constant
initial and final end sectors of each wall and, if needed, the
bounded sectors next to the two occurrences of its initial
archive Q. All persistent A-corner cells, original static cells,
source-order cells and end caps also have total O(m) size.

Thus the number of row pieces and fixed cells is O(m). There is
no separately fixed cell per clone, interior wall triangle or
identity rung.

## Physical words and bank simplicity

Write W_v for the actual cohort path at working node v, including
its initial old tip and final fresh tip. It has one edge per bin
visit. Different cohort tips at a fixed node are distinct; tips
belonging to different nodes are also distinct in this model.
An archive is merged only into its own old node tip. No operation
identifies two old cohort edges: owner moves identify only their
specified fresh-pole directions, and there are no shadow collapses.

The wall boundary has the physical decomposition

    W_p, final live edge, reverse(W_v),
    initial child-to-Q edge, initial Q-to-parent edge.

Every displayed cohort edge occurs once. The three end edges
are separate physical edges and are retained by their old face
maps. The initial Q may later equal its own child-node cohort
station as a true vertex, but this does not identify an end edge
with a cohort edge. Its owner pole is a fresh child tip, not an
endpoint of either original cap edge. Consequently the wall
word has physical blue-edge multiplicity one. Its bounded end
fixing also separates the optional repeated Q corner occurrences.

Every wall bank has one fine red corner and a physical blue edge
with two non-fine ends. A repeated physical bank face would have
to repeat that uniquely distinguished blue edge. Hence wall
banks are edge-simple. The fixed-fine row audit gives the same
conclusion for the type-I/type-II pieces after their stated cuts.
All active red cores contain a fine endpoint and every blue
sector edge has two non-fine endpoints, so these two physical
edge sets are disjoint.

## All long bank maps come from the initial A-link

Consider one initial physical A-corner face A U_v x, with x a
fine station. Its two incident cells are two of the initial
moving cell types. At every visit to v both are subdivided on
the same physical A U_v radial. Their deposited pieces meet
along the actual face

    x v_old v_new.

This face uses the same physical cohort edge on both sides.
It is not opened by an archive owner move, which has no fine
corner. If one incident cell is a working-edge cap, its deposited
triangle lies in that wall's F_e. The paired-cone exchange keeps
the indicated face as the corresponding x-bank face of the wall
row, with its original corner map. If both are caps, both wall
replacements keep it. Thus every such initial adjacency gives
one literal whole-W_v bank match: non-wall/non-wall, wall/non-wall,
or wall/wall, as appropriate. Reversal of the parameter word is
the inherited face orientation, not a new permutation.

The remaining long bank type is the archive bank from an initial
A U_v T_v face. Its two endpoint cells are the type-II rows of
the same retired coarse interval. They are cloned together and
retain their whole common W_v word. The sole owner opening and
the true archive/cohort coincidence occur among the already fixed
own-bin sectors. The root B role has only its bounded initial
end-frame exceptions.

An initial face containing two working nodes is an A-side cap
face, not a new long interface. Its final incidence is in the
fixed live-end stock. The initial non-A cap attachments are the
fixed wall-start stock. This exhausts the boundary faces of the
listed rows: an ordinary bank either has the initial fine or
archive adjacency just described, or meets the fixed exterior.

There are O(m) initial physical A-link adjacencies. Bounded row
cuts and owner/end fixing split their certificates only O(m)
times in total. Hence the complete ordinary bank system has
O(m) compatible runs. All its maps preserve the local red/blue
corner roles. No global colouring of true vertices is inferred;
the local-role version of shared-turn applies.

## Sector inventory and consequence for the sphere mesh

An ear attachment increases a wall disk's boundary length by one.
Starting from its initial triangle gives the exact wall length

    length(boundary(F_e)) = 3 + |C_p| + |C_v|.

Each of these clone incidences is already charged by the initial
physical radial-degree sum. The non-wall row lengths are charged
by that same sum. Consequently total ordinary sectors are
O(m + R_initial), hence O(m log(g+1)) on the balanced half-family.

The geometric shared-turn theorem therefore supplies a sphere
mesh of O(m[1+log log(g+4)])+B_g tetrahedra while retaining the
specified finite fixed exterior. This last statement alone is
NOT an inverse-bearing lower bound: the deleted wall rungs are
still needed to recover the source partition. A counted chord
enrichment needs its own connectivity and transport theorem
before that mesh bound can be used in the sphere count.

## Independent receipts review

The uncontracted model is essential for the stated physical words:
distinct node cohort paths do not acquire shared old edges through
a shadow collapse. The two initial Q cap edges are also distinct
from the cohort edges after the own-archive merger. Fixing their
bounded incident sectors handles true-name coincidences without
discarding a long run.

For each original A U_v x face the two starred incident cells use
the same old/fresh radial pair, so their deposited x v_old v_new
face is literally common. Its blue edge and fine corner survive
the non-fine owner openings. A wall exchange retains that face
as a boundary triangle, including when the other side is another
wall. This verifies the complete wall/non-wall and wall/wall
matching claim, with the original reversal map. Archive-bank
matches are the analogous common A U_v T_v faces, apart from
the already fixed own-bin opening.

Each one-node ear contributes one new boundary edge, giving
3+|C_p|+|C_v| before the bounded cuts. These are the very clone
incidences charged by the initial radial inventory. The active
wall boundary edges are physically distinct, so D=1 and bank
edge-simplicity follow as stated. Bounded fixing creates only
O(m) additional run endpoints.

This independently confirms the ordinary geometric certificate
and its shared-turn size consequence. It does not restore the
deleted rung identities or verify a compressed carrier for their
recorded chords. The counted inverse remains a separate premise.

## Independent root review

Root checked the fine-bank proof against the actual initial A-link table.
Cloning a different working corner of an incident tetrahedron leaves its
AU_vx boundary face in the A-corner child. At the v clone, both sides
therefore still supply the identical x-v_old-v_new face, independently
of the order of other clones. Owner openings contain no fine corner.
The wall exchange is relative to this whole face, so its physical cohort
edge and reversal map are retained even in the wall/wall case.

Root also checked the archive end: the original wall pole Q belongs to
the new extraction hub's archive, as the actual W/W0/T cap table shows.
Its owner pole is a subsequently fresh live tip. That pole is not an
endpoint of the two original Q cap edges, so the owner merger cannot
identify one of them with a cohort edge. Fixing the bounded Q-neighbour
sectors handles its true-name alias. The type-II own-bin exceptions and
all static/end cells have the stated linear inventory.

The displayed boundary partition exhausts the wall banks; the fine and
archive A-link interfaces exhaust the remaining active banks. Thus the
run count, local-role maps, D=1 on separated pieces and total sector
charge are verified. Shared-turn consequently proves the stated ordinary
sphere mesh bound. The equatorial chord graph is additional data that
this audit does not transport. No non-isomorphism count for the shortened
spheres follows until that inverse is supplied and its description priced.
