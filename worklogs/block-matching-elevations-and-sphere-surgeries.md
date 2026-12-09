# Block permutations with a shared family of meridian words

Choose an even seed size \(\ell\) and a numbered matching \(p\) of its cyclically ordered stations. Require that the rim together with \(p\) has edge expansion at least \(h_0>0\) and that a triangulated ball with suspension boundary over the rim carries its disjoint matching arcs in at most \(C_0\ell\) tetrahedra. The expanding sphere-dual construction supplies unbounded such sizes with absolute constants. Use just one seed at each chosen size, independently of all the permutations below. [Seed construction and boundary chart](expanding-matchings-and-recoverable-sphere-surgery.md#a-ball-with-the-required-boundary-order)

On \(d=3\ell\) sheets in cyclic order set
\[
 P_i=3i,\qquad A_i=3i+1,\qquad B_i=3i+2,\qquad 0\le i<\ell.
\]
For \(2\le k\le\ell\), take an independent permutation of each full consecutive block of \(k\) indices, fixing indices in the final shorter block. Write \(\pi\) for their union. The first unlink meridian \(x\) advances by one sheet modulo \(d\). The second meridian \(y\) exchanges \(P_i\) with \(P_{p(i)}\) and \(A_i\) with \(B_{\pi(i)}\). This is a fixed-point-free involution.

The rim and \(y\)-matching expand uniformly in \(\ell,k,\pi\). The three vertices at each index form a connected cluster along the rim, and after contracting clusters the graph contains the entire seed rim and matching. A cut crossing many clusters already cuts an internal edge in each of them. Otherwise round the partially occupied clusters to obtain a seed cut, losing at most a constant number of boundary edges and vertices per such cluster. Bounded cluster size and degree give a positive lower expansion constant depending only on \(h_0\).

## The elevations in the filled unlink cover

Use right actions, so a sheet traverses \(y\) first in \(w_s=yx^{-s}\). At \(A_i\) the word has a closed elevation of period one for
\[
                s=3(\pi(i)-i)+1 .
\]
Thus all \(\ell\) variable handles have representatives among the fixed-point elevations of the same at most \(2k-1\) words \(w_{3t+1}\), with \(-(k-1)\le t\le k-1\). This includes fixed indices of \(\pi\). All fixed points of these words lie in the \(A\) bank since the other two banks have \(y\)-displacements \(0\) or \(-1\) modulo three. If two exponents agree modulo \(d\), use one representative of that residue. Traversing an extra full rim is trivial in the completed cover. The fixed-point sets of the distinct residue representatives recover \(\pi\) on the numbered sheets by sending \(i\) to \(i+t\bmod\ell\).

For the \(\ell/2\) seed transpositions retain one orientation \(P_i\to P_j\) of each pair. The corresponding period-one elevation at \(P_i\) is that of \(w_{3(j-i)}\). These choices and words are fixed for the entire family at this \(\ell\); the \(2k-1\) bound applies to the variable part.

To see precisely what the elevations generate, lift the two-meridian rose and impose the meridian fillings. Each \(y^2\) return identifies the two directed \(y\)-arrows on its transposition as inverses. The single \(x\)-return fills the full rim by a disk. Its edge paths between any two rim vertices are now homotopic relative to their endpoints. Contract the filled rim. The resulting graph has one vertex and one loop per unordered transposition of \(y\). In particular, before surgery the manifold is \(\#^{d/2}(S^1\times S^2)\). [Filled rose calculation and manifold identification](../cover-enumeration.md#topology-from-the-meridians)

Base each selected elevation by travelling from sheet zero along the rim to its chosen starting point, and return by the inverse basing path. After contracting the rim, the based elevation is exactly the positive loop of its oriented \(y\)-edge. The variable \(\ell\) elevations and fixed \(\ell/2\) seed elevations therefore form a free basis of rank \(3\ell/2=d/2\). This is a basis in the filled unlink cover. In the stabilizer for the unfilled rim in \(\mathbb Z*C_2\) there is also the full rim generator. The short common words describe many elevations; their separate geometric representatives still require a disjoint tangle.

## Relative cost and unmarked count

For each full block make a disk port joining the \(k\) ordered \(A\) slots to the \(k\) ordered \(B\) slots by \(\pi\). Stable binary partition by destination digits realizes this in at most \(\lceil\log_2 k\rceil\) linear-size slabs. End diameters have prescribed orders; a reversal of the second interval, if needed for the oriented boundary circle, costs one linear collar. Join the two end diameters along the lateral annulus to place all \(2k\) ends on a single rim. One inverse stable partition puts them in the consecutive order \(A_i,B_i\) within that block. The residual identity block uses only linear size. These are fully triangulated balls with disjoint proper arcs. [Stable partition and relative disk conversion](expanding-theta-port-reduction.md#providing-an-expanding-matching-at-the-same-scale)

Concatenate the block balls and the seed ball along unused boundary disks at rim gaps. Gluing along these disks gives a ball with the two ordered lists \(P_0,\ldots,P_{\ell-1}\) and \(A_0,B_0,\ldots,A_{\ell-1},B_{\ell-1}\). Attach one inverse stable binary partition along an opened rim disk to interleave these lists into the specified triples. A linear collar restores the exact suspension boundary. The seed arcs and the variable arcs are disjoint throughout. The number of tetrahedra in the resulting return tangle is
\[
 O\!\left(\ell+\lfloor\ell/k\rfloor k(1+\log k)\right)
       =O\!\left(d(1+\log k)\right).
\]

In the punctured-sphere model, close each return arc by the strand in the tube at its own matched pair. The central punctured sphere is simply connected, so its chosen return arc represents the same class as the rim return in the elevation above. The tube belt meets this link component once and misses every other component. The simultaneous surgery and its protected rim and matching record give an ordinary uncoloured simplicial sphere within the same size bound. Its dihedral matching is recoverable. [Simultaneous surgery and uncoloured inverse](expanding-matchings-and-recoverable-sphere-surgery.md#recovering-the-action-after-surgery)

There are exactly \(M=(k!)^{\lfloor\ell/k\rfloor}\) numbered rows; the \(A\) partners recover every permutation. A cyclic origin and orientation of the rim account for at most \(2d\) rows per unmarked matching. Consequently
\[
  S_{\le C d(1+\log k)}\ \ge\ \frac{(k!)^{\lfloor\ell/k\rfloor}}{2d}
\]
with an absolute \(C\) for these seeds. For fixed \(k\) the logarithmic lower bound per sheet tends to \(\log(k!)/(3k)\). Uniformly for \(2\le k\le\ell\) its numerator has logarithm \(\Theta(d\log k)\). For \(k\) growing, the proved geometric cost has the same order as this logarithmic multiplicity. The estimate counts spheres up to the displayed size and makes no claim that their post-surgery duals expand.
