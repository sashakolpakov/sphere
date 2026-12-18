# Odd multiple attachments to the same Schreier branch

Each donor below uses a single existing set of index names to choose any odd number \(s\) of attachment sites. All donors attach simultaneously to one centre, the native group is trivial, and the product remains a full cycle. No auxiliary site is added inside a donor. In contrast to a [single-arrow reattachment](reattaching-full-sphere-branches-in-one-based-conjugation-orbit.md), the relative order of several ports enters the transversal proof.

For any even \(v\ge4\) put \(t=(0,1,\ldots,v-1)\), \(a=(0,1)\), and take the four matched rows \((1,A=a,B=t,C=t)\). Use a centre of size \(h=2sk+2\) and \(k\) donors of the same even size \(L<h\). Require \(s\le L-1\) odd. On the centre take all nonzero even sites, splitting them in increasing order into \(k\) consecutive batches of \(s\) marked sites each. On each donor choose an increasing \(s\)-subset of \(\{1,\ldots,L-1\}\) with alternating parities in that increasing order. Match it to its centre batch by any bijection reversing the two numerical cyclic orders. The resulting involution \(\tau\) exchanges all matched pairs, fixing the other sites. Keep all rows except \(C\), which is replaced on the disjoint union by \(C'=B\tau\). Put \(m=h+kL\).

**Count.** Up to simultaneous relabelling this gives exactly \((s M_{L,s})^k\) distinct successful full-transversal tables for this prescription, where
\[
 M_{L,s}=\binom{(L+s-1)/2}{s}+\binom{(L+s-3)/2}{s}.
\]
A binomial coefficient with top less than \(s\) is zero. Indeed if the first mark is odd the marks are \(i+2z_i\), \(1\le i\le s\), for a weakly increasing nonnegative sequence bounded by \(\lfloor(L-1-s)/2\rfloor\). If it is even use \(i+1+2z_i\) instead. There are \(s\) cyclic registrations for each chosen subset.

## The five native return families suffice

In the chart after switching, \(B^{-1}C'=\tau\) and \(B\) still has one cycle per block. For any block-preserving permutation \(K\) full on each block, first return of \(K\tau\) to the centre has permutation \(K_{\rm centre}\rho\), where \(\rho\) is the product of the donor return permutations on their marked sites transported to their respective centre batches and fixes unmarked centre sites. A departure on a marked site switches to its donor and follows \(K\) there until the next mark, where it switches back and takes a centre \(K\)-step. Every orbit meets the centre. Thus one can count cycles by restricting the centre also to its union of marks.

Take \(K=B\). Its centre order on the marks is concatenation of the batches. Each transported donor return is the backward one-step rotation of its batch. Composing with the centre successor fixes all but the first position of each batch; the first positions form one cycle through the batches. Therefore \(c(C')=1+k(s-1)\). The pair \(B,C'\) is transitive since the block clocks and the matched pairs connect every block. Its planar rotation equality is
\[
 c(B)+c(C')+c(B^{-1}C')=(k+1)+(1+k(s-1))+(m-sk)=m+2.
\]
On each block of size \(v\), the pair \(A,B\) also gives a connected planar map, since its three counts are \(v-1,1,2\). Apply the [five-family stabilizer formula](recovering-the-schreier-tree-from-its-alternating-peripheral-lines.md#a-uniform-inventory-with-five-return-families) with common row \(B\). Its orbit incidence has one vertex for the whole \(B,C'\) map and one vertex per \(A,B\) block, joined by its single \(B\)-cycle. This graph is a star. Its tree rank and all its map genera vanish, so the first five families already give the trivial group. Adding the \(A,C'\) family preserves it.

## Full transversal and inverse

Use the conjugate full-product candidate \(BAC'=K\tau\), \(K=BAB\). In each original even block the cycle of \(K\) is
\[
            (0,1,3,5,\ldots,v-1,2,4,\ldots,v-2).
\]
The centre marks, all even, occur in increasing order. On a donor's \(s\) marks, the two parity runs give the forward two-step rotation of the increasing list, since \(s\) is odd and the list alternates parity. Its transported return on the centre batch is therefore the backward two-step rotation. Combining with the centre successor would give the backward one-step rotation of each batch in isolation. In concatenation, the step landing at its first position instead lands at the first position of the next batch, cyclically. This splices the \(k\) local cycles to one. It follows that \(BAC'\), and hence \(C'BA\), is full.

On each block \(A,B\) generate the full symmetric group since conjugating \(a\) under the clock gives the adjacent transpositions. The centre is the unique orbit of \(\langle A,B\rangle\) of size \(h\); its large symmetric group has trivial centralizer. Once the centre coordinates are fixed, the partner of every marked centre site \(x\) is explicitly \(C'^{-1}(Bx)\). This identifies the donor assigned to each batch, and within that donor its two fixed rows also have trivial common centralizer. Distinct selected roots or cyclic registrations thus give distinct tables even without markings. This family reuses the same donor names for all its ports; its registrations around each selected subset are cyclic, and it lies in the exponentially counted five-family sector.

[Independent cycle, native rank and unmarked inverse checks](verify_odd_multiport_transversal.py)
