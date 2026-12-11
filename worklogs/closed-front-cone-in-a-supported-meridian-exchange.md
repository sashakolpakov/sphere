# Maintaining a coned exterior across a closed meridian exchange

A marked end surface inside a closed three-manifold can perform the [supported slit and retained-middle erasure](archiving-the-middle-of-an-old-meridian-seam.md) while keeping the cone on its exterior side. Let \(F\) be the front fan apex, \(p_1,\ldots,p_h\) its interior support path, and \(X\) the distinct exterior cone vertex. Require the true \(FXuv\) tetrahedron on each affected material sector, with a single \(FX\) direction there. The inner support, distinct-rung and parameter-shell hypotheses are those of the open slit and erasure. On the exterior side the two tetrahedra of the erased material bank must have precisely the common \(Xcd\) face. Any additional collars must preserve the incidences used at that step.

For slit tips \(a,b\), split on the actual cycle \(a,p_1,b,X,a\) in the spherical link of \(F\); split the interior poles by the usual cycles. Equivalently use the supported slit on the inner end and the height-one opposite slit from \(F\) through \(X\) on the outer end. Their replacements agree on the two new surface fans. The filling at the new edge is the join of \(ab\) with the closed pole cycle
\[
     L_0,L_1,\ldots,L_{h-1},p_h,R_{h-1},\ldots,R_1,R_0,X,L_0 .
\]
It has \(2h+2\) tetrahedra. The inner \(2h\) give the ordinary direct split; the two outer tetrahedra are exactly the cones on the new material triangles. All untouched boundary sectors retain their old tetrahedra on the respective sides. This is also the gluing of the two parameter-ball proofs, so it preserves the ambient manifold and the indicated interface.

Apply the four-cell pillow in the inner angular interval at the old bank \(cd\), leaving the three inner middle occurrences \(t_{\rm L},s,t_{\rm R}\). The full *interior* edge link now has length \(2h+4\). Its last vertex, between the two front apices, is the exterior \(X\). Refill its parameter star with the cones from \(c,d\) on the usual ladder polygon augmented by the triangle \(R_0 X L_0\). The interface between the two cone regions is a disk. The unchanged shell is a suspension of the full original link cycle. Copy all original shell face pairings. Fold the rungs starting at the deepest. The final rung \(L_0R_0\) now has degree four as well: in addition to the two interior cells, its two exterior cells are the cones on \(R_0 X L_0\). Its collapse identifies the two physical edges from the front apices to \(X\). The external coning over every remaining front triangle is therefore available again.

For an \(m\)-slot edge link the two cones have \(2m-4\) tetrahedra; here \(m=2h+4\), so the refill adds \(2h\). The \(h\) true degree-four collapses remove \(4h\). Together the slit, four-cell pillow, refill and folds have net change \((2h+2)+4+2h-4h=6\).

The [native checker](verify_closed_double_sided_meridian_exchange.py) fills the actual solid-torus fixture by a bare coned complementary torus, obtained by cutting its boundary on the private cuff, capping both ends, coning and identifying those caps. It refills the entire cyclic edge link with its exterior identifications, collapses every native rung, verifies the resulting closed three-sphere and checks that all ten previously distinct outer-sector incidences carry the same physical front-to-cone edge.

| Height | Unsplit sphere | After slit and rear pillow | After both sides of the fold |
| ---: | ---: | ---: | ---: |
| 1 | 64 | 72 | 70 |
| 2 | 124 | 134 | 130 |
| 3 | 284 | 296 | 290 |
| 5 | 604 | 620 | 610 |

This statement applies when the front-facing exterior sectors actually form the indicated cone. Extra strand collars on spent private caps need an independent incidence check. A global sphere count additionally needs the persistent marked data and a sufficiently small inverse ambiguity.

## Two nested cuts on a trunk and branch

A planar piece has two holes \(A,B\). The old red cuts are a trunk \(P\) from the external boundary to \(A\), and a branch \(J\) from \(A\) to \(B\). In the disk cut along this tree, take a green tip on each private boundary interval and two consecutive public green ports. Suppose their two chords are nested with \(P\) joining the two outer disk regions and \(J\) joining the middle disk region to an outer one. Require the inner shelf on both old banks, the four rear-pillow cells at each, the two nested supported slits and the distinct-rung conditions of the preceding construction. The two old exterior banks have the coned faces described above.

The two closed exchanges can **merge all three front apices while retaining precisely two exterior directions**. All surviving outer rows carry the same true \(FX\) edge. All surviving middle rows carry a second true \(FX\) edge.

First perform the two supported slits. Denote the exterior directions of their three disk regions by \(F_LX,F_MX,F_RX\). The ordinary closed ladder on \(P\) joins \(F_LX\) and \(F_RX\). The middle region has no bank on \(P\). Its exterior coning persists through this fold.

For \(J=cd\), write \(O\) and \(M\) for its outer and middle front apices. Subdivide the old exterior tetrahedron \([c,d,M,X]\) at an interior vertex \(b\) by the \(1\)-\(4\) move. In the cyclic link of \(cd\), this replaces the edge \(MX\) by \(MbX\). The old physical \(MX\) still has its two witnesses \([c,M,X,b]\) and \([d,M,X,b]\) attached across \([M,X,b]\), both outside the old \(cd\)-star. For the exterior end of the link polygon take the triangles \(OMX\) and \(MbX\), sharing their **new diagonal** \(MX\). Refill by the two endpoint cones as above. Upon folding \(OM\), the old \(OX\) becomes this new diagonal. Its two cones connect to the two ends of the old \(OX\) link obtained by removing its bank-sector tetrahedron. The old \(MX\) remains in the two exterior witness tetrahedra and the middle-sector fan. Its link is closed there by their common \([M,X,b]\) face. These are distinct link circles after folding. The old exterior direction from every unchanged row therefore belongs to precisely the indicated region. At the same time the two old front vertices become one. The edges \(cb,bd\) survive as distinct degree-two edges. The latter edges require additional incidence information to carry a chronological label.

The two ordinary exchanges cost twelve tetrahedra in total. The subdivision adds three. The tagged link is one corner longer. Its suspended polygon has two more tetrahedra, and the old edge star being replaced already has one more, for an additional net one. The paired exchange costs sixteen tetrahedra at any provisioned height.

The [two-hole checker](verify_paired_hole_closed_meridian_exchange.py) uses a real genus-two handlebody obtained from a 32-edge cut rim. Positive and negative trunk banks are rows 1 and 20. Branch banks are 8 and 14. Private tips 5 and 11 join public tips 26 and 23. Capping the two private rims in the complementary handlebody gives a closed three-sphere. On this same sphere the checker folds \(P\), subdivides the middle-side \(J\) tetrahedron, folds \(J\), recognizes the final sphere, and verifies the actual exterior direction on all 28 original rows outside the four bank sectors.

| Shelf height | Initial sphere | Both slits and rear pillows | Final sphere | Live and middle exterior edge degrees |
| ---: | ---: | ---: | ---: | ---: |
| 1 | 204 | 220 | 220 | 24, 12 |
| 2 | 236 | 256 | 252 | 24, 12 |
| 3 | 268 | 292 | 284 | 24, 12 |
| 5 | 332 | 364 | 348 | 24, 12 |

This calculation supplies the exterior two-region incidence for one block. The general counting application still needs a chronological station on its middle direction and repeatable interior support across many blocks.
