# Preparing a batch of doubled bands on a subtree of cap tiles

The cost of exposing many sites together can be much smaller than the sum of their individual route lengths. Suppose the required sites of one cap belong to a connected subtree of \(r\) ready polygon tiles. One can put all \(k\) selected sites on a single new ready tile at net cost \(O(r+k)\). The cyclic order of the selected sites is their order on the actual cap rim. After a batch of cuts one can also replace the processed part by one ready tile again, without touring the rest of the cap.

Here a site consists of its two material band feet and their bounded intervening guard edges. The cap is a disk. Each ready tile is a triangulated fan backed by a disposable cone ball with fixed lower interface. The protected middle Heegaard surface, the windows in shared sides and the opposite orders of the two compressions are as in the [complementary band filling construction](complementary-band-fillings-with-polygon-caps.md). All costs below count tetrahedra in the resulting generalized triangulation.

## One disk through many prescribed windows

Choose a tree of actual usable interfaces connecting tiles that contain the sites. Include every intervening tile in \(r\). For each tree edge mark a common one-edge window strictly inside its interface. In each tile mark also the exterior windows containing the complete selected sites. The closed windows on a tile are disjoint, buffered from corners of other interfaces and separated by old edges. Use private buffers in the initial chart or on an interface at its birth. A window may be a path of several old edges. Let \(t\) count all the marked windows tile by tile, counting each tree window twice, and let \(L\) be the sum of their edge lengths in that convention. Thus \(t=2(r-1)+k\) and \(L=O(r+k)\) for bounded sites. Assume \(k>0\) and omit unused leaves of the tree.

Inside the characteristic disk of a tile, join the end of each marked window to the beginning of the next by an interior arc of two edges through its own new vertex. Run the arcs in cyclic order, cutting off the unmarked gaps on the old boundary. This leaves one central polygon and one polygon shielding each gap. With a single marked window the two-edge arc returns to the beginning of that same window and the central polygon still has at least three edges. Fan all these polygons from separate new hubs. Cone this entire disk subdivision from the old backing vertex \(W\). Every old lower triangle in \(W*\partial P\) and every exterior identification stays fixed. A shielding fan has a disposable ball of its own with backing \(W\).

For a tile of perimeter \(p\) with \(a\) windows of total length \(l\), the shielding polygons have total perimeter \(p-l+2a\). The central polygon has perimeter \(l+2a\). The cones on their fans have exactly \(p+4a\) tetrahedra, replacing \(p\). In particular the change is independent of the number of old edges in the gaps.

The central polygons meet along the chosen tree windows and nowhere else. Their new vertices lie in the respective tile interiors. The ends of a tree window lie in the interior of its shared side, and an exterior site has only one cap-side owner. Thus other tile contacts, including contacts outside the chosen tree, introduce no identifications in the central patches. Gluing disks successively along the windows of a tree makes an embedded disk \(K\). Its triangulation has \(L+2t\) triangles and its boundary has \(L+2t-2(r-1)\) edges. Each selected site lies on \(\partial K\) in its entirety. Disjoint arcs on the boundary of an oriented disk embedded in another disk occur in the same cyclic order on both boundaries. One can see this by following the complementary arcs of \(\partial K\) inside the ambient disk. Each cuts off the corresponding complementary boundary interval. This applies also when only one site is marked.

Attach a ball along the old triangulated \(K\). Take its boundary to be the union of that disk and \(H*\partial K\) with a private \(H\), and cone the boundary sphere from a private \(W'\). The subball \(W'*(H*\partial K)\) is precisely the new ready tile. The part \(W'*K\) receives its lower interface. The new top meets the old cap rim exactly along the chosen exterior windows. The old gaps survive within the shielding fans. Before any extra guard subdivisions the exact total increase is
\[
                      8t+2L-2(r-1).
\]
Extra windows on a new side can be reserved at birth and charged once to the history that uses them, as in the [single-route construction](complementary-band-fillings-with-polygon-caps.md#a-cut-across-a-polygon-at-constant-net-cost). For instance, each two-edge shielding arc can receive a guarded contact at constant cost. A lower-interface cone point may be shared by older ready balls. All replacements above are made separately in their characteristic balls with their lower identifications fixed. The only assembly that requires an embedded disk in the frontier is the assembly of the central patches.

## Running a batch and returning a single ready tile

Prepare the selected sites independently on the two caps. Use the fresh tile on either side as the initial disk for the doubled matching induced by the selected sites. Every complementary component outside it is attached along one boundary arc between consecutive exterior site windows. This follows by cutting the ambient cap disk along the internal boundary arcs of \(K\). Keep those attachments throughout. All band feet used by the batch are in the selected windows. A standalone band schedule can therefore run entirely in this subdisk, with the same choices of cut paths and the same complementary orders as on an isolated disk. Exterior sectors stay attached along the appropriate bank. After each completed doubled pair, the local cap and the full cap are both disks. Further subdivision of the passive stretches of the local rim is harmless because the cone replacements fix old lower interfaces. Runnable schedules here use only the specified feet and their own newly created interfaces.

In particular, if the selected matched sites are monotone in two rim intervals, the cost on both sides together is \(O(k+r_1+r_2)\), where \(r_1,r_2\) are the chosen tree sizes. After the initial preparation the seven-tile argument keeps each future tail on one endpoint daughter. Sites omitted from the batch belong to the outside pieces and can still be used later. The word *monotone* applies after all omitted sites are suppressed, so interleaving other colours between selected sites is allowed.

At the end of the batch the local cap is a triangulated disk \(K'\). In the monotone case its entire triangulation has \(O(k+r_i)\) triangles. The initial perimeter has that bound. On a cut through \(a\) polygons, the new surface fans in the old tiles change the top triangle count by \(O(a)\), the compression disks add \(O(a)\) triangles, and the merger adds a bounded tile. Summation gives the stated bound, including both flanks. Additional reserved subdivisions are charged to their uses. Attach one more cone ball with boundary \(K'\cup(H'*\partial K')\) as above. This leaves a single ready hub tile attached along the surviving shielding arcs, at the same order of cost. This optional operation removes the local cut history from subsequent route searches. **Each populated shielding sector still counts as a tile between the hub and its exterior branches.**

More generally the same preparation and return apply to any standalone batch whose routed construction and final local mesh together have size \(A\), at cost \(O(r_1+r_2+k+A)\). Here the initial local rim is counted at its actual length if a schedule depends on additional prescribed ports.

## A common plane tree for both fillings

Starting from one tile on each side, the preparation and return permit both sides to use a single combinatorial tree throughout. Keep a tree of allowed contacts between ready tiles in the disk and record the cyclic order of its contacts and unspent site windows at every tile. Compare both copies in the orientation of the same marked rim. The two fillings can have different tetrahedra.

For a batch take the same subtree in both copies and promote the same complete site windows. At a touched tile, each old contact leading out of the subtree and each unselected site lies in one of the gaps between its marked windows. All data in a given gap stay on its shielding fan in their old order. Each off-tree component attaches at a unique such contact. At the boundary of the promoted disk keep one buffered contact to every shielding sector with remaining data, including data reached through its off-tree branches. In the promoted disk their cyclic order is the contour order of the thickened subtree. Forget other adjacencies when choosing future routes.

These buffered contacts are passive boundary arcs of the local disk. For a doubled pair, write the rim as \(a,b,U,a',b',V\), where \(a,b\) and \(a',b'\) are the two packets and \(U,V\) contain all the other marked arcs. Tracing the oriented boundary across the four attachments shows that after both bands are installed, \(U,V\) are each traversed once in their original directions. The cyclic order on them is unchanged for either order of compression. In particular, all peripheral contacts retain their common cyclic order through the entire batch. The requirement that every packet include the gap between its two feet matters here. A contact placed in that gap need not keep its place relative to \(U,V\).

The single-tile return now gives an explicit update of the common tree. Remove the touched subtree and the spent sites. Replace every populated gap by one tile carrying its old outside contacts and sites in order. Connect each of these tiles to one new hub, in contour order. All off-tree components persist. Empty branches can be pruned. Each new contact has its reserved window on the shielding arc. In both fillings this update is realized by actual ready tiles. At most \(2(r-1)+k\) gap tiles are created. They are counted in any later subtree that uses them. Induction gives a common ordered tree after every batch.

There is an exact price for a minimal subtree in this description. Just before a batch of \(k\) sites, delete a tree edge \(e\) and count the selected sites \(k_e\) on either side of the cut. The minimal subtree on the tiles owning the sites has size
\[
                        r=1+\sum_e {\bf 1}_{0< k_e< k}.
\]
Indeed an edge belongs to the minimal subtree precisely when it separates two owners. Site windows attached to a tile need no separate tree edge. Each paid edge disappears during this batch. An edge that survives keeps its original window. Thus a single guarded window per new tree edge suffices for all later subtree preparations. New edges may be required to reach the resulting gap tiles. The formula reduces the cost estimate to a statistic of one evolving plane tree.

## A counting target with a price for every reset

Partition a rooted first list into \(h\) consecutive blocks of \(b\) sites. Put a balanced word on \(h\) letters on the second rooted list, with \(b\) occurrences of each letter. Within each letter match the first-list block to its second-list occurrences in reverse order. With \(n=hb\), the number of input matchings is exactly
\[
                          M_{h,b}=\frac{n!}{(b!)^h}.
\]
Reading the first-list block of the partner of each successive second-list site recovers the word. Thus this is a count of matches on the protected central surface. Equivalently, it is the index of the stabilizer of the ordered sets of positions of each letter in the symmetric group. No choices of charts or witness schedules enter it. For \(h\to\infty\), \(n(\log h-1)\le\log M_{h,b}\le n\log h\).

Process one letter at a time, in any chosen order. Let \(r_c\) be the size of the minimal subtree of the common tree reaching its \(2b\) site windows. Within the promoted disk those pairs are nested. At each step all future sites lie in one of the two intervals between the chosen endpoints, hence in one daughter of the cut tile. The merger keeps that daughter available. Thus the entire letter uses one-tile cuts on both sides. Returning the resulting disk to a single hub synchronizes the next batch. The resulting sphere has
\[
                        N\le C\left(n+\sum_c r_c\right)
\]
original tetrahedra. If \(H\) different words have \(\sum_c r_c\le B\), and \(S_j\) counts unlabelled unmarked sphere types on exactly \(j\) tetrahedra, the finite marking palette gives
\[
                   \sum_{j\le C(n+B)} S_j\;\ge\;H\exp[-O(n+B)].
\]
A marked output recovers its word, and a triangulation with \(j\) tetrahedra admits at most \(\exp(O(j))\) such markings. Selecting a word and dividing by the number of construction histories would charge multiplicity that is absent from this inverse.

For example, it suffices to find \(\exp(\Omega(n\log h))\) of these words for which the displayed sum is \(o(n\log h)\) uniformly. More generally the logarithm of the word count need only dominate its common size budget by an unbounded factor. The numerator and the single-batch cost are explicit. No subentropy estimate for the sum of connecting tree sizes over many letters has been established. In particular, assigning every later letter the one-tile cost of the first omits the surviving shielding sectors.

The [sparse-run ball splice](splicing-sparse-run-partitions-in-triangulated-balls.md) uses the disk preparation at the breaks between child runs. Its marked forest also permits all colour names to be forgotten in the count.

## Checks

The [Regina verifier](verify_cap_subtree_promotion.py) constructs the old and new triangulated balls, including a fixed lower scaffold. It checks every affine gluing incident to that scaffold, the new peripheral fan balls, the promoted fan ball and the cyclic orientations of the external windows. The four fixtures include a branching six-tile tree with five exterior windows and give net tetrahedron increases of 10, 36, 74 and 148. The tree seams have guards on both sides of their single central window.

The [passive contour verifier](verify_passive_batch_contours.py) tracks the signed edges of the local cap and of attached shielding disks through both complementary band orders. It checks 315 cases, including all perfect matchings and processing orders through six sites. The 1,862 cuts and 1,012 returns preserve the directed order of the passive windows together with the remaining twin feet. The return in this verifier is the boundary operation. The native triangulation of the promotion is checked separately above.
