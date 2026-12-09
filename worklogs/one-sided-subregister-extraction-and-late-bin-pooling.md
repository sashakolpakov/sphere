# One-sided extraction on independent surviving intervals

Let the original fine rim be an open interval I. A complete working strip on a subinterval J is the actual relative ball [A,W,B]*J. The interior pairings pair the two tetrahedra on every fine edge along W*edge. An end frame is part of the boundary. The outside may identify boundary vertices or attach another strip along some boundary faces, as in the parameter form of the open-strip split. Interior pairings must be the prescribed ones.

Start with m distinguished fine stations, each assigned one of g extraction rounds. Pad each distinguished station by distinct disposable flanks. Two permanent end guards put all distinguished stations in the interior. In one round visit precisely the surviving intervals containing at least one station due this round. In a visited interval J with s due stations, choose disjoint short retiring intervals, one per due station, with each such station as a coarse endpoint. For example, retire the fine edge immediately to its right, leaving an inert fine edge between that retired edge and any other one. Remaining maximal intervals are the other class. A shared endpoint can remain a geometrical endpoint of a surviving strip, but its distinguished station has been processed and is never selected again. No station due later is lost. Empty intervals are discarded.

Apply the relative [open-strip split](open-strip-alternating-hub-split.md) to J with one coarse edge per consecutive interval and with the inherited fine subdivision inside that edge. If the first or last coarse interval has the other class, reflect or interchange the new pole labels. Here the guard padding lets both ends be survivors. There are at most 2s+1 coarse edges. Every surviving coarse interval K has the literal strip [A,U,B]*K, with its own actual U–B direction and the two working tetrahedra on each fine edge. No spatial merger is required between different K. At a later stage the union of its working tetrahedra has precisely the same parameter boundary and fine inner face maps, so one can apply the next relative split to K. Distinct current K have disjoint sets of working tetrahedra. Their images may meet on boundary poles or edges. Each relative replacement copies its original external facet pairings, so replacing one does not remove a working tetrahedron or internal pairing of its siblings. In particular a shared true U is compatible with carrying several separate working strips. It does not imply that their U–B directions are equal.

The archive T for this visit is incident to every chosen coarse station. Hence T has an actual edge to every distinguished station retired in J at this visit. Later replacements occur in surviving strips, all of whose tetrahedra have fine-edge and working-pole corners. They omit T and its spoke interiors. The original fine stations and rim edges survive these replacements. No pole or fine-station identifications are needed for the extraction construction. We can mark the original ordered rim, each source station and the new spokes using fixed colours. In an open rim the end orientation fixes the source indices; for a closed initialization cut away a permanently unused guard interval first and mark the two end frames.

Sum s over all visits to get m. Every visited J has s≥1, so the number of visits is at most m. Their total coarse-edge count is at most 3m. The exact open-strip surplus is 4q+8 at a visit with q coarse edges, giving at most 20m new cells over the initial O(m). A round with no due station costs zero, regardless of the number of surviving intervals. This count does not charge the sum of their fine widths.

The archives group stations according to **(round, surviving interval)**. A final partition into g bins needs an additional, observable equivalence between the distinct archive vertices for each round. Interpreting the round number of each such vertex as external input can cost m log g and does not prove the intended count. One may postpone this additional operation until all distinguished stations are retired. At that point only the ordered source footprints, the source–archive associations and the eventual bin-equivalence evidence need survive. There is no further working-strip obligation. If separate terminal pooling uses disposable true stations from the original rim, the original ordered-rim inverse above must be rechecked after those identifications.

## Exporting each local archive onto one original edge

Complete the initial open strip by the passive AB*I and the pair of end tetrahedra ABW*l and ABW*r. The three pieces together triangulate the boundary of the four-ball (triangle AWB)*I. The two end tetrahedra share AWB. This provides an actual common exterior AB with original triangle ABx at every interior fine station x. Neither AB*I nor its internal face pairings participate in the temporal replacements.

At each affected-run visit reserve one distinct auxiliary toggle x, for instance the right end of one retiring site edge. The distinguished site at the left end keeps its original T spoke. Do the following after all extractions. The two different coarse classes next to x supply actual triangles TxA and TxB, with the same Tx. Their Ax and Bx directions are the exterior Ax and Bx. This follows directly from the two coarse end cells at a toggle and the boundary A*I, B*I of the replaced strip. Later temporal replacements within a surviving run fix these exterior boundary germs and omit T.

1. Insert a 0→2 pillow at Tx on these faces. Its new AB core has degree two. Stellar subdivide just this core at P, adding two cells. Both APx and APT use one new AP. The Ax in APx is the original exterior Ax.
2. Apply the [two-cell whole-owner merge](spent-owner-far-frame-merges.md) to APx with pole A. It identifies P with x and the specific AP with Ax. Apply it to the original exterior ABx with pole A, identifying x with B and Ax with the old global AB. The junction absorbs a disposable x. It preserves T and its spoke to the distinguished source. The uncut APT triangle is now an actual TAB page of that original global AB.

The two true identifications have distinct endpoints when made. The prescribed temporal parts for later exports are disjoint, except for boundary role vertices and directions whose custody is explicit. In particular each other helper x′ has a different true vertex and its original exterior Ax′ is unaffected. The same holds for the next T′x′. The owner move retains every old cell. Among old physical edges it identifies only the two selected A-directions. Thus exports use eight additional cells each, and the resulting common AB has one marked direction page per local archive. Multiple exports may change the cyclic order of original sectors on AB. They do not imply that same-round archives have been pooled.

One can retain the original source index after these exports without guessing a permutation of the helpers now identified with B. Mark the old passive tetrahedra ABuv and their corner roles, and at every exported auxiliary x mark its original ABx interface. A whole-owner move at ABx opens this single old passive adjacency. The two old passive tetrahedra on it now attach to the two finite new owner cells of this move. Within that local pair the original passive mates are recoverable; their common freshly added t vertex is private, retained, and used nowhere else. Give the two affected faces and that t a fixed role. The first APx owner move and all temporal replacements avoid the passive ABx interface. Thus these marked interfaces reconstitute the original passive interval of cells ABuv and its oriented order even if many named x now have the same true B. This statement assumes later pooling preserves these owner-star witnesses, or supplies a separate inverse for any changes to them.

The [native sphere check](verify_local_archive_export.py) uses the open split with lengths (4,2,8,3,5), caps it by the exterior above, and checks the edge incidences, the two legal fresh-edge collapses, the retained spoke and the eight-cell surplus (96 to 104).

## Independent review and scope

Root independently checked the complete-strip induction on each surviving
interval. The interiors of sibling supports are disjoint, their external
face maps remain fixed, and a processed station can remain as an inert
endpoint without being selected again. With v visits, q_total<=2m+v
and v<=m; hence 4q_total+8v<=20m. This proves the extraction bound
for arbitrary assignments and arbitrarily many rounds.

Root proposed the export and independently reviewed its actual edge
chain AP -> Ax -> AB. The new AP has degree two before the merges;
the two true unions form the tree P-x-B, with distinct endpoints at
each step. Other disposable guards have unchanged A spokes, and old
archive-to-distinguished-source edges are not among the merged A
directions. The private stars that repair original passive adjacencies
are untouched by subsequent exports at different guards. Root read the
native table and replayed it to the same 104-cell sphere, with actual
global AB17 and retained source spoke41.

Thus extraction plus one export per visit costs at most 28m additional
cells over the initial linear register, under the stated padding and
corner conditions. It gives local receipt pages on one common actual
AB and a marked static source inverse. It does not give the equality
relation between receipts belonging to the same global bin. Any final
pooling must preserve or reconstruct the marked passive-interface
witnesses just used in the inverse.

## A surviving exterior tree connecting all local receipts

There is additional physical structure in the completed extraction and
export construction. In the sphere link of A, let b denote the
direction of the common original AB edge. Outside b there is a marked
embedded tree containing every exported archive contact. If v is the
number of nonempty visits, this tree has exactly 2v edges and 2v+1
vertices: one original working direction, one fresh working direction
per visit, and one archive leaf per visit.

For one visit use the names W,U,V,T from the open-strip replacement,
with class zero denoting the surviving intervals. The two end-cap
tetrahedra AWUl and AWUr share the actual AWU face. It gives an
edge from the old AW direction to the new AU direction in lk(A).
On any retired, class-one coarse interval xy, the symmetric flip
supplies AUVx and AUVy with their AUV faces paired. Subdivision
of UV at T replaces that pairing by an actual AUT pairing between
AUTx and AUTy. It gives the edge from AU to AT. Every nonempty
visit has such a retired interval.

All of the AU occurrences just used belong to one physical edge.
Before the flips they lie in the single full join [A,U,V,B]*I.
Each flip preserves its boundary AU edge, replacing its local sector
by the two matching end sectors when necessary. The UV subdivision
does not change AU. Hence the surviving intervals of this visit share
this actual AU direction, even when they are subsequently treated as
separate working strips. This claim concerns AU; it is not inferred
merely from equality of their true U names.

A later split on [A,U,B]*K fixes its boundary AU direction. It uses
none of the old AWU or AUT tetrahedra: those lie in the end frames
or archive sectors, outside the full two-cell working strips. Thus
it adds a fresh working direction U' adjacent to U and a fresh
archive leaf T' adjacent to U'. Induction gives precisely the stated
tree. All its working and archive true vertices are distinct from B,
so it avoids b.

At an export toggle, the AUT face uses the same AT as the TxA
face used by the export. The pillow and the two owner moves retain
AT. Their only selected A-direction mergers are AP with Ax and
then Ax with AB; none is a working or archive direction. They
open no AWU or AUT face. Therefore the entire tree survives all
exports, and its leaf at T is the actual AT of the exported ABT
page, not another direction with the same true endpoint.

Give a visit its bin number, processing bins in increasing order.
The parent working direction of a visit was created at a strictly
earlier bin, or is the original root. After a visit all remaining
intervals contain no further proxy due in its bin. Consequently
the visit numbers increase strictly on each root-to-working-node
path, while its archive leaf has that node's bin number. These
numbers describe the construction; supplying them as external
labels is not part of the finite-marked inverse.

Root derived this tree and the geometry agent independently checked
the actual AU and AT incidences, the end-cap faces and their custody
under later splits and exports. It provides a linear-size exterior
connector before pooling. It does not say that all bins can use
that same tree unchanged: separator moves can split its directions,
and new caps must be priced through the whole pooling sequence.

The working part of this tree can also be contracted at linear cost.
Process its parent-child edges from the root outward. On an actual
AWU face use the two-cell whole-owner merger with pole A. The fresh
child U is still a distinct true vertex from the accumulated root W,
so the move identifies precisely the two selected A directions.
Every unused parent-child face remains a valid face to its still
fresh child. No archive T is identified, and no AT direction or
exported ABT face is among the selected edges or faces. Each leaf
face AUT becomes an AWT face using the same common AW and the
same AT as its ABT page. The previously marked passive source
interfaces are outside these operations.

Thus, at a further two cells per visit, all local receipts can be
given contacts to both common physical AB and common physical AW.
Extraction, export and this contraction have surplus at most 30m.
This is a simultaneous initial supply of two common directions.
After subsequent pooling splits their directions, the copies may
have the same true endpoint W; the fresh-child merger argument
cannot be reused on those copies without a separate construction.
