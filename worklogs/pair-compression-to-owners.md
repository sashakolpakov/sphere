# Compressing a written seed pair to a single owner edge

Take two distinct six-tetrahedron seeds on the shared working edge in the [indexed closed-seed bank](indexed-closed-seed-bank.md#a-direct-pair-with-both-used-tips-removed-from-the-working-pole). Write \(g,h\) for their permanently indexed owners, \(X,Y\) for their private tips, and \(p,q\) for their distinct target stations. Perform the direct pair write and its two target-spoke cancellations. Stop before the optional move on the face \(bE\). Here \(E\) is the resulting true loop at \(V\), with parameter endpoints \(V_1,V_2\).

The three surviving tetrahedra \(gXE,XYE,YhE\) form exactly the join of the path \([g,X,Y,h]\) with the one-edge circle \(E/(V_1\sim V_2)\). Indeed, consecutive tetrahedra share the full faces \(XE,YE\). For each path edge \(ij\), the faces \(ijV_1,ijV_2\) are glued fixing \(i,j\). The two original owner folds supply this pairing on the first and last edges, and the new pair fold supplies it on the middle edge. The only attaching faces to the complement are \(gE\) and \(hE\); each has its two radial edges identified and has boundary \(E\). The seed tips are interior vertices of this join. The boundary is the suspension of the circle from \(g,h\), with its given two triangular disks.

Suppress both interior subdivisions of the path factor. The affine homeomorphism of intervals fixing their endpoints, joined with the identity on the circle, fixes the entire marked boundary. The replacement is one tetrahedron \(ghE\) with its \(ghV_1,ghV_2\) faces glued fixing \(g,h\). It creates a physical degree-one edge directly between the two indexed owners. The two private tips disappear. Every boundary attachment, including the directions of the equatorial loop, is preserved. The whole write and compression use five fewer tetrahedra than the initialized sphere, independently of the distance between the selected pages.

The full circular link of \(E\) now has seven sectors. In order, their other edges are the edges of

\[
(b,p,a_p,g,h,a_q,q,b).
\]

The subscripts distinguish two directions with true vertex \(a\). Outside the three replaced cells this is the old nine-sector link. The two actual \(bV\) rails still carry the two unselected runs cut out by the chosen pages.

The [whole-sphere replay](verify_owner_pair_compression.py) uses the directed ends of the physical loop to attach both faces of the replacement. It finds the chosen pair by scanning all degree-one edges whose endpoints both belong to the indexed reference path. For consecutive owners it separately identifies the pre-existing path edge, which remains distinct from the new rank edge. The replay passed all 119 pairs on the banks of sizes three through nine, including each seven-sector link and the recognition of every output sphere.

There is also an exact connection to the [five-tetrahedron selected block](selected-seed-rank-block.md). At the \(a_q\) direction the tetrahedra \(ahE,aqE\) meet on \(aE\). Replace their parameter bipyramid by the three cells \(hqE,aV_1hq,aV_2hq\). Together with \(ghE,bqE\), these are the five selected-block tetrahedra with the pole names exchanged, source \(g\), tag \(h\), and target \(q\). The two \(aV_i hq\) cells share \(ahq\); their \(aV_i h\) faces retain the outside attachments. The fold in \(ghE\) is unchanged. The analogous choice at \(a_p\) gives the reversed description. The terminal-transfer theorem also requires specific paired caps and fan intervals at the relevant passages. The seven-sector configuration alone does not supply those attachments for every later pair, and arbitrary repeated writes remain open.
