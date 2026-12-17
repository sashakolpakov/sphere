# Counting registrations after cancellation in the quotient graph

Take the [paired-edge quotient](four-positive-comparisons-on-paired-doublets.md) of a successful mixed comparison. The plane map \(H=(R,a)\) is known once the original noncrossing page and the visible matching are given. The remaining matching determines a plane map \(M=(R,u_s)\) and an edge map \(H\to Q\) with exactly two preimages for each \(Q\)-edge. Work independently on each connected component of \(H\), as a successful matching respects components. The following condition on the physical facial words of \(H\) bounds the number of possible registrations.

Choose some faces of \(H\). Read their words as oriented \(Q\)-edges, and make any number of cyclic free cancellations within each face. Suppose each unoriented \(Q\)-edge occurs at most twice in total in the remaining words. Let \(k\) be the codimension of their binary parity vectors in the cycle space of \(Q\), summed over components. The inventory admitting such a choice is at most \(C^h(h+1)^{O(k)}\), where \(h\) counts matched doublet pairs in the input. One may minimize \(k\) over all choices separately for every input. Thus a rank loss of \(O(h/\log(h+1))\) in these selections still gives an exponential bound on their sphere inventories.

## Encoding the turns after cancellation

Attach polygons with the remaining nonempty words to \(Q\). The first binary Betti number of the resulting complex is exactly \(k\), by construction. To use the [split-vertex encoder](an-exponential-bound-for-all-straight-doublet-transports.md) we need the physical link components on identifiable halfedges of \(Q\) *before* knowing how those halfedges pair to form \(Q\)-edges.

At a \(Q\)-vertex \(v\) its halfedges are the particular track edges of the plane map \(M_v\). The turns of the selected original faces of \(H\) use corners in the known local rotation at a vertex of \(M_v\), since \(H\) and \(M\) share rotation \(R\). Mark their corner occurrences. A track edge has at most four incident side germs from these marks, two at each end, counting a loop by its two ends. For two cancelled, oppositely directed occurrences of one \(Q\)-edge, mark a pair of germs at its departure track and a pair at its arrival track. At each track these little matchings cost only a constant number of bits. The two ends of a loop in \(Q\) correspond to distinct tracks even in the same \(M_v\).

Follow corner arcs and the marked bypasses at a fixed \(v\) until reaching unmatched germs. Each resulting path gives one reduced turn, with the unmatched endpoints on the indicated track edges. Discard closed paths. For a single cancellation the bypass at the departure track joins the preceding corner to the following one. At the arrival track the intervening corner closes up. Iteration proves this description also for nested cancellations. It produces the exact link of the reduced polygons, independently at each \(v\). Empty polygons contribute no turn and no first homology.

Each link now has maximum degree two. Split \(v\) at its link components. The pieces are compact surfaces and isolated intervals, with total capped Euler genus plus incidence graph cycle rank at most \(k\), by the point-identification argument in the [binary-defect count](binary-corank-and-sparse-orientations-in-doubled-comparisons.md). Encode their rooted maps, the plane maps \(M_v\) with their corner and bypass flags, and the incidence forest with at most \(k\) further links. The linear total number of corners and the tree and cotree encoding give \(O(h+k\log(h+1))\) bits. The endpoint alignment bit for each quotient edge restores \(R,a,u_s\). To match the reconstructed \(H\) to the given one, record a root dart per component and process the components in their given order. A connected rotation map is determined from a root by walking its permutations. The product of possible root locations costs \(O(h)\) bits. Finally the locations and noncrossing matching of the visible doublets and the original noncrossing page also cost \(O(h)\) bits.

## A sphere that needs a cancellation for this test

On six doublets take the pairs \((0,5),(1,3),(2,4)\). The middle pair is visible. In numerical slot order take
\[
 B=(1\,2\,3\,4\,11)(5\,6\,7\,8)(9\,10).
\]
The numerical comparison kills the visible height. Of the other heights, one then has a unit row and the other is equated to the visible height. This is a sphere by the positive comparison transfer.

Here \(Q\) is a bouquet of two loops, named \(x,y\). The signed words of **all three** faces of \(H\) are
\[
 xyxx^{-1},\qquad y,\qquad y^{-1}x^{-1}y^{-1}.
\]
Every rank-two selection of the raw faces uses some edge at least three times. The first face alone uses \(x\) three times. The last two together use \(y\) three times. Taking the first two faces and cancelling \(xx^{-1}\) gives \(xy,y\), full rank with each edge used at most twice. The [permutation verifier](verify_doublet_binary_defect.py) checks both the native group eliminations and these literal words.

If \(Q\) is nonplanar there is no certificate with \(k=0\): splitting would give planar pieces joined along a forest of points, whose one-skeleton is planar on reversing the splittings. The rank allowance matters even for genuine spheres with nonplanar quotients.
