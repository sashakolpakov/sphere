# A signed power transfer along an entire tree path

The [twelve-site construction](corner-registrations-on-prisms-with-twelve-site-components.md) admits a mixed local order that repairs all the independent involutions arising from its fully pinned squares. For every even \(h\ge2\) take \(m=3h\) indices arranged in \(h\) triples by \(\tau\). Choose a path through the triples. An index \(i\) in each non-root triple faces its parent. An incoming index \(k\) in the parent triple faces that child. Set \(\pi i=k,\pi k=i\). Pair the remaining \(h+2\) indices by any fixed-point-free involution. Both ends of the path have two such free indices; an internal triple has the order \((i,k',l)\) of outgoing, incoming and free indices.

There is a connected planar pair of corner charts of linear size whose exact full signed group is
\[
                            F_{h+2} * C_{2h}.
\]
The free matching of \(h+2\) sites is recovered up to exponentially many readings after forgetting chart roles: colouring the designated path within the represented cubic graph identifies the \(h\) triples up to reversal. Thus this is a factorial family still having a free factor, with a single explicit cyclic factor common to the path. The extra free names are one per unmatched *halfedge of the path*, two for each unconstrained pair.

Use the same physical names \(A,B,C,D\) and the same \(\sigma\) as in the preceding construction. Put \(R=\sigma^{-1}U\), and at an index \(j\) use either
\[
               U=(A_{\pi j},B_j,C_j,D_j)
       \quad\text{or}\quad
               U=(A_{\pi j},B_j,D_j,C_j).
\]
Choose the second order at the incoming indices and the first at all others. In both cases \(R A_j=C_j\). In the first order \(R B_j=A_j,R C_j=D_{\tau^{-1}j},R D_j=B_j\); in the second \(R B_j=D_{\tau^{-1}j},R D_j=A_j,R C_j=B_j\). Each \(R\)-cycle still runs exactly once through the twelve sites of one \(\tau\)-triple, as its first return on the \(A\)'s sends \(j\) to \(\tau^{-1}j\).

Use the opposite-corner \(A_j\) unit with two stubs except when \(j=i\) is outgoing. At that square use the horizontal pairing. For every tree edge \(i\to k=\pi i\) switch \(D_i,B_k\) horizontally and keep all other non-\(A\) squares vertical. Cap the following two top paths by single arcs in the common exterior:
\[
         A_k\longleftrightarrow D_{\tau^{-1}i},\qquad
         C_i\longleftrightarrow D_k.
\]
The top corners \(C_i,D_{\tau^{-1}i}\) at the child are consecutive, as are \(D_k,A_k\) at the parent. The two orientations therefore make parallel copies of each tree edge, and the doubled tree embeds with the prescribed local orders. More explicitly, after deleting a leaf, its two incident consecutive ends can be attached as a new puncture inside a disk at the corresponding consecutive pair of the parent. Also cap \(B_k\leftrightarrow C_k\) on both ends. These ports are consecutive by the second square order and are distinct from the four tree ports. The order \((i,k',l)\) prevents two different tree edges at one triple from using the same \(D\) channel. Leave every remaining end port as a stub.

Here is the exact elimination, with \(d_j\) denoting a generator, and \(P_j=d_{\tau^{-1}j}\). The old first-return words on a \(U\)-square of the first order are
\[
 a_{\pi j}c_{\pi j}P_j^{-1}c_j b_{\pi j}c_{\pi j}^{-1},\qquad
 b_ja_{\pi j}b_j^{-1}d_jd_{\tau j}a_j^{-1}.
\]
For the second order they are
\[
 a_{\pi j}c_{\pi j}a_j^{-1}d_jd_{\tau j}c_{\pi j}^{-1},\qquad
 b_ja_{\pi j}b_j^{-1}c_j b_{\pi j}P_j^{-1}.
\]
These follow directly by pairing \(L_t\)'s around \(U^{-2}\), including when the two ends use different orders.

On a tree edge \(i\to k\), the cap on \(A_k,D_{\tau^{-1}i}\) pins \(a_kc_kP_i^{-1}\), and that on \(C_i,D_k\) pins \(d_kd_{\tau k}c_i^{-1}\) up to inverse. Here \(a_k=1\) by its independent square unit. Suppose at the child \(d_i=D,\ P_i=D^{-1},\ a_i=D^\alpha\), with no constraint on \(D\) coming from the portion of the path already eliminated. Then the two pins and four old words at \(i,k\) give
\[
 c_k=D^{-1},\quad c_i=d_kd_{\tau k}=D^{-\alpha},\quad
 b_k=D^{\alpha-1},\quad b_i=D^{1-\alpha}P_k .
\]
The two through paths at the parent go from top to bottom at the unchanged indices \(B_k,C_k\). The horizontal unpinned \(A_i\) makes the first word \(b_k a_i^{-1}c_i=D^{-\alpha-1}\). The second reads \(c_k b_i a_k=D^{-\alpha}P_k\). Both end caps compare them, giving \(P_k=D^{-1}\). Thus this transfer has imposed
\[
                           d_kd_{\tau k}=P_k^\alpha
\]
at the parent, while recovering the eliminated child element as \(D=P_k^{-1}\).

At an unused halfedge \(j\), both \(a_j,a_{\pi j}\) are pinned. Its two old relations are equivalent to \(d_jd_{\tau j}=1,\ b_{\pi j}=c_j^{-1}P_j\). They leave \(c_j\) free. At the initial leaf the two unused indices give \(P_i=D^{-1}\) and \(d_i=d_{\tau i}=D\). The remaining old row gives \(a_i=D^2\). At an internal triple with order \((i,k',l)\), the unused \(l\) gives \(P_i=d_l=d_i^{-1}\). The incoming relation gives \(d_{k'}=d_i^{\alpha+1}\). The outgoing old row then makes \(a_i=d_id_{k'}=d_i^{\alpha+2}\). The initial exponent two thus increases by two at every internal triple. At the root its two unused indices give \(d_k=d_{\tau k}=P_k^{-1}\), so the last incoming relation is exactly \(P_k^{2h}=1\). All substitutions were reversible eliminations; the one remaining cyclic relation and the free halfedge letters are the full group.

The [verifier](verify_mixed_prism_tree_repairs.py) constructs the actual permutations, the original and corner signed words, the exterior Euler check and the abelian invariants. Twenty-one instances through fourteen triples give free rank \(h+2\) and torsion \(2h\). In nineteen of them Regina's direct simplification also returns the single pure power relation in the claimed rank.

## Both orientations of every remaining pair

Pair the two unused indices of each terminal triple to each other, and freely match the \(h-2\) internal unused indices. This still gives \((h-3)!!\) choices for \(h\ge4\), with at most exponential ambiguity on a marked path. Switch \(B_l\) horizontally at every unused index \(l\), retaining its first \(U\)-order. At every triple use the order \((i,k,l)\) above; at a terminal use the missing tree role as one of its unused indices, so that \(l\) is still unused. Compare the through path at \(C_l\) with the spare through path \(A_i\) by a cap at each end face.

Indeed both square switches on the \(C_l\) path are horizontal: they are at \(B_{\pi l}\) and \(B_l\). Its endpoints have index \(C_l\) on both banks and its word is
\[
             c_l b_l^{-1}a_l=c_l P_{\pi l}^{-1}c_{\pi l}.
\]
The \(A_i\) path stays vertical. At an internal triple it reads \(a_i c_i b_{\pi i}=d_i^{\alpha-1}=d_k=P_l\), using the transfer with child exponent \(\alpha\). At the initial leaf this gives \(d_i=P_l\). At the root, \(i\) is unused, so \(a_i c_i b_{\pi i}=P_i=d_l=d_k=P_l\). Consequently the new caps impose, in full nonabelian form,
\[
                   P_l^{-1}c_l\,P_{\pi l}^{-1}c_{\pi l}=1 .
\]
Each internal pair can give this law in both directions, which are the same cyclic word. Each terminal pair gives it once. No other circuits are added: all \(A_i,C_l\) through endpoints were previously free, and the switches have affected only the chosen \(C\)-channels.

The comparison is one additional petal loop at each top hole after suppressing the unused ends. The already used two-port attachments of each doubled edge are consecutive and the \(B_k,C_k\) comparison is consecutive, so every such petal is planar (one can embed the two attached branches on opposite sides). In each bottom disk it coexists with the consecutive \(B_k,C_k\) chord. A short computation of the exterior Euler formula is included in the verifier as an independent check.

With \(v_l=P_l^{-1}c_l\), the new law reads \(v_l v_{\pi l}=1\). Thus the **entire** group is now
\[
                           F_{(h+2)/2} * C_{2h}.
\]
Every undirected free edge contributes just one generator, while the path of \(h\) components still contributes the single cyclic factor. The verifier checks another 21 full registrations, including the two terminal comparisons with their correct cyclic signs. These caps alone cannot kill an individual undirected edge by changing the end-face arcs if its only new occurrences lie in the already imposed inverse products.
