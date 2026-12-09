# The exact geometric cost of the closed star-sentinel surface

For a perfect matching \(M\) on \(m=2s\) cyclic sites, write \(B(M)\) for the smallest tetrahedron count of a ball with \(s\) disjoint proper edge paths realizing those pairs on a marked boundary circle in the specified order. Allow any knotting of the arcs. The two boundary hemispheres and their common marked circle are part of the port. Let \(L(M)\) be the minimum total sphere-extension slot count for the [star-sentinel table](star-permutations-square-controls-the-joint-compressions.md), with its named returns. There are absolute comparison constants such that

\[
L(M)\asymp m+B(M).
\]

If a set of chords \(R\) can be deleted so that the remaining chords admit a two-page drawing in their original order, there is also a two-sided estimate

\[
L(M)\asymp m+B(R),
\]

where \(R\) retains its induced cyclic order and the empty tangle has bounded cost. In particular \(O(m+r\log(r+1))\) tetrahedra suffice if \(r\) chords are deleted. This is a cost for completing the closed input chart. It imposes no requirement that a minimum-cost extension follow a specified partial sequence of triangular cuts.

## Constructing the closed surface on the boundary of a handlebody

Cap a tangle ball by a ball \(H\). At each equatorial station place two small attachment disks on \(\partial H\). Take a product neighbourhood of each tangle arc. Within it run two parallel thinner tubes with disjoint cross sections, from the outgoing disk at either station to the incoming disk at its mate. The product cross section allows either labelling of the two disks at the far end. These \(m\) tubes attached to \(H\) give a genus-\(m\) handlebody.

Draw a vertex at the centre of the northern hemisphere, and give each station a disjoint radial sector. In its sector draw three spokes in the central rotation \(s_i,x_i,y_i\). Draw the sentinel spoke to a leaf vertex, and the other two to the outgoing hole. In the sub-sector containing the leaf, connect the leaf by two short tracks to the incoming hole. Label their ends to give the prescribed physical leaf rotation \(V_i^{-1}\). Two tracks on a tube form two disjoint sections of an annulus, and either bijection of their tips can be realized by rotating the far end. Thus the central and leaf orders are both physically realized on the handlebody boundary.

The ribbon graph has \(m+1\) vertices, \(3m\) edges, and one face cycle by the explicit calculation of \(VU^{-1}\). Its regular neighbourhood has genus \(m\) and one boundary component. Its complement in the connected closed genus-\(m\) handlebody boundary is connected, has one boundary component, and has Euler characteristic one. It is a disk. Fan the characteristic disk to install the closed source chart.

Derived regular neighbourhoods of disjoint edge paths have linear total incidence in the given tetrahedra. Each product block requires a bounded chart for two sub-tubes and their tracks. A boundary disk and a second triangulation of that disk with the same perimeter can be joined by a disk-times-interval ball, triangulated by coning its boundary. Use this transition on the two hemispheres to install the station sectors, and on both sides of the complementary characteristic disk to install the fan. Repeated perimeter incidences are identified only after meshing the parameter disk. The size is \(O(B(M)+m)\). The [embedded chart to native extension construction](universal-involution-first-return-sphere-extensions.md) now realizes the named three returns in a genuine sphere with that cost.

## Recovering the chord tangle from any extension

Extract the embedded closed star chart by the converse in the same construction. Orient each undirected matching edge \(i\to j\) arbitrarily. Inside the chart take the two-edge loop running from the central vertex along \(x_i\) to the leaf \(j\), and back along \(s_j\). The selected loops meet only at the central vertex. Remove a small open ball about that vertex. Its complementary closure in the ambient sphere is a ball by PL Schoenflies.

The truncated loops are disjoint proper paths in this ball. The link of the central vertex on the marked surface gives their common boundary circle. In its order \(s_k,x_k,y_k\) at each site there is exactly one selected direction, namely \(x_k\) for a tail and \(s_k\) for a head. Thus the induced chord diagram is precisely \(M\). A derived subdivision and a boundary collar give this ball with \(O(L(M))\) tetrahedra. The original slots already give \(m=O(L(M))\).

## Restoring any two-page subsystem

Take a ball for \(R\), restore the omitted rim sites, and add a collar outside its boundary sphere. On an intermediate sphere of that collar draw the two pages in opposite hemispheres. Each page has disjoint arcs, and its disk chart can be triangulated with \(O(m)\) triangles. The terminals of \(R\) travel radially along the equator across the collar, missing the page interiors. Prolong the tips of the two page systems radially to the outer sphere as well. All paths are now proper in the enlarged ball.

Transition from the old hemispheres to the page chart by two disk-times-interval balls with product charts on the equator. Cone their boundaries. The outer collar uses the page chart itself. The whole enlargement costs \(O(B(R)+m)\). Conversely, forgetting the extra chords restricts a tangle for \(M\) to \(R\). The generic \(O(r\log(r+1))\) estimate for \(B(R)\) follows from [the surface realization of a one-page disk with bands](two-bank-matching-hosts-without-a-ribbon-cap.md).
