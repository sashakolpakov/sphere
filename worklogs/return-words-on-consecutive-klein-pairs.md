# Return words on consecutive two-site blocks

Let the packet clock in the [two-generator mother](offset-packet-returns-in-the-two-generator-mother.md) read \(a_1,b_1,a_2,b_2,\ldots,a_n,b_n\). Put \(K=\prod_i(a_i\, b_i)\). Suppose the fixed-point-free matching \(p\) permutes these blocks by an involution \(P\). A block is *reversed* if \(p(a_i)=b_{Pi}\), and otherwise *preserved in order*. Both blocks in a \(P\)-pair have the same type.

**Claim.** If the full return quotient is trivial, every block is reversed. In the surviving case its whole presentation has one letter \(A_i\) per block, with \(A_{Pi}=A_i^{-1}\) and \(A_i=1\) at fixed blocks. For each \(j<n\) attach one chord from \(B_{a_{Pj}}\) to \(L_{b_{P(j+1)}}\), with oriented word \(A_j^{-1}A_{j+1}\). Take all boundary words of these chords on the circle with the \(L\)-sites in increasing clock order followed by the \(B_a\)-sites in decreasing block order. These are all remaining relators.

For a nonfixed pair of blocks the relations for the two-cycles of \(pK\), together with \(Y_{pu}=Y_u^{-1}\), identify both letters of each block. At a fixed block \(p=K\), both \(pK\)-words are singletons. This gives exactly the stated letters and inverse relations. Write \(A_i\) for the common letter also in the mixed case.

The through-cycle in the wrap permutation is exactly the circle in the claim. Every \(B_b\)-site is fixed by that permutation, so its chord reads a backtrack and drops out. If block \(i\) is preserved in order, the chord from \(B_{a_i}\) goes to \(L_{b_i}\) with identity word. If block \(i\) is reversed and \(Pi<n\), its chord goes to \(L_{p(a_{Pi+1})}\) in block \(u=P(Pi+1)\) with word \(A_i A_u^{-1}\). It is absent when \(Pi=n\), by the end convention of the register. Substituting \(i=Pj\) gives the displayed chord and word when all blocks are reversed.

For arbitrary block types put \(c(i)=1+\#\{h<i:\ h\text{ is preserved in order}\}\). Write \(X_1,X_2,\ldots\) for free generators. The substitution
\[
               A_i=X_{c(i)}X_{c(Pi)}^{-1}
\]
satisfies every return word. It respects inverses and fixed pins. Cut the through-circle disk along the identity chords \(B_{a_i}L_{b_i}\) of the order-preserving blocks. They are nested. On the \(B_a\) side the end of a reversed chord lies in region \(c(i)\). Its \(L\)-end in block \(u\) lies in region \(c(u)\), since at an order-preserving target the end is \(L_{a_u}\), strictly before the cut at \(L_{b_u}\). Regions are numbered from the beginning of the \(L\)-side, and the final region is kept distinct. The reversed chord has \(c(Pi)=c(Pi+1)=c(Pu)\), since \(Pi\) is a reversed block short of the end. Its word thus evaluates to \(X_{c(i)}X_{c(u)}^{-1}\). Every boundary word telescopes by following the regions along the walk.

If the group is trivial then \(c(i)=c(Pi)\) at every block. An order-preserving block is the unique order-preserving block of its region, so \(Pi=i\) at that block. This contradicts the fixed-point-free property of \(p\). The [signed word check](verify_consecutive_klein_pairs.py) tests the substitution directly on the packet presentation and compares the chord words in the all-reversed case.

## A polynomial inventory for the surviving block permutations

There are \(O(n^6)\) passing matchings in this named block family, including those with arbitrarily many fixed blocks. The estimate also bounds those with vanishing rational first homology among the all-reversed matchings. Write \(T=(1\,\ldots\,n)\) for the macro clock and \(s\) for the number of transpositions of \(P\).

Use the alternating-circuit bound in the [two-generator register](offset-packet-returns-in-the-two-generator-mother.md). When \(r=pK\) is an involution, the wrap adds at most one independent relation per alternating circuit of \(r,m_1\), where \(m_1\) is the effective edge pairing of the second compulsory map. Fixed ends of \(r\) give paths and supply no relation. Here is the groupoid reason. Contract time 1 in the three-matching comparison. Time 2 repeats time 1. The earlier comparisons identify reverse arrows for each of the two remaining involutions and kill fixed loops. In a circuit the two mixed first returns then read mutually inverse cyclic words, and in a path they backtrack. On the first of the two effective maps every mixed word already has all labels equal to the identity after interior elimination. The second map therefore supplies the asserted bound. Since the first group on the \(A_i\) is free of rank \(s\), at least \(s\) circuits are necessary for vanishing rational first homology.

Before the single seam switch the second pairing is \(m_0=U^{-1}pU\), with \(U=SpS\) for the original \(2n\)-clock \(S\). In the all-reversed case \(r\) acts as \(P\) on each of the \(a\) and \(b\) shores. We have \(U(a_i)=b_{Pi}\), \(U(b_i)=a_{TPT i}\). Consequently \(m_0\) pairs \(a_i\) with \(b_{Hi}\) for \(H=T^{-1}PT^{-1}\). Contract these pairs. The two alternating matchings on \(n\) sites become \(P\) and \(P'=H^{-1}PH\), retaining the same number of circuit components. Switching two edges of \(m_0\) increases the number of alternating circuits by at most one. Indeed cutting the old edges opens any circuits they meet, and reconnecting adds at most one to the previous number, whether the old edges belonged to circuits or paths. In the case of two distinct paths the resulting graph has the same number of path components, and at most one circuit can be created. Thus \(P,P'\) have at least \(s-1\) alternating circuits.

If \(P\) and \(P'\) share fewer than \(s-1\) transpositions, the only way to have \(s-1\) circuits is to share \(s-2\) transpositions and have one alternating four-cycle on the rest. Each other noncommon circuit needs at least two edges of each colour. If they share at least \(s-1\) transpositions, at most one transposition of each colour remains. In either case \(P,P'\) agree away from at most four sites. In permutation Hamming distance this says
\[
 d(PH,HP)\le4,\qquad PH=(PT^{-1})^2=W,\qquad HP=T^{-1}WT.
\]
Thus \(W\) carries the numerical successor to the numerical successor at every site except at most four. Choose the break sites in \(O(n^4)\) ways. The resulting at most four cyclic intervals map to intervals with the same orientation and lengths, so their order and one image determine \(W\) in \(O(n)\) additional ways, including the zero-break translations. Finally put \(Q=PT^{-1}\). Since \((QT)^2=1\),
\[
          QTQ^{-1}=T^{-1}Q^{-2}=T^{-1}W^{-1}.
\]
The conjugation transports a full clock to a full clock. Knowing \(W\) and one image under \(Q\) therefore determines \(Q\), hence \(P\), proving the polynomial bound. In particular an arbitrary decision about which blocks supply fixed pins does not yield an independent exponential factor.

## Arbitrary interval lengths and phases

Let \(K\) now consist of positively rotated consecutive intervals of any lengths in the specified linear order. Allow any fixed-point-free \(p\) with \(pKp=K^{-1}\). This induces a macro involution \(P\) permuting intervals of equal lengths, with an arbitrary reversing phase on each exchanged pair or fixed interval. Over **all** such \((K,p)\) with \(k\) sites, the number passing is \(\exp(O(k))\). Vanishing rational first homology suffices for the bound.

Write \(a_i,b_i\) for the first and last site of interval \(i\), allowing equality at a singleton. Call \(i\) active if \(p(a_i)=b_{Pi}\). For a reversing phase this is symmetric in \(i,Pi\). The \(pK\)-relations again identify every letter inside each interval, equate the letters of partner intervals to inverses, and pin the letter at every fixed interval. Indeed a \(pK\)-two-cycle gives \(Y_{Kj}=Y_j\); a self-paired interval has even size because \(p\) is a fixed-point-free reflection, and \(pK\) has two fixed sites there. Each of these sites kills its letter and its neighbour's letter by inversion. Thus all letters on such an interval vanish.

The through-cycle has all \(L\)-sites in increasing order, followed by precisely the \(B_{a_i}\) in decreasing interval order. Every other \(B\)-site is fixed and drops out as before. For an inactive source \(i\) its chord ends at \(L_{b_i}\), since \(p(a_i)\) is internal to its partner's forward traversal and \(pSp(a_i)=pKp(a_i)=K^{-1}a_i=b_i\). For an active source the previous formula still holds: its chord goes to \(L_{p(a_{Pi+1})}\), and it is absent at \(Pi=n\). Therefore the same free region substitution applies without change. If it is nontrivial its abelian specialization already gives a nonzero rational character. Vanishing homology requires \(P\) to preserve each region and every inactive block to be fixed, as each region contains at most one inactive block.

Cutting the identity chords now separates the remaining presentations. Each region is a run of active blocks, with the next inactive block included as its terminal block if one exists. For each \(j\) before the last block of a region, its chord starts at \(B_{a_{Pj}}\) and ends at the unique retained \(L\)-end in block \(P(j+1)\). This end precedes the cut when the target is inactive. For all other targets it is the last site of the block. Hence the cyclic endpoint orders and the oriented words \(A_j^{-1}A_{j+1}\) agree exactly with the all-reversed two-site presentation on this region. The source at its last \(j\) contributes no extra chord, by the cut or by the terminal convention. The block letters in distinct regions are disjoint. Cutting along a chord carrying identity partitions the boundary readings into the readings of the pieces, with the original identity factor omitted; consequently the full quotient is the free product of these region quotients.

There are at most \(2^k\) interval compositions and \(2^k\) active masks. If region lengths in blocks are \(n_i\), their macro-involutions have at most \(\prod_i O(n_i^6)=\exp(O(k))\) total possibilities. The reversing phase is specified by one site on each partner interval, costing at most \(\prod_j |I_j|\le 2^k\). This includes all the independent choices of \(K\) allowed above. Simultaneous conjugacy can only reduce this named inventory.

## A second almost-geodesic permutation for arbitrary reversible blocks

Here \(K\) may be any noncrossing permutation on the numerical \(k\)-clock \(S\), and \(pKp=K^{-1}\) as above. Put \(a=\#\)pairs of exchanged \(K\)-cycles and \(h=\#\)self-paired cycles. For the pre-seam matching let \(c_0\) count circuits of \(r=pK,m_0\). Then \(c_0\le a\) identically. At a successful registration \(a-1\le c_0\le a\). These two values are the genus-one and genus-zero cases of a second named permutation on the numerical clock.

Indeed, with transposition length denoted by \(|\cdot|\), put
\[
   H=(pS)^2,\qquad K_0=p m_0=S H^{-1} S^{-1}H,\qquad D=K^{-1}S,\qquad M=H D H^{-1}.
\]
The identity for \(K_0\) follows by expanding \(m_0=(SpS)^{-1}p(SpS)\); it gives \(K_0^{-1}S=H^{-1}SH\). The alternating graph of \(r,m_0\) has \(h\) paths, since the \(h\) self-paired \(K\)-cycles give exactly two \(r\)-fixed ends apiece. Thus \(rm_0\) has \(2c_0+h\) cycles. By conjugacy and the geodesic property of \(K\),
\[
 |M|+|M^{-1}S|=|D|+|K^{-1}K_0|
 =(2a+h-1)+(k-h-2c_0)=k-1+2(a-c_0).
\]
The triangle inequality gives \(c_0\le a\). The alternating-circuit bound and the single seam switch give \(c_0\ge a-1\) at vanishing rational homology. Consequently both \(K\) and \(M\) can be recorded in \(O(k)\) bits. For \(M\), the rotations \(M,M^{-1}S\) form a rooted bipartite one-face map of genus \(a-c_0\le1\). Any spanning tree leaves at most two edges outside it; the tree and the positions and pairing of the four additional ends cost \(O(k)\) bits. The numbered face reconstructs the site labels.

At fixed \(K,M\), \(H\) transports cycles of \(D\) to cycles of \(M\). If \(d_\ell\) cycles have length \(\ell\), this costs at most \(\prod_\ell d_\ell!\,\ell^{d_\ell}\) choices. Knowing \(H\) determines \(p\) up to \(k\) choices. In fact \(Q=pS\) satisfies \(QS^{-1}Q^{-1}=S H^{-1}\), so its action on one site determines it everywhere. Alternatively, \(p\) registers the cycles of \(K\) directly. If it exchanges \(a_\ell\) pairs of length \(\ell\), choosing their shores by bitmaps, and their phases and the fixed-cycle reflections in at most \(2^{O(k)}\) ways, leaves at most \(\prod_\ell a_\ell!\) registrations. For specified profiles, the resulting upper bound is
\[
     \exp(O(k))\min\left\{\prod_\ell d_\ell!,\ \prod_\ell a_\ell!\right\}.
\]
The sharper exponential inventory above uses the interval condition. For a general noncrossing \(K\), the two factorial products can still both have superlinear logarithm.
