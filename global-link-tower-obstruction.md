# A sphere-cover tower that cannot occur over a link orbifold

A normal cover of closed orientable 3-orbifolds with link singularities and deck group containing \(A_4\) has
\[
             H_1(\lvert\mathcal O_{\rm up}\rvert;\mathbb F_2)\ne0.
\]
In particular its underlying closed manifold cannot be \(S^3\). The asserted obstruction applies at every intermediate level of a finite tower over a closed orientable link orbifold, regardless of its rotation orders or whether the tower lies over a universal link. In contrast, there is an explicit normal sphere-cover tower in the tetrahedral subgroup correspondence whose quotient at one step is \(A_4\).

## An obstruction from the three involutions

Write \(K'\triangleleft X'\) for the normal step, and \(F=X'/K'\). The deck action on the underlying upstairs manifold is faithful on the complement of the singular locus. All its point stabilizers are cyclic. In a uniformizing chart this follows because the stabilizer of a point downstairs is cyclic and its image on the upstairs \(K'\)-orbit is the deck stabilizer. Equivalently, at a lift of a regular point the deck action is free, and a meridional disk at the branching link is a cyclic disk cover. The same observation applies to regular branched covers of closed orientable manifolds over a tame link even without fixing an orbifold in advance.

If the source were a mod-two homology 3-sphere, restrict the action to the Klein four group \(V\triangleleft A_4\le F\). For a subgroup \(D\le V\), write \(r(D)\) for the dimension of its fixed set, with \(-1\) for an empty set. Borel's fixed-set formula for elementary abelian groups gives
\[
                 3-r(V)=\sum_{[V:D]=2} (r(D)-r(V)).
\]
All point stabilizers are cyclic, so \(r(V)=-1\). Conjugation in \(A_4\) permutes the three order-two subgroups transitively. Thus the right side is a multiple of three and the left side is four. This contradiction rules out a mod-two homology sphere. A connected closed orientable three-manifold with \(H_1(-;\mathbb F_2)=0\) is a mod-two homology sphere by Poincaré duality, proving the claim. The argument does not require the regular action to be free or the downstairs manifold to be a sphere. [Borel, *Seminar on Transformation Groups*, Chapter XIII, Theorem 2.3](https://www.jstor.org/stable/j.ctt1bd6jxd) · [Fixed-set formula and empty-set convention](https://arxiv.org/pdf/1403.0383#page=12)

## The normal index-twelve step

The rotation action of \(A_4\) on \(S^2\) gives the regular degree-twelve map \(S^2\to S^2/A_4\). Its target is a sphere with three branch values of orders \(2,3,3\). Place those values at three vertices of \(\partial\Delta^3\) and suspend the map. The resulting regular cover \(S^3\to S^3\) has an eight-tetrahedron base and 96 tetrahedra upstairs. Its branch locus is the theta graph consisting of the suspensions of the three marked points. Equatorial edge degrees are four. Suspension edge degrees are three on the base and \(3,6,9\) upstairs. All divide 180, so the induced flag subgroups
\[
       K\triangleleft X\le G=[3,3,180]^+,\qquad
       [G:X]=96,\qquad  X/K\cong A_4
\]
are eligible and both represent spheres. The map on generic sheets is the regular \(A_4\)-action, which gives normality. This step is the regular closure of the degree-four nonnormal example over the same base. [Flag-subgroup correspondence](sphere-coxeter-quotient.md) · [Four-sheet sphere cover and its local obstruction](local-link-replacement-obstruction.md)

In particular, let \(J\) be any finite-index subgroup of the orbifold group of a closed orientable developable link orbifold. If \(f:J\twoheadrightarrow G\) were used to transfer all eligible sphere subgroups by inverse image, then \(f^{-1}K\triangleleft f^{-1}X\) would have quotient \(A_4\). Its upstairs underlying manifold must have nonzero mod-two first homology. Thus a fixed epimorphism and ordinary subgroup pullback cannot accomplish this transfer, even if \(J\) is chosen at arbitrarily large finite index. The same conclusion holds for an epimorphism directly onto this particular \(X\). For the order-four Borromean orbifold there is a second restriction on the parent alone. Every torsion element has order dividing four, so a rotation-generated subgroup has no quotient \(C_3\). The displayed \(X\) does surject onto \(C_3\) through \(A_4/V\). [Borromean group and its point stabilizers](universal-orbifold-comparison.md)

This obstruction concerns preserving the normal tower or pulling subgroups back by a fixed map. A different encoding could discard the original deck groups. To deduce the exponential sphere-triangulation bound from the Borromean sphere-subgroup count by such an encoding, one still needs to assign a sphere subgroup of index \(O(N)\) to every \(N\)-tetrahedron sphere, with at most \(\exp(O(N))\) original combinatorial types per output. Universality alone gives a cover for the common homeomorphism type and supplies no such control on its fibres.

## A limit on realization of first homology in characteristic two

There is no closed connected orientable three-manifold \(M\) and epimorphism \(p:\pi_1M\twoheadrightarrow A_4\) inducing isomorphisms on first homology over \(\mathbb F_2\) for every finite-index pullback. Take the subgroup \(\{1\}\le A_4\). Its preimage is the fundamental group of a closed regular cover \(\widetilde M\to M\) with deck group \(A_4\). The proposed isomorphism would force \(H_1(\widetilde M;\mathbb F_2)=0\), making \(\widetilde M\) a mod-two homology three-sphere. Its deck action is free, so the fixed-point obstruction above applies. This single finite target rules out a characteristic-two analogue of the closed-manifold realization theorem for all finitely presented groups. [Rational realization theorem](closed-hyperbolic-homology-realization.md)
