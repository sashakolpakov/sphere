# Directional linking of the shaved ear receipts

In the sphere with both tip slots shaved, alternating spatial chords can be put in their original time order by a mod-two linking number. Let $P_i^s,P_i^t$ be the two physical tip daughters at write $i$, and $W_i^s,W_i^t$ their respective receipt cone points. The common endpoint is the archived pole $T_i$. For $a=v$ or $k$, let $L_i^a$ be the closed edge path

$$a,\ P_i^s,\ W_i^s,\ T_i,\ W_i^t,\ P_i^t,\ a.$$

Write $\epsilon_{ij}=1$ if exactly one tip position of $j$ lies in either open interval cut out by the two tip positions of $i$ on the original numerical circle. Use $\epsilon_{ij}=0$ otherwise. The four positions are distinct. With row $i$ closed at $v$ and column $j$ closed at $k$, the off-diagonal entries are

$$\operatorname{lk}_2(L_i^v,L_j^k)={\bf1}_{i>j}\,\epsilon_{ij}.$$

The two curves at distinct indices have no common vertex. Same-index curves share a five-vertex path, so the formula assigns no diagonal value. The chart assumptions are the short front seam, the four-letter rear cap, the four normalizing folds, the two tip shaves and the off-belt printed-guard shave, with the reset taking the $k$-star and the remaining virgin flaps. [Four-letter normalization](restoring-the-guard-polygon-after-every-four-letter-cap.md) and [two archived tip slots](shaving-both-tip-slots-and-cutting-the-alternating-pole-exterior.md).

## The zero before the later write

Immediately after normalizing write $j$, before shaving, the two true $tkP_j^s,tkP_j^t$ faces share the single $tk$ edge. The first fold has coned the two sides of the old $tP$ edge of its ten-face disk. It supplies the actual $tP_j^sW_j^s$ and $tP_j^tW_j^t$ faces on the corresponding daughters. The other three folds avoid both tip daughters and both receipt cone points. Together the four triangles form an embedded disk whose boundary is the $k$-based receipt, with the current $t$ in the role of $T_j$. Its interior shared edges are $tk,tP_j^s,tP_j^t$. Its six vertices are distinct, and it misses the entire older $L_i^v$ for $i<j$.

The three shaves are Pachner moves in balls at the new sites. Carry the disk through those balls as a PL surface. The reset is a vertex split in a ball at the current $t$. Both receipt edges at $t$ lie on its archived side, so the resulting boundary is isotopic there to the actual $L_j^k$ through $T_j$. No older receipt uses the active $t$, and its private materials are absent from these local balls. The resulting two curves have linking zero.

Persistence through a later switch merits a relative argument. Before that switch take a small regular neighbourhood of the new two-strand core, including the thin ear slits and endpoint balls. Its exterior $V$ is a solid torus since the two fresh tips and the numerical axial strip exhibit an unknot. Both older curves avoid the new core, current working poles, slits and fresh tips. They lie in the interior of $V$. On the front endpoint annulus of $\partial V$, take a core circle $x$. It is a meridian of the solid torus removed from the old sphere.

After the tube-side identification, inset $V$ a little so its original boundary stays embedded. The same $x$ on the front annulus is parallel on the new front torus to the seam slope. This is the longitudinal direction of the two tube-side annuli in the product description of the switch. The front seam filling therefore gives a disk outside the inset $V$ bounded by the original $x$. Both fillings together give $S^3$. The complementary side of the inset torus has a compressing disk there and is a solid torus: compress its boundary and use PL Schoenflies on the resulting sphere. Its meridian is $x$, just as before the switch. The identity on $V$ extends over the two complementary solid tori because it matches the meridian slopes. In particular these two older curves have the same linking before and after every later switch and filling. The bounded print moves can be made in the respective new-site or pole charts. In the one subsequent hub fold which touches an older $T_i$, that vertex is a boundary tip. The interior of the fold disk misses the two receipt edges there. Isotoping their turn in a sufficiently small tip ball preserves the old curve. All other normalizations and shaves miss the old receipt paths or take place in disjoint pole balls. This proves the zero in the final sphere. [Marked annuli and the seam slope](crossing-ear-matchings-with-a-geometric-cost.md#the-compact-exterior-and-the-two-slopes).

## Exchanging the two closure poles

For any two distinct writes the numerical $vuP$ and $ukP$ faces at all four tip positions survive the shaves and resets. They supply two radial edges from each tip, and the triangle between them, at each axial segment. First move the $k$ closure point towards $u$ through its two $ukP$ triangles. This misses the other curve closed at $v$. Move the two closure points onto the interior of $vu$, and interchange their order there before retracting to the exchanged poles. Distinct radial sheets only meet at the common axis. All private rear paths stay out of this small motion, except for their own fixed endpoints.

At the interchange, a transverse disk to $vu$ has four distinct marked directions in the actual cyclic numerical order. Resolve the turns of the two curves by arcs joining their two marked directions on nearby transverse disks. Passing the disks through one another changes mod-two linking by the intersection parity of these arcs. That parity is $\epsilon_{ij}$, by separation of a disk by a proper arc. Thus the two ordered linking entries sum to $\epsilon_{ij}$. Combining this with the zero above gives the claimed directional value. This calculation uses only disjoint mixed-pole representatives. Merely drawing a crossing at a common vertex would require an angular push-off convention.

## What a reconstructed handlebody can measure

In the alternating-pole colouring, the blue epochs give closed curves in the reconstructed blue handlebody $E$. The two closures of the same receipt represent the same class in $H_1(E)$. Their difference bounds its two numerical strips along $vu$ and $uk$, all in the blue complex. The alternating-slot difference above is therefore accessible by a local choice of angular push-off. For example, moving one return through a fixed small $v$-ball adds the intersection of its angular correction with the two other $v$ rays. This correction is determined by the numerical positions and by the chosen arc in that ball.

The one-sided formula uses the particular ambient sphere. In a different sphere embedding of the same oriented handlebody, the change in mod-two linking of two disjoint curves factors through a symmetric bilinear form on $H_1(E)$. Indeed, changing a representative by the boundary of a chain in $E$ changes both ambient linking calculations by its same intrinsic intersection number. Symmetry then follows from symmetry of linking. Consequently a calculation using only the exchanged closures determines their difference without generally determining either entry. The present construction gives no calibration of that symmetric contribution after the blue ball is cut and its scars are reglued.

The native checker verifies the actual four birth triangles and their six-edge boundary before every shave. It then transports all receipts, pushes the $k$-based curves into the dual graph of the final triangulation, and evaluates their intersections with spanning triangle chains for the $v$-based curves. The six-write input checks 30 ordered pairs. A second four-write input checks 12, with native sphere recognition. [Regina verifier](verify_directional_linking_of_shaved_ear_receipts.py).

~~~sh
python worklogs/verify_directional_linking_of_shaved_ear_receipts.py --width 3 --seed 0
python worklogs/verify_directional_linking_of_shaved_ear_receipts.py --width 2 --seed 1 --recognise
~~~
