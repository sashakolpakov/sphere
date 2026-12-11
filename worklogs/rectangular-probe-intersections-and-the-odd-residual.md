# The rectangular probe intersection form has an odd residual

Let \(D\) be a rectangle with \(m\) private disks removed, and let \(H=D\times[-1,1]\) have its standard planar embedding in the three-sphere. Number donors by decreasing column, and let \(\pi(i)\) be the increasing row rank of donor \(i\). Its boundary probe \(\gamma_i\) follows its red spoke on the lower sheet, the private vertical transition, its green spoke on the upper sheet and the southeast outer return. Use the short private corner which excludes its own hole, and choose all orientations consistently. Orient the boundary intersection form \(\omega\) with the common sign in the formula below.

For different donors the source satisfies
\[
  2\omega(\gamma_i,\gamma_k)
       = \operatorname{sgn}(k-i)+\operatorname{sgn}(\pi(k)-\pi(i)).       \tag{1}
\]
This uses the paired *probes* themselves and requires no tube through-measurement.

To see it, put a positive private peripheral circle \(\alpha_s\) just inside \(H\) at the middle height. Its planar spanning disk crosses precisely the private vertical transition of \(\gamma_s\). All other private transitions are outside and the horizontal parts are at other heights. Thus \(\operatorname{lk}(\gamma_i,\alpha_s)=\epsilon[i=s]\) with one global orientation sign. The retraction of \(\gamma_k\) into the punctured rectangle is the boundary of its southeast region, representing precisely the sum of \(\alpha_s\) over \(s<k,\ \pi(s)<\pi(k)\). This homology computation can be made entirely in the interior for an inward parallel of \(\gamma_k\), disjoint from the boundary curve used to evaluate linking. Consequently
\[
 V_{ik}=\operatorname{lk}(\gamma_i,\gamma_k^{\rm in})
       =\epsilon [i<k][\pi(i)<\pi(k)] .
\]
For boundary curves, the difference between the inward and outward parallel readings is their oriented algebraic intersection up to a global sign: the annulus between the parallels meets the other boundary curve in its surface intersections, and interchanging the inside and outside parallels gives the transpose by linking symmetry. Thus \(V-V^{\mathsf T}\) gives \(\omega\) with the chosen orientation. For distinct indices the difference of the two opposite dominance indicators is half the sum of their sign comparisons. This proves (1). Shared portions of boundary returns represent integral chains; the pairing only uses their classes.

## The counting consequence

Suppose one marked reading gives independently indexed integral cycles \(R_1,\ldots,R_m\) and \(G_1,\ldots,G_m\) with a single recoverable integral alternating bilinear pairing. Their matched sums \(R_i+G_{\pi(i)}\) must obey (1) under that pairing for each input giving the reading. Define \(A_{ik}=\omega(R_i,R_k)\), \(F_{i\ell}=\omega(R_i,G_\ell)\), and \(H_{j\ell}=\omega(G_j,G_\ell)\). Let \(S_{j\ell}=\operatorname{sgn}(\ell-j)\). Expanding the sums gives, at \(j=\pi(i),\ell=\pi(k)\),
\[
 (S-2H)_{j\ell} =
     2A_{ik}-\operatorname{sgn}(k-i)+2F_{i\ell}-2F_{kj}.              \tag{2}
\]

**For any integral \(H\), the rational rank of \(S-2H\) is at least \(2\lfloor m/2\rfloor\).** Modulo two this alternating matrix has zero diagonal and all ones off the diagonal. A vector in its kernel must have every coordinate equal to the sum of all coordinates. This leaves no nonzero vector for even \(m\), and only the constant vectors for odd \(m\). A nonzero minor modulo two stays nonzero over the rationals.

Apply the [residual comparison bound](the-rank-of-the-residual-comparison-matrix-controls-permutation-ambiguity.md) to (2) **over the rationals**. The signed disjoint-minor Pfaffian identity and both profile counts in its proof use only a field in which two is invertible. Modulo two was used solely to certify rational rank. One reading therefore accounts for at most
\[
 m!\exp\bigl(-\tfrac14m\log m+O(m)\bigr)
\]
assignments. Unknown choices from a fixed number of orientation conventions per listed cycle may be guessed at \(\exp(O(m))\) cost. A factorial stock with \(N=o(m\log m)\) tetrahedra and at most \(\exp(O(N+m))\) such readings per sphere would give superexponential growth. The original rectangular surface proves (1) before compression. Recovering the indicated pairing and the two ordered lists after compression is the geometric hypothesis.

## Ribbon data and marking cost

It suffices to recover an oriented ribbon neighbourhood of the graph carrying the two lists of closed integral cycles. The two lists must specify their orientations, edge paths or coefficients, and their independent red and green indices. The true matched sums must retain the **source** intersection form (1). One need not label pairings, measuring tubes, an entire complementary handlebody, or a full ambient Heegaard surface. A ribbon-tree contraction extending over an oriented disk preserves the pairing of all carried cycles under the induced map. Arbitrary identifications of graph vertices do not have this property. In particular, simply merging many endpoints at a three-dimensional vertex supplies no cyclic order of the incident paths.

One way to bound the reading cost in a triangulated sphere is for the oriented link of each ribbon vertex to contain a registered simple closed polygon passing through its incident directions in the required order. If these polygons are oriented subgraphs of a bounded subdivision of the vertex links, marking their oriented edges uses a fixed palette on \(O(N)\) cells: the vertex links of \(N\) tetrahedra have \(4N\) triangle occurrences altogether. Independent indices and the passage rule for any shared edge must also be recoverable at this cost. Merely supplying an arbitrary rotation at a vertex of degree \(d\) can cost \(\log((d-1)!)\).

**Linear abstract ribbon size is sufficient.** Take a dipole with vertices \(u,v\), root edge \(e_0\), and \(m\) donor edges. Its red rotation is \((0,1,\ldots,m)\), and its green rotation is \((0,\pi^{-1}(1),\ldots,\pi^{-1}(m))\) in red donor labels. Contracting the root gives the usual one-vertex chord diagram. In chronological order \(i<k\) its two oriented donor chords interlace with positive sign exactly when \(\pi(i)<\pi(k)\), yielding (1). To expose two separate lists, subdivide the root at \(w\), subdivide each donor at \(a_i\), and attach an auxiliary band from each \(a_i\) to \(w\). Keep the old graph's oriented ribbon rotation on its old darts, so its old ribbon neighbourhood embeds as a subsurface. For the red half use the path \(u\to a_i\to w\to u\). For the green half use \(w\to a_i\to v\to w\) in green rotation order. The auxiliary bands cancel in the matched sums. Contracting the auxiliary star leaves a three-vertex ribbon graph with \(2m+2\) edges and two rooted lists of length-two cycles. Both lists have linear total passage count. The rotation data of this **abstract** graph carry factorial information. Realizing the necessary rotation from an economical sphere remains a separate problem.

**Typical source forms require linear genus.** In the original dipole the donor-minus-root loops form a homology basis of the oriented ribbon surface. The radical of its integral intersection pairing over the rationals is spanned by the boundary components with one relation; equivalently a genus \(g\) surface has \(g\) intersecting handle pairs and the remaining boundary classes. If the two rotations are \(R,G\), following both ends of a boundary step gives a cycle of \(RG\) on the red labels. Thus the number of boundary components is \(b=\#\operatorname{cycles}(RG)\), and Euler characteristic gives
\[
         \operatorname{rank}(\omega(\gamma_i,\gamma_k))=2g=m+1-b .
\]
The \((m+1)\)-cycle \(G\) determines \(\pi\), so \(\pi\mapsto RG\) is injective. A permutation of \(m+1\) letters with cycle deficit at most \(2s\) has at most \(2^{m+1}(m+1)^{2s}\) possibilities: insert labels in increasing order, specifying singleton insertions and the predecessor for each nonsingleton insertion. Thus at most that many assignments can have their source form carried by a surface of genus at most \(s\). In particular for each fixed \(\eta>0\) a proportion tending to one requires genus greater than \((1/2-\eta)m\). This is a restriction on any candidate ribbon witness, not on the genus of the ambient three-sphere.

The [finite checker](verify_rectangular_probe_intersection_parity.py) constructs the three-vertex rotations and the two length-two lists, computes their four bank pairings, verifies the doubled comparison and the parity rank, and checks the dipole genus formula for all permutations of sizes two through seven.
