# Two planar shore maps and the exact count of their cyclic transports

Let \(f_0,f_1,f_2,f_3\) be the named black-to-white matchings. On the two shores set

\[
(R_B,V_B)=(f_2^{-1}f_0,f_3^{-1}f_1),\qquad
(R_W,V_W)=(f_0f_2^{-1},f_1f_3^{-1}).
\]

Take the bipartite map on each shore with rotations \((R,V^{-1})\), one edge per sheet. For every \(n\)-tetrahedron sphere there is an encoding on \(2p\) tetrahedra, for the least prime \(p>24n+33\), where **both maps are connected planar and both pairs generate \(S_p\)**. The full flag image is the prescribed \(P_p\). The inverse has at most \(\exp(O(p))\) readings. This strengthens the [one-planar-pair encoding](a-rigid-pair-and-one-free-permutation-for-the-sphere-count.md).

## Splicing on both shores

Start with the flag subdivision on \(m=12n\) sheets per shore. On each shore both permutations are fixed-point-free involutions, so each map is a union of alternating polygons, including two-edge polygons. All six return signs are even. Use the two-site sphere of the one-shore construction, with \(f_0=f_1=(1\,2)\) and \(f_2=f_3=1\). Replace a white chamber \(w\) by this sphere minus one black chamber. Its remaining black chamber is \(x\) and its two whites are \(w_+,w_-\). Take \(f_2(x)=f_3(x)=w_+\) and \(f_0(x)=f_1(x)=w_-\). With \(b_i=f_i^{-1}(w)\) taken before the replacement, the old external arrows of colours 0 and 1 go to \(w_+\), and those of colours 2 and 3 go to \(w_-\).

On the black shore this inserts \(x\) in both arrows \(b_0\to b_2\) and \(b_1\to b_3\), belonging to \(R_B,V_B\), respectively. If they lie in different components the new map edge \(x\) is a bridge. On the white shore the old occurrence of \(w\) in *each* directed cycle of \(R_W,V_W\) becomes the consecutive pair \(w_+,w_-\). For instance \(R_W\) follows \(w_+\to x\to w_-\). Reversing the \(V_W\) rotation places these new edges in opposite cyclic orders at their incident vertices. The result duplicates an existing map edge by a parallel edge bounding a digon. The number of white components and the genus of every white component are preserved. Exchanging the two shores inverts both rotations, which reflects the map and preserves this calculation.

Use distinct original white chambers along a spanning tree of the black orbit components. Such a tree exists because each \(w\) connects the components of \(b_0,b_1\), and all four old incident black vertices are joined by the two arcs and this connection. The original chamber graph is connected. Next apply the mirror operation at distinct black chambers along a spanning tree of the components on the white shore. In the second pass the black map gains only digons and stays connected and planar. Each pass uses at most \(m/2-1\) chambers. If the total is odd, repeat the last substitution at its new inward site, namely \(w_+\) in the white-chamber convention. It inserts a new sheet immediately before \(x\) in both directed permutations on the opposite shore and duplicates an edge there too. Both maps are planar after this extra substitution. Write \(d\) for the resulting even total, so \(d\le m-2\).

Each substitution increases the site count by one while preserving the separate cycle counts of \(R,V\). It changes the pair-return sign vector by the vector induced by \((1,1,0,0)\) on colour names, since pair signs add under connected sum. There are no three-edge chamber pairs initially, and the two whites and one black of a substitution cannot create one. The central black has two edges to each new white. Each new white has at most two edges to old black chambers; distinct original whites remain distinct after substitution. The same reasoning applies on the other shore. [Signs under connected sum](near-unit-size-transfer-to-the-fixed-prime-monodromy-group.md#signs-and-the-calibration-sphere)

Initially every cycle of \(R\) or \(V\) has length two. Each pass subdivides each arrow of a cycle at most once because the selected chambers are distinct within that pass. The length can therefore at most double at each pass; the optional final digon adds at most one. The resulting maximum length is at most nine, and each of \(R,V\) has \(m/2\) cycles on each shore. The two shores have the same respective cycle types by conjugacy.

## Preserving the two maps and fixing the group

Choose any black \(R\)-cycle of length \(\ell\) and an old chamber on it. Insert \(13-\ell\) colour-0 melons in a chain at that chamber to bring its cycle length to 13. If \(13-\ell\) is even, insert one more colour-0 melon on a different original \(R\)-cycle. This exists since \(m/2\ge6\). Its resulting length is at most ten. The total \(n_0\) of colour-0 melons is odd and lies between 5 and 13. At the first old chamber add two colour-1 melons, no colour-2 melons, and \(n_3=p-m-d-n_0-2\) colour-3 melons. This last number is even and exceeds 13. In either shore map a melon inserts a new sheet in one return and fixes it in the other, adding a pendant edge. Both maps stay connected and planar.

The resulting \(R\) has a unique 13-cycle and every other length is at most ten. A power of \(R\) is a 13-cycle. On each shore \(\langle R,V\rangle\) acts transitively in prime degree, and this 13-cycle fixes at least three sites. Jordan's theorem puts \(A_p\) inside the pair group. Since the return \(R\) is odd, each pair generates \(S_p\). All other input-independent group conditions follow from the four distinct missing-colour triple counts \((n_0,2,0,n_3)\) and sign \(\chi_0\). The chains are inserted on old chambers of the post-substitution stock so their outside edges can be extended without opening a three-edge pair. This gives exactly \(P_p\) on flags. [Jordan's theorem](https://arxiv.org/abs/1209.5169) · [Fixed full image](a-single-imprimitive-target-for-sphere-triangulations.md#independence-of-the-24-alternating-factors)

To decode, contract the three-edge melon pairs. Name the centre and shore of the optional final substitution and undo it. Mark the centres for the second pass by one bit per site at this stage and undo those patches. Their two outside neighbours in each patch are distinct from those of any other patch in the same pass. After this, do the same for the first pass. Intermediate marks are counted separately, so a first-pass centre deleted in the second pass is available when it must be named. Reversing the original rank-coloured flag subdivision recovers the input. The product of the numbers of choices at the successive stages is \(\exp(O(p))\).

## Exact number of four-colour completions

Choose labelled representatives of two unlabelled shore maps, preserving the two vertex classes and their directed cyclic orders. For compatibility assume they have the same respective profiles \(\lambda_R,\lambda_V\) and that each pair generates \(S_p\). All completions are obtained from independently chosen transports

\[
 aR_Ba^{-1}=R_W,\qquad bV_Bb^{-1}=V_W,
 \qquad(f_0,f_1,f_2,f_3)=(aR_B,bV_B,a,b).
\]

Indeed \(a=f_2\) and \(b=f_3\) are forced by a completed labelled table. On either shore an automorphism of its map must centralize \(S_p\) and is trivial. Hence the number of inequivalent named, shore-designated completions of these two unlabelled maps is **exactly**

\[
 z(\lambda_R)z(\lambda_V),\qquad
 z(\lambda)=\prod_j j^{m_j}m_j!,
\]

where \(m_j\) is the number of cycles of length \(j\). These choices match cycles of equal length and choose one rotation per matched cycle. Equivalently normalize \(f_2=1\), so that \(R\) is fixed on both shores. The second map then has \(z(\lambda_R)\) distinct allowed representatives \(TVT^{-1}\), because \(C(R)\) acts on these representatives with trivial stabilizer \(C(R,V_W)\). For each literal representative, exactly \(z(\lambda_V)\) values of \(T\) give that conjugate.

For the constructed degree profiles the logarithm of this pool is at least \((p-d)\log p-O(p)\), in particular at least \(\tfrac12 p\log p-O(p)\). In fact \(c(R)+c(V)=m+n_0+2+n_3=p-d\). There are boundedly many distinct cycle lengths for both permutations. For \(R\) all lengths are at most 13. For \(V\) all cycles before melon insertion have length at most nine, colour 0 adds fixed points, and the colour-1 and colour-3 insertions at the same old chamber extend only its \(V\)-cycle. For either permutation with \(h\) cycles of at most \(L\) distinct lengths, \(\prod_j m_j!\ge h!/L^h\). Also \(h\ge m/2\) and \(p=O(m)\), by Bertrand's postulate. Taking logarithms gives the stated estimate.

The number of phase choices for one permutation is \(\prod_j j^{m_j}\le 2^{p-h}\), since \(j\le2^{j-1}\) and \(h=\sum_jm_j\). Over both maps at most \(4^p\) phases accompany any fixed pair of equal-valence vertex bijections. If \(M(B,W)\) counts just the pairs of bijections for which **some** phases pass the sphere test, then \(M(B,W)\le N(B,W)\le4^p M(B,W)\), with \(N\) defined below. Thus the source of any superexponential gain in this sector is the two bijections of vertices within their valence classes. The rotations of the cyclic stars cost at most an exponential factor.

There are only \(\exp(O(p))\) pairs of unlabelled connected plane maps, by the spanning-tree and planar matching encoding in the one-shore theorem. Let \(N(B,W)\) count the transports passing the actual six-word normal-generation test. Summing the inputs above and using the inverse bound gives \(S_n\le\exp(O(p))\max_{B,W}N(B,W)\) at the stated prime. Conversely \(N(B,W)\le48S_{2p}\) since colour and shore name an unmarked output in at most 48 ways. Consequently the unflagged growth limit is infinite exactly when, along an unbounded sequence of primes, one can choose a pair of maps at each prime with \(p^{-1}\log M(B,W)\to\infty\). Necessity uses \(p=O(n)\) and the exponential bound on the choices of maps, marks and phases. For sufficiency \(M(B,W)\le48S_{2p}\) yields an unbounded subsequence of the all-size growth rate. [Existence of the all-size limit](a-rigid-pair-and-one-free-permutation-for-the-sphere-count.md) The full transport count above is before the normal-generation test. [Six-word criterion](a-single-imprimitive-target-for-sphere-triangulations.md#counting-on-one-block-with-six-words) · [Two-shore verifier](verify_two_planar_shores.py)
