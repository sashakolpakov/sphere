# Limits of finite-quotient tests for the sphere condition

The subgroup dictionary gives Π_T = H/⟨⟨w_e⟩⟩. Finite quotients of Π_T supply necessary tests for the sphere condition. The following consequence of standard Seifert theory gives a quantitative limitation; historical priority is not claimed.

**Proposition.** For each integer B ≥ 3 there is a closed orientable aspherical integral homology 3-sphere M_B admitting a generalized triangulation with fewer than 14B tetrahedra such that every homomorphism π₁(M_B) → S_d is trivial for 2 ≤ d ≤ B. Its infinite fundamental group consequently has no proper subgroup of index at most B.

**Construction.** Bertrand's postulate gives primes B < p < 2B < q < 4B < r < 8B. Put (p₁,p₂,p₃) = (p,q,r) and P = pqr. Choose 0 < β_i < p_i with β_i(P/p_i) ≡ 1 modulo p_i. Then S = Σ_i β_i P/p_i is congruent to 1 modulo P, and t = (1−S)/P belongs to {−1,−2}.

Use the normalized Seifert data (S²; (p,β₁),(q,β₂),(r,β₃); t). With consistent orientations the fundamental group has generators x₁,x₂,x₃,h and relations: h is central, x_i raised to p_i equals h raised to −β_i, and x₁x₂x₃ = h^t. The determinant of the abelianized relation matrix has absolute value |P(t+Σ_i β_i/p_i)| = 1. The manifold is therefore an integral homology sphere. Its base orbifold is hyperbolic, so it is aspherical and its group is infinite. See [Wilkes, Section 2](https://link.springer.com/article/10.1007/s10711-016-0209-6) for the standard central-fibre presentation and orbifold quotient.

**Finite images.** Let Q be finite with gcd(P,|Q|)=1 and φ:π₁(M_B)→Q. Write z=φ(h) and choose a_i with a_i p_i ≡ 1 modulo |Q|. Lagrange's theorem gives φ(x_i)=φ(x_i)^(a_i p_i)=z^(−a_i β_i). Thus the image is cyclic, hence trivial since the source has zero abelianization. For Q=S_d with d≤B none of p,q,r divides d!, proving the assertion. A subgroup of index d>1 would supply a nontrivial transitive action.

**Tetrahedron bound.** If t=−2 reverse orientation, replacing β_i by p_i−β_i and t by −t−3=−1. All exceptional multiplicities exceed 3, so the exceptional Seifert families in Martelli–Petronio's Theorem 1.11 do not occur. That theorem gives Δ(M_B)=c(M_B)≤c₃(M_B)=Σ_i |p_i,β_i|≤p+q+r−3<14B. Their subtractive Euclidean complexity satisfies |p,q|≤p−1 for 0<q<p: every subtraction decreases the maximum positive entry until reaching (1,1). Complexity equals the minimum generalized tetrahedron count for this irreducible aspherical manifold. [Martelli–Petronio, Definition 1.3, Theorem 1.11, and introduction](https://arxiv.org/pdf/math/0303249).

The [arch construction](sphere-reduction.md#starting-from-generalized-face-pairings) makes the triangulation one-vertex with fewer than 28B+2 tetrahedra. This manifold-preserving operation does not require the input to be a sphere.

**Implication.** No fixed list of finite targets or fixed covering-degree cutoff replaces normal generation. There are arbitrarily large minimum tetrahedron counts N for which a nonspherical integral homology sphere has no nontrivial connected cover of degree at most N/14: the distinct prime exceptional multiplicities give infinitely many different manifolds, hence unbounded complexity. Integral homology together with the absence of covers up to a sublinear degree cutoff therefore cannot recognize S³.

This does not exclude polynomial-time sphere recognition by other methods or the use of these necessary tests in a counting proof. It provides no superexponential lower bound for sphere triangulations. The argument and the specialization of Martelli–Petronio's bound were independently checked within the project.
