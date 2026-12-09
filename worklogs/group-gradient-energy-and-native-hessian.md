# A continuous energy from the native paired planar graphs

Use the [ordered nonabelian gradient correspondence](nonabelian-common-gradients-in-paired-plane-graphs.md) and [native incidence factorization](native-homology-as-a-signed-common-tree-count.md). This model is independent of interval-pairing algorithms. It does not supply a geometric replacement-cost bound.

Let G,G' be connected plane graphs on the same oriented edge set E, with u vertices each, and let G* be the dual of G. Put e=|E| and f=|V(G*)|, so e=u+f-2. Let A,B,C be reduced incidence matrices of G,G',G*, with compatible signs so AC^T=0. Fix one root in G' and one in G*. Loops and parallel edges are permitted.

For a group F, a based vertex potential has edge gradient z_tail^(-1) z_head, with z_root=1. Connectivity makes this map injective. Edge values integrate exactly when every closed-path product is one; in a plane graph the face words suffice. The cited ordered-word lemma gives

```
Hom(pi_1(M),F) = Grad_F(G') intersect Grad_F(G*).
```

These are sets, generally not subgroups under pointwise multiplication. A sphere has only the identity common gradient for every F. The converse holds when EVERY group is tested, taking F=pi_1(M). No converse for one chosen Lie group is asserted.

For a compact matrix Lie group K inside a unitary group, define the smooth nonnegative function on the two based potential spaces

```
Energy_K(z,t) = sum_e ||grad_G'(z)_e - grad_G*(t)_e||_Frobenius^2.
```

Its zeros are the common gradients. A sphere gives a unique zero at the identity. The formula uses the ACTUAL edge registration; it does not encode that registration for free. Unique zero does not imply global bijectivity, unique solutions to inhomogeneous equations, or absence of other critical points. Simultaneous conjugation may give continuous critical orbits elsewhere.

## Linearization and determinant

Assume K has positive Lie algebra dimension d, and use an orthonormal basis for the induced inner product. At the identity the differential of the gradient difference and the Hessian are

```
M tensor I_d,       M = [ B^T , -C^T ],
Hessian = 2 (M^T M) tensor I_d.
```

M is square of size e. Its determinant satisfies

```
det M = plus-or-minus det(A B^T).
```

To check the normalization, maximal minors of A are zero off spanning trees and plus or minus one on trees. Complementary edges are dual spanning trees, with the same unit-minor property for C. The orthogonal row spaces of A and C have complementary exterior minors up to signed shuffle and one global scalar; these unit tree minors fix that scalar to plus or minus one. Expansion of det[B^T,-C^T] along the first u-1 columns is consequently the Cauchy-Binet expansion of det(AB^T), up to a global sign.

The identity is therefore a nondegenerate minimum exactly when the real native homology cofactor is nonsingular. If first homology has finite order t,

```
det( (1/2) Hessian_identity(Energy_K) ) = t^(2d).
```

An integral homology sphere has normalized Hessian determinant one. This does not bound its individual eigenvalues, other critical values, or registration complexity. For K=U(1), the zero set sees only abelianization: finite first homology of order t gives t zeros, or t^d for a d-dimensional torus. The nonabelian version retains the ordered relators.

This supplies a continuous model of integration and of singular linearization. To connect it to counting still requires an actual native replacement, a proved potential change, a summable tetrahedron bound, and an inverse encoding bound. Neither the unique zero nor its unit normalized Hessian proves either requested counting bound.

There is also a concrete loss of information. Take two rooted plane bouquets with e side-by-side petals and match their edges arbitrarily. Their duals are plane stars. There are e! edge registrations in the rooted setting, but the first bouquet has only its based root potential. The resulting energy is always sum_j ||1-t_j||^2 on the dual-star leaves. Thus the energy alone does not faithfully record the registration, even though its zero is unique and its normalized Hessian is one. These arbitrary paired maps need not satisfy the remaining native manifold conditions. A counting application must retain those conditions and a faithful combinatorial record alongside the potential.

The upper-bound agent independently audited the Hessian calculation and the complementary signed incidence minors fixing the determinant normalization. The resulting continuous energy remains an exact representation test with the counting limitations stated above.
