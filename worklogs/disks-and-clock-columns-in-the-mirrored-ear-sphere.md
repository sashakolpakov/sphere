# Disks and clock columns in the mirrored ear sphere

On each of the mirrored three-low schedules 132, 213 and 231, a 28-triangle surface gives an embedded spanning disk for the difference of the two red circuits at each low. The disks admit simultaneous disjoint interiors, and the corresponding five-edge knots can be moved off them. Leaving the rank-one clock uncut gives a short boundary graph detecting the suffix of later data rows in red homology. The same graph records a blue clock coordinate. One natural four-edge clock meridian contributes the signed correction in the final section. [Mirrored schedule and five-edge knots](mirrored-sentinel-ears-have-a-dual-unlink.md) · [Native checker](verify_mirrored_clock_disks.py)

## The outer disk

Write $z_i=Z_i^C$, $P_i$ for the paired tip at row $i$, and $h_i$ for its midpoint. At a low $j$ the outer circuit runs through $z_{j-2},z_{j-1},z_{j+2},z_{j+1}$, in that order. Take the four triangles from $m$ over its four edges. Their extra boundary is the pair of true $mz_{j-1}$ edges and the pair of true $mz_{j+1}$ edges. For each $s=j-1,j$, add the following twelve triangles.

- Take both triangles of each material type $m z_s h_s, m h_s P_s, m z_{s+1}P_s$.
- At each of the two private detours $d$ of the standard rear seam take $h_sP_sd, R_sh_sd, R_sP_sd$, where $R_s$ is the rear apex.

The two additions cancel the extra boundary. At $z_j$ replace its four incident surface triangles by the four opposite faces in the tetrahedra having $w_j$ as their fourth vertex. This moves the disk off the central red path. The resulting surface uses exactly the four boundary vertices of the red graph.

Glue its triangle sides by true ambient edge indices. The connected abstract surface is a disk with four boundary edges. Every material vertex has one preimage except $m$, which has two interior preimages with disjoint eight-edge link circles. Resolve these in a small $m$-ball by disjoint disks. Across distinct events the link circles also have disjoint directions. Consecutive events share one additional material vertex, their intervening high red centre, and their boundary germs there have disjoint directions. Thus the surfaces give proper disks after truncating a sufficiently small red neighbourhood and choosing disjoint parallel boundaries.

The original knot uses $h_j,z_j^A,P_{j-1}$. This arc and $h_j,z_j,P_{j-1}$ cobound the four-face disk $w_j*z*e$, for $z$ one of the two daughters and $e=h_j,P_{j-1}$. After the four-face replacement above, the true link at each endpoint puts $z_j$ on the side of the outgoing target arc of the knot. The ray to $z_j^A$ is on the other side. Slide across the four-face disk, then take a small parallel arc on the target side avoiding the central red edges. The test at $P_{j-1}$ takes the target numerical germ. The corresponding corner through $k$ can be displaced through the triangle over that rim edge.

These are local criteria for a disk in another schedule. They require the stated true triangles, the normalized disk and link conditions, the endpoint sectors, and the mutual disjointness of the material charts away from their stated intersections. The checker verifies them after exchanging every maximal target-bank run in all three listed orders.

## The two numerical disks

For the C circuit put $r=j$. Its three chronological edges connect $z_{r-1},z_r,z_{r+1},z_{r+2}$. Its last edge is the bypass between its first and last centres. Cone the three chronological edges to the near guard and the bypass to the far guard of row $r$'s target ear. The earlier centre sees the original guard diagonal and supplies one fan triangle. The later centre sees the two numerical edges through the paired tip and supplies two fan triangles. Fill the remaining ear triangle's boundary with its nine-face rear repair. This gives a 16-face embedded disk. The same construction on row $r=j-1$, with the near and far guards reversed, fills the D circuit. The two disks for a low share exactly their two common chronological red edges and the three vertices on that path. They supply a second way to attach disks at an auxiliary low when its own five-edge knot is expendable.

## A clock left uncut

Designate the rank-one low as the clock and annex the 28-face disks only at the two other lows. In the interface of the red and blue neighbourhoods keep all mixed steps whose blue ends are nonnumerical. Close each truncated data disk with its two separate scar disks. On the final bar include its numerical rim and its port to the final $h$. From the clock's middle add the port to the near C guard $g$, then follow the future column with constant blue end $g$ to the final bar.

Compute the image of this outside connected graph over $\mathbb F_2$. For the red projection contract the chronological tree, identify the two bypasses at each cut data row, and project away the two uncut clock handles. For each original C or D red four-cycle the blue coordinate is its linking with the blue projection of the mixed loop. The checker calculates these coordinates using cocycles on the complement of that four-vertex subcomplex. Its true edge graph is the four-cycle. Cutting the interface separates the sectors at every mixed vertex. On each copy of a scar the vector of a crossing is computed by a boundary path. The whole scar boundary has zero vector.

With this projection the outside component has one generator. Its red component is the sum of all **later data events**. Its blue component is one on the clock's own C circuit and zero on every other C and D circuit. Including the past column and the initial bar adds the red sum of **all** data events, with zero blue component. The check compares the entire binary image subspaces, allowing all routes through both copies of each data scar.

## Signed correction in the original sphere

For either clock bypass let $M$ be its four-edge numerical shortening. Its $m$ corner uses the two tetrahedra at the true $m$-face of that bypass, and its other corner runs through $v$. An endpoint at a spent high tip can have two $v$ spokes. Use the one in the $v$-triangle over the first rim segment towards the other endpoint on the target bank. Write $B$ for the two-edge loop through $t$ and the corresponding standard rear apex. Write $A$ for the original red four-cycle of that bypass.

Both $B$ and $M$ have unit signed linking with $A$. Give $M$ the orientation matching the $A$-charge of $B$. In the tested orders, $B$ links the data knots before the clock with absolute value one and has zero linking with the later knots. The numerical shortening has the complementary support. With the charge-matched orientations, subtracting its signed data linking from that of $B$ gives the same signed value on the earlier and later data. In particular the middle-clock test distinguishes the signs on the two sides at the same clock. The C and D bypasses each pass this test. The calculation uses the integer peripheral meridians and longitudes of each two-component exterior. The first-edge orientation conventions are printed by the checker as raw charges and a calibrated difference.

This certificate covers the three specified permutations with the same rank order on the two target banks. The paired signed correction gives no chronological digit in those tests. Different mixed-bank orders, joint slides of several clock disks and changes of sphere filling require their own peripheral calculations.
