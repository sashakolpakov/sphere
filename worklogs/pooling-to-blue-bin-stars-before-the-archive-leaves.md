# Stop shadow pooling one edge before every archive

Clone-first pooling can retain one material identity spoke per archive
while ensuring that the global bin vertices never become archive
vertices. Its exact cost is only four extra tetrahedra per archive.
The resulting long bin-link geometry is entirely blue-role geometry.
This does not yet compress the pinched cap histories.

## The terminal-node fact

Use the original rooted extraction tree and let S_b be the union of
the paths from its artificial working root to the working parents
of the archives of bin b. A working node owns bin b exactly when
its extraction interval has minimum b. Removing all copies of that
minimum leaves children with strictly larger minimum. Thus no two
b-owned working nodes are in an ancestor relation.

Consequently the b-owned working nodes are precisely the terminal
nodes of S_b. Every such node has an incoming working edge: the
artificial root owns no archive. Removing these final edges leaves
one connected root-containing trunk, together with the isolated
terminal nodes. The trunk may consist of just the artificial root.

## The native operation and exact cost

For bin b, clone the same A-radials as in the existing clone-first
construction. Collapse only the shadow edges of the root-containing
trunk. Do NOT collapse the final edge into any b-owned node v.
The clean-star proof permits any subforest: different shadow-edge
stars have disjoint cell sets and no third shadow tip, so all the
chosen collapses are legal in any forest order.

Denote the contracted trunk tip by R_b and the isolated old tip
at v by D_v. Use v's fresh live tip as pole for the usual whole-owner
merger, merging its archive T_v into D_v. Its selected owner face
still survives; the proof only required the shadow component at v,
not that every shadow tip belonged to the same component.

The omitted final edge is now the physical edge

    R_b T_v.

Different bins have disjoint old cohort vertex sets. The new live
tips are never merged, and no later owner merger identifies two
previously permanent tips. Therefore the marked edges for bin b
form an actual star with centre R_b and its own archive tips as
leaves. Different bin stars are disjoint. Retained source spokes
at T_v recover exactly the original indexed source partition.

If a batch originally had s shadow edges and r_b archives, its
size change becomes

    sum_(v in S_b) d_v - 4(s-r_b) + 2r_b.

Relative to full clone-first pooling this is exactly +4r_b. Summing
over bins adds only 4M, where M<=m is the archive count. Thus the
established O(m log(g+1)) raw bound is unchanged in order.

## Constant fixed stock per retained identity spoke

Before any wall preconversion, each omitted shadow edge has the
actual clean four-cap star from the clone-first proof. The other
same-batch shadow contractions have disjoint cell sets. Each of
its four retained cells contains the two now-old spoke tips and
at most one subsequent live working tip. It can never belong to
a later shadow star, which needs two CURRENT shadow tips.

Its faces containing both spoke tips cannot be owner openings:
neither old tip is an unpooled archive or a fresh live pole. The
remaining boundary faces contain a fine guard. An initial cap
pole Q may later be renamed by its own archive merger, but this
does not change these face occurrences or their pairings. Even
when such a rename creates a repeated true vertex in a parameter
tetrahedron, it does not identify the retained spoke with a
different physical edge: owner moves identify only their two
specified directions from the fresh pole.

Thus all retained spoke stars can be fixed in O(M) tetrahedra.
This uses the four-cap model BEFORE preconversion. A converted
three-cap presentation requires its own table. The receipts agent
independently checked this four-cap custody argument for the
retained-frontier-edge version; the same local argument applies
to these terminal edges.

## Why the long bin corners are now all blue

No archive is merged into R_b. Every archive is merged into its
own isolated terminal tip T_v, which is distinct from R_b and
from all other bin centres. Fine names also never merge. In the
ordinary long-cell inventory the only red endpoints are fine
vertices and archive vertices. Therefore every R_b occurrence in
an ordinary long cell has a BLUE local role.

A type-II row still has its own archive endpoint T_v. That name
can coincide with its own terminal blue station in the at-most
two already fixed own-bin sectors. Initial archive cap aliases,
owner helpers and retained spoke stars belong to O(m) fixed stock.
Outside those exceptions, the usual fine/archive red roles and
working/bin blue roles are now compatible with one global naming
convention. In particular a bin-centre link has no archive-fine
red-core germ requiring the packet-companionship argument.

The root-bin centres need not be externally labelled. The marked
star components already recover bin equality. If named bins are
convenient for a restricted permutation-block source, one canonical
reference block registers the centres by its source positions;
its cost is fixed-g setup. This does not fix the entire final star
of R_b, whose ordinary incidence may still be large.

## What remains

The trunk-edge collapses still split chronological paired-cone
cap disks into pieces. The old wall-fusion move can still split
R_b and separate its marked spoke directions. Thus one cannot
apply that move and then ignore the bin identity merely because
there are now only O(m) marked spokes.

The gain is a stronger input for a relative cap construction:
O(m) actual fixed spoke charts, globally blue bin centres, and
O(m log(g+1)) ordinary traffic. A simultaneous annular replacement
must preserve which fixed spokes meet each centre while using
only O(m) essential rows/runs. This lemma supplies neither that
replacement nor a bound on its normal-coordinate description.
