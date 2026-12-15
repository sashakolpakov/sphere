# The stationary face order of a paired ribbon pivot

Let an oriented ribbon graph have two loop edges at the same vertex, with their four ends alternating. Compress the top of its surface product along the first loop, then contract the arc left by the second loop on that top surface. Compress the bottom along the second loop and contract the arc left by the first there. The two surviving vertex rotations agree. Every old oriented face walk has its old order on the surviving darts.

Write the ends of the edges \(a,\bar a\) and \(b,\bar b\). With a choice of orientation the rotation reads
\[
       a\ X\ b\ Y\ \bar a\ Z\ \bar b\ W .
\]
The letters \(X,Y,Z,W\) denote arbitrary intervening lists, including empty lists. Compression along \(a\) splits the vertex into rotations \((X,b,Y)\) and \((Z,\bar b,W)\). Contracting the edge \(b\) between them gives \((Y,X,W,Z)\). In the other order the two rotations at the split are \((Y,\bar a,Z)\) and \((W,a,X)\), so the final rotation is \((Z,Y,X,W)\). Both are the cyclic word \((X,W,Z,Y)\). If there are no surviving darts at this vertex the resulting disk has an empty marked rotation. Other vertex rotations are unchanged.

For the face assertion let \(\tau\) exchange the two darts of every edge and let \(\sigma\) be the vertex permutation. The oriented face permutation is \(\phi=\sigma\tau\). Where the next vertex dart was deleted, the face walk crosses the corresponding old edge before taking its next surviving step. For example, reaching the end of \(X\) leads to \(b\), and \(\phi(b)\) starts \(W\). The reattachments at the ends of \(Y,Z,W\) lead respectively to the starts of \(X,Y,Z\). Empty lists are skipped. This is precisely the first return of \(\phi\) on the surviving darts. A face with no remaining dart can be retained as an unmarked boundary circle.

Topologically a regular neighbourhood of the two alternating loops is a torus with one boundary circle. Its product, with the two opposite meridian attachments, becomes a ball relative to its vertical annulus. The two attaching curves form a free basis of its rank-two fundamental group and its compressed horizontal ends are disks. The resulting manifold is simply connected with sphere boundary, hence a ball. The calculation of the rotations specifies how the other bands meet it.

## Which marking suffices

Suppose the full old stationary face walks have physical records, including the locations of skipped darts. The attachment to the free vertex disk can then be reconstructed if the two sides of each original band can also be paired. Indeed the recorded face permutation and this involution recover the original vertex permutation by \(\sigma=\phi\tau\). One transverse marking across either mouth of each band identifies those two sides. It suffices to keep one such marking per band.

A longitudinal marking can be put along one stationary boundary interval. It joins the two ends of a single band side. The other side lies on its own face interval, possibly on a different face. The equality between these two occurrences still needs a record. For a permanent private ball with left and right ends at two numerical stations, the four interface sectors are the endpoints of these two longitudinal intervals. A subsequent surgery which separates its two transverse corners may therefore lose the paired-side data even though it retains both face walks. Establishing bounded cost for retaining those identifications in the [registered surface products](two-fillings-of-the-private-torus-and-their-retained-permutation.md) is the geometric part of a sphere-counting application.
