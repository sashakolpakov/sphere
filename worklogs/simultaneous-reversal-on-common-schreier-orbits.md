# Simultaneous reversal and almost invariant blocks in the packet action

Use the [two nearly geodesic rotations](return-words-on-consecutive-klein-pairs.md#a-second-almost-geodesic-permutation-for-arbitrary-reversible-blocks) for an offset packet action with \(pKp=K^{-1}\). The clock \(S\) is full on \(k\) darts and \(p\) is an involution. At success both named permutations \(K,M\) can be recorded in \(O(k)\) bits. Define
\[
 T=S M^{-1},\qquad \mathcal C=\operatorname{Orb}\langle K,T\rangle,
 \qquad c=|\mathcal C|.
\]
**The matching \(p\) reverses both \(K\) and \(T\)**. Thus it permutes the named two-colour Schreier components \(\mathcal C\). If the numerical clock \(S\) differs at \(d\) darts from a permutation of the darts that permutes these components as blocks, the entire successful inventory on this slice is
\[
                      \exp\!\big(O(k+(d+1)\log(2k))\big).
\]
This is exponential for \(d=O(k/\log(2k))\). At \(d=0\) the induced permutation of the blocks has at most \(c^2\) possibilities at fixed \(K,M\), for arbitrary component sizes and multiplicities.

## Two named rotations on the same labels

From the two-rotation construction put \(H=(pS)^2\), \(D=K^{-1}S\), \(M=H D H^{-1}\), and \(U=SpS\). Then
\[
 T p = S H S^{-1} K H^{-1}p
     = U(pK)U^{-1}.
\]
For the second equality use \(SHS^{-1}=(Sp)^2=U p\) and \(H^{-1}p=U^{-1}\). Since \(pK\) is an involution, \((Tp)^2=1\) and hence \(pTp=T^{-1}\). The same identity gives \(T(pS)^2=(Sp)^2K\).

If the induced block permutation \(\bar p\) is specified, choose one root dart of each source component. Its image propagates everywhere in that component: crossing a \(K\)- or \(T\)-arrow in the source crosses its reverse in the target. Thus the further number of choices is bounded by \(\prod_{C\in\mathcal C}|C|\le 2^k\). Even without clock control there are at most \(2^{O(k)}\prod_j b_j!\) possibilities, where \(b_j\) is the number of exchanged pairs in each unoriented component type. Here the type identifies isomorphic named components and their simultaneous reversals. Mark fixed components and the two shores of exchanged pairs by bitmaps; matching the shores costs at most the displayed factorial product.

## Approximately induced numerical clocks

Choose a closest block-preserving permutation \(\widehat S\) by a fixed tie-breaking rule on the named darts. It can be reconstructed once \(K,M\) are known. Replacing the numerical clock at \(d\) places gives \(\widehat S\) at most \(d+1\) cycles, by cutting the old cycle at the changed arrows. Its block permutation \(s\) therefore also has at most \(d+1\) cycles.

In the equality \(T(pS)^2=(Sp)^2K\), replacing both occurrences of \(S\) on either side by \(\widehat S\) changes each side on at most \(2d\) darts. The descents of \(K,T\) to \(\mathcal C\) are identities. Thus
\[
 F=(\bar p s)^2,\qquad (s\bar p)^2=sFs^{-1}
\]
can disagree on at most \(4d\) blocks; each disagreeing block contains a disagreeing dart. Mark the exceptional blocks. The agreement implies that \(F\) commutes with \(s\) along every unbroken run in an \(s\)-cycle. One image determines \(F\) on each such run or whole unbroken cycle. Altogether the marked sites and images cost \(O((d+1)\log(2k))\) bits.

Finally \(Q=\bar p s\) satisfies \(Q s^{-1}Q^{-1}=s F^{-1}\), since \(\bar p^2=1\). For fixed \(F\) the image of one root on each \(s\)-cycle determines \(Q\), and \(\bar p=Q s^{-1}\). When \(d=0\), \(s\) is a full cycle; its commuting \(F\) must be a power of \(s\), and a single more root image determines \(Q\). This gives the sharper \(c^2\) bound. The same propagation shows an exponential inventory even without an approximately induced clock whenever only \(O(k/\log(2k))\) common components are exchanged in pairs.
