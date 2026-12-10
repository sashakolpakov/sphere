# Disjoint chord balls from arbitrary full-link paths

There is a positive strengthening of
[the material chord construction](material-chords-and-the-meridian-loop-left-by-a-reset.md):
each chord and its local meridian can be confined to a new embedded
three-tetrahedron ball. Balls for disjoint endpoint pairs are literally
vertex-disjoint, even when later helper paths use earlier helper edges.
There is no additional port permutation in this local readout.

Use the ordered-site sphere C4*C_(2m), with opposite true vertices U,V
and distinct true source vertices k_i. All changes are at U and at newly
added cells. The old V-star is retained. Suppose P is a simple path of
s >= 2 edges in the CURRENT full link of U between chosen directions
at two unused source vertices x,y. Require each selected face to have
three distinct true corners, as in the native tree-write theorem.
The path may pass through previously created helper directions or edges.

## A private two-sided fan around the endpoint diagonal

Perform the tree write on P, adding 2s cells and a fresh receipt w.
Its Uw star has a 2s-gon link. The leaf directions x,y each occur once
on that polygon. Insert a new interior diagonal xy. On each side of
that diagonal, put one PRIVATE interior fan centre: a on one side and
b on the other. Both are new true vertices distinct from w,x,y and
every old vertex. Fan each of the two polygonal disks from its centre.

The two disks have boundary lengths whose sum is 2s+2. Their fan
triangulations therefore have 2s+2 triangles altogether. Replace the
Uw edge-star by the two cones U*D and w*D on this triangulated polygon,
retaining every boundary occurrence and old boundary pairing. This is
the checked [relative archive](two-cell-class-tethers-and-tree-slit-successors.md#archiving-a-tree-receipt-as-a-uniformly-backed-polygon).
Its new diagonal xy is a new physical edge, even if another ambient
edge with those endpoint names already exists.

The two U-side tetrahedra incident to xy have opposite tips a,b. Apply
the 2-to-3 move on their common Uxy face. It introduces the fresh edge
ab and moves xy entirely outside U. The exact star of xy consists of

    [x,y,w,a],  [x,y,w,b],  [x,y,a,b].

All five true vertices are distinct. There are no extra pairings among
their six outer faces: their true vertex triples are different. Thus
this is an honest embedded ball Q, the join of the edge xy with the
triangle cycle a--w--b--a. It has no old vertex except x,y and contains
no U or V. Its chord xy has degree three and is a proper arc of Q.

The two-cone replacement uses 2(2s+2)=4s+4 cells in place of the 2s
fresh tree cells, and the final 2-to-3 adds one. The total cost above
the old triangulation is exactly

    4s+5.

No prior cell is deleted by this complete operation. Tree writes retain
the old cells; the archive removes only its own fresh cap; and the final
flip removes only its two fresh U-side cells. All old U-free faces keep
their maps.

## Simultaneous persistence and independent meridians

Repeat for a matching of source vertices, with any available full-link
paths. The new ball for a pair has only that pair's original endpoints
and three private vertices. Hence the balls are pairwise vertex-disjoint
as subcomplexes. Each old ball has only U-free cells, so later U-tree
writes, archives and the prescribed final flips leave its entire indexed
face table unchanged. A later helper route can use the edge ab in the
old ball's boundary without touching any old ball cell: it cuts the
Uab face on the other side, and its final private ball uses different
vertices. A shared helper route is not a shared material chord support.

Let M_i be the three-edge equator a_i--w_i--b_i--a_i of Q_i. Let C_j
be the material chord for pair j closed by the two original edges
through V. Each C_j is an embedded circle; different C_j can share V,
which does not affect any individual linking test with M_i. The old
V path meets Q_i only at its two endpoints when i=j, and misses Q_i
when i is different. Therefore

    lk_2(M_i, C_j) = 1 if i=j, and 0 otherwise.

For the diagonal entry, a small spanning disk of the equator in Q_i
meets its proper chord once. For an off-diagonal entry that disk is
disjoint from C_j. The M_i themselves lie in disjoint balls and form
an unlink. These are intrinsic independent mod-two tests once the
material chord edges, meridian edges and opposite source chart have
their finite roles. No ordering of the newly created balls is required.

The material chord alone already records its two true endpoints, whose
positions are read from the unchanged V-link. The local meridian gives
an additional geometric dual certificate. It can be marked using the
same fixed palette at every pair; a growing set of numerical labels
is unnecessary.

This proves a host bound 8m + sum_i(4s_i+5) for the supplied paths,
before the standard constant-factor encoding of finite roles. It does
not supply a sublogarithmic average bound for the s_i. The new result
is that disjoint archival supports and independent linking readout do
not create an additional registration cost beyond those path lengths.

## Native check including a crossing helper route

[verify_disjoint_material_chord_balls.py](verify_disjoint_material_chord_balls.py)
starts with C4*C12. Its first path has length two. The second path has
length five and is FORCED to use the first ball's ab helper edge in
the current U link. The added costs are 13 and 25, respectively. The
final 86-tetrahedron complex recognizes S^3. Both induced chord stars
are balls with five distinct vertices and six boundary triangles;
their vertex sets are disjoint. Every indexed adjacency and corner
map in the first ball and in the original V-link is unchanged after
the second write.

The check uses actual U-link edge occurrences, two-colours the chosen
path to form the cap frames, and keeps the physical radial component
keys in the cut complex. Its private polygon fans preserve all old
cap boundary self-pairings. The existing eighteen register/archive
fixtures and the material-reset verifier also still pass.
