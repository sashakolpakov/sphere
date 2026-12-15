# The three cycle statistics of two independent guarded lanes

The local row in the [doubled partner construction](halving-the-genus-of-every-doubled-partner-order.md) extends to two independently ordered lanes. Let \(A,B\in S_m\), let \(c=(0\,1\,\cdots\,m-1)\), and set
\[
 \pi(2i)=2A(i),\quad \pi(2i+1)=2B(i)+1,\quad T=B^{-1}A.
\]
Write \(k(\sigma)\) for a permutation's number of cycles, including fixed points. Put
\[
 t=k(T),\qquad v=k(T^{-1}c^{-1}),\qquad w=k(T A^{-1}c^{-1} A).
\]
There is a simultaneous row of \(2m\) noncrossing transpositions whose new boundary link has Euler characteristic \(2-2h\), where
\[
 h=2m+2-t-v-w.
\]
This formula is for the total link Euler characteristic and requires no connectedness assumption. At any fixed value of \(h\), the number of inputs \((A,B)\) is at most \(C^m(2h-1)!!\) for an absolute constant \(C\). Consequently these three cycle statistics, by themselves, cannot give the excess over the [handlebody inventory threshold](amplifying-handlebody-inventories-with-short-boundary-meridians.md).

## The material row and its count

In the reference chord diagram, first take the cyclic predecessor separately on each bank. The two-step face map on even numerical tokens is \(T^{-1} c^{-1}\), and its map on odd numerical tokens is \(T A^{-1} c^{-1}A\). Indeed the odd predecessor of numerical even token \(2i\) is the odd token of index \(i-1\), which leads to remote odd token of index \(B(i-1)\). Its even predecessor leads back to numerical even index \(A^{-1}B(i-1)\). Starting at odd numerical index \(i\) instead gives successive indices \(A(i)\) and \(B^{-1}(A(i)-1)\). Restoring the single bank-spliced predecessor joins two different cycles because the even numerical and even remote starts belong to opposite types of orbit. Thus the chord face count is \(v+w-1\), and the [reference boundary](a-second-cusp-and-prefix-words-in-its-chord-faces.md) has genus \(2m+2-v-w\).

For token \(k\), write \(u_k,w_k\) for its first and remote triple sites and take their left active copies in the new bank. Use the transpositions
\[
 (u_{2i,L}\;w_{2T(i)+1,L}),\qquad
 (w_{2i,L}\;u_{2i+1,L}).
\]
In the first case the portion of the \(d=f_1K^{-1}\) cycle from the first endpoint to the second contains exactly one other new site, the blue mate of \(v_{2i,R}\). In the second case the intermediate new site is the blue mate of \(u_{2i,R}\). To check the first path, the two-step return on the new bank sends \(u_{2i,L}\) to that mate; the following return lands at the left active site at the physical remote position following \(w_{2i}\). This is \(w_{2T(i)+1,L}\). For the second path the next active numerical position after the siblings of token \(2i\) begins token \(2i+1\). These are the same two-step returns as in the sixteen-site address table. All the short arcs are disjoint, even when the reference has multiple chord faces. Their union is therefore a noncrossing permutation \(s\) and gives \(k(ds^{-1})-k(d)=2m\).

The other return \(d_0=f_0K^{-1}\) visits \(u_{k,L},w_{k,L}\) in a single cycle for each token \(k\). Restricting to just the selected endpoints gives the matching \(u_k\leftrightarrow w_k\), with the other sites reinserted afterwards. The union of this matching and the new transpositions has \(t\) alternating cycles, one for each cycle of \(T\). The product of the two matchings has two cycles on every alternating component. Hence \(k(d_0s^{-1})-k(d_0)=2t-2m\). The third face count and the number of triangles stay fixed, so the Euler characteristic rises by exactly \(2t\), as asserted.

## Counting orders at fixed Euler characteristic

Define \(2g_1=m+1-t-v\) and \(2g_2=m+1-t-w\). These are twice the genera of two bipartite one-face maps with \(m\) edges. For the first map take the rotation permutations \(T, T^{-1}c^{-1}\); their product is \(c^{-1}\). For the second put \(S=ATA^{-1}\) and use \(S^{-1},S c^{-1}\). The face order and a distinguished initial dart recover the multiplicative labels. Thus the maps determine \(T\) and \(S\) in their respective rooted orders.

A rooted orientable one-face map with \(m\) edges and genus \(g\) has a spanning tree and exactly \(2g\) edges outside it. Cutting those edges in half leaves a rooted plane tree with \(4g\) half-edge stubs interleaved among its corners. It takes \(O(m)\) bits to encode this plane tree, the stub places, vertex colours, and the original root. The remaining pairing has at most \((4g-1)!!\) choices, with the empty pairing counted once. This gives an upper bound of \(C_0^m(4g-1)!!\) on the number of either type of rooted map.

To identify the \(T\)-cycles in the first map with the \(S\)-cycles in the second requires a length-preserving bijection of cycles and a rotation within each. The first choice costs at most \(t!\) and the product of the lengths costs at most \(2^m\). These data determine \(A\) and then \(B=AT^{-1}\). Finally \(h=t+2g_1+2g_2\), so
\[
 (4g_1-1)!!\,(4g_2-1)!!\,t!\ \le\ (2h-1)!!.
\]
Indeed one can pair three disjoint labelled sets of sizes \(4g_1,4g_2,2t\) internally, and \((2t-1)!!\ge t!\). Summing over the polynomially many triples at fixed \(h\) proves the bound.
