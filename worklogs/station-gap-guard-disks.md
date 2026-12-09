# Guard disks for the five-pole construction

In the join of the pole pentagon \(u,v,r,h,p\) with a station circle, write \(U_0=[u,p]\) and \(V_0=[v,r]\) for the two original edges. A tetrahedron labelled \(upxy\) below carries a specified occurrence of \(up\) and of \(xy\). The distinction matters after the first move. The five-pole write and the twelve-tetrahedron parameter ball are described in [the two-fan worklog](two-fan-interval-reversal.md).

## Preparing a station gap

Let \(xy\) be a station edge. Its original link is the pole pentagon. Cut the two-triangle disk \(xy*u\cup xy*p\) and insert a two-tetrahedron lune. This separates the short \(u,p\) interval of the link from the other interval. The short copy of \(xy\) has degree two. Its two tetrahedra carry \(U_0\) and the new edge \(U_i\) from \(u\) to \(p\), respectively. The long copy has its original \(uvxy\) tetrahedron and a new \(upxy\) tetrahedron carrying \(U_i\), on opposite sides of the material face \(uxy\). At the two ends of this face the original \(ux,uy,px,py\) rim edges persist. In particular the two triangles \(U_0*x\) and \(U_i*x\) have the same \(ux,px\) rims.

On the long copy of \(xy\) perform the same lune between its \(v,r\) tips. The short sector at \(v,r\) is disjoint from the previous short sector. The resulting central copy of \(xy\) still supports \(uvxy\). Its \(uxy\) and \(vxy\) faces see tetrahedra with the private edges \(U_i\) and \(V_i\), respectively, where \(V_i\) is the new edge from \(v\) to \(r\). The two original \(hp,hr\) tetrahedra over the station gap remain on this central copy.

Stellar-subdivide the first degree-two short \(xy\) at a private vertex \(z_i^P\), and the second at \(z_i^R\). Each two-tetrahedron star is replaced by four tetrahedra. At \(z_i^P\) the two material triangles

$$
 U_i*z_i^P,\qquad U_0*z_i^P
$$

share the very same \(u z_i^P\) and \(p z_i^P\) rim edges. Their interiors and their \(up\) edges are distinct. Their union is an embedded disk with boundary \(U_i\cup U_0\) and interior vertex \(z_i^P\). The two \(vz_i^R,rz_i^R\) rims give the analogous disk from \(V_i\) to \(V_0\). The original \(xy\) endpoints do not belong to either disk. Two lunes add four tetrahedra and the two stellar subdivisions add four more, for **eight additional tetrahedra per prepared gap**. The preparations can be made at any set of distinct original gaps. They use disjoint tetrahedron interiors and preserve the shared old radial rims.

## Joining two private edges

For prepared distinct gaps \(i,j\), join their \(P\)-disks along \(U_0\). The material result has four triangles and boundary \(U_i\cup U_j\). The two original disks intersect exactly in \(U_0\), since their interior guards and all four rims adjoining those guards are distinct. Interchanging \(U_i,U_j\) and \(z_i^P,z_j^P\) is a simplicial involution of this disk fixing \(u,p,U_0\). The corresponding four-face disk from \(V_i\) to \(V_j\) is disjoint from it; its endpoints are \(v,r\). All these assertions concern actual face and edge occurrences.

The first local preparations of the five-pole write at a chosen source and target use the central \(xy\) copies. The two working two-to-three moves, the lune at the station pair, and the twelve-tetrahedron parameter block do not consume any private guard triangle. In particular the two four-face disks remain available before the reflection. Their external guard vertices do not occur in that parameter block, and its \(up\) and \(vr\) edges in this preparation are the private edges, distinct from the two original master edges.

For a reflection that uses a master edge as a seam edge, preserving its endpoint names does not determine the cyclic order in its link. The four-face disks above supply specified local continuations. A repeated write requires an account of which physical master edges continue to serve all unused stations after regluing. The preparation itself proves no such persistence and gives no new family count.

## What the three-pole shortcut records

In the separate join \(C_3(u,v,p)*C\), the material \(up\) and \(vp\) edges both see the original station circle. At each of two fresh gaps \(mc,ta\), a two-to-three move through \(uxy\) puts \(p\) into the \(uv\) link and creates a private \(vp\) edge. The two remaining \(vpxy\) tetrahedra have opposite \(vp\) edges, one old and one new, and are glued along \(vxy,pxy\). Stellar subdivision of their degree-two \(xy\) edge again gives a private guard and a two-face bigon to the original \(vp\). After the lune at \(m,t\), the two \(p\) faces from the two rails share their actual \(up\). The four-face \(vp\) disk bridges their other two rims. They form a disk between the rails, and the two \(t\) faces form a second such disk. Their union is the same-pole cut sphere. Its reflection exchanges the two rails and the two guards.

At \(up\), the reflection interchanges the two distinct face occurrences with third vertex \(v\) that the gap preparations created. At \(vp\), it interchanges the two guard occurrences. In either cyclic list the marked positions separate the same interval of old stations. The regluing reverses it in both lists. Thus, in the order on real stations, \(m,t\) become neighbours on the two master edges as well as on the live rail. Also, when both live arcs have real stations outside this short seam, a connected reference subcomplex disjoint from the seam cannot join all those stations: they lie on opposite sides of an embedded sphere. This exact shortcut supplies no independent unchanged reference order for a matching.
