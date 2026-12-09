# Linear transfer to closed hyperbolic integral homology spheres

Let \(I_n\) count unlabelled closed orientable integral homology sphere triangulations with \(n\) tetrahedra, and \(J_n\) the subcount with closed hyperbolic underlying manifold. Generalized face identifications are allowed. For universal constants \(A,C\),
\[
                     J_n\le I_n\le C^n\sum_{j\le An}J_j .
\]
The output associated to a triangulation of \(M\) also has a specified epimorphism \(\pi_1 X\twoheadrightarrow\pi_1 M\). Thus an exponential bound for either sequence implies one for the other. The counts are of triangulations, with all construction marks forgotten.

**Construction.** Merge the vertices along a primal spanning tree by Matveev arches. This gives a one-vertex triangulation \(T'\) of the same manifold with \(n'=n+v-1\le 2n+2\) tetrahedra. From \(T'\) a subset of its tetrahedra marking the arches suffices to undo the operation, including chains at a repeated face. [One-vertex construction and inverse](sphere-reduction.md)

Use the doubled hyperbolic manifold \(D(T')\) of Costantino–Frigerio–Martelli–Petronio. It consists of \(2n'\) regular ideal octahedra. Its simultaneous cusp sections are rectangular. At the cusp of an edge \(e\) the waist \(\alpha_e\) has length \(\deg(e)\) and the doubled transverse arc \(\beta_e\) has length two, perpendicular to the waist. Fill along \(\alpha_e+q_e\beta_e\), where each \(q_e\) is \(4\) or \(-4\). Its length is \(\sqrt{\deg(e)^2+64}>8\). All signs give closed hyperbolic \(X\) by the six-theorem and geometrization. Equivalently, Futer–Kalfagianni–Purcell's volume estimate and strict decrease under filling give the simultaneous bounds
\[
 (1-(2\pi/8)^2)^{3/2}\,2v_{\rm oct}n'
       \ \le\ {\rm vol}(X)\ <\ 2v_{\rm oct}n'.
\]
The chosen sections may be shrunk slightly to give disjoint closed neighbourhoods while all lengths still exceed eight. The one-vertex filling determinant is \(\prod_e p_e\) for an integral homology sphere, where \(p_e\) is the coefficient of \(\alpha_e\). Here all \(p_e=1\), giving \(H_1(X;\mathbb Z)=0\). The quotient of \(\pi_1X\) by the normal closure of the filling cores is the group of the vertex-truncated input, hence \(\pi_1M\). [CFMP, Corollary 2.2 and §3](https://arxiv.org/pdf/math/0402339#page=23) · [Futer–Kalfagianni–Purcell, Theorem 1.1](https://arxiv.org/pdf/math/0612138#page=2) · [Peripheral quotient and integral determinant](mirrored-link-surgery-graph-count.md)

**Size and recovery.** Subdivide each truncated octahedron by a fixed compatible chart. Superpose the filling curve and a transverse \(\beta_e\) on the rectangular cusp chart. The filling curve traverses one horizontal period and four vertical periods, giving \(O(\deg(e)+1)\) total crossings with the unit grid. Triangulate a collar carrying these curves. Attach a 2-handle along an annular neighbourhood of the filling curve, triangulated as a cone disk times an interval, then cone the resulting sphere. The pushed-in transverse curve is isotopic to the core of the attached solid torus since it goes once around it on a parallel torus. Retain this curve as an edge cycle in the collar, with one such cycle on each cusp. This costs \(O(\deg(e)+1)\) per cusp, and \(\sum_e\deg(e)=6n'\) gives \(O(n)\) tetrahedra overall.

In a \(j\)-tetrahedron output the union of the disjoint core cycles is specified by a subset of at most \(6j\) edges. Drilling it recovers the homeomorphism type of \(D(T')\). CFMP's bijection recovers \(T'\) up to isomorphism, including the exceptional block decompositions. Marking the arch subset costs at most \(2^{n'}\) further choices. Together these give the stated inequality. For a simplicial output take two barycentric subdivisions, of total size \(576j\). Mark the subdivided core cycles by their edges and apply the same drilling and arch reconstruction. The total inverse multiplicity is still \(\exp(O(n))\). [CFMP, Theorem 2.1 and Proposition 2.4](https://arxiv.org/pdf/math/0402339#page=14)

## Representations into groups of bounded exponent

Fix \(p\ge2\) and use framing changes \(+4p\) instead of \(+4\). The output is still hyperbolic, has volume \(\Theta(n)\), and preserves the integral homology sphere condition and the recoverable input. Its size is \(O(pn)\). For every group \(G\) satisfying \(g^p=1\) for all \(g\), there is a bijection of based representation sets
\[
 \operatorname{Hom}(\pi_1X,G)\cong
 \operatorname{Hom}(\pi_1M,G)\times\operatorname{Hom}(\pi_1M,G).
\]
No finiteness assumption is needed; finite representation counts are squared.

The filling relations on \(D(T')\) are \(\alpha_e\beta_e^{\pm4p}=1\). In such targets these are exactly \(\alpha_e=1\). Filling every waist slope gives the double of \(Y=M\setminus\operatorname{int}B^3\), namely \(M\#(-M)\), whose group is \(\pi_1M*\pi_1M\). Restriction to the common unfilled double identifies the representation sets. This does not identify the hyperbolic group with that free product. Slope lengths are \(\sqrt{\deg(e)^2+64p^2}>8\), and the charts cost \(O(\deg(e)+p)\) per cusp.

Write \(Q_p(\Lambda)=\Lambda/\langle\!\langle w^p:w\in\Lambda\rangle\!\rangle\) for the universal exponent-\(p\) quotient. If \(Q_p(\pi_1M)=1\), then \(Q_p(\pi_1X)=1\), by applying the identity to \(G=Q_p(\pi_1X)\). The finite-cover homology proof below also works with \(4p\) in place of \(4\).

## Recovering knot records with no small-index subgroups

Every nontrivial knot realized as an edge cycle in an \(n\)-tetrahedron sphere gives a closed integral homology sphere \(M\ne S^3\) with \(O(n+\log p)\) tetrahedra and \(Q_p(\pi_1M)=1\), for any \(p\ge2\). The constant is universal. Finite marks of total length \(O(n+\log p)\) recover the knot type. For fixed \(p\) the preceding hyperbolic transfer gives a hyperbolic integral homology sphere \(X\) with the same trivial exponent-\(p\) quotient and exponential inverse multiplicity. That last step costs \(O(p(n+\log p))\); its bound is not uniformly additive in \(p\).

The [short cable and Whitehead construction](arc-presentation-knot-enrichment.md#an-additive-cost-for-the-exponent) gives a nontrivial prime genus-one knot \(K'\), an explicit Seifert surface and preferred longitude with \(O(n+\log p)\) simplices, and \(Q_p(\pi_1E(K'))=C_p\), generated by its meridian \(\mu\). Its preferred longitude \(\lambda\) has trivial image in every exponent-\(p\) target. Integral \(+1\) Dehn surgery imposes \(\mu\lambda=1\), so all such representations of the resulting group are trivial. The result \(M\) is an integral homology sphere. It is not \(S^3\) by Property P for the nontrivial knot \(K'\). [Kronheimer–Mrowka](https://arxiv.org/abs/math/0311489)

The supplied surface gives a collar carrying \(\mu,\lambda\) and the surgery slope with \(O(n+\log p)\) triangles. Attach a solid torus using the disk-and-collar construction above, retaining its core as an edge cycle. Drilling the marked core recovers \(E(K')\), and the canonical satellite pieces recover the original knot exterior. A knot exterior in the sphere determines its knot type up to the orientation conventions already used. An unmarked surgery triangulation has at most \(\exp(O(n+\log p))\) possible input knot types.

For the hyperbolic output first mark and drill its final filling-core link. CFMP recovery gives the one-vertex triangulation of \(M\). Mark its arch subset to recover the surgery triangulation, then mark and drill the earlier surgery core as above. Each stage uses simplex subsets or finite flags in a triangulation of the stated size; the numbers of choices multiply to an exponential bound. This recovers knot types, not every original sphere triangulation carrying the same knot.

Let \(\mathcal K_n\) count nontrivial knot types admitting an edge realization in a sphere with at most \(n\) tetrahedra. Let \(I_j^{(p)}\) count unlabelled integral homology sphere triangulations with \(j\) tetrahedra and \(Q_p(\pi_1)=1\), and \(J_j^{(p)}\) the hyperbolic subcount. There are universal constants \(A,C\) with
\[
 \mathcal K_n\le C^{\,n+\log p}\sum_{j\le A(n+\log p)}I_j^{(p)}.
\]
For each fixed \(p\) there are also constants \(A_p,C_p\) with
\[
 \mathcal K_n\le C_p^n\sum_{j\le A_p n}J_j^{(p)}.
\]

For \(D\ge2\), take \(p=\operatorname{lcm}(1,\ldots,D)\), whose logarithm is \(O(D)\). A proper subgroup of index \(d\le D\) would give a nontrivial transitive representation into \(S_d\), whose exponent divides \(p\). Thus \(M\) has no such subgroups, and no nontrivial representation into any finite group of order at most \(D\), at cost \(O(n+D)\). In particular \(D\) can be proportional to input size while the overhead remains linear. The hyperbolic conclusion has linear overhead only for fixed \(D\) in this construction. For the factorial knot family the starting size remains \(O(h\log h)\); these restrictions do not establish superexponential sphere growth.

## First homology in every finite pullback

For any closed connected orientable triangulated \(M\), the same construction with a specified choice of signs gives a closed hyperbolic \(X\) and an epimorphism \(\phi:\pi_1X\twoheadrightarrow\pi_1M\). For every finite-index subgroup \(J\le\pi_1 M\), including nonnormal ones, the induced map is an isomorphism
\[
 H_1(\phi^{-1}J;\mathbb Q)\ \longrightarrow\ H_1(J;\mathbb Q).
\]
One sign choice works for all \(J\), with the same size, volume, and inverse bounds as above. The integral conclusion for \(X\) itself holds when \(M\) is an integral homology sphere.

Let \(Y=M\setminus\operatorname{int}B^3\) be the vertex truncation after the arches. Start with the dual handlebody \(H\) and attach the three-dimensional edge 2-handles along its side annuli \(A_e\) to obtain \(Y\). Thickening by an interval gives a four-dimensional 2-handlebody \(W_0=Y\times I\) with one 2-handle for each edge. In \(\partial(H\times I)\) the attaching circle is the midlevel waist of \(A_e\). Removing open tubular neighbourhoods of these circles leaves the compact doubled exterior \(D(T')\), up to product collars. The annular parallel of each waist gives the product framing \(\alpha_e\). A meridian circles its normal disk by following a transverse spanning arc on each half of the double, giving \(\beta_e\) up to sign. This identifies the framing coordinates also for loop edges.

Increase each product framing by \(+4\) using the oriented 4-manifold convention. In previously fixed torus coordinates these choices give \(q_e=4\) or \(-4\) in the slope \(\alpha_e+q_e\beta_e\). Write \(W\) for the resulting 2-handlebody, with \(\partial W=X\). Its handle spine has the same attaching words and the same homotopy type as \(Y\), since the framing only changes the thickening. The inclusion of \(X\) followed by \(W\simeq Y\hookrightarrow M\) induces \(\phi\). Turning the handles upside down attaches only handles of indices \(2,3,4\) to the boundary collar, so \(\phi\) is onto.

Take the \(J\)-cover \(W_J\) and the corresponding \(J\)-cover \(W_{0,J}=Y_J\times I\). The boundary of \(W_J\) is connected because \(\phi\) is onto. Every attaching circle maps trivially into \(\pi_1W\), so each of its lifts is attached at degree one with the same \(+4\) change. The two handle complexes have identical cellular differentials. With rational coefficients \(H_2(W_J)=\ker\partial_2\) inside the vector space with coordinates indexed by the lifted 2-handles, since there are no 3-handles. The absolute intersection form for \(W_{0,J}\) vanishes because two 2-cycles of \(Y_J\) can be represented in distinct product levels. A change of framing by \(+4\) adds \(4a_e b_e\) to the intersection pairing of classes with signed handle coordinates \(a_e,b_e\). Only the normal push-off at that lifted core changes, linking its attaching circle four more times. Summing gives \(4\) times the coordinate inner product on \(\ker\partial_2\), hence the form is nonsingular. [Handle intersection calculation in finite covers](closed-hyperbolic-homology-realization.md)

Poincaré–Lefschetz duality identifies \(H_2(W_J;\mathbb Q)\to H_2(W_J,\partial W_J;\mathbb Q)\) with this intersection pairing. Also \(H_1(W_J,\partial W_J;\mathbb Q)=H^3(W_J;\mathbb Q)=0\). The exact sequence of the pair therefore identifies \(H_1(\partial W_J;\mathbb Q)\) with \(H_1(W_J;\mathbb Q)=H_1(J;\mathbb Q)\) via inclusion.

The constructed map \(X\to M\) has degree zero because it factors through \(Y\), which has \(H_3(Y)=0\). Kawauchi's imitation theorem supplies a degree-one map preserving homology with local coefficients, and Auckly–Kim–Melvin–Ruberman obtain hyperbolic partners by invertible homology cobordisms. The quantitative transfer here uses the explicit cusp chart, the fixed absolute framing change, and the recoverable core link. [Cochran–Masters, Proposition 1.2 (Kawauchi)](https://math.rice.edu/~cochran/virtualbetti8_8.pdf#page=2) · [Auckly–Kim–Melvin–Ruberman, Theorem A](https://arxiv.org/pdf/1804.03777#page=2)
