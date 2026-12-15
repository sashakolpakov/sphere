# A permutation on the rim of an embedded disk in a sphere

Let the temporal polygon have vertices \(P_0,\ldots,P_{m-1}\) and the spatial polygon have \(s\) vertices, including a distinguished dummy \(D\) and a path of numbered sites \(A_1,\ldots,A_k\). Assume \(3\le m\le k<s\), with indices on the first polygon taken modulo \(m\). For every injection \(f:[m]\to[k]\) there is a triangulated sphere with exactly \(m(s+4)\) tetrahedra containing both the numbered path and an embedded disk with rim
\[
P_0,A_{f(0)},P_1,A_{f(1)},\ldots,P_{m-1},A_{f(m-1)},P_0.
\]
A single root and direction on each marked order read the injection.

Start with the polygon join, a triangulation of \(S^3\) with \(ms\) tetrahedra. Slit along the embedded disk \(D*C_m\), then fill with the cone from a fresh \(W\) on the doubled disk. This inserts a ball with \(2m\) tetrahedra. The rim stays in place, and there is exactly one true \(WP_i\) and a face \(WP_iP_{i+1}\) on every temporal edge. The original numerical path survives.

Each true \(E_i=P_iP_{i+1}\) has both \(W\) and the selected \(A_{f(i)}\) in its edge link. Perform a native \(0\to2\) between those two faces. It creates two tetrahedra sharing the two triangles \(WP_iA_{f(i)}\) and \(WA_{f(i)}P_{i+1}\). Their common diagonal is the new true \(WA_{f(i)}\). A move on another temporal edge leaves these triangles and the relevant \(WP_i\) untouched. Thus the \(2m\) triangles form the cone from \(W\) on the displayed rim: consecutive rows use the same genuine \(WP_i\). Distinctness of the scheduled sites makes all rim vertices distinct, so this is an embedded disk. Both types of move preserve the sphere.

The numerical path and the disk, each with one directed origin, use a fixed palette on actual faces, edges and flags. There are therefore at most \(\exp(O(N))\) such decorations on any \(N\)-tetrahedron sphere. In particular, for \(m=k\), a family of \(k!\) permutations with these same two marked orders in spheres of at most \(T(k)=o(k\log k)\) tetrahedra would give \(\log S_N/N\to\infty\) along a subsequence after removing the markings and pigeonholing the size. It even suffices to retain just the two ordered paths or cycles on the shared sites, without the disk interior. The single-sweep volume above is quadratic for \(m=k\).

The [face-table verifier](verify_synchronized_temporal_writes.py) traces both sides of the disk, counts the true edges along its spokes and boundary, and recognizes the completed spheres. The [open-book construction](two-hamilton-orders-one-sphere-page.md) realizes pairs of Hamiltonian orders with other geometric markings.
