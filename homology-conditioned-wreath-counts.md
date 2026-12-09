# Wreath-product counts restricted to integral homology spheres

For finite \(Q\), let \(\widetilde B_N(Q)=\sum_H|\operatorname{Hom}(\Pi_H,Q)|\), summing over **all** actual index-\(12N\) subgroups of the tetrahedral group \(\Gamma\) whose coset actions are free on the two finite factors. The link genera are unrestricted. Remove an open neighborhood of each vertex of the associated oriented tetrahedral gluing to obtain a compact connected orientable 3-manifold \(X_H\). It retracts onto the dual 2-skeleton: the dual graph has fundamental group \(H\), and the dual 2-cells attach along the edge-meridian words. Hence \(\Pi_H=H/\langle\!\langle w_c\rangle\!\rangle_H=\pi_1(X_H)\). The cones on positive-genus links would impose extra relations. Let \(I_N(Q)\) sum over the closed integral homology spheres. Thus \(I_N(1)\) counts rooted oriented integral homology spheres, and \(I_N(Q)/I_N(1)\), when defined, is their mean number of representations into \(Q\). [Edge words and wreath lifts](sphere-subgroup-upper-bound.md)

The unrestricted inputs \(\widetilde B_N(Q)\) use the same wreath disintegration and connected-component formula, omitting planarity everywhere. Write \(z(\sigma)\) for the number of cycles of the one fixed word \(p=b^{-1}t\). On regular fibres \(Q\) the permitted lifts are exactly those satisfying
\[
                   z(\widehat\sigma)=|Q|\,z(\sigma).
\]
Indeed, over a base cycle with return product \(h\in Q\), there are \(|Q|/\operatorname{ord}(h)\) cycles. Equality forces the return product to be the identity on every cycle. This argument applies at every link genus.

Equivalently, on \(W=Q\wr S_n\) use the class function \(|Q|^{-\#\mathrm{cycles}(\bar g)}\operatorname{Ind}_{S_n}^{W}1(g)\) at \(g=\widehat\sigma(p)\), with \(\bar g\) its projection to \(S_n\). The induced character counts fixed points in \(W/S_n\cong Q^n\). The fixed-tuple equations around a base cycle permit \(|Q|\) choices when its return product is trivial and zero choices otherwise. Thus the class function equals precisely the required zero-or-one indicator.

**Why mod-two homology imposes the manifold condition.** If \(H_1(X_H;\mathbb F_2)=0\), Poincaré–Lefschetz duality gives \(H_2(X_H,\partial X_H;\mathbb F_2)\cong H^1(X_H;\mathbb F_2)=0\). The long exact sequence of the pair now gives \(H_1(\partial X_H;\mathbb F_2)=0\). Each boundary component is a closed orientable surface and consequently a 2-sphere. Capping the components by balls recovers a closed triangulated manifold and preserves its fundamental group. Thus the first factor below simultaneously excludes positive-genus links and closed manifolds with nonzero mod-two homology. The condition \(\Pi_H=1\) on this full pool likewise suffices for the sphere condition, by capping and the Poincaré theorem.

**Finite reduction.** Put \(r=N+1\) and \(B=3^r\). For \(m\ge1\) define \(D_m=\prod_{p\mid m} C_p^{v_p(m)}\), with \(D_1=1\). The conditional sum \(I_N(Q)\) is a rational linear combination of
\[
 \widetilde B_N\bigl(Q\times C_2^j\times D_e\bigr),
       \qquad 0\le j\le N,\quad 1\le e\le B,\quad e\text{ odd}.
\]
There are at most \((N+1)3^{N+1}\) target types, each of order at most \(|Q|6^{N+1}\). These bounds describe the inputs to the reduction. Evaluating the constrained sums and controlling cancellations in an estimate are separate questions.

**Presentation size.** Every \(H\) in the full pool is free of rank \(r=N+1\), so every \(A=(\Pi_H)_{\rm ab}\) has at most \(r\) generators. For the orders needed below we only use the case \(H_1(X_H;\mathbb F_2)=0\), after capping its spherical boundary. In that closed manifold Euler characteristic gives \(E=N+V\). Collapse a maximal tree in the primal 1-skeleton to get an abelian presentation on \(E-V+1=r\) generators. Each oriented triangular face gives an integral relation row of \(\ell^1\)-norm at most three, including repeated edge occurrences. For the finite group \(A\) take any \(r\) linearly independent rows. Hadamard's inequality bounds their absolute determinant by \(3^r\). Their lattice lies in the full relation lattice, so \(|A|\) divides that determinant and is at most \(B\).

**Mod-two factor.** The number \(w=|\operatorname{Hom}(\Pi_H,C_2)|\) is \(2^b\) for some \(0\le b\le N\). Hence
\[
 J(w)=\prod_{s=1}^{N}\frac{2^s-w}{2^s-1}
     =\sum_{j=0}^{N}a_j w^j
\]
equals one exactly when \(A\) is finite of odd order, and vanishes otherwise. Its monomials count homomorphisms into \(C_2^j\). The sharp bound \(b\le N\) follows because the sum of all edge-meridian columns over \(\mathbb F_2\) is the nonzero all-ones vector. The projector has condition number \(\exp((\log2)N^2/2+O(N\log N))\). [Proof and positive determinant alternative](homology-projector-estimates.md)

**Odd-order factor.** For \(A\) finite of odd order \(\le B\), sum the Möbius function of the intervals \([K,A]\) in its subgroup lattice over all \(K\le A\). The sum equals one for \(A=1\) and zero otherwise. Each interval is the subgroup lattice of \(A/K\). For an abelian group \(D\), its bottom-to-top Möbius function \(\mu(D)\) vanishes unless each Sylow subgroup is elementary abelian. A Sylow subgroup \(C_p^a\) contributes \((-1)^a p^{\binom a2}\), and the contributions multiply. Quotients isomorphic to \(D_m\) occur with multiplicity \(|\operatorname{Epi}(A,D_m)|/|\operatorname{Aut}(D_m)|\). Thus the odd-order factor is
\[
 J_{\rm odd}(A)=\sum_{\substack{m\le B\\m\ {\rm odd}}}
       \frac{\mu(D_m)}{|\operatorname{Aut}D_m|}
                   |\operatorname{Epi}(A,D_m)|.
\]
The right-hand side is defined even for other finitely generated abelian \(A\), which the first factor discards. [P. Hall, *The Eulerian functions of a group*, Equation (2.7)](https://doi.org/10.1093/qmath/os-7.1.134)

For each \(m\), expand the epimorphism count as
\[
 |\operatorname{Epi}(A,D_m)|=
       \sum_{E\le D_m}\mu(D_m/E)|\operatorname{Hom}(A,E)|.
\]
Every \(E\le D_m\) has type \(D_e\) for \(e\mid m\). Its multiplicity is \(\prod_{p\mid m}{v_p(m)\brack v_p(e)}_p\), the product of the numbers of subspaces of the prescribed dimensions. Multiplying \(J(w)J_{\rm odd}(A)\) by \(|\operatorname{Hom}(\Pi_H,Q)|\) and summing over \(H\) proves the reduction and specifies every coefficient. Direct powers of \(Q\) give conditional moments. In particular substitute \(I_N(1),I_N(Q),I_N(Q^2)\) into the [two-moment upper bound](sphere-subgroup-upper-bound.md).

## Published estimates and their hypotheses

Adiprasito, Lackenby, Souto and Yashfe's Theorem 4 compares counts of combinatorially triangulated \(d\)-manifolds with vanishing first homology over a **fixed field** to counts of cubic graphs whose first homology is generated by cycles of length at most a constant \(L\). For \(d\ge3\) and \(L\) sufficiently large, the two cumulative counts bound one another after constant rescalings of size. Their Problem 3 states the corresponding graph counting question. The theorem leaves the growth rate open. An example with factorially many integral homology sphere triangulations would produce factorially many triangulations with vanishing first homology over every fixed field. In passing from generalized triangulations to simplicial triangulations, two barycentric subdivisions cost a constant factor in size and at most a constant multiplicity, as the original face dimensions propagate across tetrahedron facets. The individual Seifert examples invisible to any fixed finite target establish no such growth rate. [Adiprasito–Lackenby–Souto–Yashfe, Problem 3 and Theorem 4](https://arxiv.org/html/2509.06275v1#S1.SS1) · [Subdivision and recovery](sphere-reduction.md) · [Finite-target false positives](sphere-finite-quotients.md)

Sawin and Wood obtain a joint finite-quotient limit law for the Dunfield–Thurston model of random Heegaard splittings. For a finite set of primes \(S\), their Equation (1.4) gives the limiting probability that the entire pro-\(S\) completion is trivial. The abelian factors are \(\prod_{p\in S}\prod_{i\ge1}(1+p^{-i})^{-1}\); each nonabelian simple \(S\)-group \(G\) contributes \(\exp(-|H_2(G;\mathbb Z)|/|\operatorname{Out}G|)\). The limits take the random-walk length to infinity first, then Heegaard genus to infinity. These limits do not estimate the action-dependent quotients \(\Pi_H\) at fixed flag index \(12N\), or their restriction to integral homology spheres at that index. Müller's total wreath-representation formula omits the cusp restrictions and gives the same \(|Q|^{N+1}\) based representations of each free \(H\). The conditional counts still require estimates for the constrained sums in the finite reduction. [Sawin–Wood, Theorem 1.2 and Equation (1.4)](https://arxiv.org/pdf/2203.01140#page=3) · [Müller](https://doi.org/10.1006/aima.1998.1885)

For each **fixed** finite list of targets there are at least exponentially many false-positive triangulations cumulatively by size, even after imposing integral homology. Choose one of the aspherical integral homology 3-spheres with trivial image in every target in the list. Every triangulation of that fixed manifold passes the same tests, and the fixed-manifold triangulation count has an exponential lower bound. This supplies no superexponential lower bound. [Fixed target examples](sphere-finite-quotients.md) · [Adiprasito and coauthors, Remark 2](https://arxiv.org/html/2509.06275v1#S1.SS1)
