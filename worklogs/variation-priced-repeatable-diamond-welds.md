# Repeatable diamond welds priced by station variation

The [defect-sensitive construction](defect-sensitive-repeatable-diamond-welds.md) can localize an unequal hub visit to the interval between its two station indices. With seed period p0, k stations per block, B seed balls and the same fresh-station hypotheses, the resulting sphere has a mesh of size

    O(B p0 k + sum_defects (1 + |j_left-j_right|)).             (1)

Set the pole indices to 0 and k+1. A matched ordinary visit still adds no cells. All old station receipts and the next fresh station-access charts survive. Thus (1) prices the actual repeated sphere construction, including the final compatible hub fillings. It replaces the previous O(k) charge per unequal or pole visit by its actual station variation.

This is a positive relative meshing result. It does not establish a superexponential count: variation-restricted words by themselves need not retain that much information.

## An interval sector is a cone on a disk

The standard full sector is

    Q = (C times I)/(all fibres over N-X-S collapsed),
    C = X * [N,U_1,...,U_k,S].

It is equivalently the cone X*T, where T is the rectangle
[N,U_1,...,U_k,S] times I with its two pole fibres collapsed. The full exposed positive disk is X*boundary(T), and T is the actual old inner interface.

For j<l take the closed interval sub-sector Q_J over
[U_j,...,U_l], with U_0=N and U_(k+1)=S. It is exactly X*T_J, where T_J is that strip rectangle, with an end fibre collapsed if the interval reaches a pole. T_J remains a disk. Its native chart has O(1+l-j) cells. The complete other boundary disk is

    D_J = X*boundary(T_J).

For an interior interval this disk includes the front and back subfans AND the two radial curtain triangles at j and l. The front/back subfans alone meet only at X and are not an appropriate exposed disk.

The selected two-edge trace joins opposite corners

    a=U_j^-,    b=U_l^+

through X. Here minus/plus name the two copies of the station chain; at a pole its two copies coincide. In every legal unequal visit a and b are distinct. The path a-X-b is a proper arc of D_J. Exchanging minus and plus covers the reverse-direction case.

## The local cross-weld is a relative ball

Take the two donor interval sectors with their prescribed identical boundary charts. Replace each interior by the cone from a private interior vertex c on its entire boundary. Every original boundary triangle remains whole; this costs O(1+l-j). The two cone triangles

    cXa, cXb

form an embedded disk with outer boundary path a-X-b and inner path a-c-b. The latter is a proper boundary-parallel arc in the donor ball. Cut along this disk and exchange opposite banks between the two donors, using the specified station correspondence.

This is the two-sheeted branched-cover construction of a ball along a boundary-parallel proper arc. It is a ball: identify the ball/arc pair with D^2 times I and {0} times I; the double cover is the product of the branched disk cover z -> z^2 with I. This description is only a ballhood certificate. The actual face gluing uses the supplied two-triangle slit and leaves all other boundary faces unchanged.

There are two old base disks T_J^(A), T_J^(B) on the resulting boundary. The remaining boundary consists of two mixed apex-star disks D_1,D_2. To check their charts directly, the two arcs of boundary(T_J) between a and b have equal station-index directions but lie on opposite front/back sides. Cutting D_J along a-X-b separates its two cones on those arcs. Cross-pairing the halves gives

    D_1 = cone_(X_1)(first arc from A + second arc from B),
    D_2 = cone_(X_2)(first arc from B + second arc from A).

Each is the same standard interval-sector exposed disk, with the donor assignments prescribed by the native weld. For an interior interval each complete radial curtain belongs to one half, so it is reassigned as a WHOLE face. It is never subdivided or cut across its station order. The two mixed disks have disjoint interiors and meet only at the selected rim vertices a,b. The same description holds when an interval end is a collapsed pole fibre.

These statements identify the exact relative boundary, including both radial curtain maps and both old inner strips. They are stronger than the assertion that some ball has the same number of boundary faces.

## Rebuild access while retaining the outer apex vertices

The local cross-weld alone need not provide the desired product access for later requests. Rebuild it from its actual boundary as follows. In its boundary sphere replace each mixed disk D_i by a standard inner-interface strip T_i' with the same rim and station subdivision. Replacing two disks with disjoint interiors by disks keeps a sphere, even when their rims meet at a or b. Cone this new sphere from a private core vertex. Attach the standard interval sector X_i*T_i' along each T_i'.

The union is a ball whose boundary is EXACTLY the previously welded boundary: the two D_i are restored with their original outer apex X_i, and the old strips T_J^(A),T_J^(B) and all external radial curtains have their old face maps. The new inner strips need not coincide with the old strips. The latter remain on the boundary of the local ball and retain their attachments to the untouched old core. The newly attached sectors give the next standard access chart.

All pieces have O(1+l-j) cells. Importantly, the old donor interval-sector interiors were discarded. An alternative that leaves an old apex inside an abandoned pillow and then identifies a new exposed apex with it does NOT give this relative construction.

Reglue the unchanged outside sub-sectors on the whole radial curtain faces. Their assignment to X_1 or X_2 is precisely the assignment made by the cross-weld above. Their original meshes and unused station fibres are retained. The interval sectors just rebuilt have the same station fibres on the other side of those interfaces. Thus the entire positive sector again has the standard fresh-access form.

## Global cost and custody of the inverse

At each stage use the invariant from the defect-sensitive note: sector interiors for distinct hub occurrences are disjoint, old record cells lie in the external witness collar or the old core, and selected stations are fresh. Only the two interval-sector interiors are replaced. The actual old inner strips, exterior collar, other sectors and all their attachment maps are fixed. In particular an old spent fibre already meeting the old core is not deleted by replacing the new interval-sector interior.

The local cross-weld has the same marked outside boundary and native donor reassignment as the original sphere-preserving curtain weld. Substituting the proved relative ball therefore preserves that sphere certificate. Each modified hub regains standard sectors for the next step. These local replacements can be made simultaneously at the disjoint hub interiors, with common rim vertices retained.

The station-pair decoder from [the cyclic weld register](cyclic-diamond-weld-decoder.md) uses the outside witness collar and the completed source fibres, which have just been kept. It does not use the discarded interior triangulations. Consequently the old fixed-palette inverse applies without extra choices.

The seed stock costs O(B p0 k). Matched visits are the unchanged zero-cost standard exchanges. Every remaining visit costs O(1+|j_left-j_right|), including a pole index when present. This proves (1) with one absolute constant, independent of history depth, repeated donor choices and interval widths.

The saving is substantial for histories with many small unequal changes: the cost depends on their summed variation, rather than that number times the full alphabet width. A further source or shared repair with an unbounded information-to-variation ratio would still be required for the superexponential lower bound.

## The exact entropy threshold for separate distance charges

There is a restricted counting obstruction even if the geometric distance price could be improved to logarithmic. This concerns the given balanced history and its literal station choices, not all sphere constructions.

Let c(d)>=0 be the charge for an increment of absolute size d, with c(0)=0. Suppose, for some fixed lambda>0,

    Z_lambda = 1 + 2 sum_(d>=1) exp(-lambda c(d)) < infinity.   (2)

At each internal history node list its station choices in the actual cyclic block order, opening the list at the prescribed root gap. There are B-1 such lists. The number T of entries over all lists is at most O(B p0 J), hence O(B p0 k) under the freshness range. Fix the initial entry in each list, in at most k^(B-1) ways. From any current index the total exp(-lambda c)-weight of possible next entries is at most Z_lambda, independently of k and of that index. Therefore histories for which the sum R of these increment charges is at most a given budget satisfy

    number <= k^(B-1) Z_lambda^T exp(lambda R)
           <= exp(O(B p0 k + R)).                            (3)

Allowing or omitting the two pole increments only strengthens this upper bound. Freshness restrictions can only reduce the number of lists. The auxiliary angular flags and parent choices of the existing decoder cost exp(O(B p0)) and are absorbed in (3).

In particular c(d)=log(1+d) satisfies (2) for lambda>1. Equivalently, record each signed increment with a zero flag, a sign and an Elias gamma code for its positive magnitude. Its cost is O(1+log(1+d)). Thus a proved O(log(1+d)) repair, by itself, would still charge the information scale of these histories. Sharing only a numerical jump value on a fixed, already registered incidence network does not add new independent choices. A variable assignment of many stored jumps to tracked occurrences is an additional registration, not part of this counting statement.

Conversely, suppose a different actual reusable repair preserved the same exterior and station-pair inverse with worst-case cost a(k)=o(log k) for EVERY legal visit, including pole visits. The full-period source with fixed p0 and J of order k supplies entropy Omega(B k log k), while its sphere mesh would have size O(B k(1+a(k))). The logarithmic count per tetrahedron would diverge. This is a sufficient geometric target, not a repair supplied by this note.

## What a secondary page must change

The present standard sector has more structure than a boundary disk with many named points. For each available station s it has an actual material fibre

    alpha_s = {U_s} times I in T

and the radial curtain X*alpha_s. On an untouched sector all k fibres are available. More generally the following statements count only the retained, distinct available fibres between the requested indices.

In the primary disk T, a proper return arc from U_j^- to U_l^+, j<l, must cross every alpha_s with j<s<l: that proper fibre separates the two endpoints in the disk. Consequently re-triangulating T while retaining all these arcs does not make their simultaneous intersection inventory logarithmic. In a transverse common mesh these are different intersections with distinct physical arcs. Forcing the route through shared endpoints is not an interior return arc and does not supply the required fresh proper curtain.

This statement alone concerns a route IN T; our own two-triangle three-dimensional slit is not such a route. The following are the corresponding explicit relative conditions for a secondary page.

* If a secondary page lies inside Q=X*T and all the old future radial curtains X*alpha_s are retained materially, each of those curtains is a proper separating disk of Q. A proper connector between the two requested boundary sites crosses every intervening curtain, whatever internal page carries it. The curtains have disjoint interiors and may share X only on the boundary; passing through X does not give a proper connector.
* If the secondary page lies beyond the primary interface T in a product collar, consider a spanning curtain supported in Q plus that collar, relative to the remaining lateral/rim boundary. Suppose its boundary meets T transversely in exactly two points, one in each requested aperture, and its interior avoids the fixed rim of T. Its intersection with T then contains an arc joining those apertures, in addition possibly to closed curves. That arc crosses every intervening retained alpha_s. Merely allowing two aperture REGIONS is insufficient if multiple boundary crossings occur inside either. Extra apertures or motion of the rim change these hypotheses and require their own physical chart.

Thus a balanced secondary disk with short routes does not automatically preserve the current zero-cost matched-access invariant. It may omit the old material radial curtains, or use additional changing apertures, but a new construction must then regenerate the actual future curtains and their correct outer/inner endpoint maps. Neither separator statement excludes a new three-dimensional invariant, a relative replacement discarding those curtains, or a separately priced restoration. They locate the fixed cuts which an adaptive-page argument cannot silently ignore.

The [balanced polygon-access construction](balanced-polygon-access-for-repeatable-diamond-welds.md) supplies such a changed invariant. It restores the same bounded-dual-diameter working disk after every weld using a short cone patch. All visits, including matches, cost O(log(k+2)); it does not retain the full old family of one-edge station fibres.

## Independent words audit

The interval repair passes with the stated sector and custody invariant.
The cone identity Q_J=X*T_J is exact for the collapsed product: the radial
cone coordinate is the coordinate in C, and the remaining coordinates are
the station strip and I. Collapsing an end fibre at a pole does not change
T_J from a disk. Coning the exact boundary supplies the two-triangle slit
without refining any outer radial curtain or old inner-strip triangle.

The two lifted apex stars have precisely the stated mixed cone boundaries.
Their interiors are disjoint; at branch endpoints their rims may meet,
which causes no problem. Replacing either closed disk by a disk with the
same rim is a homeomorphism of the boundary sphere relative to the
complement. Doing both and coning, then attaching the standard sectors one
at a time along their inner disks, therefore constructs a ball with the
entire original welded boundary chart.

In particular the outer X_i appears only in its fresh sector, not as an
old interior apex. The radial curtains are whole prescribed faces, so
gluing to the untouched outside sectors restores the full standard
sector. The old T_J disks remain on the new core boundary with every
existing attachment, while the new T_i' supplies future access. These
are different interfaces; the proof does not identify them for free.

All statements are relative to actual parameter face occurrences. If
earlier welds identify spent boundary fibres through the old core, those
pre-existing boundary identifications are copied unchanged. No interior
of the replaced interval sector is part of the external receipt collar.
Thus the old decoder and all future fresh endpoints have the same
incidences as before. This audit confirms the variation cost, not an
unbounded entropy-to-cost ratio.
