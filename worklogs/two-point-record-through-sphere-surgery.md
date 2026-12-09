# A matching path survives a two-point sphere surgery

Let X be an orientable closed PL three-manifold with a nonseparating embedded two-sphere S. Let G be a protected embedded finite graph disjoint from S. A marked embedded path P has its two distinct endpoints a,b on G, has interior disjoint from G, and meets S transversely in exactly two points. Any other marked matching paths are disjoint from S and from the interior of P.

Cut X along S and cap its two spherical boundary components by balls. Each boundary copy has exactly two marked points, one copy of each intersection of P with S. In each cap insert a marked arc joining its two points. Keep the three pieces of P outside the caps.

The resulting marked one-complex has exactly two vertices of degree one, a and b, and all other vertices have degree two. It therefore contains an embedded path from a to b. There can additionally be a disjoint circle. More explicitly, cutting P makes its two end pieces and its middle piece. If both middle-piece ends lie on one boundary bank, its cap closes that piece into a circle while the other cap joins the two end pieces. If the middle ends lie on different banks, the two cap arcs join all three pieces into the a-to-b path. The surplus circle can be unmarked; no cells need be removed.

Thus this surgery preserves the abstract matched pair {a,b}, the complete graph G, and all the other matching pairs. It need not preserve the old knot type of P or its separately named internal segments. A decoder follows marked degree-two paths between the protected endpoint ports, ignoring marked circles if any remain. Fixed local role marks suffice.

If X is S^1 x S^2, the surgered closed manifold is S^3. Equivalently, cutting along a nonseparating sphere leaves a connected manifold with two sphere boundaries; prime decomposition and the cyclic fundamental group identify its capped manifold as S^3. In an explicit standard handle description one may instead recognize the cut manifold as S^2 x I directly.

## Cell cost is the size of an actual sphere chart

Assume the input has a triangulated product neighbourhood of S using m tetrahedra, with the two transverse path segments already included as marked subcomplexes after bounded local subdivisions. Cutting that chart makes O(m) boundary triangles. Cone each boundary sphere from a new vertex. Joining its two marked vertices to that cone vertex gives the required cap arc. These two cones and the bounded subdivisions cost O(m) tetrahedra. Everything outside the chart is unchanged.

This is a cost statement about a supplied material sphere chart. A topological description of S as two co-core disks does not alone bound m. In particular collaring a combinatorially short curve through a high-valence rail can require an unbounded number of cells. Nor does transversality to two designated paths show that S avoids the rest of a protected graph.

## Application to a punctured spatial fold

The [symmetric one-hole-per-page fold](perforated-spatial-page-fold.md) produces S^1 x S^2 when it keeps the two working spokes. Its natural nonseparating sphere crosses each retained transverse source path once. If those paths end at the two stations joined by the existing archive gap edge, their union with that edge is a single candidate matching path P. It is not necessary to preserve its two source-to-archive branches separately: the sphere surgery above preserves the original source pair.

Three material facts remain required before applying this lemma to the lower construction:

* the archived station bridge and the two retained source branches really form one path for the desired combinatorial matching;
* the co-core sphere is disjoint from every other protected base incidence, matching path, and working rail;
* its complete product chart, including actual edge sectors, has the required bounded or summably compressible size.

This note proves the relative matching-preservation lemma, not those chart hypotheses. It changes the required inverse from two individual source-to-time records to their combined source pair, which is sufficient for the existing complementary-matching decoder when the first item holds.

The lower topology agent independently checked the two-cut path argument and the bank pairing in the simplest punctured fold. In the present passive chart, however, the through-path is D_left--H_minus--x--H_plus--D_right: it joins two pieces of the original base register. It is not yet a separate branch from an independently identified source to its archive. Applying the cap reconnection to these through-paths can crosswire the base registers. The protected-G hypothesis above is therefore substantive. The matching decoder cannot be invoked until either that original base association survives or a controlled inverse recovers the crosswiring.
