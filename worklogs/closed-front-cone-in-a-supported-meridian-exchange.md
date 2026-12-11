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
