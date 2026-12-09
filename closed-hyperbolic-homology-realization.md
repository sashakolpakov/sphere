# Realizing first homology of finite covers in a fixed closed hyperbolic 3-manifold

**Theorem.** For every finitely presented group \(\Lambda\) there are a closed connected orientable hyperbolic 3-manifold \(M\) and an epimorphism \(p:\pi_1M\twoheadrightarrow\Lambda\) such that for every finite-index subgroup \(H\le\Lambda\) the induced map is an isomorphism
\[
             H_1(p^{-1}H;\mathbb Q)\ \longrightarrow\ H_1(H;\mathbb Q).
\]
One \(M\) and one choice of integer surgery coefficients work for all \(H\), including nonnormal subgroups. This preserves subgroup index and rational first homology. The proof gives an injection of the actual subgroups of \(\Lambda\) into those of \(\pi_1M\). Other subgroups of \(\pi_1M\) can occur. The pullback also preserves conjugacy classes and deck groups, since \(N_{\pi_1 M}(p^{-1}H)=p^{-1}(N_\Lambda H)\) by surjectivity.

The coefficient field matters: no analogue preserving first homology over \(\mathbb F_2\) under every finite-index pullback can hold for all finitely presented targets. The finite group \(A_4\) already obstructs it, since the pullback of its trivial subgroup would give a mod-two homology sphere with a free \(A_4\) deck action. Borel's fixed-set formula rules out that action. [Proof](global-link-tower-obstruction.md#a-limit-on-realization-of-first-homology-in-characteristic-two)

## The link and the handlebody

Take a finite presentation with \(d\) generators and \(r\) relators. Adjoining a redundant generator and matching relator allows \(d,r\ge1\). The boundary \(Y\) of a four-dimensional \(0,1\)-handlebody \(U\) with \(d\) one-handles is \(\#^d(S^1\times S^2)\), and inclusion identifies both fundamental groups with \(F_d\). Represent the relators by disjoint oriented embedded circles in \(Y\). Myers' excellent-link theorem allows the whole link to be replaced, through a homotopy, by one with complete finite-volume hyperbolic exterior. The attaching circles have the same individual free homotopy classes and the same normal closure after replacement. This is exactly the relator-link step in Aitchison's proof. Fix this link \(L\) and a reference choice of oriented normal framings. [Myers, *Excellent 1-manifolds in compact 3-manifolds*](https://openresearch.okstate.edu/bitstreams/b948a900-c087-4041-a3c5-8ccea8ee57fe/download) · [Aitchison, proof of Theorem 6](https://arxiv.org/pdf/1008.1311#page=12)

Attach \(r\) two-handles to \(U\) along \(L\), using the reference framings plus \(t\) positive full twists on each component. Denote the resulting four-manifold by \(W_t\). It retracts up to homotopy to the same presentation two-complex for every \(t\), with \(\pi_1 W_t=\Lambda\). Turning the handle decomposition upside down gives only relative handles of index \(2,3,4\). Therefore \(\pi_1(\partial W_t)\to\pi_1 W_t\) is surjective. Equivalently the exterior surjects onto \(F_d\) by filling the meridians, and on further mapping to \(\Lambda\) both meridians and attaching longitudes vanish. The boundary is connected, and in the cover \(W_{t,H}\) corresponding to \(H\) its inverse image \(M_{t,H}\) is connected and equals the boundary of that cover.

Let \(n=[\Lambda:H]\). The cover of the \(0,1\)-handlebody is determined by \(F_d\to\Lambda\) and is independent of \(t\). Every relator acts trivially on the \(n\) cosets, so each attaching circle lifts to \(n\) circles of degree one. The two-handle chain group in the cover has the standard Euclidean basis of \(rn\) oriented lifted two-handles, the same for all \(t\). Because there are no three-handles,
\[
              H_2(W_{t,H};\mathbb R)=\ker\bigl(\partial_2:C_2\to C_1\bigr).
\]
The boundary operator here records the attaching loops in the fixed graph of lifted one-handles; it is independent of their framings.

## A uniform intersection-form bound

Write \(I_{t,H}\) for the absolute intersection pairing on this second homology. There is a finite \(B\), depending solely on the **reference** \(W_0\), such that
\[
                |I_{0,H}(x,y)|\le B\|x\|_2\|y\|_2
                     \quad\text{for every }H,x,y.
\]

Here is a cellular proof of uniformity. Use the finite absolute handle complex for \(W_0\) and the complementary relative handle complex for \((W_0,\partial W_0)\). On the universal cover these are finite based free chain complexes over \(\mathbb Z\Lambda\). The relative handles are dual: its index-\(j\) basis is dual to the absolute index-\(4-j\) basis, with the group-ring involution from exchanging lifts. Realize the inclusion from absolute to relative chains with these handle complexes. One can take cellular approximations through a common finite triangulation, using the absolute and dual handle filtrations. Equivalently, compose inclusion in relative chains with the inverse of the chain-level Poincaré–Lefschetz duality equivalence to absolute cochains in complementary degree. All maps can be chosen on the base and lifted equivariantly. In degree two this gives a fixed \(r\)-by-\(r\) matrix \(A=(A_{ij})\) of finite sums in \(\mathbb Z\Lambda\). No acyclicity or contractibility of the universal cover is assumed: the complexes compute manifold homology with local coefficients and the relative identification is geometric manifold duality. [Wall, *Surgery on Compact Manifolds*, §2, chain-level Poincaré duality](https://webhomes.maths.ed.ac.uk/~v1ranick/books/scm.pdf#page=35)

For an \(n\)-sheeted cover evaluate \(A\) in the permutation module on the cosets. In the resulting handle bases absolute/relative intersection is the ordinary dot evaluation of dual chains; the map from absolute to relative homology followed by that evaluation is precisely \(I_{0,H}\). Thus \(I_{0,H}(x,y)=\langle A_Hx,y\rangle\) on absolute cycles, with consistent side conventions (transposing the matrix gives the same bound). Every group element acts by an isometry of the sheet-coordinate Euclidean norm. It follows from the triangle inequality that \(B=\sum_{ij}\sum_{\gamma\in\Lambda}|[\,\gamma\,]A_{ij}|\) bounds the operator norm on every such cover. This is the place where finiteness of the single base handlebody matters.

## Effect of changing all framings

In the lifted handle coordinates,
\[
                   I_{t,H}(x,y)-I_{0,H}(x,y)
                                  = t\sum_{e}x_e y_e
                   \qquad (x,y\in\ker\partial_2).
\]
It is enough to check integral cycles. In the fixed covered \(0,1\)-handlebody the signed sum of attaching circles with multiplicities \(x_e\) is nullhomologous when \(\partial_2x=0\). Cap it there by an oriented two-chain, then attach the corresponding signed core disks. Do the same for \(y\), using parallel copies and transverse perturbations. All capping chains, cuts in their collars, and pairings away from the core disks can be kept fixed as the framings vary. At one core disk the twisting changes the relative normal Euler number by \(t\), hence changes the intersection of a sheet with a normal pushoff by \(t\). For sheets of the two cycles the signed multiplicity is \(x_e y_e\). Local effects add over the disjoint attaching handles. Equivalently, after consolidating the lifted zero/one-handles the usual Kirby linking matrix computes the form on cycles with zero algebraic one-handle incidences. Changing the framing of a two-handle changes just its diagonal entry; every lifted attaching circle receives the same \(t\) since its covering degree is one. Extending the formula by real bilinearity gives the displayed identity. [Gompf–Stipsicz, *4-Manifolds and Kirby Calculus*, §4.5](https://bookstore.ams.org/gsm-20)

## One hyperbolic boundary for all finite covers

For any integer \(t>B\) this proves that \(I_{t,H}(x,x)\ge(t-B)\|x\|_2^2\) on every \(\ker\partial_2\). All these forms are nonsingular over \(\mathbb R\) and therefore over \(\mathbb Q\). Poincaré–Lefschetz duality identifies the map \(H_2(W_{t,H};\mathbb Q)\to H_2(W_{t,H},M_{t,H};\mathbb Q)\) with the map to its dual given by the intersection form; hence it is an isomorphism. Also \(H_1(W_{t,H},M_{t,H};\mathbb Q)=H^3(W_{t,H};\mathbb Q)=0\), since the cover has a two-dimensional spine. The pair exact sequence now gives
\[
            H_1(M_{t,H};\mathbb Q)\ \xrightarrow{\ \cong\ }\
            H_1(W_{t,H};\mathbb Q)=H_1(H;\mathbb Q)
\]
for precisely the inclusion-induced map.

Finally, \(\partial W_t\) is the closed 3-manifold obtained by Dehn surgery on the fixed hyperbolic link exterior. On every cusp the surgery slope is \(\lambda_i+t\mu_i\) with suitable coherent choices of framing longitude and meridian. Its length on a fixed horotorus tends to infinity. Hyperbolic Dehn filling of a fixed finite-volume hyperbolic 3-manifold gives a closed hyperbolic manifold for all sufficiently large such \(t\). Choose one integer satisfying this and \(t>B\), and set \(M=\partial W_t\). This proves the assertion for all finite-index \(H\) simultaneously. [Hyperbolic Dehn filling, Hodgson and Kerckhoff](https://annals.math.princeton.edu/2005/162-1/p06)

## Consequence for the counting problem

Take \(\Lambda=[3,3,180]^+\). It is generated by finite-order products of consecutive simple reflections and hence has finite abelianization. Taking \(H=\Lambda\) in the theorem gives a fixed closed **hyperbolic rational homology 3-sphere** \(M\). For every \(n\), the inverse-image injection preserves degree and first Betti number. Thus \(z_n(\Lambda)\le z_n(\pi_1M)\). An exponential bound for all degree-\(n\) rational-homology-sphere covers of this particular \(M\) would imply an exponential bound for all uncoloured rational-homology-sphere triangulations by the [Coxeter-group reduction](rational-homology-subgroups.md). Conversely such a triangulation bound controls the covers of every fixed manifold by lifting a fixed triangulation: the projection is determined by the image of one flag, and marking a sheet costs at most \(n\). Equivalently apply the [finite-presentation characterization](finitely-presented-homology-growth.md) to \(\pi_1M\). Therefore the two exponential questions are equivalent. All finite covers of this \(M\) are hyperbolic. This construction addresses the rational-homology-sphere count; it makes no assertion that any of its covers is \(S^3\).

The input link realization and hyperbolic surgery are classical. A related published result identifies twisted homology under hyperbolization of an already specified closed 3-manifold by invertible homology cobordism. The argument here starts directly from a finite presentation, which need not present a 3-manifold group. No claim of historical priority is made. [Auckly–Kim–Melvin–Ruberman, Theorem A](https://arxiv.org/pdf/1804.03777#page=2)

## Comparison with earlier hyperbolization and localization results

Kawauchi's imitation theorem already gives a closed hyperbolic source for the fundamental group of a given closed orientable **3-manifold** \(N\), preserving considerably more homology in that case. Cochran and Masters state and prove the consequence as Proposition 1.3 of their arXiv version: the degree-one map induces integral homology isomorphisms on all covers pulled back from \(N\), equivalently an isomorphism with the indicated local coefficients. Auckly–Kim–Melvin–Ruberman's Theorem A gives an equivariant invertible group-ring homology cobordism when \(N\) carries a finite group action. These theorems also supply a second path to the hyperbolicity step here: establish the positive-framing transfer to the boundary of an arbitrary relator-handlebody, then apply Kawauchi to that closed boundary. For an arbitrary finitely presented target the uniform first-homology comparison must first be established for the nonhyperbolic boundary. [Cochran–Masters, Proposition 1.3 and references to Kawauchi and Boileau–Wang](https://arxiv.org/pdf/math/0508294#page=3) · [Auckly–Kim–Melvin–Ruberman, Theorem A](https://arxiv.org/pdf/1804.03777#page=2)

Cha–Orr's Theorem 4.1 starts from a closed 3-manifold \(M_0\) and a homomorphism to the specified finitely presented group \(G\) inducing an isomorphism on first homology and a surjection on second homology with coefficients in the specified subring \(R\subseteq\mathbb Q\). They construct an \(R\)-homology cobordism to a closed hyperbolic manifold and an \(R\)-homology 2-connected epimorphism from its fundamental group to \(G\). That condition is on the ordinary group homology of the specified map. The conclusion quoted there does not assert simultaneous \(H_1\) isomorphisms for its pullbacks to every finite-index subgroup of \(G\). Our construction assumes only finite presentability and asserts an induced isomorphism on rational first homology in every finite pullback. It does not assert a surjection on \(H_2(G;\mathbb Q)\). For example when \(H_1(G;\mathbb Q)=0\) but \(H_2(G;\mathbb Q)\ne0\), any closed orientable hyperbolic source inducing the required \(H_1\) isomorphism has zero rational \(H_2\) by duality. [Cha–Orr, *Hidden torsion, 3-manifolds, and homology cobordism*, Theorem 4.1](https://arxiv.org/pdf/1101.4092#page=13)

## Nonarithmetic choice and distinct homeomorphism types

One can choose \(M=\partial W_t\) **nonarithmetic** without changing any of the uniform homology statements. Let \(V\) be the volume of the fixed complete hyperbolic link exterior. As the integer framing \(t\) tends to infinity, the hyperbolic fillings have volumes strictly less than \(V\) and tending to \(V\). Borel's finiteness theorem leaves only finitely many isometry classes of arithmetic hyperbolic 3-manifolds of volume below \(V\). Their finitely many volumes are bounded away from \(V\). Hence all sufficiently large \(t\) in this family give nonarithmetic manifolds and still exceed the single intersection-form threshold. [Borel, §8](https://www.numdam.org/article/ASNSP_1981_4_8_1_1_0.pdf#page=27) · [Yoshida, Theorems 1.1–1.2](https://arxiv.org/pdf/1901.05572#page=2) · [Hodgson–Kerckhoff, volume convergence under long filling](https://annals.math.princeton.edu/wp-content/uploads/annals-v162-n1-p06.pdf#page=49)

For one such fixed \(M\), represent \(\pi_1M\) by its lattice \(G<\operatorname{Isom}^+(\mathbb H^3)\) and take its commensurator \(D\) in the **full** isometry group. The Margulis commensurator theorem for nonarithmetic lattices gives \(c=[D:G]<\infty\), allowing the possible orientation-reversing coset. Mostow rigidity implies that two finite-index subgroups of \(G\) give homeomorphic total spaces, with either orientation allowed, exactly when they are conjugate in \(D\). Indeed a conjugating isometry between the two subgroups commensurates \(G\), since both subgroups have finite index. Each such \(D\)-conjugacy class meets at most \(c\) \(G\)-conjugacy classes of subgroups of \(G\): choose representatives of the left cosets \(G\backslash D\). This also applies to nonregular covers. [Belolipetsky–Lubotzky, subgroup counts and geometric conjugacy, §5](https://arxiv.org/pdf/0905.1841)

Let \(h_n\) count unoriented homeomorphism types among the connected degree-\(n\) **rational-homology-sphere** covers of this \(M\), let \(u_n\) count the unbased covers over \(M\), and let \(z_n(G)\) count actual index-\(n\) subgroups with finite abelianization. Then
\[
                    h_n\le u_n\le c h_n,\qquad
                    u_n\le z_n(G)\le n u_n\le cn h_n .
\]
The \(n\) bound is the number of possible sheets above the basepoint. For the one nonarithmetic \(M\) obtained from \([3,3,180]^+\), exponential counting of these **distinct hyperbolic homeomorphism types** by covering degree is therefore equivalent to exponential counting of all rational-homology-sphere triangulations by tetrahedra. This lower-to-upper comparison uses the previous subgroup realization, and does not assert either exponential bound.
