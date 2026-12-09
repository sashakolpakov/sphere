# Quantitative estimates for the homology restriction

Let \(\mathcal H_N\) be all actual free index-\(12N\) subgroups of \(\Gamma=A_4*_{C_3}S_3\), and let \(X_H\) be the compact vertex truncation. This note quantifies cancellation in the [finite-target homology formula](homology-conditioned-wreath-counts.md) and gives a positive alternative. The exponential counting estimate remains open.

## Sharp mod-two Betti range

The dual graph has \(N\) vertices and \(2N\) edges. Contract a maximal tree and put \(r=N+1\). Let \(D_H\) be the integral \(r\)-by-\(E\) abelianization matrix of the edge-meridian relations, one column per primal edge. Then \(H_1(X_H;\mathbb Z)=\operatorname{coker}D_H\). Each row is indexed by a paired triangular face and has at most three signed contributions, including multiplicities. Its \(\ell^1\)-norm is at most three.

Over \(\mathbb F_2\), the sum of all columns is the all-ones vector, since every triangle has three edge incidences. Thus \(\operatorname{rank}D_H\ge1\) and
\[
             0\le b_H=\dim H_1(X_H;\mathbb F_2)\le N.
\]
The upper bound is sharp for every \(N\ge2\). Frigerio–Martelli–Petronio construct orientable compact manifolds with a one-edge ideal triangulation of size \(N\), connected boundary of genus \(N\), and \(H_1\cong\mathbb Z^N\). These face pairings belong to our unrestricted ensemble. [Theorem 1.2(4) and §2](https://msp.org/pjm/2003/210-2/pjm-v210-n2-p05-s.pdf#page=5)

Consequently the mod-two projector needs only degree \(N\):
\[
 P_N(w)=\prod_{s=1}^{N}\frac{2^s-w}{2^s-1}
       =\sum_{j=0}^{N}a_jw^j,
 \qquad P_N(2^{b_H})=\mathbf1_{b_H=0}.
\]
The coefficient \(a_j\) has sign \((-1)^j\).

## Size of the cancellation

Put \(M_{N,j}=\sum_H2^{jb_H}=\widetilde B_N(C_2^j)\). The desired mod-two homology count is \(C_N=\sum_j a_jM_{N,j}\). The sum of absolute term sizes is \(A_N=\sum_j|a_j|M_{N,j}\). A subgroup with Betti number \(b\) contributes
\[
 \prod_{s=1}^{N}\frac{2^s+2^b}{2^s-1}
           =\Theta\bigl(2^{b(b-1)/2}\bigr),\qquad0\le b\le N,
\]
with absolute constants. Factor \(2^{b-s}\) for \(s\le b\); their product is \(2^{b(b-1)/2}\). The remaining factors are uniformly bounded using convergence of \(\prod_{k\ge1}(1+2^{-k})\) and \(\prod_{k\ge1}(1-2^{-k})\).

The examples with \(b=N\), the upper bound \(b\le N\), and \(|\mathcal H_N|=\exp(N\log N+O(N))\) give
\[
 \log A_N=\tfrac{\log2}{2}N^2+O(N\log N).
\]
Whenever \(C_N>0\), the same estimate holds for \(\log(A_N/C_N)\), because \(1\le C_N\le|\mathcal H_N|\).

If every moment is known only with an independent relative-error bound \(\varepsilon\), the worst permitted absolute error in the combination is \(\varepsilon A_N\), attained by matching error signs to \(a_j\). Keeping this error within \(e^{O(N)}\) therefore requires
\[
 \varepsilon\le\exp\bigl(-\tfrac{\log2}{2}N^2+O(N\log N)\bigr).
\]
Ordinary fixed-target relative asymptotics cannot simply be substituted term by term. Exact cancellation or correlated error estimates could avoid this limitation; it is not an obstruction to all representation-counting methods.

## A positive determinant

Set \(\Delta_H=\det(D_HD_H^{\mathsf T})\). Changing the dual spanning tree changes the integral graph-cycle basis unimodularly, so \(\Delta_H\) is independent of that tree. Orientations and orderings also do not matter. The row bound and Hadamard's inequality give
\[
                  0\le\Delta_H\le9^{N+1},\qquad\Delta_H\in\mathbb Z.
\]
It is positive exactly when \(H_1(X_H;\mathbb Q)=0\). Duality then forces spherical vertex links, and capping gives a closed rational homology sphere \(M_H\).

More precisely,
\[
              \Delta_H=\tau(G_H)\,|H_1(M_H;\mathbb Z)|^2,
\]
where \(G_H\) is the primal multigraph and \(\tau\) counts spanning trees. In the closed dual cell complex, \(\partial_3\) is the signed vertex-edge incidence matrix of \(G_H\). Since \(H_2(M_H;\mathbb Z)=0\), its image is the integral kernel of \(D_H\). Complementary maximal minors of \(D_H\) are proportional to those of a reduced graph incidence matrix. The latter are zero or \(\pm1\), nonzero precisely on spanning trees. The common nonzero absolute value of the maximal minors of \(D_H\) is their gcd, \(|\operatorname{coker}D_H|\). Cauchy–Binet proves the identity. This includes loops and multiple edges; a one-vertex graph has one empty spanning tree.

If \(R_N\) counts actual subgroups producing rational homology spheres, then
\[
              R_N\le\sum_{H\in\mathcal H_N}\Delta_H\le9^{N+1}R_N.
\]
The full counting proof now gives
\[
       \sum_{H\in\mathcal H_N}\Delta_H
           \le C^N N^{(1/3-1/126)N}.
\]
This uses the bound for every uncoloured rational homology sphere, the factor at most \(12N\) for flag roots, and \(\Delta_H\le9^{N+1}\). An exponential upper estimate on this positive sum would suffice for sphere counting and remains open. [Proof of the strict factorial-exponent saving](shared-edge-meridian-packing.md)

For a fixed prime \(\ell\), instead count the maximal minors nonzero modulo \(\ell\). This weight is zero unless \(H_1(X_H;\mathbb F_\ell)=0\), and otherwise equals \(\tau(G_H)\). It gives the analogous positive comparison for homology spheres over a fixed field.

## Earlier work and scope

The determinant expansion applies the higher-dimensional matrix-tree method, not a new matrix-tree theorem. [Duval–Klivans–Martin](https://arxiv.org/abs/0802.2576) gives the general torsion-squared weights. The argument above works directly with dual cells of generalized face pairings.

Rivasseau already uses the dual edge-face matrix, maximal-tree gauge fixing, and full rank in *Spheres are rare*. His ensuing bound uses globally coloured triangulations. Section 2 sends an arbitrary tetrahedral triangulation to a coloured one by 24-fold barycentric subdivision. This preserves the exponential-growth question but not a factorial exponent at the original tetrahedron count. His real rank test concerns rational first homology. [Rivasseau, §§2–3](https://arxiv.org/pdf/1303.7371#page=3)

The positive sum avoids the large cancellation of the finite-target projector. The full upper estimate above uses the planar vertex links together with the rank of the meridian relations. A separate class admitting a maximal occurrence minor with perfect-matching forcing number at most $k$ has sum at most $C^N N^k$. A universal sublinear forcing bound fails on explicit spheres with twelve-edge knots of linearly growing group rank. The positive wreath-cycle expression gives another exact route to the remaining exponential estimate. [Restricted estimate and counterexamples](determinant-forcing.md) · [Positive wreath formula](positive-homology-count.md)

The related bounded-degree short-cycle homology-basis counting problem is explicitly open in [Adiprasito–Lackenby–Souto–Yashfe, Problem 3 and Theorem 4](https://arxiv.org/html/2509.06275v1#S1.SS1). For the full cubic graph class, the spanning-tree argument gives $C_L^n n^{\beta_L n}$ with $\beta_L\le1/2-3/(2L)$, and the triangle–quadrilateral case is exponential. These graph-size bounds do not settle the unrestricted determinant sum. [Proof and historical comparison](short-cycle-cubic.md)

## The two-tree model and the determinant

At zero middle-graph couplings, the tree-decorated dynamical triangulation model gives each triangulation the weight \(\tau(G)\tau(G^*)\), apart from the automorphism and vertex-count factors. Here \(G^*\) is the 4-regular dual graph. On a triangulation of \(S^3\) this is exactly \(\Delta_H\tau(G^*)\). Moreover \(1\le\tau(G^*)\le4^{N-1}\), since orienting a tree toward a fixed root chooses one incident outgoing edge at each other tetrahedron. On a rational homology sphere the corresponding tree product has to be multiplied by \(|H_1(M;\mathbb Z)|^2\) to obtain \(\Delta_H\tau(G^*)\). The 2025 two-tree study uses Monte Carlo simulations and the restricted-degenerate convention. Its equations (10)–(11) give this precise weight; they supply no exponential bound for the entire two-tree ensemble. [Phases of tree-decorated dynamical triangulations, §§2.1–2.3](https://arxiv.org/pdf/2507.01604#page=4)

The Budd–Lionni triple-tree bijection imposes an additional condition on the residual graph of non-tree edges and non-tree triangles. Its enumerated class does not contain any one-vertex triangulation. Indeed their Theorem 1 gives the number of triangulation vertices as one plus the number of loops in the superposition of two perfect pairings of a nonempty set. There is always at least one loop. One sees the same obstruction in the generalized incidence convention by counting each triangle-side occurrence separately. With one vertex the primal spanning tree is empty. After choosing a dual tree there are \(N+1\) primal edges and \(N+1\) surviving triangles, giving a middle multigraph on \(2(N+1)\) vertices with \(3(N+1)\) incidences. Its first Betti number is \(N+1\) plus the number of its connected components. For an integral homology sphere the corresponding signed square incidence matrix is unimodular even though this multigraph always contains cycles. [Budd–Lionni, Theorem 1](https://arxiv.org/pdf/2203.16105#page=11) · [Middle graph definition](https://arxiv.org/pdf/2507.01604#page=3)

## Group field theory and coloured diagrams

Baratin et al., equation (37), express each leading melonic amplitude as the \(-\dim(G)/2\) power of a weighted spanning-2-tree sum, with torsion squared and complementary face-length factors inside the sum. Their nonzero radius of convergence concerns the leading melonic series. In dimension three, the number \(F_p\) used in equation (46) for \(2p\) graph vertices is \(\binom{4p}{p}/(3p+1)\). Fixed positive jacket degree is also tractable via finitely many reduced schemes. For the canonical coloured image of an arbitrary triangulation, the relevant degrees grow. For a connected closed 4-coloured triangulation on \(n=2p\) tetrahedra with \(V\) vertices, the sum \(\omega\) of the genera of the three jackets is \(3+3p-E=3+n/2-V\): each jacket has \(n\) vertices and \(2n\) edges, and each bicoloured face, corresponding to a primal edge, occurs in two jackets. An original \(N\)-tetrahedron triangulation with \(v\) vertices has \(N+v\) edges and \(2N\) faces. Its barycentric subdivision therefore has \(n=24N\), \(V=4N+2v\), and \(\omega=8N-2v+3\). For every one-vertex input the degree is **exactly \(8N+1\)**. Thus fixed-degree enumeration cannot be applied uniformly by this transfer. [Baratin et al., equations (37) and (46)](https://arxiv.org/pdf/1307.5026#page=6) · [Gurau–Schaeffer, fixed-degree coloured graphs](https://arxiv.org/abs/1307.5279)

At finite spin cutoff \(\Lambda\), Magnen, Noui, Rivasseau and Smerlak bound each order-\(n\) vacuum graph amplitude by \(K^n\Lambda^{6+3n/2}\) in the Boulatov model and \(K^n\Lambda^{6+3n}\) in its modified BFL version. Their constructive Theorem V.1 gives Borel summability of the latter perturbation series. Borel summability permits ordinary coefficients of factorial size. These are bounds on individual amplitudes and a resummation of a model with additional interactions. Neither gives ordinary coefficient convergence for the positive sum of \(\Delta_H\) over generalized uncoloured gluings. [Magnen–Noui–Rivasseau–Smerlak, Theorems III.1–III.3 and V.1](https://arxiv.org/pdf/0906.5477#page=6)
