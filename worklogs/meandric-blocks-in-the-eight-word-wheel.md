# Meandric blocks in the eight-word mother quotient

Let \(P_m\) be the maximal-subgroup count in the [eight-word wheel](eight-wheel-words-for-the-mother-group-sphere-count.md). Thus \(L\) is a full cycle, the four permutations generate \(S_m\), and their eight families of first returns normally generate the point stabilizer. Then
\[
                    \liminf_{m\to\infty}P_m^{1/m}>46.6334.
\]
The exponent is per sheet of the rank-four quotient. Its standard transfer uses eight tetrahedra per sheet.

Write \(M_j\) for the number of ordered pairs of noncrossing perfect matchings on \(2j\) linearly numbered points whose union has one alternating cycle. Its exponential rate \(\mu=\lim_j M_j^{1/j}\) satisfies \(\mu\ge11.380\). [Albert and Paterson, Theorem 1.1](https://fpsac-archive.github.io/FPSAC04/papers.pdf#page=48)

## Counting the inputs

Fix a full numerical clock on \(j\) sites. The noncrossing permutations \(A\le L\) correspond to noncrossing perfect matchings on the doubled order \(1^-,1^+,2^-,2^+,\ldots,j^-,j^+\): match \(i^+\) to \(A(i)^-\). Consecutive visits to a block of a noncrossing partition give its permutation cycle in numerical order. Conversely contracting each doubled site recovers disjoint blocks, their induced numerical orders, and hence the unique inverse permutation. Under a second matching \(C\), starting at a plus site, crossing first by \(C\) and back by \(A\) advances by \(A^{-1}C\). Consequently there are exactly \(M_j\) pairs for which this relative permutation is a full cycle. Each has exactly \(\operatorname{Cat}(j)\) choices of \(D=B^{-1}\) in the absolute-order geodesic interval \([A,C]\). All pass the wheel test by the [zero-rank registration formula](planar-rotations-and-three-registration-counts-for-the-wheel.md#an-explicit-free-group-on-the-missing-registrations).

Take any noncrossing partition of the numerical sites. On each block of size \(j\), independently make one of the preceding \(w_j=M_j\operatorname{Cat}(j)\) choices in its induced order. Form \(A,C,D\) by disjoint union. Both prefixes are still noncrossing, and the distance equalities giving \(D\in[A,C]\) add across the blocks. The cycle supports of \(A^{-1}C\) recover the entire partition, including its singleton blocks. The site orders then recover the three choices on each block. In particular there is no division by a permutation of equal-size blocks.

Let \(f_m\) count these numerical triples, including \(f_0=1\). The block containing the first site leaves one independent interval after each of its sites, giving
\[
 W(t)=\sum_{j\ge1}w_jt^j,\qquad F(x)=\sum_{m\ge0}f_mx^m=1+W(xF(x)).
\]
Concatenation makes \(f_m\) supermultiplicative. Its finite exponential rate \(\lambda\) is bounded above by 64 from the two Catalan prefix counts and the bound \(\prod\operatorname{Cat}(|C_i|)\le4^m\) for the geodesic choices.

The radius of \(W\) is \(1/(4\mu)\). In fact
\[
                 \lambda=\inf_{0<t<1/(4\mu)}\frac{1+W(t)}{t}.
\]
For such \(t\), iterating the series equation at \(x=t/(1+W(t))\) from the constant 1 gives partial heights bounded by \(1+W(t)\). Conversely, a positive \(x\) inside the convergence disk of \(F\) gives \(t=xF(x)\) with \(W(t)<\infty\) and the same equality. A convergent endpoint is obtained as the limit from below. These observations identify the radius of \(F\), and supermultiplicativity gives the ordinary growth limit.

The first four weights are \(1,4,40,588\), from \(M_1,M_2,M_3,M_4=1,2,8,42\). Thus the infimum is at least the infimum of
\[
              t^{-1}+1+4t+40t^2+588t^3
\]
on \(0<t\le1/45.52\). The derivative is strictly negative there (multiply by \(t^2\) and check the increasing positive part at the endpoint). The value at \(1/45.52\) exceeds \(46.6334118\).

## Keeping the full symmetric image

Fix a block length \(q\ge2\) and an odd prime \(p>q\). On the first \(p\) consecutive sites put the full forward \(p\)-cycle in \(C\), fixing these sites in \(A,D\). Put arbitrary triples counted by \(f_q\) on consecutive intervals of length \(q\) in the remaining region, reserving the last two sites with fewer than \(q\) further leftovers fixed. At the last pair use a transposition or the identity in \(C\) to make \(C\) odd, and keep \(A,D\) fixed there. The markers preserve both prefix conditions and \(D\in[A,C]\). The unique \(p\)-cycle of \(C\) pins the numerical origin when \(m>p+2\), since its support is a specified proper consecutive interval. The fixed interval boundaries then recover every interior choice.

A power of \(C\) isolates the forward \(p\)-cycle: use a multiple of \(\operatorname{lcm}(1,\ldots,q)\) congruent to 1 modulo \(p\). Its product with its inverse translate by one is a three-cycle supported on \(0,1,p\) in zero-based notation. The clock translates of this triple generate the alternating group, by the connected-triple argument in the [wheel construction](eight-wheel-words-for-the-mother-group-sphere-count.md#a-positive-stock-of-maximal-subgroups-at-every-index). Odd \(C\) gives the symmetric group. Hence for all sufficiently large \(m\),
\[
                 P_m\ge f_q^{\lfloor(m-p-2)/q\rfloor}.
\]
Taking the lower \(m\)-th root limit and then \(q\to\infty\) gives \(\liminf P_m^{1/m}\ge\lambda\).

A direct permutation calculation through five sites gives \(f_1,\ldots,f_5=1,5,53,805,15345\), agreeing with the series equation. The independent eight-word Schreier presentation eliminated all generators on every one of the 864 inputs through four sites. The four-term numerical lower estimate above is exactly \(429540377809/9211000450\).
