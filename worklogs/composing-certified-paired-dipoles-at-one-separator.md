# Exact second-bank schedules compose across one separator handle

Use the [paired-dipole calculation](paired-block-dipoles-with-one-explicit-handlebody-bank.md). A certificate here consists of exactly one cofacial second-bank cut per handle, each reducing free rank by one, with free intermediate quotients and trivial final quotient.

Write \(P\star Q\) for the permutation obtained by placing \(P\) on the low labels, then a new separator \(i=|P|+1\), then \(Q\) on the high labels in its given relative order. Suppose \(P,Q\) have exact second-bank schedules with one rank drop per handle. Then \(P\star Q\) has such a schedule.

Use the E conventions of the paired-block worklog. Write \(Q_u,Q_v\) for the two strings of ordinary slots on the high labels, in their respective E orders, and similarly for \(P\). Initially the two cycles are
\[
 (0,Q_u,b_i,a_i,P_u),\qquad
 (0,Q_v,a_i,b_i,P_v).
\]
Make the cut \((0,0,a_i)\). It is legal, and its interval products are \(U=1\) and \(V=t_i^{-1}\), since each complete ordinary block multiplies to \(1\). The relation kills \(t_i\). The new letter \(z\) and all three old slots \(0,a_i,b_i\) now have trivial words. The resulting cycles are exactly
\[
\begin{array}{c|cc}
 &\text{high}&\text{low}\\ \hline
 u_E &(0,Q_u,b_i,a_i)&(z,P_u)\\
 v_E &(0,Q_v,a_i)&(z,b_i,P_v).
\end{array}
\]

Deleting the neutral slots \(0,b_i\) from these cycles gives the two child instances, rooted at \(a_i\) and \(z\), respectively. **The substantive point is that every legal child move lifts.** Independent deletion from the two returns does not in general preserve the anchor test. Here it does, for two specific reasons.

* The old slot \(0\) has the same predecessor in both returns, initially \(a_i\). Equivalently, \(v_Eu_E^{-1}\) fixes \(0\). This persists because an insertion updates the face permutation by \(\delta'=(b\,z')\delta(a\,z')\), and child starts never use the old \(0\). Its common predecessor remains a child slot: it stays put unless it is the endpoint \(d\), in which case the new letter \(z'\) takes its place. Smoothing out \(0\) therefore just removes a singleton from the face permutation on slots.
* After smoothing \(0\), the edge \(b_i\) is a bridge of the bipartite ribbon graph whose vertices are the return cycles. Its \(u_E\) occurrence is on the high side and its \(v_E\) occurrence is on the low side. Every child insertion splits vertices within one side and assigns its new edge to that same side. Thus \(b_i\) remains the sole edge between sides, even if a side becomes disconnected internally. Adding a ribbon bridge between distinct components splices the two incident face walks into one: following the joined boundary traverses the first walk, goes around the second, and returns. In particular, corners cofacial in a child remain cofacial in the full state.

For completeness, smoothing commutes with the two return updates. In cyclic-list notation the update closes the inclusive interval \([a,d]\) as a cycle and puts the new letter at its former position in the complementary cycle. Erasing unused slots before or after this operation gives identical child lists, including when the complementary child list consists only of the new letter. The erased slots have trivial words and are never endpoints, so the interval products and the updates \(w_{z'}=U,\ w_d\gets w_dU^{-1}\) also agree exactly. These observations prove the lift inductively through **all** later moves, including moves on child auxiliaries. The two child presentations use disjoint surviving generators, so their rank drops persist in the full group. This proves the composition theorem.

For a concrete count, take \(k\) blocks of size four and place a separator between consecutive blocks. In each block choose independently between \(1234\) and \(2413\). The worklog gives the four-cut certificate for \(2413\). For the identity, repeatedly use the common root as both starts and end at \(a_i\) of the first remaining E block. The displayed separator calculation with \(Q\) empty leaves the remaining identity instance rooted at \(z\), and the same lifting proof applies. Consequently, at \(g=5k-1\) there are at least \(2^k\) distinct rooted order words with exactly \(g\) second-bank cuts and total size \(12g+4\). The fixed block positions recover every choice.


## A growth rate for the certified class

Let A_g count certified rooted input permutations and put A_0=1. The position of the separator is fixed by the two input lengths, so the two child words are recovered from the parent. The construction gives A_{s+t+1} >= A_s A_t for every s,t>=0, with empty children interpreted by the displayed return cycles. Hence log(A_{n-1}) is superadditive. Its ratio to n has a limit in [0,infinity], equal to its supremum. Every proved finite input rate persists at all large genera. Unbounded finite rates along any subsequence would therefore give superexponential growth through all large genera in this exact-cost family.

The [sphere construction and inverse](hamiltonian-dipole-surfaces-as-boundaries-of-theta-neighbourhoods.md) charge 12g+4 tetrahedra per certified sphere and lose at most an exponential factor in forgetting markings. Closure under a fixed finite library of compositions gives only exponential entropy, even allowing all binary bracketings. Finiteness of the limiting rate for all possible certificates is open.
