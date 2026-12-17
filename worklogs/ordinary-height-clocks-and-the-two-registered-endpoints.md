# Ordinary height clocks and the two registered endpoints

Open the \(K\)-seams on **every** site of the [22-site switched module](planarity-and-registered-heights-for-all-paired-spacer-switches.md), including the three ordinary phases of each \(A,Q,R\) block. Keep \(D\) and \(A_{\rm tab}\) fixed. Use both pole rotations and identify their common \(E\) darts as in the seam transfer. The following ordered pairs give an exact test for a proposed \(K\)-rewiring, without rebuilding a pole chart.

For each site \(u\), the two components seen at \(b_u\) in pole order xor \(1,3\) are identical, entry by entry, to the components at the other ends \((b_u\mathbin{\rm xor}1,b_u\mathbin{\rm xor}3)\) of the opened bands. They are also the two components of the literal height-13 occurrence at square 0 slot 3. Write this ordered pair as \(T(u)\). Four distinct components \(a,b,c,d\) give the spacer types
\[
 T(s_L)=(a,b),\quad T(t_L)=(b,a),\quad
 T(s_R)=(d,c),\quad T(t_R)=(c,d).
\]
The phase-zero ordinary types, in the order \(Q,A,R\), are
\[
 \begin{array}{c|ccc}
 L &(c,b)&(b,b)&(b,c)\\
 R &(d,a)&(a,a)&(a,d).
 \end{array}
\]
For **each** physical column and each private phase \(1,2\), its three types in this order are \((x,y),(y,z),(z,x)\), with three new distinct components belonging only to that private triangle. There are 16 components meeting the 22 seams. The [finite verifier](verify_opened_ordinary_height_clocks.py) computes the components by ordinary rotations, the surviving xor edges and the common ports. The directed triangle is consistent with reading the actual height product in order \(A,Q,R\), as a positive height starts on pole xor 3.

For any prescribed \(K\) joins, identify the first coordinates of \(T(u),T(Ku)\) and separately identify their second coordinates. Those are precisely the two edges restored at the seam in the augmented pair of pole maps. In particular the two numerical banks stay separate in the open giant template exactly when neither of \(a,b\) joins either of \(c,d\). Starting from ordinary three-cycles and exchanging two of their successors gives 153 possible single changes. Exactly 45 keep the banks separate. These are precisely the swaps between sites with the same role. Every \(Q\)-to-\(R\) successor swap merges the banks, at every choice of the two phases. Multiple successor changes have the same exact coordinate-identification test.

## Varying the giant clock under fixed numerical pole charts

There is a separate constraint when both references must retain the same rewired giant clock. Start from the original ordinary three-cycles. The four types above imply that if \(A\) is the reindexing of numerical module copies on the four terminal types in one pole, the reindexing on the other is \(\bar A=MAM\), where \(M(s_i)=t_i\) and conversely. Here \(A\) preserves terminal types and the same per-component reindexing is used at all its incident darts. Use ordinary function composition. For any fixed reference giant clock \(K\), the two transported physical clocks agree exactly when
\[
 B=\bar A A^{-1}\in C(K).
\]
Because \(MBM=B^{-1}\), such a \(B\) also centralizes \(MKM\). Put \(G=\langle K,MKM\rangle\). On each transitive \(G\)-orbit, a \(G\)-equivariant bijection to a specified target orbit is determined by the image of one point. In particular if \(\langle K,M\rangle\) is transitive, \(G\) has at most two orbits (it is normalized by \(M\)). There are at most \(2(4h)^2\) choices of \(B\) in that case. This bounds the *relative* between-pole registration.

For arbitrary reference orbits put \(M'=AMA^{-1}=B^{-1}M\). It is an involution and \(M'KM'=MKM\). Thus the physical clock components in the reference names, namely the orbits of \(\langle K,M'\rangle\), are obtained from \(G\)-orbits either singly or by pairing two. Once a target \(G\)-orbit is specified, \(M'\) acts by an equivariance twisted by \(M\) and is determined on the source orbit by one dart image. Choosing an arbitrary pairing among many identical orbits is permitted by this count. On a paired component every \(M'\)-edge runs between its two constituent orbits, while \(K\) stays inside one. Hence the [two-band spacer equations](the-spacer-clock-genus-and-the-number-of-direct-height-comparisons.md) \(h_vh_{M'v}=1\), together with \(h_v=h_{Kv}\), have exactly one free height there. Assign a free letter on one orbit and its inverse on the other to verify that it has infinite order. This concerns the indicated giant-height equations. Other native relations can be studied with the full square table.
