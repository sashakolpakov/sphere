# Exact symmetric sphere sums along prime-power block systems

Fix the reflections \(a(i)=-i,\ b(i)=1-i\) on \(n=p^s\) sheets, for an odd prime \(p\) and \(s\ge2\). Allow every third permutation \(x\). Set \(\delta=ab,\ y=ax\), and define \(P_n(u)\) as the number of noncrossing permutations in the \(\delta\)-order with \(u\) cycles for which \(\langle\delta,y\rangle\) is primitive. The base case is the Narayana distribution
\[
 P_p(u)=N_p(u),\qquad N_n(u)=\frac1n\binom nu\binom n{u-1}.
\]
The whole distribution is determined by downward recursion over the proper prime-power quotients:
\[
 P_n(v)=N_n(v)-
 \sum_{\substack{d=p^i,\ 1\le i<s\\b=n/d}}
 \ \sum_{u=1}^d P_d(u)\,R_{d,b}(u,v),
\quad
 R_{d,b}(u,bu-k)=
 \frac1b\binom{bu}{k}\binom{b(d+1-u)}{b-1-k}
\]
for \(0\le k<b\), with other entries zero.

For every such \(n>9\) the exact number with full symmetric monodromy and sphere output is
\[
 \sum_{\substack{1\le v\le n\\(n-1)/2\ \mathrm{odd}\ \text{or}\ n-v\ \mathrm{odd}}}
 P_n(v).
\]
Its denominator in the original named conjugator experiment is \(n!\), and exactly \(\operatorname{Cat}_n\) choices give a sphere before imposing full image. The retained pair has trivial centralizer. The recurrence uses integer arithmetic and no recognition oracle.

## Why the block counts do not double count

Spherehood for this pair means precisely that \(y\) is noncrossing. The full cycle forces every invariant system of \(d\) blocks to equal the residue classes modulo \(d\). The reflection preserves all these partitions. Thus \(\langle a,b,x\rangle\) and \(\langle\delta,y\rangle\) are primitive on exactly the same pages. For an imprimitive page, choose the **smallest** \(d>1\) for which the residue partition is invariant. Its action on those \(d\) blocks is primitive: any proper invariant system downstairs would pull back to a smaller one upstairs. Conversely a refinement of a primitive intermediate on \(d\) blocks cannot preserve a smaller proper modulus. In prime-power degree every smaller divisor divides \(d\), so its preservation upstairs would descend. Each discarded page is counted exactly once.

For a primitive page \((y,y^{-1}\delta,\delta^{-1})\) is an indecomposable polynomial branch-cycle system. In odd composite prime-power degree \(n>9\), Müller's list forces its group to contain \(A_n\). The cyclic and dihedral primitive families have prime degree, and the only exceptional odd composite prime-power degree on his list is 9. Adjoining \(a\) preserves \(A_n\). The full image is \(S_n\) exactly when \(a\) or \(y\) is odd, giving the parity restriction in the formula. The [prime-degree proof](exact-symmetric-monodromy-over-an-odd-prime-reflection-pair.md) explains the branch-cycle realization. [Müller, §2](https://ypfmde.github.io/Papers/mon.pdf)

## Refinements with a specified number of cycles

A rooted two-meridian disk action of degree \(d\) corresponds to a named noncrossing page on \(d\) sheets: enumerate the sheets from the root by its full boundary product. An intermediate page with \(u\) cycles of the first permutation and \(d+1-u\) cycles of the second has one lifted meridian per cycle. Its fibre refinement on \(b\) sheets is a rooted disk action of \(r=d+1\) meridians. This is the fixed-intermediate correspondence of the [disk refinement count](composition-and-fibre-products-in-the-unlink-disk-sector.md).

Weight a refinement meridian \(j\) by \(t_j^{\ell_j}\), where \(\ell_j=b-C(\sigma_j)\) is its transposition length. In the rooted incidence tree, a cycle of length \(l\) reached through a sheet gives an ordered list of \(l-1\) children, each charged \(t_j\). Write \(A\) for the series of a root sheet and \(B_j\) for a sheet reached through colour \(j\), with that colour unavailable. The ordered lists give \(A=z\prod_j(1-t_jB_j)^{-1}\) and \(B_j=A(1-t_jB_j)\), so
\[
 A=z\prod_{j=1}^r(1+t_j A).
\]
Lagrange inversion now gives \(\frac1b\prod_j\binom b{\ell_j}\) for specified lengths summing to \(b-1\). Aggregate the lengths on the \(u\) first-colour meridians, writing their total as \(k\). Summing by Vandermonde yields the stated \(R_{d,b}\). Each such lifted parent cycle splits into \(b-\ell_j\) cycles in the final permutation. The resulting first-colour cycle count is \(bu-k\). Taking two meridians in this calculation also gives the starting Narayana distribution.

The [verifier](verify_prime_power_noncrossing_sphere_sum.py) checks the entire fixed-divisor cycle distribution by direct enumeration at degrees 4, 6, 8, 9, 10 and 12. It also checks the minimum-divisor subtraction on the prime powers among them. For a degree having incomparable proper divisors, the converse in the minimum-divisor argument requires additional intersection data.

The exact symmetric contributions at 25 and 27 sheets are respectively 2,430,972,983,000 and 69,533,533,415,664.
