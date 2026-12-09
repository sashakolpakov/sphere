# Distributed source fans in the common boundary of a clock's two temporal sheets

Let I be an embedded fine interval and let the two working sheets have cells on A--W+--B and C--W- --B joined to I, with the physical B*I faces paired between them. Keep the independent ordinary passive AC side. Partition some of I into disjoint positive-length chips J, with disjoint fine-edge interiors; neighbours may share an end station. The first chips can each be a whole contiguous original base. Assume distinct true interval tips x,y and distinct required pole roles, using empty-of-other-chips positive padding at an open end if needed.

On J=[x,y] replace the common disk B*J by

    D_J = (m*J) union (B m x) union (B m y),

using a fresh true m per chip. This is the fan from m over the boundary of B*J, with interior diagonal Bm and unchanged boundary B--x, J, y--B. Its two-sheet support is the suspension {W+,W-}*(B*J). The suspension of either disk is a ball with exactly the same boundary suspension of the boundary circle. Thus the replacement gives a sphere, costs four additional tetrahedra per chip, and supplies a true m-to-station edge for every station in its J. Its actual physical Bm belongs to the two cap triangles on each side. Distinct chips may use the same W+,W-,B names; replacing their disjoint open balls relative to boundary is legitimate. When originally there are b base origins, marking or naming those b vertices costs at most O(b log(2+N)) bits. Claims below refer to these material markers on their current chip. When one named base has several descendants, free external names for all the descendants are not permitted.

The source graph is distributed: on a long chip the local transverse path over its fine interior uses m in the backing role rather than B. A five-edge page using the *same* middle B at every fine station is not claimed. The independent passive pickup disk and source rays from A,C retain their former cells.

## The temporal lifting calculation

Apply the ordinary [open two-sheet temporal replacement](open-strip-alternating-hub-split.md) to the unaugmented chart, with prescribed coarse intervals and any fixed allocation allowed by that construction. Partition any chip at a coarse event inside it. First consider a resulting subchip J wholly contained in one coarse interval and with no gate in its relative interior. In the ordinary input its physical working cones on B*J have the two input tips. In the output its physical working cones on B*J have the two tips corresponding to the selected class of that coarse interval. B*J is fixed on the boundaries of the individual temporal grafts. The extra coarse cap cells use the ends, and do not add a third tetrahedron across an interior B*J face. Thus one can apply the same augmented-disk replacement at the output with its new tips. The B--m incidence and all m-to-station edges are again present in the transported common base disk. An equivalent direct topological construction does the ordinary graft on each sheet with this base patch substituted in its boundary disk on both sides. Use its two coned versions at the input and output. This fixes the shared augmented disk and the remaining exterior. A chip with no change of partition costs zero *additional cell surplus* at this temporal step: its four extra cells occur on both sides. This is not an assertion that additional unrelated old tetrahedra incident to its formerly private m could also be transported.

If one old chip is divided at an actual interior coarse cut z, the two new chips use eight surplus cells against four on input. One can use the old m on one side and a fresh m' on the other. Before the temporal step this is a relative retriangulation of the suspended whole old disk over J, fixing its complete outer boundary, then an uncut-subchip lift on either side. Marked associations that already extend out of that ball have not been preserved by this argument. In particular the old base name is not automatically attached to both new fans. A correct descendant forest, if supplied by actual additional edges, would suffice: its connected components give original base names without any chronological date for an edge. Initial order within a component, where needed, is a separate inverse requirement.

## An uncut chip at a backing-pole extraction

Suppose J lies inside one surviving sector and its open subfan does not meet any of the selected spatial endpoint/fringe supports. Read the ordinary backing-pole star at B. There used to be a B-link fine path J running from x to y, with the two working poles as its fan tips. Exactly the triangles of the form Bmx and Bmy now contain B in the substituted disk, so this piece of the B link consists of the two fans over the path x--m--y. The physical Bm is common to those fans. All fine triangles of m*J are outside the open B star. The other side of each fan is attached as before at Bx and By. This holds simultaneously for disjoint chips, subject to the usual separation of all required fringe germs. Consequently the [backing-pole extraction](pair-disks-in-the-doubled-alternating-chart.md) uses the old two-sheet disk on the compressed fine path, with the same four outer vertices. Replacing its cone and adding its collar has width-independent surplus; the m*J faces and their m--data edges are on the unchanged side. A spatial operation that only changes the two stated backing poles and constant endpoint/fringe cells transports such a chip inside its one retained arm. This does not prove the complete split-and-rejoin induction at a cut chip or at a new active end.

## A two-cell parent edge and its precise cost in rail incidences

Immediately after a split of a chip at z and before the tips diverge, the two subchips with owners m_L,m_R have separate Bz m_L and Bz m_R triangles sharing the same actual Bz. The two sheets see the same physical Bz. Insert a 0-to-2 pillow on that edge between the displayed faces. Both added tetrahedra have corners B,z,m_L,m_R. It creates a real degree-two m_L--m_R edge, as desired for descent of an original base name. All ordinary A/C passive faces are untouched. The move also splits Bz into two *physical* copies, one on each of the two old cone banks. Both old diagrams of fine triangles persist, but are separated along their Bz incidence at z; each has a copy of its old cap face. In lk(B) the exact intervening patch has two triangles z_+ m_L m_R and z_- m_L m_R on one common new m_L--m_R link edge; z_+,z_- denote the directions of the two physical Bz edges. Thus the two copies of the fine path route through different z directions here. This is a concrete obstruction to applying the unmodified spatial extraction/fold, which uses the same B_e z ray on both sheets after backing-pole extraction. Merely retaining a pair of equal endpoint names does not restore that ray. No all-stage source forest or entropy conclusion is proved.

## A persistent source tree in a two-bank layer, at twelve cells per split

There is a stronger local state in which an owned chip can already have an exterior edge to its parent. The two working tips U+,U- are distinct from B and every fine vertex. For each bank the working chart on J=[x,y] is its cone on m*J together with the two cap triangles Bmx and Bmy. The two cones are directly paired across every fine triangle of m*J. The upper and lower copies of each B cap can instead face further archive cells. Hence the claim concerns separate-sheet working stock, with a common fine base m*J. Do not require a common Bm across the two banks. Previously marked source relations must occur in the fixed exterior of the replacements below, or on their explicitly retained boundary. The layers constructed by the induction have this property. Take x,z,y distinct true fine sites in this order and z interior to J. All new owner names are fresh.

First replace the suspended fine fan {U+,U-}*(m*J), relative to its entire boundary. In place of the central base disk m*J use the single disk

    m_L*[x,z]  union  m_R*[z,y]
      union  m m_L x, m m_L z, m m_R z, m m_R y.

These are two fans with backing m, joined along mz. They have the old outer boundary mx, J, ym. Cone the new disk separately from both old tips and pair their base faces. The four extra base triangles give a surplus of eight tetrahedra. The new edges m m_L and m m_R are physical edges in this common disk. The true old m, the boundary edges mx,my, both tip-to-m occurrences, and prior exterior source incidences retain their outer attachments.

Now work on each sheet separately. At U the old B m x and B m y caps and the four new nonfine triangles form the six triangles coned from m over the simple hexagon

    H = B,x,m_L,z,m_R,y,B.

Their U cones are directly adjacent along the six relevant U-to-m radial facets. In particular U m x and U m y have the old inherited pairings from the previous relative replacement. Let F denote the four triangles coned from B on the path x,m_L,z,m_R,y. Replace the six tetrahedra U*(m*H) by the eight tetrahedra

    U*F  union  m*F,

paired along F. Both triangulations are balls on the very same boundary U*H union m*H. Use the old outer occurrence maps even when a base cap has different upper and lower faces. The two supports have disjoint tetrahedron interiors. The m*H triangles, including those holding the physical ancestral edges, remain actual boundary faces of these replacements. Each sheet pays two cells.

The total surplus is twelve, independent of either length. On both sheets the output working fan for the left child has backing m_L and the two ordinary cap faces Bx m_L and Bz m_L; the right child likewise has Bz m_R and By m_R. The opposite tips are directly paired across each *fine* m_L*[x,z] and m_R*[z,y]. The eight archive tetrahedra, four on each bank, are precisely the two copies of

    m B x m_L,   m B m_L z,   m B z m_R,   m B m_R y.

They keep the true parent m, both edges to its children, and a direct m--z edge at its pivot. They lie outside the new fine-fan interiors. A future split of either child uses only its fine-fan suspension and its own two working cones at its B caps. The intervening archive is the exterior of those cones, and a replacement preserves the caps' outer attachments. Thus the argument iterates for an arbitrary binary sequence of subdivisions within the original chip in this two-bank state. The old parent edge of the active owner remains a specific old incidence in its fixed archive. No bound on the increasing number of ancestors or the fine widths enters the surcharge. One finite set of edge/flag roles marks the resulting source tree, the pivot incidences, and the two child roles. From each independently named base root a decoder traverses the actual tree and its two child roles; an event mark attached to a retained physical mz then identifies its source node without a chronological edge list. Recovering an individual unqueried slot inside a terminal chip additionally needs its within-chip order. No clock depth has been encoded by this static nested subdivision alone.

There is a precise interface difference in each split. The physical Bx and By edges were on the boundary of the central hexagons and keep their former occurrences. Bm_L, Bz and Bm_R are *interior diagonals* of F. Their upper and lower copies after the two independent replacements have no cross-bank identification through the new F disks. Further exterior incidences in a different application must be checked explicitly; in the local two-bank layer they are the two distinct copies. In particular the two Bz directions needed at a coarse spatial-gate end are separated. The archive tetrahedra are real material controlled in number, not free identifications across those copies. Applying a spatial merger to these independently backed chips, or reuniting the necessary B_e z rays while retaining this tree, is a further geometric problem. The subdivision theorem proves none of the all-stage clock pairing or depth-recovery conditions.

## Independent review and an inverse for the repeated-split state

Root independently audited the two relative replacements. The first
replacement changes a suspended disk only in its interior, so all old
end triangles and their external face maps persist. In each bank the
six central tetrahedra are the cone from U on the fan m*H over the
displayed simple hexagon. Their replacement by U*F union m*F is a
three-ball with exactly the same triangulated boundary U*H union m*H.
The two bank supports have disjoint tetrahedron interiors; preserving
their shared boundary faces permits the replacements successively.
The fine-fan edges to the new owners have the claimed pairings afterward.

At a later child split its earlier parent edge is in an archive
tetrahedron, outside the new fine-fan suspension and outside the two
working cap cones. Thus the earlier physical edge occurrence and its
face attachments persist. A child need not have a single physical Bm
shared by both banks: each bank's two caps have its own Bm, which is
enough for that bank's six-cell replacement. The surcharge is eight
plus two plus two, independent of widths and ancestor depth. Conversely,
the two interior copies of Bz are not identified by any retained face
of this local layer. The relative-ball proof therefore supplies the
repeated split but does not supply the common-ray spatial interface.

Within the repeated-split state alone, the remaining within-chip order
has an explicit finite-mark inverse. Mark the actual owner-tree edges
by left and right child roles, the actual owner-to-pivot edge at each
internal node, and the fine chain of each terminal chip with its ordered
end roles. One may use flag roles to distinguish these from other edges
with the same endpoint names. Every terminal chain is an embedded
interval in the stated local hypothesis. Its order is obtained by
walking that chain, or equivalently by walking the chosen bank of its
fine fan. These marks use a fixed palette and hence exp(O(N)) choices
in a triangulation with N tetrahedra.

For a root interval [x,y], define the decoded interior word recursively.
At a terminal owner it is the chain's fine vertices excluding x and y.
At an internal owner with pivot z it is

    word(left child), z, word(right child).

The two child intervals are [x,z] and [z,y]; excluding their endpoints
in this recursion prevents duplicating z. Induction reconstructs the
original ordered stations of the root, including the root endpoints
once when required. A pivot lies in the interior of its old chip and
is an endpoint of all surviving chips that contain it afterward, so
it cannot become a second interior pivot in that root. Distinct initial
chips have disjoint interiors. No list of split times is needed.

If an event is attached to the preserved physical owner-to-pivot edge,
this decoder identifies its original root and ordinal within that root.
Root identifiers or their order must still be supplied as assumed at
the start of this note; independently naming b roots costs
O(b log(2+N)) bits and is not silently included in a finite palette.
This is an inverse for the nested subdivision state, not a depth
decoder or a proof that later temporal and spatial operations retain
the terminal-chain and event-edge hypotheses.
