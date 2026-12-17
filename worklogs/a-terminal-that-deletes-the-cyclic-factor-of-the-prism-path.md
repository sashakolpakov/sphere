# A constant-size terminal removes the entire cyclic factor of the prism path

For every even \(h\ge2\), the mixed prism path admits a terminal with full residual group \(F_{h/2}\). There are \((h-1)!!\) named registrations before the exponential loss for forgetting the path coordinates. The \(h/2\) free generators correspond individually to the undirected free pairs. The stable cyclic factor has disappeared for every path length. In particular, killing the undirected edge generators would now give the trivial group directly.

Use the indices, permutations and square words of the [mixed path](cyclic-tree-transfers-in-mixed-twelve-site-prisms.md). At the initial triple label the outgoing halfedge \(0\), and use \(\tau=(0,1,2)\). Take \(\pi\) to fix both unused indices 1 and 2. The other \(h\) unused indices, including the two at the opposite terminal, have arbitrary perfect matching. Preserve the two original square orders everywhere except 1 and 2. On the eight slots they formerly used, take
\[
 U|_{\{A_j,B_j,C_j\}}=\sigma^2\quad(j=1,2),\qquad
 U|_{\{D_1,D_2\}}=(D_1\ D_2).
\]
The permutation \(\sigma\) retains order three. In the ordinary chart the old prism of length 12 at the initial triple has split into prisms of lengths 5, 3, 3 and 1. The two length-three cycles are the indicated \(A,B,C\) triples, and the length-one cycle is \(D_1\).

### The end relations

For the \(D\) transposition the two old \(U^{-2}\)-returns are singletons. The general formula \(L_t=x_t x_{\sigma t}x_{\sigma^{-1}U^{-1}t}^{-1}\) gives \(d_1 d_2 d_1^{-1}\) and \(d_2 d_0 d_0^{-1}\). Thus \(d_2=1\). At each of the six fixed \(A,B,C\) slots, \(R=\sigma^{-1}U=\sigma\). Its middle diagonal is a genuine unit; draw all six. The old words at these slots now vanish.

Leave the square of the length-one \(D_1\) component open and choose its square as its exterior face. The top end of \(D_0\) in the main prism is the corner partner of the bottom slot zero of \(D_1\), since \(q(T_{D_0,2})=B_{D_1,0}\). Join those two ports in the exterior, imposing the unit \(d_0=1\). The two ordinary \(A,B,C\) components can be joined to the rest by single bridges between free top ports, for instance \(A_1\) to \(A_2\) and \(B_2\) to \(B_0\). Every letter in these two components already has its own diagonal unit. Each added bridge joins different components along open paths and inserts no other relation. The \(D_1\) component sits as a leaf of the ordinary exterior with the specified square outward.

### The first transfer

Write \(A=a_0\), \(Z=d_2\), and let \(k=\pi0\) be the incoming port at the next hole. The unchanged old words and four tree caps across this edge admit the following elimination without assuming any initial power of \(d_0\):
\[
 c_k=Z,\qquad c_0=d_k d_{\tau k}=A^{-1},\qquad
 b_k=A Z,\qquad P_k=d_{\tau^{-1}k}=A Z A^{-1}.
\]
Indeed the top pins and first old word at the parent give \(c_k=Z\), \(c_0=d_kd_{\tau k}=A^{-1}\). The first old word at the child then gives \(b_k=AZ\). The through comparison says \(b_k A^{-2}=Z b_0\), while the other old word at the parent says \(b_k A b_k^{-1} Z b_0=P_k\). Substitution gives the stated conjugate. The remaining old word at the child is \(A=d_0d_1\).

Here \(Z=1\). At the next internal triple \((i,k,l)\), \(d_i=P_k=1\) and its unused \(l\) gives \(d_l=d_i^{-1}=1\). Then \(d_kd_l=A^{-1}\) implies \(d_k=A^{-1}\), and \(a_i=d_id_k=A^{-1}\). The next outgoing interface again has zero \(Z\) and replaces \(A\) by its inverse. At the opposite terminal the last incoming relation has \(P_k=1\), and its two unused slots force \(d_k=d_{\tau k}=P_k^{-1}=1\). Therefore the propagated \(A^{\pm1}\) is 1. The initial relation \(A=d_0d_1\) now removes \(d_1\) as well. These are explicit eliminations of every nonfree path letter.

### The free pairs

At every remaining unused index \(l\) the old words give \(a_l=a_{\pi l}=1\), \(d_l d_{\tau l}=1\), and \(b_{\pi l}=c_l^{-1}P_l\). Switch \(B_l\) horizontally at every such index. Compare the two through paths at \(C_l,A_l\) using a chord on both faces. Their words are respectively \(c_l b_l^{-1}a_l\) and \(a_l c_l b_{\pi l}=P_l\). Both slots are consecutive on their ends since \(RA_l=C_l\). This works at each unused index simultaneously and requires no special matching at the opposite terminal. It imposes \(v_l v_{\pi l}=1\) with \(v_l=P_l^{-1}c_l\). Only one of these two cyclic readings is needed for each pair. Thus the undirected free generators are the complete residual. The same consecutive-port improvement can also be used on the original mixed path before changing its initial terminal.

The joint ordinary chart is planar: after the consecutive free-pair and incoming-port chords, each pair of tree attachments has consecutive endpoints at both ends, so the doubled path embeds by adding its leaves. The three extra components at the initial triple attach by the bridges described above. The [verifier](verify_free_cotree_prism_terminal.py) constructs the full interleaved six-port rotation and edges, checks transitivity and the Euler equality, and simplifies the complete two-family presentation. All 24 registrations checked from two through sixteen holes give exactly the specified free presentation.

The named hole order and local roles can be restored by one among exponentially many markings on the linear number of ports. The path then distinguishes its holes, the fixed initial terminal distinguishes its ends, and \(\sigma(B_j)=A_{\pi j}\) recovers the free matching. This gives at least \((h-1)!!/\exp(O(h))\) unmarked objects with the explicit free residual.
