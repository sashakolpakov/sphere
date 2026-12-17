# Four ternary layers preserve two independent permutations

For every pair of permutations of \(n\) addresses the ternary square construction has a table on \(60n\) squares. Both permutations are recoverable with four distinguished clock origins and a bounded choice of role colours. The square presentation is exactly
\[
                  F_{2n+4} * \left(\mathop{*}_{2n} C_2\right).
\]
The letters designated \(a\) below normally generate all but a quotient of bounded presentation rank. Killing them leaves the exact quotient
\[
                   F_3 * \langle u,v\mid u^n v^n=1\rangle.
\]
The second statement is about adding specified relations to the presentation. It does not provide those relations as native square returns.

## Action and recovery

Use the [ternary return presentation](ternary-square-returns-and-the-rational-triangle-test.md) and compose permutations right to left. Indices on layer \(l\in\{0,1,2,3\}\) are \(a_j,b_j,c_j\) for \(j\in\mathbb Z/n\). Set \(Cj=j+1, J_0j=-j, J_1j=-1-j\). Choose arbitrary \(\sigma_0,\sigma_1\), put \(\sigma_2=J_1\sigma_1,\ \sigma_3=J_0\sigma_0\), and use the triples \(\pi=\prod_{l,j}(a_j\ b_j\ c_{\sigma_l j})_l\). Every index \(i\) has five sites \(A_i^0,A_i^1,B_i^0,B_i^1,S_i\).

Start the matching \(P\) with the pairs \((A_i^t,B_{\pi i}^t)\) and \(V\) with \((A_i^0,B_i^0),(A_i^1,S_i)\). Pair layer copies of the \(b\) indices by \((03)(12)\), and copies of the \(c\) indices by \((01)(23)\), always at equal \(j\). For each such pair \(x,y\), add \((S_x,S_y)\) to \(P\) and \((B_{\pi x}^1,B_{\pi y}^1)\) to \(V\). Other sites are fixed. Rotate the \(S_b\) and \(S_c\) on each layer in increasing index order. For \(i=a_j\) on even layers, use the quadrilateral \((A_i^0,A_i^1,B_{\pi i}^0,B_{\pi i}^1)\). Everywhere else rotate the two \(A_i\) superscripts and the two \(B_{\pi i}\) superscripts independently. This defines \(W\). Directly \(WP=PW\). Each promoted pair of dummy triples replaces two three-site paths of \(P,V\) by an alternating hexagon, so \((PV)^3=1\).

Read the rotation system with \(W\) as vertices and \(V\) as edge pairing, allowing pending edges. There are six plane components. On the \(c\) side, contracting subdivided edges gives two dipoles. The \(c\)-clock at layer 0 connects to layer 3 with address change \(\sigma_3\sigma_0^{-1}=J_0\). The layer 1 clock connects to layer 2 by \(J_1\). Both reverse cyclic order. The other four components have one \(b\)-clock each and are trees. On an even layer the quadrilateral joins its \(b_j\) branch to the \(a_j\) branch. This branch continues across one interlayer edge to the partner's odd \(a\)-branch, which ends at its fixed \(S_a\). On an odd layer the \(b\)-branches end at the fixed \(B_b^1\). Viewing fixed flags as pendant ends leaves exactly the stated trees. Common planar port rotations on the six components can be concatenated. On each of the two port charts this operation wedges the planar completions at their restoring vertex. It introduces no change to the ordinary square rows after contracting the common root edge.

Colour the sites by layer, bank and one of the five roles, and distinguish the \(b,c\) clock origins on layers 0 and 1. The site permutations \(P,Q\) are read from the left, middle and right square slots, giving \(V=Q^{-1}PQ, W=(PQP)V\). Starting at \(S_{b_j}\), follow \(V\) to \(A_{b_j}^1\), then \(W\) to \(A_{b_j}^0\), \(P\) to \(B_{c_{\sigma_l j}}^0\), \(V\) to \(A_{c_{\sigma_l j}}^0\), \(W\) to the superscript 1, and \(V\) to its own \(c\) clock. This reads both permutations. Suppressing marks costs at most \(\exp(O(n))\), leaving at least \((n!)^2\exp(-O(n))\) tables.

## Exact group

Write \(z_i=Z_{A_i^0}\), \(d_i=Z_{A_i^1}\). The active rotations of \(X=PV\) give \(d_i=z_{\pi^{-1}i}^{-1}z_{\pi i}^{-1}\). Write \(a,b,c\) for the three \(z\) values of a matched triple, in that order. The unpromoted dummy row gives \(d_a=a^{-1}\) on even layers and \(d_a=a\) on odd layers. Put \(\epsilon=1\) on even and \(-1\) on odd layers. Thus
\[
             c=b^{-1}a^\epsilon,\qquad d_b=a^{-1-\epsilon}b,
                    \qquad d_c=b^{-1}a^{-1}.
\]

For a matched pair \(x,y\) on bank \(b\) or \(c\), orient the clock on one layer, set \(h_j=Z_{S_x}\), and write \(j\) for the address. The two active dummy returns and the clock return give
\[
         z_x=h_jd_y,\qquad z_y=h_j^{-1}d_x,\qquad
                           h_{j+1}=d_x d_y^{-1}.
\]
The three equations on their \(P\)-partners are their inverses. Each pair has one odd layer end, where \(d=z\) already. Substitution gives \(d=z\) at the even end too, forcing \(a^2=1\) on every even triple. It also gives \(h_{j+1}=h_j\). Conversely, \(d=z\) on both ends, constant \(h\), and \(z_x=hz_y\) imply all three original equations.

There are four independent constants, denoted by \(B_{03},B_{12},H_{01},H_{23}\), in the directions
\[
 b_0=B_{03}b_3,\quad b_1=B_{12}b_2,\quad
 c_0=H_{01}c_1,\quad c_2=H_{23}c_3 .
\]
These equations hold at equal numerical addresses. Choose freely the \(b,c\) values on layers 0 and 2 subject to \((b_{l,j}c_{l,\sigma_l j})^2=1\), the only remaining relations. The odd-layer \(b,c\) and then their \(a\) are determined. For each even triple replace its independent \(c\) generator by \(a=b c\). This is reversible, yielding the claimed free product.

If every \(a\) is killed, write \(b_j=b_{0,j}\). All four layers then have \(c_{l,\sigma_l j}=b_{l,j}^{-1}\). Transport along the \(c\)-clock pairing from 0 to 1, the \(b\)-pairing from 1 to 2, the \(c\)-pairing from 2 to 3, and finally the \(b\)-pairing from 3 to 0. The address map is
\[
       T=\sigma_3^{-1}\sigma_2\sigma_1^{-1}\sigma_0
        =\sigma_0^{-1}J_0J_1\sigma_0
        =\sigma_0^{-1}C\sigma_0,
\qquad
       b_{Tj}=B_{03}B_{12}^{-1}b_j H_{01}H_{23}.
\]
Since \(T\) is one cycle this eliminates every \(b\) except the rooted value \(b_*\). Put \(u=B_{03}B_{12}^{-1}\) and \(v=b_*H_{01}H_{23}b_*^{-1}\), a reversible free basis change with the three remaining free symbols. The one remaining relation is \(u^n v^n=1\).

[Exact permutation and native group checker](verify_four_layer_ternary_returns.py)
