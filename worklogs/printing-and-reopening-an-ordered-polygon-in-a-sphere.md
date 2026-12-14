# Printing and reopening an ordered polygon in a sphere

Let the link of \(U\) be the suspension of an ordered cycle from poles \(V,K\), with distinct materials in the chart. Further tetrahedra outside the open star of \(U\) can contain an independent record of the numbered sites. A marked edge joining two of those materials then records a pair without any construction chronology.

## One edge print

When \(x,P,y\) are consecutive in the link cycle, the two tetrahedra \(UVPx,UVPy\) share their \(UVP\) face. Take their opposite-to-\(U\) faces \(VPx,VPy\). They use the same true \(VP\) edge. A zero-to-two move across these two faces adds a true \(xy\) edge for two tetrahedra. Neither new tetrahedron contains \(U\), and every old gluing incident to \(U\) is unchanged. In particular, the entire link of \(U\) is unchanged. The two new tetrahedra give exterior witnesses for the pair.

A site can be removed from the suspended cycle by a four-to-four move on its \(U\) edge. This retains the two incident numerical cycle edges. Thus two sites far apart in the original numerical order can be brought to this print configuration without adding tetrahedra. Printing can increase the degree of the edges of compressed intervals, so reversing all the preparatory moves requires additional analysis.

## Reopening with an arbitrary number of extra sectors

Suppose the cyclic link of a true edge \(xy\) reads
\[
 U,V,Z_1,\ldots,Z_h,P,K.
\]
The individual tetrahedra at the displayed \(U\) and \(K\) corners are specified as true occurrences. Assume \(U,V,P,K,x,y\) are distinct materials and the following two ordinary two-to-three moves are legal. Other sectors may involve repeated materials, as long as they retain their own true incidences.

1. The two tetrahedra \(xyUK,xyKP\) meet across \(xyK\). The move introduces \(UP\) and produces \(UPxK,UPyK,UPxy\).
2. The last tetrahedron and \(UVxy\) meet across \(Uxy\). The move introduces \(VP\) and produces \(UVPx,UVPy,VPxy\).

The result exposes \(P\) on the rim of \(U\) between \(x,y\). It retains the original global \(UV\) and \(UK\) edges. The increase is two tetrahedra, independently of \(h\). At \(xy\) the remaining circular link is \(V,Z_1,\ldots,Z_h,P\); none of those tetrahedra contains \(U\). With the regular four-sector interface, the inverse four-to-four also exposes \(P\) at zero net cost.

There is an exact description at each child. In the link of the old true \(xP\), the edge from \(y\) to \(K\) supplied by \(xyPK\) has been replaced by the path from \(y\) via the new \(V\) direction and \(U\) to \(K\). All its other old sectors survive. In the link of \(yP\) the analogous replacement starts at \(x\). This follows by listing the tetrahedra in the two moves. Only the terminal old parent tetrahedron \(xyZ_hP\) meets the child edges among the \(Z\) sectors. Any preexisting \(K\)-side lookup to the next child root is consequently retained. A physical \(VP\) edge that existed outside the region may remain distinct from the new one; the restored suspension only requires the indicated true \(UVP\) face.

## Choosing the root of a virgin interval

Suppose the untouched part behind a compressed edge \(xy\) contains the double cone \(\{V,K\}*\Delta\) over a triangulation of its ordered polygon. Assume the interior diagonals have exactly their four double-cone tetrahedra, with embedded octahedra, and all protected exterior data miss those tetrahedra. A planar diagonal flip of \(\Delta\) is then the four-to-four move interchanging the diagonals of the underlying quadrilateral in the double cone. It fixes the boundary and has zero net tetrahedron cost. For any boundary site \(P\ne x,y\), flip to a fan at \(P\); the triangle \(xyP\) then supplies the \(K\)-side root lookup needed for the preceding expansion. The flips may take time proportional to the polygon size, while their net contribution to volume is zero.

These statements price an individual print and an individual exposure. An asymptotic matching construction still needs a bound on how many exposures are charged over a branching family of schedules. In particular, deleting the two already paired endpoints from the visible cycle does not by itself establish that all formerly compressed intervals again form one virgin polygon.

The [native verifier](verify_printing_and_reopening_a_polygon.py) makes an off-star print between original sites 2 and 10, checking the entire numerical path and the stationary link. It also tests the two moves in closed three-spheres with 1, 2, 8 and 32 extra sectors on the parent edge, including both exact child links.

## A restriction when the exterior suspension is fixed

There is a span cost for restoring a wholly untouched polygon in the original four-pole join. Assume the entire star of the opposite pole \(W\) still has its initial suspension link over the numbered cycle, with poles \(V,K\). Suppose a marked true \(xy\) has survived, and the working star at \(U\) is restored to a suspension with the same poles over a rim containing all unused sites. Require the four polar edges \(UV,VW,WK,KU\) to be the specified original edges. Call an unused site unchanged if its true \(Vs,Ks\) spokes in the working suspension are both the same true edges used by its exterior \(WVs,WKs\) faces.

If \(p,q\) unused sites are on the two numerical open arcs between \(x,y\), at least \(\min(p,q)\) sites must have a changed spoke. Otherwise there are unchanged sites \(a,b\) on opposite arcs. The eight true faces at those sites give the embedded two-sphere \(\{a,b\}*C_4(U,V,W,K)\): all six materials are distinct and the two suspensions agree on each named spoke. Its trace in the link of \(W\) is the four-cycle through the directions \(V,a,K,b\). The directions of \(Wx,Wy\) are on opposite sides. The open edges \(Wx,Wy\) are disjoint from the sphere, so their endpoints \(x,y\) are in opposite complementary components. The surviving edge \(xy\) cannot join those components disjointly from that sphere.

This argument also applies to a proposed free expansion if that expansion keeps both the marked edge and the given exterior. It explains why deleting just the two printed ears cannot leave a single freely expandable polygon with all original spokes in this chart. The estimate concerns one restored state; changed spokes at different times can coincide.
