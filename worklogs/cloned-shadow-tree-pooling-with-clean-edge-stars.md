# Clone the live radials, then collapse the shadow tree

There is a simpler all-stage pooling operation for the completed one-sided extraction BEFORE exports. It keeps the whole A-link unchanged throughout and needs neither whole-owner working mergers nor four-face restoration. Its geometric invariant is a literal four-tetrahedron star on every working-tree edge.

This note gives the parameter proof. [The native probe](verify_cloned_shadow_tree_pooling.py) has separately checked two successive bins on one fixed four-node path: all shadow contractions were legal, the A-link was unchanged, the selected archive aliases were correct, and all results were spheres. The sizes were 49 and 60. That fixture uses a join initializer, whose initial edge stars have degree three; it is a useful finite audit but is not the initializer used in the proof below.

## Clean working-edge stars

In the actual open-strip extraction, the working edge from an old hub X to its fresh surviving hub Y has exactly four incident tetrahedra:

    X Y A l, X Y A r, X Y T l, X Y T r.

Here T is that visit's archive, and l,r are its distinct fine interval endpoints. The actual edge link is the four-cycle A,l,T,r. The two XY A faces are paired, the two XY T faces are paired, and the two XY l and two XY r faces are paired. This is read directly from the W-A-U and W-U-T endpoint caps of the open-strip template. No later extraction uses these cap cells. Different working-tree edges have disjoint sets of cap tetrahedra.

All six true names X,Y,A,T,l,r are distinct. Exports are omitted, so no fine station is identified with B or any archive. During pooling maintain the same shape, allowing the non-A cap pole T to be an unpooled archive or a previous permanent bin R. It remains distinct from A, all current working names and all fine names. The two fine endpoints are the original fixed l,r.

A four-cell star E*C_4 with six distinct true vertices is an embedded octahedral ball: all eight boundary triangles have different true vertex sets, and its edges have no additional identifications. Collapsing its central edge is a legal relative edge flattening. It removes four tetrahedra and pairs the X and Y boundary banks by their identical C_4 coordinates. Boundary cycle edges and all their endpoint names survive. The two central endpoints become one true name.

## One bin

Let S be a connected subtree of the working tree containing the parents of every selected archive. Its working tips have distinct true names.

1. Individually subdivide every physical A-X radial for X in S at a fresh live tip X'. Keep every old X as a shadow tip. Do this before any working-tip identifications. Each affected parameter tetrahedron has one A corner and only one occurrence of the particular selected edge, so this is the ordinary two-child subdivision. The A-link table is unchanged, with the relevant direction renamed X'. Every old non-A face and edge survives.

2. Ordinarily collapse the OLD shadow-tree edges XY in S. They have distinct true endpoints until their turn because S is a tree. All old X become one permanent shadow name R. The fresh live X' are never contracted.

3. A chosen archive-parent face AXT became both AX'T and X'XT in step 1. The latter survives as an actual X'RT face after the shadow contractions. Its original AXT page has fine opposite corners in both incident cells; neither midpoint tail contains a second shadow working tip, so no shadow-edge star removes it. Use the whole-owner merger at pole X' on that face to merge T into R. A face lookup must retain the chosen physical occurrence, or find an actual triangle with these three distinct names; endpoint equality alone is not an edge address. No merger face contains A.

The selected archive tips are now precisely the bin R. Other archives retain their names. Original protected source spokes remain physical edges: subdivision does not remove them; a shadow collapse only pairs its two working banks and retains every boundary cycle edge; the final owner mergers identify only archive endpoints with R and their selected X' directions. Source fine tips are never identified.

## Why every shadow contraction is legal

Before cloning, an old working edge XY has the clean four-cell star with link A,l,Q,r. If both A-X and A-Y are to be subdivided, the first subdivision replaces A by its fresh live tip, say X', in the OLD XY-star. The second subdivision affects only the A-corner children and therefore does not meet old XY. Thus the old shadow edge still has four cells, now with link X',l,Q,r. The same statement holds if its first cloned endpoint was Y.

The six true names at this shadow star remain distinct: the old shadow endpoints are different components of the as-yet-uncontracted tree; X' is fresh; Q is an old archive or permanent bin, and l,r are never-identified fine endpoints. All shadow stars still have disjoint tetrahedron sets. Each contains only its own two shadow endpoints, with no third shadow tip. Contracting one edge cannot delete a cell or change an internal face pairing of another star. It merely updates its endpoint name. Hence the embedded-octahedron argument applies to every edge in any forest contraction order.

This uses the actual clean-star invariant. It is not a claim that arbitrary edges in an arbitrary triangulation can be collapsed.

## Why the next live working tree has the same stars

The A-link never changes combinatorially. Consider an original working edge XY, whose actual AXY page has the two opposite fine corners l,r.

If exactly X was cloned, the new live X'Y edge lies in exactly the two A-side children and two shadow-side children from that subdivision. Its link is A,l,R,r after the shadow tips are pooled. If both endpoints were cloned, the second subdivision creates exactly the same four cells on X'Y'; its shadow-side pole is the second old endpoint, subsequently identified with R. If neither endpoint was cloned, the old four-cell star persists.

No archive merger adds a tetrahedron containing two live working tips. Its selected face has one live pole, the shadow R and an archive tip. It cannot open an A-side cap face. It cannot open a non-A cap face on a working edge either: those contain two live working tips, or one live tip and a fine endpoint. Changing an unpooled archive's true name to R may rename an old non-A cap pole, but that pole remains distinct from the working and fine names. Thus the clean four-cell form persists for every working edge, including boundary edges of S.

The live working names are distinct because each cloned radial has its own fresh midpoint and no later move identifies these midpoints. Each actual archive-parent A-page remains attached to the same live working node. The source order is the untouched passive AB*I interval. This closes the induction for arbitrarily many bins.

## Exact cost and the remaining compression problem

Let d_v be the INITIAL physical A-radial degree at v, s the number of edges of S, and r the number of selected local archives. The A-link table stays fixed, so those degrees never grow. Each radial subdivision adds exactly its degree, every shadow collapse removes four tetrahedra, and each archive merger adds two. Therefore one bin changes the size by exactly

    sum_(v in S) d_v - 4s + 2r.

Together with the [actual initial-degree estimate](initial-radial-degrees-in-the-extraction-tree.md) and the [harmonic connector estimate](degree-weighted-volume-of-bin-connector-trees.md), this gives another direct O(m log(g+1)) realization on a full-entropy balanced family.

The construction also coalesces earlier-bin radial directions whenever their actual common triangle R_old X Y is flattened with a shadow edge XY. It therefore avoids turning every old corridor spoke into an unmerged parallel edge merely because its shadow endpoints have been identified by a pole-A owner move. This is useful physical progress toward a row inventory.

It does not yet establish O(m) total red cores or compatible bank runs. The fixed two-bin probe has six physical edges between its two permanent bins, so an assertion of one physical core per bin pair would already be false for that fixture. Some such edges come from archive contacts; a valid argument must charge their actual directions to receipts or to an explicit corridor/junction mesh. The raw bound alone is still on the entropy scale and does not prove superexponential sphere growth.

## Independent root review

Root checked the four cap tetrahedra against the open-strip tables.
Subsequent extraction acts in surviving fine strips and omits them.
In the no-export initializer, A, the two working tips, the archive
cap pole and both fine endpoints are six distinct true vertices.
The eight outside faces therefore cannot identify with one another.
The radial and flank pairs in a central-edge flattening are disjoint
pairs, so additional neighbours elsewhere in the ambient triangulation
do not impose a simplicial-only obstruction to this native collapse.

The first endpoint clone replaces A by one fresh midpoint in the OLD
edge star. The second endpoint clone does not meet that star. Other
shadow contractions only rename its two shadow tips, which remain
distinct until their own forest edge is contracted. Its cap pole,
fine endpoints and fresh live tip cannot become such a shadow tip.
This proves preservation of the clean local chart through a batch.

Root also checked the next live-edge star. The second clone supplies
its non-A pole when both endpoints are selected; with only one cloned
endpoint the same two-child table supplies it directly. Archive
mergers have only one live working corner and cannot open its cap
faces or add a tetrahedron on its live working edge. The protected
source spokes have no working endpoint and survive all shadow
flattenings as boundary edges or untouched exterior edges. The
passive source-order strip remains unchanged.

Root read and independently ran the two-bin native probe to exit
zero, obtaining 49 and 60 tetrahedra and the six reported interbin
edges. Its first stars have degree three, as the note states; it
does not replace the separate four-cell parameter proof for the
actual extraction initializer. The exact cost formula and unchanged
A-link follow from that proof. A joint wall/row count is still needed.
