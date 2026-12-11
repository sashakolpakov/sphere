# Which measuring limb carries the adjacent green gap

In the two-fold sparse lookup, moving an ordinary probe across the requested green station puts its full unit of linking on the upper measuring limb. The lower limb gets zero. The result below is an integral calculation on actual closed charts. The two disjoint circles obtained from the original private cuff give a second potential readout with independently identified red and green ends. [Sparse lookup](two-sparse-lookups-across-a-marked-rear-hub-reset.md) · [Integral checker](verify_green_gap_limb_linking.py)

Use the stage after the released-disk bypass around a single angular sector and the two rear contractions. The material probe uses the front pole \(Z\). The marked measuring path passes through a different vertex \(w\). Let \(M_U\) start at \(w\) and follow the measured path to its upper endball tip, and let \(M_L\) start at \(w\) and follow the path in the other direction to its lower tip. Each tip has a true edge to the same exterior cone vertex. Close both by the same exterior route to a fixed unused bank vertex and its rear edge to \(w\). Thus the oriented through-cycle is \(M_U-M_L\). The side at the original cap identifies the upper tip. A choice of labels from the order of the marked path would give inconsistent results across the fixtures. [Cap-side identification](the-cap-side-at-a-sparse-green-slot.md)

For two public green bank vertices \(x<y\), take the oriented cycle consisting of the front rays \(y\to Z\to x\) and the forward material bank from \(x\) to \(y\). At the active slot \(g\) there are two distinct physical rays, coming from the previous and following front rows. Each makes a true triangle with the installed green spoke. The table gives the linking numbers with \((M_U,M_L)\). Here \(u\) is a unit in \(\mathbb Z\), with sign set by the orientation of the sphere and the chosen bank direction.

| Bank interval | Ray at the active slot | Linking with the upper and lower closures |
| --- | --- | --- |
| \([g-3,g-1]\) or \([g+1,g+3]\) | No active slot | \((0,0)\) |
| \([g-1,g+1]\) | No endpoint at the active slot | \((u,0)\) |
| \([g-1,g]\) | Incoming / outgoing | \((0,0)\) / \((u,0)\) |
| \([g,g+1]\) | Incoming / outgoing | \((u,0)\) / \((0,0)\) |

The two shorter intervals sum to the long one when they use the same ray at \(g\). In particular the local jump of the through-cycle is entirely the jump of the green-registered upper limb. Passing to ranks modulo three preserves the sign information. Subtracting readings made on a common remote return leaves this contribution on the green side. A duplicated probe whose only relative change is this bank gap therefore needs a second geometric change to obtain an informative residual. [Neighboring-gap rank criterion](surface-genus-and-sparse-failures-in-green-linking-comparisons.md#testing-the-residual-rank-on-neighboring-spatial-gaps)

## Two genuine private cuff circles

Before inserting the bypass lens, each of the four original cuff edges has exactly one true occurrence class across the front, rear and mount rows. It lies on the seam between the annulus and the cap of the disk being opened. The bypass and disk crush have already separated the front cuff from the rear cuff before either rear contraction. After both contractions they are disjoint four-edge circles avoiding both \(Z\) and \(w\). The new green spoke meets the front circle \(C_G\) at its private end. The archived old red edge meets the rear circle \(C_R\) at its private end. No tetrahedron meets both circles in a vertex.

Orient both circles by increasing original private rim position. Their signed linking numbers are

\[
\begin{array}{c|cc}
 &M_U&M_L\\\hline
 C_G&-u&0\\
 C_R&0&u
\end{array}
\qquad
\operatorname{lk}(C_G,C_R)=0 .
\]

Thus the two circles both detect the complete through-cycle with the same sign. Each detects a different separately registered half. A full twist between short subarcs of the two circles changes their mutual linking by one. Performing such twists between matched private circles in mutually disjoint parameter balls would give a signed red–green matching matrix when the initial cross-linkings vanish. The relative cost of retaining the modified arcs through all contractions is part of this construction.

The short distance before the final contraction identifies a specific place to test an alteration. Count tetrahedra in a shortest face path from any front cuff-edge star to any rear cuff-edge star. Exclude the dormant front and rear row tetrahedra at every level; here those are the rows outside the old private interval and the two rows at the requested slot. The last rear contraction identifies the two old \(Zw\) edges through two triangles with the same \(Zp\) and \(pw\) sides.

| Original rim and request | Immediately after the marked disk crush | After the first rear contraction | At that stage avoiding the two merger faces | After both contractions |
| --- | ---: | ---: | ---: | ---: |
| 24, 12 | 5 | 9 | 10 | 10 |
| 64, 32 | 5 | 9 | 30 | 30 |
| 128, 64 | 5 | 9 | 62 | 62 |

The shortest distances are taken in the existing tetrahedral dictionaries. In the last two rows a short corridor to install a clasp is available before the last rear contraction. The length-nine route crosses one of the faces that identifies the live \(Zw\) edges. Preservation of both the clasp and that identification has not been established.

## Verifying the linking calculations

To evaluate linking with a fixed oriented edge cycle \(M\), choose one carrier tetrahedron for each directed edge of \(M\). At each intervening vertex join the two incident carriers through the dual of its link. The resulting oriented dual walk is a push-off of \(M\) in the complement of any vertex-disjoint edge probe. Indeed the pieces from the vertex to each incident face centre and carrier centre lie in barycentric simplices incident to that vertex. At a measuring edge, the analogous pieces run from its midpoint to its own carrier centre. The simplices used in this homotopy meet the original one-skeleton only in the measuring vertices and edges.

The signed passages of the dual walk across the true triangles give an integral two-cocycle. On a sphere it is exact. Set its one-cochain primitive to zero on a primal spanning tree and solve the triangular face equations in exact rational arithmetic. The checker verifies integrality and every triangle equation in the resulting solution. Evaluation on the probe gives its linking by the intersection of the dual walk with any integral two-chain bounding the probe. It checks actual vertex disjointness, the cycles, the two radial classes, the cap ancestry and the cuff table directly.

At rim size 24 both bypass exits, all seven choices of the access root and all five private endpoints were tested. Both exits were also tested at rim sizes 36, 40 and 64, and one at size 128. This gives 77 parameter charts. A second common return at the opposite end of the bank was checked on two of them. The calculation concerns the specified moves and closures. An asymptotic sphere count still requires a repeatable construction on the full source together with its size and marking bounds.

## A short corridor after detaching the measuring path

The four-edge turn in the link of the rear pole \(w\) gives a different result from the two-fold mesh in the last column above. Its eight-tetrahedron pillow detaches the measured strand and supplies new paths between the two cuff neighborhoods. Both true front axes \(FZ\) and \(Zw\) have been restored. In six fixtures, a seven-tetrahedron face path avoids every dormant front and rear row. A ten-tetrahedron path avoids **every tetrahedron incident to either \(F\) or \(Z\)**. The latter route passes through the rear pillow. The detached measuring path has 46 edges with total true degree 136 and maximum degree three. These four figures are the same at rim and request pairs \((24,12),(36,17),(40,27),(64,32),(128,64),(256,128)\).

The [corridor checker](verify_detached_cuff_corridor.py) returns the connected sphere, the path tetrahedra and faces in order, the two oriented cuff circles and their selected edge positions, and the original material-row registrations. It excludes either all dormant rows or the full stars of both front poles when computing the distance. This gives a bounded place for a relative clasp in each of these detached charts. Its accumulation with earlier clasps and reuse of the rear pillow require their own cost accounting.

The next sparse supply is supported in the unmodified star of \(Z\). Its initial pillow opens a face incident to \(Z\), and the seven subsequent moves each work around an edge incident to \(Z\). The checker installs its 16 tetrahedra after extracting the connected sphere and checks all six prepared front faces. A change confined to interiors of the ten corridor tetrahedra and their shared faces keeps this support.

There are two physical \(wM\) edges after the detachment. They give two directions in the link of \(w\). If \(b\) is the private centre of the eight-tetrahedron pillow, the two triangles \([w,b,M]\) each contain one of the old directions and share the same edges \(wb\) and \(bM\). Thus the two directions of \(M\) are two link edges apart through the single direction of \(b\). Any two dormant mount slots reach their respective \(M\) directions directly in their old mount rows. They are accordingly at distance at most four in the rear link through these directions. This statement covers the displayed detached state. It does not bound repeated distances after further splits of the same rear link.

## Restoring the rear axis with both clasp readings

Start with the [relative clasp](a-unit-clasp-survives-the-sparse-rear-reset.md) in the ten-chamber corridor. The corridor divides one of the two merger triangles \([w,b,M]\) through two private face ports \(a,k\). Contract \(b\) to \(M\), then \(k\) to \(w\), then \(a\) to \(M\). The opposite assignment of these last two ports also works. The [native restoration checker](verify_clasped_rear_pole_restoration.py) tests legality at every step and traces the original edges. There is exactly **one** true edge between \(w\) and \(M\) afterward, including both original occurrences. With either clasp choice the green circle now visits each of \(w,M\) once and misses the red circle. Their two signed linking values are zero and one.

There is a bounded way in the tested fixtures to leave the green circle visiting just \(w\). In the link of \(M\), join its two marked directions by a path missing the directions to \(w,Z\). The two choices of green closure have exactly the same turn there. Insert a pillow on this path and replace the two marked passages through \(M\) by the path through the new centre. This uses 12 or 16 tetrahedra according to the port assignment. Both green circles remain simple, both keep their signed readings, and the three physical support edges \(FZ,Zw,wM\) are available to all dormant rows. The green circle contains \(w\) once and avoids \(M\). Green circuits from different events could therefore share \(w\) provided their complementary paths remain separate and registered.

| Rim and request | Shortest cuff corridor after three contractions, avoiding dormant front, rear and mount rows | Also avoiding both front poles | Green turn at \(w\) avoiding \(M,Z\) | Green turn at \(M\) avoiding \(w,Z\) |
| --- | ---: | ---: | ---: | ---: |
| 24, 12 | 12 | 14 | 13 or 14 | 8 or 6 |
| 40, 27 | 22 | 23 | 28 or 29 | 8 or 6 |
| 64, 32 | 32 | 34 | 33 or 34 | 8 or 6 |
| 128, 64 | 64 | 67 | 65 or 66 | 8 or 6 |

The final detachment uses the next lower cone direction in the link of \(M\). For the six-edge choice its edge to \(M\) becomes two physical edges at the rims 24, 64 and 128. Reusing a short turn at this lower layer over an arbitrary schedule remains a separate requirement.
