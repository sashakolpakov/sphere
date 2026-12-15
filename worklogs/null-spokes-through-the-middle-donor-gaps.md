# Null arcs through the middle of every doubled donor site

Use the two-ball, one-tube-per-page realization of the [doubled donor pairing](linear-fillings-for-doubled-donor-pairings.md). There are \(2r\) donor sites, each with two consecutive feet. A matched pair of sites \(s,t\) supports two bands \(x,y\), oriented here from \(s\) to \(t\). They have the same order at both ends. Each band traverses two private page tubes longitudinally. No other band uses either tube. The genus-\(r\) filling identifies the based words of \(x,y\). Write their common value as \(u\).

Choose a donor boundary sphere with the feet on its equator, the old vertex \(V\) on one side and a vertex \(L\) on the other. Run separate radial arcs from \(L\) to the middle gap of every doubled site. Continue in the unused donor sector between the two band germs to the corresponding short interval \(M_s\) of the old bouquet boundary. These \(2r\) arcs have disjoint interiors. The donor chamber contracts to its star centre in the theta chart. Let \(A\) be the centre of the single cap disk on the new exposed boundary.

There is a system of \(2r\) simple arcs on that boundary from \(L\) to \(A\), meeting the donor equator first in its middle gaps. Their site orders at \(L\) and \(A\) agree up to opposite boundary orientation. All paths have the same relative homotopy class in the filled handlebody. Their union has a chart of size \(O(r)\).

## Traversing the other bank of a band

Write \(O_s\) for the outer gap preceding site \(s\). Starting at that gap, the cap boundary follows one side of \(x\) from \(s\) to \(t\), the middle gap \(M_t\), and one side of \(y\) in reverse back to \(O_{s+1}\). Its segment at \(t\) uses the other sides of the same two bands in the opposite directions and contains \(M_s\). In particular the side of \(x\) incident to \(M_s\) ends near \(O_t\). The *other* side reaches \(M_t\).

From \(L\) go to \(M_s\) and follow its side of \(x\) towards \(t\). In the interior of either data tube of \(x\), use the unused part of a meridian circle on the tube wall to switch to the other side of \(x\). The single longitudinal ribbon strip in that tube cuts a small interval from the circle. Its complementary interval is on the exposed boundary and joins the two banks. Follow the other bank to \(M_t\) and go radially across the cap disk to \(A\). For the arc starting at \(M_t\) use \(y\) in reverse, with a bank switch in one of its own tubes, then go radially from \(M_s\) to \(A\).

These two tracks use different bands and different tube meridians. At either middle interval the donor radial and cap radial approach the seam from opposite sides. Its two longitudinal branches run in opposite directions along the seam. The chosen incoming and outgoing germs can therefore be paired without crossing inside a small disk: pair each radial with its own adjacent longitudinal germ. Different matched site pairs use distinct bands, tubes and middle intervals. Radials in each of the two original disks can be chosen disjoint except at their common centre. Each corrected arc traverses one original bounded-length band, uses one private tube meridian, and takes two radial arcs. A bounded-width collar of each band and a disk fan at each common centre give the asserted size. The arc starting at site \(s\) reaches the cap disk in its segment indexed by \(s\), at \(M_t\). This proves the order assertion.

To compute the word, base the two centres at the donor star centre. The cap-disk prefix from \(A\) to \(M_t\) has value \(u\), since it follows \(x\) from \(O_s\). The opposite prefix to \(M_s\) has value \(u^{-1}\). The meridian switch extends across the original material tube disk, so contributes the identity in the compact handlebody. Both switched paths are therefore constant in the relative word chart: their nonconstant factors are \(uu^{-1}\) and \(u^{-1}u\). Faithfulness of the filled handlebody's graph chart proves the relative homotopy claim. The local geometry uses that the four original tubes for a matched site pair exist in the compact stock and only their longitudinal boundary bands were used in the attachment.

Thus adjacent corrected spokes give embedded null comparison loops after rounding at \(L,A\). Dehn's lemma supplies spanning disks. This boundary construction still requires control of the interiors of any selected disks and of the numerical marks after cutting them.

## A necessary sign check for cuts

For each site \(s\) write \(e_{s0},e_{s1}\) for its two old page classes, oriented from host to donor. With paths based at the donor star centre the filled group has the relation
\[
  e_{s0}^{-1}e_{t0}=e_{s1}^{-1}e_{t1}.
\]
This holds when either original host petal was oriented oppositely, since both bands in this formula are traversed from \(s\) to \(t\). A proper oriented cut disk gives an integral cohomology class. For compatible fixed paths to the centres of the two balls let \(w_{s0},w_{t0},w_{s1},w_{t1}\) be its evaluations on the four page paths; they are defined up to the same additive constant. Then
\[
                  w_{t0}-w_{s0}=w_{t1}-w_{s1}.
\]
In particular a nonzero mod-two support on just one of these four paths is impossible. If only \(w_{s1},w_{t0}\) are nonzero, their signs are opposite. A proposed reconstruction from a cut face must account for these signed passages as well as the two positions where its boundary crosses the donor equator.
