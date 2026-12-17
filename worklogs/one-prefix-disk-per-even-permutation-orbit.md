# One prefix disk per even permutation cycle

Let \(p\) be a permutation of \(h\) indices with \(k\) cycles, all of even length. Enter it into the [first paired matching batch](two-matching-batches-on-the-paired-prism.md) by \(\mu(2i)=2p(i)+1\) and \(\mu(2i+1)=2p^{-1}(i)\). The group after that batch is free on the \(x_i\) and three root symbols. In \(O(h)\) additional tetrahedra one can obtain the following actual boundary data.

* There is one polygonal disk for each cycle of \(p\).
* For every \(0\le i<h-1\) a surviving two-band path runs from the disk of \(i+1\) to that of \(i\). Its word is \(T_{i+1}T_i^{-1}\).
* Choosing one base index in each cycle, its \(T\) is one. The remaining \(h-k\) prefixes \(T_i\) freely generate, in addition to the three original root letters.

In particular the subgroup measured on these paths is exactly the fundamental group of the multigraph formed by identifying indices in the same \(p\)-cycle on the numerical path \(0,1,\ldots,h-1\). Its rank is \(h-k\).

## One polygonal return

For each cycle choose a base index \(v\). Start at \(U_v\) in the upper gap system. At an upper gap \(U_i\) follow the two-band \(B_{2i}\) path to \(L_{pi}\); at a lower gap \(L_i\) follow the reverse of the surviving side of \(A_{2i}\) going to \(U_{pi}\). Both moves have word \(x_i^{-1}\). These endpoints follow directly from the two-disk port orders after cutting the first matching. As the cycle has even length, the traversal closes after one pass. It visits precisely one of \(U_i,L_i\) at each of its indices. No disk is visited twice, including the private intermediate disks, and the traversals for distinct cycles are disjoint. Their total length is \(2h\) actual band visits.

Attach a cap on each side of these chosen curves. Each word is the ordered product of the \(x_i^{-1}\) around its cycle. The disjoint products each eliminate one generator. Define \(T_v=1\) and \(T_{pi}=T_i x_i^{-1}\). Each remaining increment is a product of two successive prefixes, and each prefix is an ordered product of increments. These inverse changes of basis give the asserted free prefix group. The polygon on the other parity of each cycle would give a cyclic conjugate of the same relation. Leave those gaps unsplit.

## Merging the two sides with the unsplit gaps

Consider the turn at the visited gap for \(i\). Its two new sectors attach to the front and back cap disks by actual spokes. Going from the cap into either sector reads the prefix \(T_i\). The other gap at the same index is unsplit. The direct \(O\) path from \(U_i\) to \(L_i\) joins the unsplit gap to one of the two sectors. The direct \(c\) path with those same endpoints joins it to the other. The cyclic-order check uses \(B\) as the outgoing upper path and reverse \(A\) as the outgoing lower path. In the upper order the direct \(O\) falls on the front side of this corner and \(c\) on the back; in the lower order their sides are reversed. Both direct paths have empty word. The intermediate disk on each is private.

Include both spokes at every visited gap and the direct \(O\) path at every index. At the chosen base index also include the direct \(c\) path. At each nonbase index the mate gap is thus a separate leaf attached to a sector, with degree-two subdivisions on its path. At the base the two direct paths connect the two sectors through the same unsplit disk. This gives exactly one tree of disks and strips per cycle. Its regular neighbourhood is a disk, and all trees may be merged once at linear total cost. Gauging from the front cap gives prefix \(T_i\) at every gap sector and its mate, since the bridge between the two cap disks is at \(T_v=1\).

The unused shift path \(O_{2i+1}\) ran from \(U_{i+1}\) to \(L_i\) with empty word before these merges. Both physical bands survive. Conjugating by its endpoint gauges proves the stated word. The [checker](verify_even_orbit_prefix_disks.py) constructs the full signed return table, sews all selected cycles, checks the forest on the actual disks and evaluates every shifted path in the quotient.

## The numerical path graph

Let \(G\) be the oriented multigraph on the \(k\) cycles, with its edges those \(h-1\) shifted paths. Start at the cycle containing zero and use zero as its chosen base. Along any segment of the numerical path the consecutive prefix differences telescope. A path to the base index of any other cycle therefore has word one. From that base to another index \(i\) of its cycle the numerical segment projects to a based graph loop with word \(T_i^{\pm1}\). Transporting this loop to the global base leaves its word unchanged. These generate the full prefix group. The graph is connected of rank \(h-k\), so this surjection between equal-rank free groups is an isomorphism.

Consequently, if the actual rotation of these disk sectors has planar regular neighbourhood, its boundary contours normally generate all prefixes at total linear length. The three root letters then remain. Planarity depends on the inherited rotation and the disk trees used. The abstract graph and the group calculation alone do not guarantee it for arbitrary cycle partitions.
