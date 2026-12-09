# Finite targets for the six simultaneous colour returns

For a closed oriented integral homology 3-sphere \(M\), put \(\Pi=\pi_1M\) and \(h_Q(M)=|\operatorname{Hom}(\Pi,Q)|\), counting actual homomorphisms. In its four-coloured graph this imposes every bicoloured face relation on the same edge labelling. The following target changes hold pointwise, hence on any prescribed profile.

## Central extensions preserve the count

Let \(P\) be the stable derived subgroup of a finite group \(Q\). Inclusion and projection give bijections
\[
 \operatorname{Hom}(\Pi,Q)\ \longleftarrow\ \operatorname{Hom}(\Pi,P)\
 \longrightarrow\ \operatorname{Hom}(\Pi,P/Z(P)).
\]
Every image of \(\Pi\) is perfect and lies in \(P\). More generally, for any central extension with abelian kernel \(A\), each map \(\Pi\to S\) to its quotient has a unique lift to its middle group \(E\). Indeed \(H_1(\Pi;\mathbb Z)=0\), and attaching cells of dimensions at least three to \(M\) to build a classifying space gives a surjection \(H_2(M;\mathbb Z)\to H_2(\Pi;\mathbb Z)\), so \(H_2(\Pi;\mathbb Z)=0\). Consequently \(H^2(\Pi;A)=H^1(\Pi;A)=0\) for the trivial action by the universal coefficient theorem. The obstruction to lifting lies in the former group, and the set of lifts is a torsor for the latter. When \(E\) is perfect, a lift of an epimorphism is onto since its image \(J\) satisfies \(JA=E\), whence \(E=[E,E]=[J,J]\le J\). The quotient \(P/Z(P)\) is centreless because an element central modulo \(Z(P)\) defines a homomorphism \(P\to Z(P)\) by commutation and \(P\) is perfect. Thus every finite target reduces to a centreless perfect one with the same count. [The central obstruction and lift torsor in the class-two case, Samperton–Weiß §1.3](https://arxiv.org/pdf/2602.02885#page=4)

For a mod-\(p\) homology sphere unique lifting still holds whenever \(A\) is a finite abelian \(p\)-group. Its degree-one and degree-two cohomology with coefficients in \(A\) vanish on \(M\) by induction on the order of \(A\) using the coefficient exact sequence. Passage to the classifying space preserves degree one and injects group cohomology into \(H^2(M;A)\). This assertion also applies when \(\Pi\) has nontrivial abelianization.

## Amplification by a noncentral abelian kernel

Let \(V\) be a finite vector space carrying a linear action of a finite group \(S\), and let \(k\ge1\). Lifts through the split extension \(V^k\rtimes S\to S\) are crossed homomorphisms in each coordinate. For \(V_\phi\) the module pulled back by \(\phi\), their number gives
\[
 h_{V^k\rtimes S}(M)=
 \sum_{\phi:\Pi\to S}
 \left(\frac{|V|}{|V^{\phi(\Pi)}|}\,
       |H^1(\Pi;V_\phi)|\right)^k .
\]
The displayed factor is the size of \(Z^1\), with \(|B^1|=|V|/|V^{\phi(\Pi)}|\). The trivial \(\phi\) contributes one. For example the regular permutation module over \(\mathbb F_p\) has fixed-space dimension \(|S|/|\phi(\Pi)|\) by its orbit decomposition. A nontrivial perfect image has order at least 60, giving \(h_{V^k\rtimes S}\ge1+(h_S-1)p^{59k|S|/60}\). The identity works in all characteristics and the crossed-homomorphism calculation allows arbitrary \(S\). Matei and Suciu's Theorem 3.4 expresses the lifting equations using one common twisted Fox matrix. Their later recursive enumeration of epimorphisms assumes a solvable target. [Matei–Suciu, §§1.4–1.6 and Theorem 3.4](https://arxiv.org/pdf/math/0405122#page=3)

For a prime power \(q\) put \(L=\mathrm{PSL}_2(q)\), \(V=\mathbb F_q^2\), and \(E_k=V^k\rtimes\mathrm{SL}_2(q)\) in the natural action. There is a unique lift \(\widetilde\phi\) of every \(\phi:\Pi\to L\). The stabilizer of a nonzero vector in the special linear group is unipotent abelian. Thus every nontrivial lifted image fixes no nonzero vector. Put \(d_\phi=\dim_{\mathbb F_q}H^1(\Pi;V_{\widetilde\phi})\). Then
\[
 h_{E_k}(M)=1+\sum_{\phi\ne1}q^{k(2+d_\phi)}
 \ \ge\ 1+(h_L(M)-1)q^{2k},\qquad |E_k|=|\mathrm{SL}_2(q)|q^{2k}.
\]
The gain is at least the entire kernel order for every nontrivial representation. It is exact when all the relevant twisted \(H^1\)'s vanish. For example take the Poincaré sphere and \(q=5\). Its group is \(\mathrm{SL}_2(5)\) and each nontrivial map to \(A_5\) is an epimorphism, with 120 choices. Each lift is an automorphism and sends the central involution to \(-I\). A crossed homomorphism on this source is a coboundary. First subtract a coboundary so its value on the involution is zero, using invertibility of \(I-(-I)\). Then commute any element with the involution to see its value is fixed by \(-I\), hence zero. The count is exactly \(1+120\cdot25^k\), and its \(j\)-th power on the connected sum of \(j\) copies. [Poincaré-sphere quotient calculation](simple-quotient-sphere-sieve.md)

In a finite ensemble \(\mathcal E\) of integral homology spheres counted with multiplicity, let \(Z_L=\#\{M\in\mathcal E:h_L(M)=1\}\). Then
\[
 0\le\sum_{M\in\mathcal E}h_{E_k}(M)^{-1}-Z_L
 \le (|\mathcal E|-Z_L)/(1+q^{2k}).
\]
When \(q^{2k}\ge|\mathcal E|\), flooring the sum gives the exact integer \(Z_L\). If \(L\) detects all nonspheres in this ensemble, the integer counts spheres. An exponential estimate requires bounding the sum under the actual coloured graph distribution. [Common detecting targets and size](simple-quotient-sphere-sieve.md)

## Primary-source scope of the shared relations

Boulatov's finite gauge-group formula (35) integrates a single set of oriented edge variables subject to every face-product equation. Equations (36)–(38) identify its reduced normalization with \(h_Q(M)\) and give its connected-sum multiplicativity. On the four-coloured graph with \(2n\) vertices, a root and spanning tree show that the unreduced count of flat edge labellings is \(|Q|^{2n-1} h_Q(M)\). Compressing one perfect matching beforehand gives \(|Q|^{n-1}h_Q(M)\), as in the constrained wreath calculation. Müller's unrestricted finite-wreath formula instead sums homomorphisms from the stabilizers before their six relations are imposed. These formulas leave unevaluated the reciprocal aggregate at a given size. [Boulatov, §3, equations (35)–(38)](https://arxiv.org/pdf/hep-th/9202074#page=10) · [Müller, Theorem 1](https://www.sciencedirect.com/science/article/pii/S0001870898918850)

For each fixed nonabelian finite simple \(S\), the full shared homomorphism count takes every value \(1+|\operatorname{Aut}S|u\) for integers \(0\le u\le\exp(cN^\eta)\) in one ten-integer profile on \(O(N)\) tetrahedra, for suitable \(c,\eta>0\) and all large \(N\). Apply the common-profile padding to the integral homology spheres of size at most \(N\) supplied by the parsimonious Kuperberg–Samperton construction, choosing a true sphere for \(u=0\). Each of the 63 proper-subset group types agrees across this whole set. Central target extensions retain exactly the same grid. This gives a pointwise separation of the joint and separate constraints. [Kuperberg–Samperton, Theorem 1.1 and equation (2)](https://arxiv.org/pdf/1707.03811#page=2) · [Grid size](simple-quotient-sphere-sieve.md#pointwise-polynomial-tests-with-a-fixed-simple-target) · [Common profile](proper-colour-return-quotients.md#one-common-profile-at-linear-size)
