# One deferred mate gives factorially many finite cyclic height groups

For every sufficiently large odd \(h\) there are at least \(h!\exp(-O(h))\) distinct numerical matchings on \(2h\) sites with a single nested sequence of odd-phase comparisons whose exact native height group is finite cyclic. Only one mate needs to be deferred while all other pairs are added consecutively. The quadratic column budget for the full comparisons gives no superexponential lower bound in the number of tetrahedra. The following gives the exact group calculation, the inverse count, and a restriction on attempts to shorten its split rows.

Use \(P\) for numerical cyclic order, \(M\) for the matching and \(Q=MPM\). The two orders on an active set \(S\) are their first returns \(P_S,Q_S\). An orbit of \(H_S=Q_S^{-1}P_S\) has word \(\prod x_i x_{P_S i}^{-1}\) and \(x_{Mi}=x_i^{-1}\) by the early native mate rows. We construct supports in increasing order, and use their reversals for the decreasing physical comparison schedule. Select the origin so one site in the smallest support receives the final comparison. [Phase realization, inverse and cost](reading-a-matching-on-one-odd-phase-of-two-full-clocks.md) · [Single-endpoint word calculation](inserting-one-mate-pair-in-two-full-clocks.md)

## One full live return

Distinguish an ordered mate pair \(u,v\). Keep \(u\) live and postpone \(v\) until the final comparison. At an intermediate stage there are \(k\) other pairs. Call these pairs the core. Write \(P_0,Q_0,H_0\) for the restricted core orders and the return. Maintain both conditions:

1. The core has a single alternating component for \(M\) and \(P_0^{-1}MP_0\). Its two \(H_0\)-cycles are \(O,MO\).
2. On adding \(u\) alone, the live return \(H\) is one full cycle.

Start with \(P=(r,s,u,v)\), \(Mr=s,\ Mu=v\). The acquisition order \(u,r,s\) first gives \(x_r=x_u\) and then adds no relation. It has both required properties. Arbitrarily large fixed seeds can be produced by putting consecutive new mates into an old gap containing neither \(u\) nor \(v\), starting with the gap after \(r\). In both the core and the live permutations this inserts the two fresh sites without changing the number of cycles: if the new local orders are \(i,r',s',P i\) and \(Mi,s',r',QMi\), the final return inserts \(s'\) after \(i\) and \(r'\) just before \(Mi\). Since the old live return is full, insertion of \(r'\) alone first splits it and insertion of \(s'\) then merges it again. After this and every subsequent step below, the exact live group is freely cyclic on \(x_u\). Indeed the first split gives one relation solving for \(x_{r'}\) in older letters. The second insertion adds no relation and \(x_{s'}=x_{r'}^{-1}\). Every height has odd exponent in \(x_u\) by the homomorphism sending all heights to the nonidentity of \(C_2\).

## Branching while preserving the one-face condition

After removing \(u,v\), suppose \(u\) belongs to the gap after \(p\) and \(v\) to the gap after \(l\) of \(P_0\). The gap of \(u\) in \(Q_0\) follows \(Ml\). Because insertion of \(u\) merges the two old halves, \(p,l\) lie in the same \(H_0\)-cycle, which we name \(O\). This description also holds when both are in the same gap. In cyclic notation the full live return has the three consecutive parts

\[
  H_0p,\ldots,p\ ;\qquad Ml,MH_0^{-1}l,\ldots,MH_0l\ ;\qquad u .
\]

This follows directly from \(MH_0M=H_0^{-1}\) and the two arrows modified by the insertion. Choose distinct gaps \(i,j\) on \(O\) away from \(p,l\). Add \(r'\) after \(i\) and its mate \(s'\) after \(j\). The corresponding \(Q\) gaps are after \(Mj,Mi\). The first site always splits the live full cycle. Its two cut points on that old cycle are \(i,MH_0j\), and those for its mate are \(j,MH_0 i\). These four cut points are distinct. The second move merges exactly when the chords between the two respective pairs of cut points alternate: after the first split the two open arcs become separate cycles.

The order of \(i,j\) on the first part is their forward order on \(O\), cut after \(p\). The second list is \(Ml,MH_0^{-1}l,\ldots,MH_0l\). Its slots \(MH_0z\) therefore occur in reverse \(O\)-order starting at \(z=H_0^{-1}l\). Removing \(p,l\) from the cyclic list on \(O\) clears both order cuts. This leaves at most two intervals of total length at least \(k-2\), on each of which the two lists give opposite linear orders on \(z\). For the two second-part endpoints \(MH_0j,MH_0i\), the names are interchanged. Whenever \(i,j\) are distinct in the same interval, both orders agree and the chords alternate. These choices keep the live return full. On the core alone the two old gaps are in the same \(H_0\)-half, so the new core again has one alternating component by the single-pair table. In particular there are at least \(c k^2\) ordered placements preserving the invariant for all large \(k\), uniformly in the input.

Root the numerical order at the buffer \(u\). From a child, identifying the directed new pair recovers the parent by deletion, including the two old gaps that produced it. There are at most \(2(k+1)\) possibilities for that directed data pair. Iteration therefore gives \(h!\exp(-O(h))\) distinct rooted matchings, including the buffer pair. Forgetting the buffer marks and numeric origin costs only a polynomial. The earlier physical mate returns read the matching directly, independently of the subsequent choice of history.

## The final cyclic quotient is finite for odd \(h\)

At the end insert \(v\). This splits the live full cycle, so the final mate-closed return has two cycles, giving mutually inverse cyclic rows. Call one half \(O'\). Both \(O'\) and \(PO'\) meet each final \(M\)-pair exactly once. For the latter this holds because \(O'\) is a transversal of both \(M\) and \(P^{-1}MP\). Each pair on which these two transversals disagree contributes twice an odd exponent, up to sign, to the relator in \(x_u\). Every other pair contributes zero. Thus the exponent is \(2s\bmod 4\) with \(s=|O'\setminus PO'|\).

Put \(L=P^{-1}MP,\ H'=ML\). Define \(U(i)=i,\ U(Mi)=M(H')^{-1}i\) for \(i\in O'\). Since \(L i=M H'i\), we have \(ULU^{-1}=M\). The sign of \(U\) is \((-1)^{h-1}\), because \(H'\) is full on \(O'\). The permutation \(PU^{-1}\) centralizes \(M\); it flips exactly \(s\) of the oriented pairs relative to \(O'\), and permutations of whole pairs have even sign. Since the full \(2h\)-cycle \(P\) is odd, this gives \(s\equiv h\pmod 2\). At each odd \(h\) the only final relator has exponent \(2\bmod4\). Its group is finite cyclic of even order.

## What direct daughter lengths cost

Each first split in the branching construction uses one cut point in \(O\) and one in \(MO\). Thus each of its two daughters passes one of the two boundaries between the halves on the full live cycle. If the shorter daughter has at most \(b\) active factors, its two cut points are within \(b+1\) positions of one of those boundaries. Given the old chart there are \(O((b+1)^2)\) possible ordered placements with that property. The whole history can consequently be described in \(O(k+\sum b)\) bits, by recording the chosen boundary and the two distances at each insertion. Large branches in this construction necessarily use longer daughters in the live active order, unless physical erasures or comparisons beyond this accounting compress those arcs. Keeping \(O(h)\) complete comparisons gives \(O(h^2)\) columns. A sub-\(h\log h\) material bound for a factorial stock would suffice.

The long prefix in the daughter containing \(u\) has an explicit middle word. Write \(F_z=x_z x_{P_0z}^{-1}\) and let \(D_{ab}\) multiply the \(F\)'s on \(O\) from \(a\) up to \(b\), excluding \(b\) and without another winding. Away from the two seams its daughter beginning at \(i\) is

\[
      x_i x_{r'}^{-1}\,x_j^{-1}D_{l,j}^{-1}
         \bigl(x_l x_u x_{P_0p}^{-1}\bigr)D_{H_0p,i}.
\]

In fact the mate factor at \(MH_0z\) is \(x_{H_0z}^{-1}F_z^{-1}x_z\), so the whole reversed mate portion telescopes from \(Mj\) through \(MH_0l\). The next site is \(u\), followed by the initial portion of \(O\). Even when \(l=H_0p\), the displayed middle element has odd parity. Deletion of that element as an identity is unavailable in the preceding native group.

The [integer verifier](verify_deferred_mate_clock.py) constructs 32 growing charts and computes every split height directly on the two true first-return orders. Its 1,408 stages check interlacing against the literal small charts and validate the exponent congruence at each size through 46 total pairs.

## A single persistent even anchor gives trivial group

There is a stronger variant inside the same phase realization. Use only the odd phase-one sites for the core, together with the even phase-zero site \(E_s\) at a distinguished numerical index \(s\). For example, with four phases, first use the all-even mask to equate even heights, then keep the phase-zero sites and add all phase-one sites for the mate comparisons. Close all phase-zero sites except \(E_s\) and use a decreasing sequence of odd supports ending at \(E_s\). This uses only one interval per site. Take \(E_s\) as final positive site so the common height is pinned to one. The retained owner comparison already gives all mate inversions and reads the numerical matching. No other work phase is needed.

In the increasing construction add pairs on a single alternating component as above, starting at \(E_s\) alone. At the first pair choose \(s\) as one of its odd numerical indices and keep that core index at subsequent stages. The restricted \(P\)-roster places \(E_s\) immediately before the odd site \(s\). The other roster \(Q\) places it immediately before \(Ms\): the phase successor in the inverse \(A\)-clock from \((s,0)\) is \((Ms,1)\). Thus the two anchor gaps follow \(p=P_0^{-1}s\) and \(Mp\) respectively. The anchor merges the two halves for every single-component core, so the live return is always full. Every insertion at distinct \(i,j\) in one half away from the anchor cuts works as before; it gives a split followed by a merge. In this case one can use the half containing \(p\) and every two distinct slots in that half other than \(p\), since the two linear order cuts coincide after deleting \(p\). Repeated same-gap additions initialize arbitrarily large fixed seeds. The first fresh odd height at each stage is solved in the prior heights and the second is its inverse. Induction from the pinned even anchor gives the trivial group at every size. This produces factorially many recoverable sphere comparisons at the established quadratic cost.

The group word on an anchored daughter is shorter than in the deferred odd construction. Here \(l=p\) and \(x_{E_s}=1\); tracing the companion arc gives the middle element \(F_p\). For \(i,j\ne p\) in the half containing \(p\), the formula hence becomes

\[
       x_i x_{r'}^{-1}x_j^{-1}
              D_{H_0p,j}^{-1}D_{H_0p,i}.
\]

The shared prefix cancels in this height word. When \(j=H_0i\) without crossing the cut, it is cyclically just \(x_{r'}^{-1}x_j^{-1}x_{P_0i}\). This is an algebraic identity after mate inversions and the neutral-letter substitutions. The corresponding daughter in the native occurrence table can still traverse a long arc through the anchor. Recovering its chronological position and preserving a short physical certificate for the cancellations are additional requirements for an improved size estimate.
