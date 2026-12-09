# Congruence quotients and the remaining primitive sphere subgroups

The natural alternating and symmetric actions left by the full sphere-counting reduction are noncongruence. More strongly, their point stabilizers are dense in their parents for the congruence topology. This holds for the algebraic Kleinian realization of every fixed \(G_L=[3,3,L]^+\), \(7\le L<\infty\), and for any finitely generated subgroup of \(\operatorname{PSL}_2(\overline{\mathbb Q})\). It requires neither arithmeticity nor strong approximation.

This extends the same composition-factor and maximality argument already recorded for the Borromean exterior group to all the parents in the present primitive reduction. The density mechanism is not a separate new discovery in this note. [Earlier Borromean calculation](borromean-congruence-covers.md)

Consequently the small congruence-subgroup counts of Lubotzky and collaborators control an explicitly countable subclass but cannot be substituted for the remaining all-subgroup estimate. The restriction here is to congruence quotients of the geometric representation; it is not a restriction on Müller-style enumeration of arbitrary permutation representations.

## The congruence topology being used

Let \(\Lambda\le\operatorname{PSL}_2(\overline{\mathbb Q})\) be finitely generated. Lift finitely many generators to determinant-one matrices and include the central element \(-I\). Their entries lie in a number field \(K\), with denominators supported on a finite set \(S\) of primes. The resulting group \(\widetilde\Lambda\le\operatorname{SL}_2(\mathcal O_K[S^{-1}])\) is the full inverse image of \(\Lambda\) in this central extension. For a nonzero ideal \(I\), reduction of \(\widetilde\Lambda\) modulo \(I\), followed by quotienting the image of its central kernel, defines a finite quotient of \(\Lambda\). A congruence subgroup contains a kernel of one of these maps. For \(X\le\Lambda\), use the restricted maps on \(X\).

The Coxeter groups in question admit such a realization. Their Lorentz reflection matrices have algebraic entries in the basis given by their Gram matrix. Passage to the spin double cover gives algebraic lifts of the finitely many orientation-preserving generators. Only finitely many denominators then occur. The particular number field need not be the invariant trace field.

## Finite congruence images exclude \(A_m\), \(m\ge7\), as a composition factor

Every subgroup of every finite group
\[
            \operatorname{SL}_2(\mathcal O_K[S^{-1}]/I)
\]
has nonabelian simple composition factors only of the forms \(A_5\) and \(\operatorname{PSL}_2(q)\). To see this, use the Chinese remainder decomposition over prime powers. In each local factor the kernel of reduction to the residue field is a \(p\)-group. Modding out its intersection with the subgroup leaves a subgroup of \(\operatorname{SL}_2(\mathbb F_q)\). Its central kernel is solvable. Dickson's classification in \(\operatorname{PSL}_2(\mathbb F_q)\) lists solvable subgroups, \(A_5\), and subfield groups of type \(\operatorname{PSL}_2\) or \(\operatorname{PGL}_2\). For a subgroup of a product, projection to one factor and its kernel give induction on the number of factors. Taking a quotient cannot introduce new composition factors. [Dickson's classification, Guralnick–Zieve, Appendix A, Theorem A.1](https://annals.math.princeton.edu/wp-content/uploads/annals-v172-n2-p11-p.pdf#page=41)

No \(A_m\), \(m\ge7\), is isomorphic to any \(\operatorname{PSL}_2(q)\). One direct check avoids exceptional-isomorphism conventions. The centralizer of \((12)(34)\) in \(A_7\) contains \(V_4\times C_3\). An involution centralizer in \(\operatorname{PSL}_2(q)\) is dihedral for odd \(q\), and elementary abelian of exponent two for even \(q\); neither contains that abelian group. Thus \(A_7\) cannot embed in \(\operatorname{PSL}_2(q)\), and neither can any \(A_m\), \(m\ge7\). The low-degree coincidences involving \(A_5\) and \(A_6\) do not enter the claim.

## Noncongruence and density for a primitive point stabilizer

Suppose \(J\le X\le\Lambda\), \([X:J]=m\ge7\), and the coset action
\[
                  \rho:X\longrightarrow S_m
\]
has image \(A_m\) or \(S_m\) in its natural action. Put \(C=\operatorname{core}_X(J)\).

If \(C\) were congruence, \(X/C\) would be a quotient of a finite congruence image. It has composition factor \(A_m\), contradicting the preceding calculation. If \(J\) were congruence, it would contain a principal congruence kernel normal in \(X\); its core would contain the same kernel. Hence both \(C\) and \(J\) are noncongruence.

Now let \(\pi\) be any finite congruence quotient of \(X\). The group
\[
                         \pi^{-1}(\pi(J))
\]
is an intermediate group containing \(J\), and is congruence. Primitivity makes \(J\) maximal in \(X\). The intermediate group cannot equal \(J\), by noncongruence, so it equals \(X\). Therefore
\[
                         \boxed{\pi(J)=\pi(X)}
\]
for every such quotient. Equivalently the closure of \(J\) is all of the congruence completion of \(X\). The statement concerns the actual embedded point subgroup and does not replace it with its normal core.

In particular, every degree-\(m\ge7\) step remaining in the [one-boundary sphere criterion](one-boundary-sphere-tower-target.md) is congruence dense in its parent. This conclusion does not use the sphere condition; it follows already from the natural primitive image. Sphere topology must distinguish subgroups that these congruence images do not distinguish.

## An elementary exponential count for the congruence subclass

There is a constant \(C_\Lambda\) such that the number of actual congruence subgroups of index \(n\) in \(\Lambda\) is at most \(\exp(C_\Lambda n)\).

Take a chain from \(\Lambda\) to such a subgroup in which each step is maximal. Every intermediate group is congruence. At a step of degree \(m\), its core is congruence relative to its parent, so the primitive image cannot be natural \(A_m\) or \(S_m\) when \(m\ge7\). The previously used primitive-group estimates give at most \(m^{O(\log m)}\) conjugacy classes of the other primitive images and order at most \(4^m\). If the parent's ambient index is \(a\), Schreier gives \(O_\Lambda(a)\) generators. Counting their images and a distinguished sheet therefore bounds the actual choices for this step by \(\exp(O_\Lambda(am))\). Degrees at most six satisfy the same estimate directly. [Primitive-action estimates and their sources](sphere-subgroup-towers.md)

Along the chain the accumulated indices at least double, so their sum is at most \(2n\). The possible sequences of step degrees cost at most \(n^{O(\log n)}=\exp(O(n))\). Multiplication and summation give the bound. No torsion-generation or boundary restriction is needed. This estimate is deliberately coarse; in arithmetic cases much stronger congruence counts are known.

## The arithmetic quotient singled out by the boundary calculation

For the ambient parent \(G_L\), sufficiently small adjoint cohomology forces the boundary divisor signature \((2,3,6)\). In the exact range the action factors through \(G_6=[3,3,6]^+\). The boundary proof also identifies the eligible one-vertex sphere outputs: exactly two edges have degree three, all other edges have degree six, and the double branched along the two resulting order-two arcs is a one-cusped manifold tiled by regular ideal tetrahedra. [Exact hypotheses and proof](adjoint-boundary-singular-graphs.md#the-ambient-parent)

This quotient is arithmetic: \(\operatorname{PSL}_2(\mathbb Z[e^{2\pi i/3}])\) has index two in \(G_6\). [Milea–Shelley–Weissman, Theorem 3](https://www.pnas.org/doi/pdf/10.1073/pnas.1809537115#page=2)

For the determinant-one arithmetic group, Goldfeld–Lubotzky–Pyber prove unconditionally that
\[
 \log C_{\le n}\!\left(\operatorname{SL}_2(\mathbb Z[e^{2\pi i/3}])\right)
 \sim \frac{3-2\sqrt2}{4}\,\frac{(\log n)^2}{\log\log n},
\]
where \(C_{\le n}\) counts congruence subgroups of index at most \(n\). Their Theorems 3 and 4 apply because the number field is abelian over \(\mathbb Q\). In particular this is subexponential in \(n\). [Goldfeld–Lubotzky–Pyber, Theorems 3–4](https://www.math.columbia.edu/~goldfeld/Goldfeld-Lubotzky-Pyber.pdf#page=2)

The same subexponential upper bound, with an unspecified constant in the logarithm, holds for congruence subgroups of \(G_6\): intersect with its normal index-two Bianchi subgroup, lift to \(\operatorname{SL}_2\), and observe that at most \(2n+1\) overgroups can have a fixed intersection of index at most \(n\). Such an overgroup is either the intersection itself or is determined by one outer coset modulo it. Use the congruence topology induced by this arithmetic realization.

Nevertheless a natural alternating or symmetric step of degree at least seven in this very arithmetic quotient is again congruence dense. Arithmeticity therefore does not remove the outstanding noncongruence sphere-cover count. The useful remaining targets are the full permutation-action count with actual torsion generation, and the ordinary one-cusped cover counts identified by the branched double, rather than the congruence counts alone.
