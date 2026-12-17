# Simultaneous pair cancellation on doubled partner orders

Fix any permutation \(s\in S_m\) and put \(k=2m+1\). Use the [root-broken two-bank presentation](planar-primary-cuts-and-the-free-basis-of-the-secondary-rim-pivots.md) with one opening cycle and one closing cycle, each numbered \(0,\ldots,2m\) in successor order. Match openings to closings by
\[
 \pi(0)=0,\qquad \pi(2t+1+v)=2s(t)+1+v,\quad 0\le t<m,\quad v=0,1.
\]
These \(m!\) rooted partner orders all have a single main contour. There are \(m\) simultaneously disjoint corner curves, with six band traversals each, giving precisely the additional relators
\[
                         z_{2t+1}z_{2t+2}=1 \qquad(0\le t<m).
\]
Consequently the resulting native group is free of rank \(m+3\). Every original signed letter now has length at most two in the displayed free basis. Both banks have trivial prefix values at every odd site. The checker supplies the curves and the reduced coordinates for subsequent fillings. [Construction and verifier](verify_doubled_order_pair_cancellations.py)

## Six band traversals

Let \(F=EK\) be the disk permutation and \(Q=K^{-1}P\) the band involution of the root-broken chart. A directed path records its departing darts. Superscripts \(+\) and \(-\) below designate the new and old layers. For an opening \(i\) let
\[
 P_i=(B^{+}_{C_i,2},\ T^{+}_{A_i,0},\ T^{+}_{D_{l_i},0}).
\]
Write \(U_i=B^{+}_{C_i,2}\) for its start and \(V_i=Q(T^{+}_{D_{l_i},0})=B^{-}_{D_i,2}\) for its end. Both lie on the lower main disk. For \(i>0\), the two internal disk moves stay in the octagons at \((A_i,D_i)\) and \((C_i,D_{l_i})\), respectively. Substitution in \(F\) gives their cyclic dart lists below. The numerical subscript after a site is its slot.

| Disk | Cyclic order |
| --- | --- |
| First | \(T^{-}_{A_i,0},T^{+}_{A_i,0},T^{-}_{A_i,1},B^{+}_{A_i,1},B^{-}_{D_i,0},B^{+}_{D_i,0},T^{-}_{D_i,1},T^{+}_{D_i,1}\) |
| Second | \(T^{-}_{C_i,1},T^{+}_{C_i,1},T^{-}_{D_{l_i},0},T^{+}_{D_{l_i},0},B^{-}_{D_{l_i},1},B^{+}_{D_{l_i},1},B^{-}_{C_i,0},B^{+}_{C_i,0}\) |

These two disks and all three bands are private to \(i\) in the list of paths. The letters on the bands are \(a_i^{-1},a_i,d_{l_i}\), with free images \(z_i,z_i^{-1},z_i\). Thus the open path reads \(z_i\) with precisely these endpoints.

To check the chords on the common disk, follow its lower rail in the cyclic order induced by \(F\). If the current mark is \(U_i\), the next marked darts are
\[
                 V_j,\quad U_{j-1},\qquad j=\pi^{-1}(\pi(i)-1).
\]
Here and below bank indices in expressions involving a predecessor are taken modulo \(k\). Indeed after \(C_i\) the rail encounters \(D_{l_i},A_{l_i},C_{l_i},D_{\pi(i)},A_{\pi(i)},C_{\pi(i)-1},D_j,A_j,C_{j-1}\). The lower corner joining \(C_{j-1}\) to \(A_j\) retains the new-layer \(U_{j-1}\). The old-layer \(D_j\) entry gives \(V_j\).

For each block \((i,i+1)=(2t+1,2t+2)\), this contour has consecutive marks \((U_{i+1},V_i)\). It also has consecutive marks \((V_{i+1},U_i)\), by the second step of the rule. To see that the rule traces a single contour, the even opening marks run \(U_{2m},U_{2m-2},\ldots,U_0\), interleaved with descending odd arrivals. From \(U_0\) the odd opening marks follow the blocks in descending closing order \(s(t)=m-1,m-2,\ldots,0\), followed by \(V_0,U_{2m}\). Thus all \(2k\) marks are visited. The rail traversal also visits every \(D\)-address, which proves connectivity of the main contour for each \(s\).

Close \(P_iP_{i+1}\) by pairing \(V_i\) to \(U_{i+1}\) and \(V_{i+1}\) to \(U_i\). Each of these chords occupies a distinct boundary interval between consecutive marks. They are disjoint for every block simultaneously. The two internal octagons per opening give the rest of each curve. The [variable-width compiler](verify_primitive_ribbon_fillings.py) realizes the whole batch at linear cost.

## The reduced coordinates

Set \(u_t=z_{2t+1}\), so \(z_{2t+2}=u_t^{-1}\). These are free Tietze eliminations on distinct generators. Together with \(z_0\), the free opening-root letter and the free closing-root letter, the \(u_t\) give the asserted rank \(m+3\). In the original root-broken coordinates an opening prefix obeyed \(b_i=b_{i+1}z_i\) for \(i\ne 0\), with \(b_0=1\). Thus \(b_{2t+1}=1\) and \(b_{2t+2}=u_t^{-1}\). The closing recurrence has the inverse factor, and the two occurrences still come consecutively, giving \(b_{\pi(2t+1)}=1\) and \(b_{\pi(2t+2)}=u_t\) on that bank. All \(c\)-letters are single generators or empty words, by the bank and dummy relations. Only the closing root's \(a\)-letter can require two letters, the closing-root generator followed by \(z_0\).

The old-slot data continue to recover \(\rho,\tau\) as in the root-broken construction. The disjoint cancellations and their linear cost hold for the whole factorial stock of partner orders. Obtaining finite native groups on that stock requires additional relators on the remaining free basis.
