# Counting independent registrations on three interval rails

Let \(b\) be the full numerical cycle on \(3L\) sites, with rails \(A,B,D\) given by residues \(0,1,2\) modulo three. Use the same partition into \(k\) consecutive intervals on each rail, with lengths \(\ell_j\) summing to \(L\). Let \(p\) be any length-preserving permutation of the interval names and \(q\) any length-preserving involution, allowing fixed intervals. Choose shifts modulo the respective lengths so that \(g_j+g_{qj}=1\bmod\ell_j\). Use
\[
 r(A_j,t)=(B_{pj},t+f_j),\qquad
 r(B_{pj},t)=(A_j,t+1-f_j),\qquad
 r(D_j,t)=(D_{qj},t+g_j).
\]
Thus \(r^2\) advances within each interval. Put \(E=b^{-3}r^2,\ C=b^{-1}r,\ a=CE^{-1}\). Use the point stabilizer of the two clocks with every \(a,C,E\)-return filled. These formulas extend the [mirrored-block construction](parity-of-mirrored-square-root-blocks.md) by independent registrations and arbitrary cycle type of \(p\).

**Theorem.** Suppose \(c(a)\le s\), \(\left|c(C)-(|E|+1)\right|\le s\), and the rational first Betti number of the filled stabilizer is at most \(d\). The number of named registrations obeying all three bounds is
\[
                         \exp(O(L))\,k^{O(1+s+d)}
\]
with absolute constants. Thus this sector has an exponential upper bound when \(s+d=O(L/\log(2+k))\). All three inequalities concern the actual permutations, with the full numerical wrap.

## Recovering the macro permutation

Set \(T:j\mapsto j+1\bmod k\) and \(u=p^{-1}q\). Read \(C^2\) on \(B\) and label a block \(j\) when its physical index there is \(pj\). If the numerical predecessor out of \(A_j\) wraps within the same interval, the next \(B\)-block is \(uj\). Call this reference successor \(F_0\). Mark the slot of phase \(f_j-1\) in block \(j\), and let \(h\) be the first return on the marks in \(F_0\). At this phase the intermediate \(A_j\)-position has phase zero. The actual numerical predecessor reaches the final position of \(D_{j-1}\), replacing the outgoing arrow of mark \(j\) by the old outgoing arrow of mark \(j-1\). All other arrows are untouched. Therefore the actual first return is \(hT^{-1}\). Entering any final \(D\)-site requires precisely this passage from a mark.

There are at most \(2k+c(a)\) \(C\)-cycles disjoint from all marks. A cycle through a final \(D\)-site already meets a mark. The remaining cycles either use a final \(A\)- or \(B\)-site, of which there are \(2k\) altogether, or avoid every moved point of \(E\) and persist verbatim in \(a\). Since \(|E|=3k-3\), the hypotheses force
\[
                c(hT^{-1})\ge k-2-2s.
\]
Put \(t=2+2s\). The transposition distance from \(h\) to \(T\) is at most \(t\). This gives at most \((1+k^2)^t\) choices for \(h\), and \(c(h)\le t+1\).

The mark at \(j\) reaches \(hj\) after \(e_j\ge1\) steps of \(F_0\), each advancing one macro along \(u\). The paths from mark to next mark partition the cycles that meet the marked slots. Thus \(\sum_j e_j\le L\) and \(hj=u^{e_j}j\). All \(e_j\)'s together have at most \(\binom{L}{k}\) choices. Group the at most \(t+1\) \(h\)-cycles into \(u\)-cycles. Within each group the length of its \(u\)-cycle is already known as the sum of the lengths of its \(h\)-cycles. Specify the location, in a cyclic array of that length, of one representative of each \(h\)-cycle. The increments \(e_j\) now place every other name in its position by walking \(h\). This determines \(u\) uniquely for every consistent record. Grouping and specifying positions costs at most \(k^{2c(h)}\) choices, using \(k\ge2\). The one-block case has at most \(L^2\) choices of shifts.

## The flow on the other registration

Write \(m\) for the number of transposed pairs in \(q\) and \(o\) for the number of orbits of \(\langle p,q\rangle=\langle u,q\rangle\). Give an \(r\)-step out of \(D_j\) value \(w_j\) constant over its interval, with \(w_{qj}=-w_j\). Give an \(r\)-step out of \(A_j\) value \(z_j=w_{u^{-1}j}=-w_{pj}\), and its return out of \(B_{pj}\) value \(-z_j\). Set the \(b\)-step values to zero. Every \(r^2,E\)-step is neutral. Distinct rational choices of \(w\) give distinct based characters before the remaining fillings, since \(b\) is full.

An actual two-step \(C\)-path from \(B\)-block \(j\) reaches \(B\)-block \(uv\), where \(v=j\) or \(j-1\) at the wrap. Its value is \(-z_j+w_v=z_{uv}-z_j\). Thus every \(B,D\)-return telescopes exactly. On \(A\) the macro successor is \(p\), so the remaining \(C\)-returns vanish as soon as the sum of \(w_j\) around each \(p\)-cycle vanishes. Those equations are the signed vertex incidences of the graph on the \(p\)-cycles, with one edge for each \(q\)-pair and \(o\) components. The space of \(w\)'s has dimension \(m-c(p)+o\). The \(c(a)\) separate \(a\)-returns impose at most as many further linear conditions. Hence
\[
                    m-c(uq)+o=m-c(p)+o\le s+d,
\]
where \(p^{-1}=uq\).

At fixed \(u\), this is exactly the [forest defect for a partial matching on a prescribed permutation](the-flow-quotient-of-permutation-square-root-registrations.md#the-exact-number-of-exceptional-transpositions-needed-for-a-forest). Choose at most \(s+d\) exceptional \(q\)-pairs by a bitmap and a matching of their endpoints. All remaining pairs are noncrossing in the cycles of the resulting permutation and have a ternary code. This gives \(\exp(O(k))k^{s+d}\) possible \(q\)'s, and \(p=q u^{-1}\) is determined. Finally the interval lengths are a composition of \(L\), and each of the two phase arrays has at most \(\prod_j\ell_j\le 2^L\) possibilities. Combining the bounds proves the theorem.

[Literal macro jumps, signed wrap values, cycle counts and orbit-rank verification](verify_independent_three_rail_registrations.py)
