# Reduction to natural alternating and symmetric monodromy

For a fixed finitely generated group \(\Lambda\) let \(z_n\) count actual index-\(n\) subgroups with finite abelianization. For \(K\le\Lambda\) of finite index \(a\) with \(b_1(K;\mathbb Q)=0\) and \(m\ge7\), let \(T(K,m)\) count its index-\(m\) subgroups \(H\) with \(b_1(H;\mathbb Q)=0\) whose coset action contains the natural alternating group \(A_m\) on those \(m\) sheets. Then the following are equivalent:
\[
      z_n\le C_\Lambda^n\text{ for all }n,\qquad
      T(K,m)\le C_0^{am}\text{ uniformly for all such }K,m.
\]
Moreover, the subgroups admitting a saturated tower in which the degrees of all natural alternating or symmetric steps are at most any fixed \(D\) are already at most exponential in \(n\), even without the homology restriction. The tower condition can hold when other primitive steps contain arbitrarily large alternating groups as *sections*. It only tests their action on their own sheets.

## Counting the other primitive steps

Write \(d_0\) for a generator bound of a group \(K\). Pyber and Shalev show that there are at most \(m^{C\log m}\) conjugacy classes of primitive subgroups of \(S_m\). For any primitive \(P\le S_m\) not containing \(A_m\), the classical Praeger–Saxl bound gives \(|P|\le 4^m\). For each fixed conjugacy representative the number of index-\(m\) subgroups with this coset image is at most \(m|P|^{d_0}\): pull back a point stabilizer under each homomorphism into \(P\) in this representative action. Hence all such proper primitive steps together cost \(\exp(O((d_0+1)m))\), with an absolute implied constant. Degrees \(m\le D\) can also be treated without any restriction at cost \(\exp(O_D((d_0+1)m))\), by counting homomorphisms to \(S_m\). [Pyber–Shalev, Theorem 1](https://www.sciencedirect.com/science/article/pii/S0021869396968180) · [Lubotzky–Segal, Theorem 16.4.16](https://math.huji.ac.il/~alexlub/BOOKS/subgroup%20growth/subgroup%20growth.pdf#page=363) · [Maróti, introduction and Corollary 1.2](https://www.renyi.hu/~maroti/primitive.pdf#page=2)

Choose a saturated finite chain \(\Lambda=K_0>K_1>\cdots>K_\ell=H\), with successive indices \(m_i\ge2\) and \(n_i=m_1\cdots m_i\), \(n_\ell=n\). Every step is primitive since its subgroup is maximal. Schreier gives \(d(K_{i-1})=O_\Lambda(n_{i-1})\), and \(\sum_i n_i\le2n\). The number of possible degree sequences is at most exponential: their length is at most \(\log_2 n\) and each entry is at most \(n\). In particular if every natural alternating step is bounded in degree the product of the preceding step estimates is \(C_{\Lambda,D}^n\), summed over all degree sequences. An eligible subgroup has at least one such code, and multiple chains giving the same subgroup only increase the upper bound.

Now impose finite abelianization on \(H\). Transfer makes restriction \(H^1(K_i;\mathbb Q)\to H^1(H;\mathbb Q)\) injective for each \(i\), so every intermediate group also has finite abelianization. In the ordinary counting direction \(T(K,m)\le z_{am}\) for each specified \(K\). Conversely, under the uniform bound in the statement, the formerly missing natural steps cost at most \(C_0^{n_i}\) at each node of this same chain count. The sum-of-indices estimate proves the equivalence. Dependence of the constant on \(K\) separately would not suffice here.

## The remaining representation count

Let \(V_m=\{(x_1,\ldots,x_m)\in\mathbb Q^m:\sum x_i=0\}\) with its standard permutation action. For \(L=A_m\) or \(S_m\) let \(e_0(K,L)\) count epimorphisms \(\rho:K\twoheadrightarrow L\) satisfying \(H^1(K;V_m\circ\rho)=0\). The permutation module splits as \(\mathbb Q\oplus V_m\). For the stabilizer \(H\) of sheet one, Shapiro's lemma gives
\[
               b_1(H)=b_1(K)+\dim_{\mathbb Q}H^1(K;V_m\circ\rho).
\]
For \(m\ge7\) and \(b_1(K)=0\) this yields the exact formula
\[
                  T(K,m)=\frac{e_0(K,A_m)+e_0(K,S_m)}{(m-1)!}.
\]
Indeed each actual subgroup defines a transitive action whose base sheet is one. Its other sheets can be labelled in precisely \((m-1)!\) different ways, as any equivariant bijection of a transitive set fixing sheet one is the identity. Every action in this numerator has exactly one of the two stated images. In this range one can equivalently count natural point-stabilizer inverse images via kernels, since \(\operatorname{Aut}(A_m)\cong\operatorname{Aut}(S_m)\cong S_m\) acting by conjugation. Fixed small degrees were absorbed into the exponential estimate above and entail no outer-automorphism convention.

On the [fixed closed hyperbolic rational homology sphere](closed-hyperbolic-homology-realization.md), take \(K\) to be a finite-abelianization covering group. Its closed orientable hyperbolic covering manifold is a classifying space. The standard local system is self-dual and has no invariants in transitive alternating or symmetric monodromy. Poincaré duality and the Euler characteristic therefore show that \(H^1(K;V_m\circ\rho)=0\) is equivalent to acyclicity of this whole local system. Thus the unevaluated global estimate on this base is exactly
\[
                  e_0(K,A_m)+e_0(K,S_m)\le (m-1)!\, C^{am}.
\]
Müller–Puchta obtain their surface subgroup estimates by counting permutation homomorphisms using the symmetric-group character formula for the surface relator. The condition here retains the cohomology of the point stabilizer and is quantified over all intermediate covers of the fixed 3-manifold. The ordinary character formula supplies neither that conditional count nor its uniform bound. [Müller–Puchta, *Character Theory of Symmetric Groups and Subgroup Growth of Surface Groups*](https://doi.org/10.1112/S0024610702003599)
