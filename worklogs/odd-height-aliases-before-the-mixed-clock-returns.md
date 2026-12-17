# Identifying arbitrarily many odd heights before their clock switches

Take the five local labels \(a,c,x,d,y\) and the two four-step paths of the [anchored comparison](an-anchored-five-site-schedule-and-its-insertion-cost.md). Use just the positive stations in this calculation. On \(n=km\) stations use the two full cycles \(A,C\) of the [matching construction](reading-a-matching-on-one-odd-phase-of-two-full-clocks.md). Here \(k=2t\), \(t\ge2\), and \(M\) is a perfect matching on the \(m\) numerical locations. Thus \(C\) runs through all \(k\) phases of each location, \(E(i,u)=(Mi,u)\) and \(A=EC^{-1}\). Introduce an additional numerical permutation \(\Pi\) on the \(x\)-labels. It fixes the evens and at each location cyclically sends each odd phase to the next odd phase. The physical row permutation is still \(K\) times the product of local states, with \(K\) applying \(A,C,\Pi\) on the respective \(a,c,x\) labels and fixing \(d,y\).

The sphere realization applies to any selection of these returns with the required group outcome. Indeed the changes of state remain the old right transpositions within each station. In each station the four steps from \(B\) to \(T\) generate a transitive group, since their product is a five-cycle. The reverse path uses four more switches. Connect the stations by \(n-1\) out-and-back transpositions on a tree. The total transposition length then equals \(8n+2(n-1)=2(5n-1)\). Retain the starting rows and the global \(H_1,H_2,L_1\) stages. The following are identities in the resulting nonabelian presentation, before any mixed returns have been used to prove them.

## Equal odd heights at each location

Pin all but one \(a\) at \(L_1\) by excursions at the physical predecessor of the chosen \(a\)-site. At \(L_1\) these are the consecutive edges of the full \(A\) cycle, with one omitted, so they provide the required tree. The full \(a\) row kills the last \(a\) as well. The \(y\) sites at \(L_1\) are singletons.

Write \(p_j=x_jd_j\). Inside \(H_1\) the row through \(d_j\) alternates \(d_j,x_{\Pi j},d_{\Pi j},x_{\Pi^2j},\ldots\), cyclically. Thus on the evens \(p_j=1\), and on the odds there is an ordered product of the \(p\)'s around each \(\Pi\)-cycle. For an odd \(j=(i,u)\) with \(u<k-1\), put \(s=(Mi,u+1)\). Then \((j,s)\) is a cycle of \(A\Pi\). Its original \(H_2\) and \(B\) rows in physical order are
\[
       a_j x_{\Pi j}d_{\Pi j} a_s x_s d_s ,\qquad
       a_j d_j x_{\Pi j} a_s d_s x_s .
\]
The first forces \(p_{\Pi j}=1\). These give all but phase 1 on each odd cycle, and the \(H_1\) product gives the last one. The second forces \(x_{\Pi j}=x_j\). Hence \(p_j=1\) everywhere and **all \(t\) odd heights at a given location coincide**. Each of their mixed heavy and light pulses can be scheduled separately. The early global rows, pins and inverse marks occupy \(O(km)\) columns.

At a mixed heavy snapshot let \(O\) be the stations already opened and \(L\subset O\) those already closed, allowing equality. Write \(J_U\) for the swap of the two rails at each site of \(U\), and \(D=\operatorname{diag}(A,C)\) on the \(a,c\) rails. After deleting the internal path labels the physical return is the permutation
\[
       D J_L\operatorname{diag}(\Pi,1)J_O .
\]
After the preceding substitutions only a \(c\)-input contributes its own \(c_j\). On the light arc the return permutation is
\[
       D J_O\operatorname{diag}(1,\Pi)J_L .
\]
A \(c\)-input contributes \(c_j\), followed by \(x_j\) if it crosses to the \(a\)-rail. An \(a\)-input crossing to the \(c\)-rail contributes \(x_j^{-1}\). A step staying on its rail has no extra factor. For example, a light input whose route crosses the \(x\) permutation reads \(x_{\Pi j}\), possibly preceded by \(d_j\) or followed by \(d_{\Pi j}\). Since \(x_{\Pi j}=x_j\) and \(p=1\), it has exactly these crossing weights. The untwisted formulas on the two original clocks cannot simply be used for the new paths.

## A forest pin producing a square

For \(k=4\) one can instead impose one odd \(x\)-singleton per location. More generally let \(M,L\) be any two perfect matchings. On phases \(0,1,2,3\), respectively, use \(M,M,L,L\) for \(E\), and still put \(A=EC^{-1}\). The product of the four internal transitions is the identity before passing the numerical seam, so \(A\) is full. Put \(g=LM\) and exchange the \(x\)-indices \((i,1),(gi,3)\) by \(\Pi\), fixing the evens. Then
\[
           j=(i,1),\qquad s=(Mi,2),\qquad t=(gi,3)
\]
satisfy \(\Pi j=t\) and form the consecutive \(A\)-path \(t\to s\to j\). The local \(A\Pi\) cycle is still \((j,s)\). Choose exactly one of \(a_j,a_s\) as the unpinned reference \(z_i\), independently for each \(i\). Also omit one \(a\)-pin at phase zero.

Use \(B\)-excursions to pin all other \(a\)'s. The physical predecessor of \(a_v\) here is \(x_{A^{-1}v}\), so these steps use the indicated edges of the \(A\)-cycle. In each three-site path just one of its two edges was omitted. At \(H_1\) the predecessor of \(x_j\) is \(d_t\), and that of \(x_t\) is \(d_j\). Either excursion adds the edge \(t\)--\(j\) and isolates the chosen singleton. The three-site paths are disjoint. Replacing one missing edge in each by this diagonal and omitting the phase-zero edge leaves a spanning tree. This pays for every \(x\) pin within the same native switch budget.

The local \(H_1,H_2,B\) words are the same displayed words, retaining the single \(z_i\) on its chosen \(a\)-site. They imply \(p_t=z_i^{-1}\), \(p_j=z_i\) and \(x_j=z_i x_t z_i\) in either placement of \(z_i\): in the \(B\)-word its position is either at the beginning or the end after the identity at \(s\) is removed. If \(x_j\) was pinned, this gives
\[
            x_j=1,\qquad x_t=z_i^{-2},\qquad d_j=d_t=z_i.
\]
If \(x_t\) was pinned the result is \(x_j=z_i^2\) and \(d_j=d_t=z_i^{-1}\). The remaining omitted phase-zero \(a\) is determined by the full \(H_1\) row and can involve a product of these roots. The crossing weights from the preceding subsection used \(p=1\) and the odd equality; in this power variant one must instead trace the indicated powers.

There is a short early inverse in both four-phase variants. Place phases 1 and 2 at \(H_3\) together. The physical pass reads \(a_{i,1},y_{i,1},c_{i,2},x_{i,2},d_{i,2}\) and arrives at \(a_{Mi,1}\). Two passes give exactly the two marked phase-1 \(y\) names of this pair in ten sites. The original \(B\) row on the \(C\)-bank numbers those marked names, so this recovers \(M\) up to an origin and finite-alphabet marks. This does not require a second large clock after the mixed pulses.

The [physical verifier](verify_odd_height_aliases_before_the_mixed_returns.py) checks the original ordered short returns and the actual excursion predecessors in 762 tables, including independent four-phase matchings and variable choices of the omitted \(a\) and pinned \(x\). The equalities and square powers supply actual heights for further comparisons. They do not by themselves normally generate the remaining stabilizer or furnish a sphere count for the factorial matching stock.
