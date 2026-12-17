# Inserting one mate pair in two full clocks

Let \(P\) be numerical cyclic order on \(2m\) sites, \(M\) a perfect matching, and \(Q=MPM\). For a subset \(S\), take the first returns \(P_S,Q_S\). Each cycle of \(H_S=Q_S^{-1}P_S\) contributes in its own cyclic order the word

\[
                  \prod_{i\in O}x_i x_{P_S i}^{-1}.
\]

Impose \(x_{Mi}=x_i^{-1}\) on the final set. These are exactly the additional odd-phase height relations after the early mate comparisons. All results below concern this presentation. [Native realization and marks](reading-a-matching-on-one-odd-phase-of-two-full-clocks.md) · [Mate-closed row identity](the-crossing-form-of-the-odd-phase-returns.md)

Start with a nonempty mate-closed set. Adjoin a mate pair \(u,v\), retaining the returns after \(u\) and after \(v\). Repeat, always completing the current pair before opening another. All selected supports make a single nested chain, which may be used in reverse order by the native schedule. **Every old group embeds in the next one. From a one-pair seed, the group of this entire chain is finite exactly for the antipodal final matching with an all-splitting history.** In particular a factorial family of short final circuits can have an extensive free quotient.

## A single endpoint

Write \(H=Q^{-1}P\) on the old sites. Insert \(u\) after \(i\) in \(P\) and after \(q\) in \(Q\). The new letters act on the right in each word and permutations compose from right to left. Extending old permutations by fixing \(u\) gives

\[
           P'=P(i\,u),\qquad Q'=Q(q\,u),\qquad
           H'=(q\,u)H(i\,u).
\]

If \(k=H^{-1}q\ne i\), the old arrows \(i\to H i, k\to q\) become \(i\to q, k\to u\to H i\). If \(k=i\), the old \(H\) cycles remain and \(u\) becomes a singleton. Hence there is a split, increasing the number of cycles by one, exactly when \(i,q\) lie in one old \(H\) cycle. Otherwise there is a merge.

For the group calculation, write the old factor at \(i\) as \(ab\), where \(a=x_i x_u^{-1}\) and \(b=x_u x_{Pi}^{-1}\). In a merge, read the other old orbit from \(q\) until \(k\), with word \(D\), and write the first old orbit as \(abA\). The merged row reads \(aDbA\). Since \(D=abA=1\) were already retained, it gives no relation. In a split with \(k\ne i\), the old word has form \(abDC\), for \(D\) the arc from \(Hi\) through \(k\) and \(C\) the arc from \(q\) up to \(i\), excluding \(i\). The daughters read \(aC\) and \(bD\). Given the old row either daughter implies the other, and either expresses \(x_u\) uniquely in old letters. The case \(k=i\) has daughters \(aA,b\) with old row \(abA\), again with that property. Thus a merge introduces one free letter and a split eliminates the new letter. This single-endpoint rule also holds when the old support is not mate-closed and the two cyclic orders are arbitrary.

## The two endpoints together

At a mate-closed stage the perfect matchings \(M\) and \(P^{-1}MP\) form alternating components. Each is the union of two \(H\)-cycles exchanged by \(M\), as \(H=M(P^{-1}MP)\). Suppose \(u\) is inserted into the old \(P\) gap after \(i\) and \(v\) after \(j\). For distinct gaps, the respective \(Q\) gaps are after \(Mj\) and \(Mi\). The results for the group \(G\) of all earlier snapshots are:

| Positions of old \(i,j\) | First move | Second move | New group |
| --- | --- | --- | --- |
| One alternating component, opposite \(H\)-cycles | Split | Split | \(G\) |
| One alternating component, same \(H\)-cycle | Merge | Split | \(G*_{\langle w\rangle}\langle t\rangle,\quad t^2=w\) |
| Different alternating components | Merge | Merge | \(G*\mathbb Z\) |

In the first case the insertion of \(u\) cuts the half containing \(i,Mj\). The insertion of \(v\) cuts its former companion, containing \(j,Mi\). At the end mate inversion pairs each daughter in the first half with a cyclic inverse row in the second, by the mate-closed row identity linked above. Thus the first cut solves for \(x_u\), after which \(x_v=x_u^{-1}\) solves the entire step.

In the last case the first merge connects the half of \(i\) to the half of \(Mj\), while the second connects their former companions. Both merged relations follow from earlier rows, leaving one new free letter after mate inversion.

In the middle case let \(O\) contain \(i,j\). For \(i\ne j\) the first merge makes one cycle, passing from \(i\) to \(Mj\), around the former companion to \(u\), and then along \(O\) from \(Hi\) to \(i\). The second cut puts \(j,u\) in one daughter and \(i,v\) in the other. Indeed from \(j\) the new arrow reaches \(Mi\) in the former companion, passes \(u\) and then reaches \(j\) through \(O\). The row on this daughter receives \(x_u\) at its source \(u\) and \(x_v^{-1}\) from \(j\), with no other new letter. For \(i=j\), take the order \(i,u,v,Pi\) in \(P'\) and \(Mi,v,u,QMi\) in \(Q'\), exchanging names if needed. The first merge is between companion halves. In the final permutation the former half of \(i\) receives \(v\) just after \(i\), while the other receives \(u\) just before \(Mi\). At \(u\) the factor is \(x_u x_v^{-1}\), giving the same two positive occurrences after mate inversion. In all cases one independent daughter thus has form \(x_u A x_u B\) up to cyclic rotation, for \(A,B\) in old letters. Put \(t=x_u A\) and \(w=B^{-1}A\). This gives exactly the middle presentation in the table.

If \(w\) has order \(s\) in \(G\), take the cyclic factor on \(t\) to have order \(2s\), with infinite cyclic used when \(s\) is infinite. The edge inclusions into both groups are injective, so the normal form for a free product with amalgamation proves the claimed embeddings. Sending every old and new height to the nonidentity of \(C_2\) respects all returns and mate inversions. Its restriction to \(G\) is onto, and \(w=t^2\) maps to the identity. Both edge inclusions are therefore proper in the middle case. Alternating elements outside the two images give infinitely many reduced words. The last case is also infinite and neither event can be repaired by any subsequent move of this chain. The one-pair seed has presentation \(\langle x\mid x^2\rangle\). Only all-split histories keep a finite group from this seed; any omission of rows from an infinite full-chain presentation also leaves an infinite quotient of the less constrained group.

## Enumeration by the accumulated defect

Let \(d=m-c\), where \(c\) counts alternating components on \(m\) mate pairs. In the three rows of the table the increments in \(d\) are respectively \(0,1,2\). Thus starting with one mate pair, an all-split history has \(d=0\). Then \(M=P^{-1}MP\). The only fixed-point-free involution commuting with a full \(2m\)-cycle is its \(m\)th power. Conversely deleting any one antipodal pair preserves the antipodal form in the induced cyclic order, giving its all-split history.

More generally fix a numeric \(P\). The number of possible \(M\) of defect \(d\) is at most

\[
              2m\,2^d\left[{m\atop m-d}\right]
               \le 2m\,2^d\binom{m-1}{d}m^d ,
\]

where the brackets denote an unsigned Stirling number of the first kind. Indeed, count triples \((M,L,P)\) with \(P^{-1}MP=L\) and \(P\) full. For \(n_s\) alternating components of \(2s\) sites, the number of labelled pairs \((M,L)\) is \((2m)!/\prod_s(2s)^{n_s}n_s!\): the colour-preserving automorphisms of one \(2s\)-circuit number \(2s\), including coincident matching edges when \(s=1\). For each pair there are at most \(2^m m!\) choices of conjugator even before requiring a full cycle. Divide by \((2m-1)!\) by symmetry over full \(P\). Summing over \(\sum n_s=m-d,\ \sum s n_s=m\) gives the first bound by the permutation cycle inventory. The second follows from the coefficient of \(z^{m-d}\) in \(z(z+1)\cdots(z+m-1)\). In particular the logarithm is at most \(d\log m+O(m)\), and growth is polynomial at bounded defect even for a seed with many sites.

Large entropy and small final orbit lengths can coexist. Start with an antipodal seed on \(m_0\) pairs. In its first numerical half select \(2j\) distinct gaps and pair them arbitrarily. Insert one new \(M\)-pair into each pair of chosen gaps. The two affected final cycles for gaps \(i,i'\) are precisely \((i,Mi',u)\) and \((i',Mi,v)\); all other old sites remain singleton cycles. Pairings of the selected gaps give \((2j-1)!!\) distinct outputs with the old sites marked, and those binary marks cost at most \(O(m_0+j)\) bits. For \(j\) proportional to \(m_0\) the logarithm is \(j\log m_0-O(m_0)\). Every insertion here is a double merge, so the complete chain group is exactly \(C_2*F_j\). This supplies a factorial stock with explicit group and with all intermediate returns of length at most three in the active permutation.

## Uniformity over a prescribed seed

There is also a relative bound independent of the seed's initial defect. Fix two arbitrary old cyclic orders, on the same named sites. Extend both by adding the same new sites, considered up to simultaneous relabelling of those new sites. Let \(N\) be the final number of sites and \(\Delta\) the total number of individual mergers in any one-endpoint insertion history. The number of joint cyclic orders is at most

\[
                  C^N \max(1,4\Delta)^{2\Delta}.
\]

To see this, regard sites as edges in the two-vertex orientable ribbon graph with rotations \(P,Q^{-1}\). Its boundary components are the \(H\)-cycles. Insertions add graph edges at the two rotation gaps. Record the number of new edge ends in every old corner, including their order as successive unnamed slots. This is a weak composition on at most \(2N\) parts, with total at most \(2N\), hence has exponential inventory. A single old boundary component carries its corner slots in boundary-walk order.

Start a new ribbon graph with one vertex disk for each such old boundary. Attach bands between slots according to the new edge matching, using these boundary walks as rotations. Its boundary walks are the final faces: at a slot the walk crosses the side of the new band, resumes at its other end, and follows the old walk to the next slot. An old face without any slots is an isolated disk. Write \(v,\kappa,g,f\) for the number of vertex disks, number of components, sum of genera after capping, and number of boundary walks. If \(E\) edges were inserted, the single-endpoint rule and Euler's formula give

\[
        f=v+E-2\Delta,\qquad
        v-E+f=2\kappa-2g,\qquad
        \Delta=(v-\kappa)+g .
\]

Take a primal spanning tree in each component and a disjoint dual spanning tree in its capped ribbon surface. Such a dual tree exists after contracting the primal tree. Deleting the edges of the dual trees merges their incident face disks to one disk per component. The number of edges kept is \(E-(f-\kappa)=v-\kappa+2g\le 2\Delta\). Mark the kept slots with one bit per slot and pair them in at most \(\max(1,4\Delta)^{2\Delta}\) ways. This constructs the kept ribbon graph. Around each of its residual face disks the remaining slots are now ordered, and the deleted edges give a noncrossing matching in that disk. Each can be recorded with a Catalan code, costing \(O(N)\) bits altogether. This proves the bound, including \(\Delta=0\). If \(Q=MPM\) is required, a full \(P\) gives at most \(N\) possibilities for \(M\) from \(P,Q\) because its centralizer has order \(N\). The argument allows a different seed for each final size and controls the number of augmentations **per seed**, even when its group was made finite by independent relations.

The [finite checker](verify_mate_pair_insertions.py) reconstructs both first returns directly, compares all three cases including both same-gap orders, and tests the signed letters of every retained orbit after setting the old heights to one. Through three old pairs it also tests every assignment of the old letters into the nonabelian group \(S_3\) satisfying the old snapshot.
