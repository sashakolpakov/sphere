# Finite conjugation orbits of odd powers certify sphere pairings

Let \(P=P_h\) be the [signed edge-pairing presentation](pairing-the-edges-of-one-plane-map-in-the-universal-commutator-sum.md), let \(\epsilon:P\to C_2\) be parity, and put \(Q=\ker\epsilon\). Define \(u\sim v\) when \(u^a=v^b\) for some nonzero odd integers \(a,b\). This is a conjugation-invariant equivalence relation, since two such comparisons can be joined by raising the equalities to odd powers. It preserves parity.

**Theorem.** The pairing gives a sphere if and only if both of these conditions hold.

1. \(H_1(Q;\mathbb F_2)=0\).
2. The conjugation action of \(P\) on odd-power equivalence classes has a finite orbit containing an odd word.

The first condition is available from [two binary systems in the half presentation](odd-central-elements-and-two-block-tests-in-the-pairing-sum.md). For the second, one can give words \(u_1,\ldots,u_k\), at least one odd, and for each named generator \(s\) a permutation \(\sigma_s\) and identities
\[
 s u_i^{a_{s,i}}s^{-1}=u_{\sigma_s(i)}^{b_{s,i}},
 \qquad a_{s,i},b_{s,i}\text{ odd}.
\]
The permutations can act transitively or imprimitively and the exponents can vary independently. The identities refer to words in the actual presented group. A finite orbit of classes conversely gives such a list by choosing representatives.

## The infinite alternative under the binary condition

We first prove that if the binary condition holds and \(Q\ne1\), then \(Q\) is acylindrically hyperbolic and its largest finite normal subgroup is trivial. As in the [parity-kernel theorem](the-even-subgroup-and-two-fixed-vertices-of-an-edge-pairing.md), the actual native group is \(Q\), the binary condition gives a closed orientable rational homology sphere \(M\), and its chamber involution has degree \(-1\). The [finite-target theorem](the-even-subgroup-and-two-fixed-vertices-of-an-edge-pairing.md#why-the-even-subgroup-cannot-be-finite-and-nontrivial) and the [binary virtually solvable test](a-binary-sphere-test-for-virtually-solvable-pairings.md) exclude finite and virtually polycyclic nontrivial \(Q\).

Apply the corrected 3-manifold group trichotomy. The remaining alternative to the claimed one gives an infinite cyclic normal subgroup \(Z\) such that \(G=Q/Z\) is acylindrically hyperbolic and is virtually a subgroup of a surface group. Conjugation on \(Z\) is trivial because its automorphism group has order two. Thus \(Z\) is central. By prime decomposition the closed manifold has only one summand with nontrivial group, since a nontrivial free product has trivial centre. The \(S^1\times S^2\) summand is excluded by rational homology. The remaining prime is irreducible with infinite group, hence aspherical. In particular \(Q\) is torsion-free and the chamber involution acts by \(-1\) on \(H_3(Q;\mathbb Q)\). [Minasyan–Osin, corrected Theorem 3](https://www.personal.soton.ac.uk/am4x07/rs/acyl-trees-erratum-long.pdf#page=2) · [Aschenbrenner–Friedl–Wilton, §§1.2–1.3](https://www.maths.gla.ac.uk/~mpowell/Aschenbrenner-Friedl-Wilton-3-manifold-groups-final-version-031115.pdf#page=13)

Let \(C\) be the full centre of \(Q\). The centre of an acylindrically hyperbolic group is finite, since it lies in the intersection of the elementary virtually cyclic subgroups of two independent loxodromic elements. Hence \(C/Z\) is finite. Being torsion-free abelian and virtually cyclic, \(C\) is infinite cyclic and characteristic. Put \(T=Q/C\). The quotient map \(G\to T\) with finite kernel \(C/Z\) embeds any torsion-free finite-index surface subgroup of \(G\) into \(T\) with finite index. Here “surface subgroup” includes a subgroup of a surface group, realized as the group of the corresponding covering surface. Passing to a normal core and to orientable surfaces if necessary, rational homology of this finite-index subgroup vanishes above degree two and has dimension at most one in degree two. By transfer the same statements hold for \(T\). [Acylindrical actions and elementary subgroups](https://arxiv.org/abs/1304.1246)

In the homology five-term sequence for \(1\to C\to Q\to T\to1\), the transgression
\[
 H_2(T;\mathbb Q)\longrightarrow H_1(C;\mathbb Q)
\]
is onto since \(C\) is central and \(H_1(Q;\mathbb Q)=0\). Both spaces therefore have dimension one and the map is an isomorphism. Each automorphism of \(Q\) preserves \(C\) and acts with the same sign on those two spaces by naturality. In the homology spectral sequence, the only term of total degree three is \(H_2(T;\mathbb Q)\otimes H_1(C;\mathbb Q)\). The terms that could hit or leave it vanish. Thus every automorphism of \(Q\) has degree \(+1\) on \(H_3(Q;\mathbb Q)\), contradicting the chamber involution. This proves the claimed alternative.

## From a finite orbit to an odd central element

Assume the binary condition and \(Q\ne1\). An infinite normal subgroup of \(Q\) has a non-elementary induced acylindrical action and contains a nonabelian free subgroup. The centralizer of such a normal subgroup is finite by the two independent loxodromics argument. The centralizer is normal in \(Q\), so it is trivial. In particular the subgroup of elements of \(Q\) with finite conjugacy class is trivial. Indeed, such an element centralizes the finite-index normal core of its centralizer in \(Q\). These facts also imply that two nontrivial normal subgroups of \(Q\) cannot commute. [Minasyan–Osin, Theorem 3.7 and its preceding discussion](https://www.personal.soton.ac.uk/am4x07/rs/acyl-trees.pdf#page=10)

Suppose \([u]\) has finite conjugation orbit with \(u\) odd. If \(u\) has infinite order, its stabilizer meets \(Q\) in a finite-index subgroup \(H\). For every \(s\in H\), the intersection of \(\langle u^2\rangle\) with its \(s\)-conjugate has finite index in both cyclic groups. Also \(u^2\in H\). Thus \(\langle u^2\rangle\) is an infinite cyclic s-normal subgroup of \(H\), meaning that its intersection with every conjugate is infinite. A finite-index subgroup inherits a non-elementary acylindrical action, and every s-normal subgroup of such a group is itself acylindrically hyperbolic. This rules out the cyclic subgroup. [Minasyan–Osin, Theorem 3.7(c)](https://www.personal.soton.ac.uk/am4x07/rs/acyl-trees.pdf#page=10)

It remains to consider an odd \(u\) of finite order \(2^a d\), with \(d\) odd. Taking an odd power of an element of finite order preserves the unique Sylow 2-subgroup of its cyclic group. Consequently the cyclic groups \(\langle g u^d g^{-1}\rangle\), for \(g\in P\), lie in a finite list, one per class in the finite orbit. The odd element \(v=u^d\) has finite conjugacy class. Its conjugates have the same parity, and the ratio of any two has finite conjugacy class in \(Q\). Such ratios are trivial by the preceding paragraph. Thus \(v\) is an odd central element of \(P\). The [odd central element test](odd-central-elements-and-two-block-tests-in-the-pairing-sum.md) gives \(Q=1\), a contradiction. Conversely a sphere has \(P=C_2\), so its odd orbit consists of one class.

## A second certificate using commuting blocks

Suppose \(P\) is a **quotient** of a semidirect product \((L_1\times\cdots\times L_k)\rtimes T_0\) where \(T_0\) is finite, permutes the factors, and every orbit has at least two factors. Then the binary condition alone decides spherehood. This allows arbitrary internal groups and includes transitive permutational wreath products on at least two blocks.

Write \(B\) for the image of the base group and \(N=B\cap Q\). If \(Q\ne1\) under the binary condition, \(N\) is an infinite normal finite-index subgroup of \(Q\) with a non-elementary acylindrical action. Its finite radical is trivial, since that radical is characteristic in \(N\) and hence normal in \(Q\). Let \(D_i=\operatorname{im}(L_i)\cap Q\). Each \(D_i\) is normal in \(N\). These groups commute across indices and conjugation permutes them in the stated orbits. A nontrivial \(D_i\) would be infinite and would have trivial centralizer in \(N\) by the same argument. A distinct conjugate \(D_j\) in its orbit contradicts that. Therefore each \(D_i=1\) and each factor image has order at most two. The finite product \(B\) has finite index in \(P\), contradicting infinite \(Q\).

Both certificates concern the half presentation of a pairing. To infer superexponential growth one still needs sufficiently many distinct pairings on the same plane map that satisfy one of them.
