# Betti numbers of intersections of point stabilizers in hyperbolic covers

Fix integers \(m\ge 3\), \(t\ge1\) and nonnegative integers \(k_I\) indexed by the nonempty subsets of \(\{1,\ldots,t\}\). There exists a closed orientable hyperbolic rational homology sphere \(N\) and an epimorphism \(\pi_1 N\to (S_m)^t\) with the following property. For \(J\subseteq\{1,\ldots,t\}\), let \(N_J\) be the connected cover determined by the simultaneous stabilizer of point one in the coordinates in \(J\), with the other coordinates unrestricted. Then
\[
                  [N_J:N]=m^{|J|},\qquad
                  b_1(N_J;\mathbb Q)=\sum_{\varnothing\ne I\subseteq J} k_I.
\]
In particular, any abstract simplicial complex on the given ground set is exactly the collection of \(J\) for which this cover is a rational homology sphere. Take \(k_I=1\) on its inclusion-minimal nonfaces and zero elsewhere. The empty subset is always included. For instance, every individual point stabilizer can have vanishing rational first homology while their simultaneous stabilizer has arbitrarily large rational first Betti number.

This is a consequence of Bartel and Page's Theorems 1.1 and 3.8. For each finite group \(F\) and finite-dimensional rational \(F\)-module \(W\), they realize \(W\cong H_1(X;\mathbb Q)\) by a free orientation-preserving action on a closed hyperbolic 3-manifold \(X\). Their hyperbolization is by equivariant surgery lifted from the quotient, with hyperbolic base. The zero-module case was proved by Cooper and Long. [Bartel–Page, Theorems 1.1 and 3.8, and proof of 3.8](https://arxiv.org/pdf/1605.04866#page=10) · [Cooper–Long, Theorem 2.6](https://web.math.ucsb.edu/~cooper/32.pdf#page=6)

Apply this theorem with \(F=(S_m)^t\). Let \(V_i\) be the standard representation on the \(i\)-th factor. Set
\[
        W=\bigoplus_{\varnothing\ne I\subseteq[t]}
                 \left(\mathop{\bigotimes}_{i\in I} V_i\right)^{\oplus k_I},
\]
using the external tensor product and the trivial module on the other factors. For the subgroup \(F_J\) in the statement, transfer gives \(H_1(X/F_J;\mathbb Q)\cong W^{F_J}\). The standard module has no \(S_m\)-invariants and has a one-dimensional invariant subspace under \(S_{m-1}\). Invariants under a product of finite groups acting on an external tensor product are the tensor product of invariants. The contribution of the \(I\)-summand is therefore \(k_I\) exactly when \(I\subseteq J\). In particular \(N=X/F\) has zero first Betti number.

For one fixed \(m,t\), all the quotient groups, natural permutation characters, meridian-free covering degrees and inclusions \(F_J\le F\) are the same across these realizations. The ambient hyperbolic manifold can vary with the multiplicities. Hence the finite quotient and its natural characters cannot alone evaluate the standard-module cohomology for general closed hyperbolic rational homology spheres. The theorem supplies no growth lower bound along degrees of a single fixed manifold. Bounds allowing a constant depending on the fixed parent remain possible. For eligible sphere parents with one spherical boundary component, the boundary geometry imposes an additional quantitative ordered-pair constraint. [Fixed-parent counting target](alternating-point-stabilizer-count.md) · [Ordered-pair boundary estimate](adjoint-boundary-count.md)
