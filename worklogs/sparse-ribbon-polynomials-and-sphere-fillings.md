# Factorially many Alexander polynomials with four ribbon intersections per band

Let \(R(r)\) count distinct Alexander polynomials of knots in \(S^3\) that bound an immersed ribbon disk with at most \(r\) ribbon intersections. For every \(m\ge1\),
\[
                          R(8m)\ \ge\ m! .                       \tag{1}
\]
The boundary knot polynomial recovers the entire permutation. So do the torsion orders in the abelianizations of the knot group's first \(100(2m-1)\) cyclic-cover subgroups. All these abelianizations have free rank one.

For each permutation a triangulated genus-\(m\) handlebody of \(O(m)\) tetrahedra contains the immersed disk and its boundary edge knot. **Every embedding of this marked handlebody in \(S^3\)** gives the specified polynomial. The explicit full sphere meshes for all permutations currently use \(O(m\log(m+1))\) tetrahedra. The count (1) charges the ribbon intersections alone.

The [single travelling band construction](one-fusion-ribbon-knots-from-disk-visits.md) allows arbitrary repeated letters and sharpens the leading asymptotic in the ribbon intersection budget, even among fusion-number-one knots. The same two-path graph used below also yields distinct ordinary adjacency spectra of constant-degree directed Schreier graphs. [Schreier graph construction](schreier-spectra-from-the-two-path-ribbon-family.md)

## Two paths and an integer determinant

Take vertices \(L_1,\ldots,L_m,R_1,\ldots,R_m\). For \(i<m\) give \(L_i\) two outgoing arcs, one to \(L_{i+1}\) and one to \(R_{\pi(i)}\). Give \(L_m\) two arcs to \(R_{\pi(m)}\). Give \(R_j\) two arcs to \(R_{j+1}\) for \(j<m\), and give \(R_m\) two arcs to \(L_1\). Let \(W_{ij}\) be the number of arcs from \(i\) to \(j\), \(h=2m\), and \(B=W-2I\).

Every simple directed cycle uses the return \(R_m\to L_1\) and exactly one exit \(L_i\to R_{\pi(i)}\). No two cycles are vertex-disjoint. Write \(r_i=m-\pi(i)\) and \(\ell_i=i+1+r_i\). The determinant expansion by disjoint directed cycles gives
\[
 D(z)=\det(I-zW)=1-\sum_{i=1}^m 2^{1+r_i+[i=m]} z^{\ell_i}.       \tag{2}
\]
The first factor of two counts the two return arcs. The \(r_i\) right-path steps contribute \(2^{r_i}\).

Given \(m,D(z)\), the sum of coefficients of \((1-D(z))/2\) is \(2^m-1+2^{r_m}\). Recover \(r_m\), then subtract the extra term \(2^{r_m}z^{m+1+r_m}\) from that polynomial. A binary digit in position \(r\) at degree \(\ell\) now gives \(i=\ell-1-r\) and \(\pi(i)=m-r\). The \(r_i\) are distinct even among summands of the same degree. This prevents carries from identifying two permutations.

## An actual ribbon disk and its knot group data

Take disjoint oriented disks \(D_0,D_1,\ldots,D_h\). A single band joins each leaf disk \(D_v\) to the root disk \(D_0\). If the heads of the two arcs out of \(v\) are \(j,l\), give its band, read from the leaf to the root, the four signed disk passages
\[
        w_v=x_jx_v^{-1}x_lx_v^{-1}.
\]
Here \(x_u\) is the positive meridian of \(D_u\). Choose the local crossing convention in which the band relation is \(x_v w_v x_0^{-1}w_v^{-1}=1\). Each letter describes a transverse passage of the band through a disk interior, producing one ribbon arc. All bands have disjoint interiors from one another. Their attachment graph on the disks is a star, so the parameter surface is a disk. This gives \(4h=8m\) ribbon arcs, including when \(j=l\).

Pushing the immersed disk into the four-ball gives a disk exterior with one meridian generator per minimum and one conjugacy relation per band. Under \(x_u\mapsto t\), each pair \(x_jx_v^{-1}\) has exponent zero. Its evaluated Fox derivative in column \(b>0\) is \(\delta_{jb}-\delta_{vb}\). The leaf columns of the Fox matrix of the displayed relators therefore form \(I+(t-1)B\). The root column is the negative sum of the leaf columns by the Fox identity, so the maximal minors agree up to sign. The ribbon disk polynomial and the boundary knot polynomial are respectively
\[
       f(t)=\det(I+(t-1)B),\qquad
       \Delta(t)=f(t)t^d f(t^{-1}),\quad d=\deg f .                \tag{3}
\]
We normalize the boundary polynomial by taking its least exponent to be zero and its value at one to be one. Formula (3) uses the Alexander norm identity for a ribbon disk. [Ribbon codes and the disk group, §5.3](https://arxiv.org/html/2409.12910v1#S5.SS3) · [Friedl–Misev–Zupan, Lemma 3.1 and §4](https://arxiv.org/html/2408.11618v1)

The graph is strongly connected and every row of \(W\) sums to two. Its Perron eigenvalue \(2\) is simple. Each nonzero eigenvalue \(\lambda\) of \(B\) satisfies \(|\lambda+2|\le2\), hence \(\operatorname{Re}(1/\lambda)\le-1/4\). The degree of \(f\) is exactly \(d=h-1\), and every root \(1-1/\lambda\) has real part at least \(5/4\). All roots of the reciprocal factor in (3) have modulus at most \(4/5\). Consequently \(\Delta\) gives \(d\) and \(m=(d+1)/2\). Its outside roots with their multiplicities, together with \(f(1)=1\), uniquely identify \(f\). The characteristic polynomial of \(B\) is \(x^h f(1-1/x)\), and replacing \(x\) by \(x-2\) gives the characteristic polynomial of \(W\). Reversing its coefficients in dimension \(h\) recovers (2). This proves (1) and also distinguishes different bank sizes.

For an integral version of the inverse write \(\chi_B(x)=xq(x)\). The reduction of \(W\) modulo two has no directed cycles, and \(B\equiv W\bmod 2\), so \(q\equiv x^d\bmod 2\). Transforming (3) gives
\[
              x^{2d}\Delta(1-1/x)=q(x)(-1)^d q(1-x).
\]
Its two monic factors reduce to the coprime polynomials \(x^d\) and \((x-1)^d\). Coprime factor lifting modulo successive powers of two uniquely identifies \(q\). [Exact determinant, Fox matrix and inverse checks](verify_sparse_ribbon_polynomials.py)

In the usual notation \(\mathfrak R_r\) for the set counted by \(R(r)\), this proves \(\log|\mathfrak R_r|=\Theta(r\log(r+1))\) as \(r\to\infty\). For the matching order of magnitude, contract edges without marks in a ribbon code. A code with at most \(r\) marks then has at most \(r+1\) disks. Give its tree a root and a planar order, distribute the marks among the ordered edges, and give each mark its signed disk label. These choices number at most \(\exp(O(r))[2(r+1)]^r\) since rooted plane trees are counted by Catalan numbers and the distributions by weak compositions. The polynomial is determined by the code. [Code invariance and edge contraction, Corollary 4.5 and Lemma 5.1](https://arxiv.org/html/2408.11618v1#S5)

## Linear-size handlebody and the cost of closing it

Keep one tube for each directed arc type with positive weight. Parallel copies in the same direction share a tube. The return and an oppositely directed exit keep separate tubes even if they have the same ends. The support has \(2m\) vertices and \(3m-1\) tubes. Thickening its vertices to balls and its tubes to one-handles gives a genus-\(m\) handlebody \(H_\pi\). Every vertex has bounded valence.

Put one small leaf disk in each vertex ball. Use a spare longitudinal sector in each tube of a spanning tree and a patch in each vertex ball to make a ribbon neighbourhood of a parallel copy of the tree. This is an embedded disk and serves as \(D_0\). It has a free boundary interval at each vertex. Put the root foot of the corresponding band on that interval beside the local leaf disk. The cyclic order of the root feet is free.

A band starts at its leaf foot, follows a private track of the tube to \(j\), passes through \(D_j\) positively, goes around its free rim and returns along a second track. It makes the negative passage through \(D_v\) locally, repeats for \(l\), and ends at the root foot. Use fresh small intervals when a target repeats. In each tube the bounded set of parallel tracks and the possible tree strip are mutually disjoint. In a vertex ball the tree patch can be put in a side collar, leaving its attachment interval accessible. Allocate distinct transverse intervals to the intended passages through the leaf disk. Connect the resulting endpoints by disjoint arcs in the rest of the ball, avoiding the sheets and going around their free edges as needed. The sheets have free edges in the interior, leaving their complement connected. Thicken the arcs narrowly to bands. The maximum number of feet, passages and tracks in a ball is absolute, so the finitely many local port orders and signs require only bounded PL templates. All double arcs, the image of the disk and its boundary knot can be made subcomplexes at total cost \(O(m)\).

Every PL embedding of \(H_\pi\) in \(S^3\) preserves the signed ribbon code up to an overall mirror, which preserves the polynomial. Thus all these invariants occur for actual knots in \(S^3\). A tetrahedron count must also pay for the exterior of the embedded handlebody. Doubling the displayed chart gives \(O(m)\) tetrahedra in \(\#^m(S^1\times S^2)\). A complementary handlebody and gluing giving \(S^3\) always exist topologically. Their relative triangulation cost is the outstanding quantity.

A sphere of size \(T\) already carrying the support graph as an edge subcomplex, allowing subdivided edges, supplies its vertex and tube charts after bounded derived refinement at \(O(T+m)\) total cost. A two-bank permutation tangle of size \(T\) supplies this graph by adding the two ordered bank paths and one exterior return from \(R_m\) to \(L_1\). The paths run on separate short bank strips, and a single outside connecting arc costs at most the size of the boundary chart. An inexpensive sphere embedding of the graph can be used even if the matching arcs no longer constitute a tangle in the original ball. Existing permutation meshes give the \(O(m\log(m+1))\) sphere bound for every input. [Permutation meshes in balls](../fixed-scaffold-word-enrichment.md)

Let \(S(N)\) count unlabelled \(S^3\) triangulations with at most \(N\) tetrahedra, and \(A(N)\) count distinct polynomials of (3) arising on edge knots with the same budget. Then for absolute \(c,C\),
\[
              A(N)\le 2^{6N}S(N),\qquad S(N)\le e^{cN} A(CN).
\]
The first inequality counts edge subsets. For the second, a sphere of size \(n\le N\) supplies a permutation on \(m=2n\) sites from an Euler tour of its tetrahedron dual, carried by a tangle of size \(O(n)\). The decoded permutation pairs the visits in this tour and hence determines the dual graph. At most \(24^n6^{2n}\) face assignments and maps realize that graph. Apply the linear transfer and exact inverse above to this particular tangle. The sphere growth question thus survives restriction to these ribbon polynomials. [Construction of the Euler port](expanding-theta-port-reduction.md#from-a-sphere-to-an-involution-port)

## A linear cutoff for cyclic subgroup homology

Let \(X_n\) be the cyclic index-\(n\) cover of the knot exterior. Since no root of (3) lies on the unit circle, \(H_1(X_n;\mathbb Z)\) has rank one for every \(n\). For any known degree bound \(D\ge d\), the orders of its torsion subgroups through \(L=100D\) determine \(f\) and \(\pi\). This quantitative argument uses the uniform root separation in this family. [Fox's cyclic-cover formula as stated by Friedl, Theorem 1.1](https://friedl.app.uni-regensburg.de/papers/fried-theorem.pdf#page=1)

Write \(f(t)=a\prod_{j=1}^d(1-z_jt)\), with \(|z_j|\le\rho=4/5\). The real factors and conjugate pairs give \(a=f(0)>0\), and \(f(1)=1\) gives \(a\le(1-\rho)^{-D}=5^D\). By the cyclic-cover formula the positive square root of the torsion order is
\[
                U_n=a^n\prod_j(1-z_j^n).
\]
Real factors are positive and conjugate pairs multiply to positive real numbers. The inequalities \((1-\rho^L)^{d/L}\le U_L^{1/L}/a\le(1+\rho^L)^{d/L}\) give \(|U_L^{1/L}-a|\le5^D\rho^L<1/2\). Round to obtain \(a\).

Put \(p_k=\sum_j z_j^k\) and \(H_n=-\log(U_n/a^n)\). Absolute convergence gives
\[
 H_n=\sum_{\ell\ge1}p_{n\ell}/\ell,\qquad
 p_k=\sum_{\ell\ge1}\mu(\ell)H_{k\ell}/\ell,\qquad
 |H_n|\le5D\rho^n.
\]
The second equality follows by collecting divisors and using \(\sum_{\ell\mid s}\mu(\ell)=[s=1]\). For two polynomials with equal torsion data through \(L\), the omitted tails give
\[
           |p_k-\widetilde p_k|\le50D\rho^L\quad(1\le k\le D).
\]
Indeed \(\sum_{k\ell>L}\rho^{k\ell}/\ell\le\rho^L/(1-\rho^k)\). In the truncated polynomial algebra through degree \(D\) with the sum of absolute coefficients as norm, \(\log(f/a)=-\sum_{k=1}^D p_k t^k/k\) has norm at most \(D\log5\). The two truncated logs differ by at most \(50D^2\rho^L\). Exponentiation has Lipschitz constant \(5^D\) along their line segment, by its power series and submultiplicativity. Multiplying by the common \(a\) gives a coefficient discrepancy at most \(50D^2 25^D(4/5)^{100D}<1\) for \(D\ge1\). The two polynomials have integer coefficients and therefore agree. A constant \(f\) is fixed by \(f(1)=1\).

An independent finite check used all nine permutation inputs through three strands. Direct integer determinants of the commuting matrices \((I-B)^n-(-B)^n\) gave 3,700 positive values of \(U_n\) through the respective cutoffs. Truncating the Möbius sum, exponentiating and rounding recovered every coefficient of every \(f\). The determinant identity follows by factoring over the eigenvalues of \(B\), including its zero eigenvalue.

The groups in this last test are characteristic subgroups of the knot group. The star presentation preceding (3) is the group of a ribbon disk exterior in the four-ball. The count of sphere triangulations uses the unmarked ambient three-sphere.
