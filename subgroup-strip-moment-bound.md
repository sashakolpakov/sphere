# Actual subgroup moments and an upper bound for sphere pairings

The [finite-group strip transfer](finite-group-strip-transfer.md) combines with ordinary, not necessarily normal, subgroup enumeration and the classical Christoffel variational bound. This gives an exactly evaluable upper bound on the entire universal strip ensemble. The final construction proves that this unfiltered scalar bound remains factorially large in its stated computational range. The cost of evaluating the bound and the size of the resulting number are different questions.

## The ensemble and actual subgroups

Fix a path-stacked ball with \(m\) tetrahedra, and put \(g=m+1\). Its boundary dual has \(2g\) cubic spots. A record \(\theta\) pairs all spots and chooses one of the three reversing identifications at each pair. Write \(c(\theta)\) for the number of alternating blue return circuits and
\[
 \Pi_\theta=F_g/\langle\!\langle w_\beta:\beta\text{ a blue circuit}\rangle\!\rangle.
\]
All return words are those of the actual pairing. Let \(a_d(\Pi)\) count actual index-\(d\) subgroups, including nonnormal ones, and set
\[
 e_D(\Pi)=\sum_{d=2}^D a_d(\Pi).
\]
Every sphere record has \(e_D(\Pi_\theta)=0\). This necessary condition is allowed to admit other records.

For a set partition \(\pi\) of \([d]\), put \(Y_\pi=\prod_{A\in\pi}S_A\). Then
\[
 a_d(\Pi)=\frac1{(d-1)!}
 \sum_{\pi\in\operatorname{Part}([d])}
 (-1)^{|\pi|-1}(|\pi|-1)!\,|\operatorname{Hom}(\Pi,Y_\pi)|.       \tag{1}
\]
A homomorphism to \(S_d\) lies in \(Y_\pi\) exactly when its orbit partition refines \(\pi\). Partition-lattice inversion selects transitive actions. Each actual subgroup gives exactly \((d-1)!\) actions on \([d]\) with that subgroup the stabilizer of 1: label its cosets with its distinguished coset labelled 1. This proves the coefficient and normalization. In particular,
\[
 a_2=h_{C_2}-1,\qquad a_3=\tfrac12(h_{S_3}-3h_{C_2}+2),
\]
where \(h_Q=|\operatorname{Hom}(\Pi,Q)|\). These count subgroups of the completed group \(\Pi\), not normal subgroups of the original free stabilizer.

Fix integers \(D\ge2\), \(r\ge1\), and the common integer \(B=(D!)^{2r}\). Define
\[
 M_j=\sum_\theta B^{c(\theta)}e_D(\Pi_\theta)^j,
                  \qquad 0\le j\le2r,                       \tag{2}
\]
with zeroth power interpreted as 1. Expand using (1) and
\(h_{Q_1}\cdots h_{Q_j}=h_{Q_1\times\cdots\times Q_j}\).
Every target \(Q\) is a product of at most \(2r\) Young groups on at most \(D\) letters per factor. Its order divides \(B\). Giving each blue circuit \(B/|Q|\) passive colours makes its weight exactly \(B^{c(\theta)}\) in every summand. Thus the transfer evaluates all moments with the same loop weight before cancellation; that weight is not silently cancelled on individual records.

## A positive bound from rational linear algebra

Let \(H_r=(M_{i+j})_{0\le i,j\le r}\), and define
\[
 U_r=\min_{\deg p\le r,\ p(0)=1}
             \sum_\theta B^{c(\theta)}p(e_D(\Pi_\theta))^2.   \tag{3}
\]
Every summand is nonnegative, and a record with \(e_D=0\) contributes exactly \(B^{c(\theta)}\). Hence
\[
 \sum_{\theta:e_D(\Pi_\theta)=0}B^{c(\theta)}\le U_r\le M_0. \tag{4}
\]
The right inequality uses \(p=1\). At fixed ensemble, \(D\), and common weight \(B\), enlarging the polynomial degree only decreases the bound. This monotonicity keeps \(B\) fixed; changing it changes the measure.

The matrix \(H_r\) is positive semidefinite: it is the moment matrix of
\(\sum_\theta B^{c(\theta)}\delta_{e_D(\Pi_\theta)}\).
Write \(H_r=\left(\begin{smallmatrix}M_0&b^T\\b&A\end{smallmatrix}\right)\).
Positivity gives \(b\in\operatorname{im}A\). Solve \(Ay=b\) over the rationals. Then
\[
                             U_r=M_0-b^Ty,                  \tag{5}
\]
independently of the chosen solution, including when \(A\) is singular. If \(H_r\) is invertible this is \(1/(H_r^{-1})_{00}\). At degree one, \(U_1=M_0-M_1^2/M_2\) when \(M_2>0\), and \(U_1=M_0\) otherwise. No floating-point optimization is needed. This is the standard Christoffel variational construction, with the singular finite-support case proved above. [Lasserre, equations (3)–(5)](https://www.numdam.org/item/10.5802/crmath.380.pdf#page=4)

For a sphere with \(v\) vertices, Euler characteristic gives \(c(\theta)=m+v=g+v-1\ge g\). Therefore its number of records on the prescribed support is at most
\[
                                  B^{-g}U_r.                \tag{6}
\]
No restriction on \(v\) is imposed. Nonspheres, or records whose blue compression has nonspherical boundary, may increase the right side; this is harmless for the upper bound.

## Summing all universal supports in the same transfer

For \(m\ge2\), a path-stacked support has two triangular end caps and \(m-2\) rungs between three strands. Each rung subdivides two strands and connects the new vertices; the third strand bypasses it. There are three choices per rung. Include all the finitely many initial cap frames and both orientations. Let \(\mathcal E_m\) contain these support words and all their complete spot pairings, retaining the word as part of the record. Distinct words may give isomorphic supports; the permitted overcount is at most exponential. The single-tetrahedron support is handled separately.

The transfer sums (2) over \(\mathcal E_m\) without enumerating its support words. At a rung, sum the three possible local updates. The frontier contains three strand colours and, during a rung, a fourth exposed-edge colour. The geometric state is just the local cap/rung phase and the named strand positions. The cyclic orders at new spots are determined by this update. The processed-spot type histogram is unchanged in meaning. The terminal histogram factor counts every compatible physical pairing once, irrespective of the distance between its endpoints. This counts the entire word-marked ensemble without bounding the number of outstanding mates.

Denote (3) for these aggregate moments by \(U_r(m,D,B)\). Every Hamiltonian-dual sphere on \(m\) tetrahedra yields a record in \(\mathcal E_m\), by cutting along a Hamiltonian path. Every record reconstructs a single triangulation. The [barycentric subdivision and parent recovery theorem](dual-hamiltonian-subdivision.md) gives
\[
       S_N\le24\,B^{-(24N+1)}U_r(24N,D,B).                  \tag{7}
\]
This covers all unlabelled sphere triangulations, with the size change and parent multiplicity included. The words and temporary colours are encoding data; the input triangulations are uncoloured.

## Evaluation cost and the remaining estimate

For \(|Q|\mid B\), each ordinary edge has \(B\) combined active/passive colours. Triples modulo common \(Q\)-translation have at most \(B^3\) types. At a cut there are at most four ordinary frontier edges and an occupation vector of total at most \(2g\). Thus there are at most
\[
                        B^4\binom{2g+B^3}{B^3}
\]
states, up to a fixed geometric factor. Local transitions add a polynomial in \(B,g\). Integer bit lengths are \(O(g\log(g+2)+g\log B)\); partition coefficients and denominators add polynomial costs. Hence (7) is exactly computable in polynomial bit time in \(N\) for fixed \(D,r\).

Uniformly, if
\[
                         (D!)^{6r}\le g,                    \tag{8}
\]
then \(B^3\le g\) and the binomial state bound is at most \(2^{3g}\). The number of partition-product terms in the moments is \(\exp(O(rD\log(D+1)))=g^{O(1)}\) under (8). Target tables, type kernels and rational linear algebra have polynomial overhead. Therefore the aggregate bound is evaluable in \(2^{O(N)}\) bit operations. This permits logarithmically growing moment order at fixed \(D\), or \(D\) of order \(\log N/\log\log N\) at fixed order, with sufficiently small constants.

This is an evaluation-time theorem. An exponential sphere-growth theorem would require an exponential upper estimate on the right side of (7), for justified parameters. No claim is made that these index cutoffs detect all nonspheres. The existing fixed-target polynomial obstructions do not contradict (3): this optimizes an aggregate rather than requiring uniform pointwise suppression at every realizable quotient count. [Earlier distinction](simple-quotient-sphere-sieve.md)

The following construction settles a limitation of this unfiltered aggregate. Its accessible scalar moment bounds cannot be exponentially small. A useful continuation must impose an additional condition, such as vanishing first homology, before applying this scalar bound, or use a different statistic or majorant.

## Positive first Betti number forces a factorial lower bound on this majorant

Put \(m=288k\), \(g=m+1\). Uniformly for every \(D\ge2\), \(1\le r\le k\), and positive integer common weight \(B\),
\[
             B^{-g}U_r(m,D,B)\ge\exp(k\log k-O(k)).           \tag{9}
\]
The constant is independent of \(D,r,B\). Definition (3) makes sense whether or not \(B\) was chosen for the transfer calculation. For large \(k\), the computational range (8) is within this obstruction.

**Many records of each free rank.** The [six-tetrahedron construction of \(\#^2(S^1\times S^2)\)](stable-integral-handle-sums.md#integral-fundamental-cycles-attaining-the-leading-coefficient) is the \(d=3\) instance there. Choose the first generator of its \(F_2\) to act as an \(n\)-cycle and the second as any permutation. These \((n-1)!n!\) labelled transitive actions give at least \((n-1)!\) covering maps up to sheet relabelling. Each lifted triangulation has \(6n\) tetrahedra. Its projection is determined by the image of one complete flag, so forgetting the projection loses at most 144. Its fundamental group is \(F_{n+1}\) by Nielsen–Schreier.

For \(k\le n\le2k\), subdivide the interiors of \(4k-2n\) distinct tetrahedra. There are enough, since \(4k-2n\le2k\le6n\). These \(1\)-to-\(4\) moves give exactly \(12k\) tetrahedra and preserve the group. Erasing the subdivisions loses at most \(\exp(O(k))\): mark the old face adjacencies among the final ones, cut at them, and recover the parent tetrahedral blocks from their four original boundary triangles. There are exponentially many choices of these face marks.

The first barycentric subdivision has \(288k\) tetrahedra, a Hamiltonian dual and at most 24 parents. Cutting along a Hamiltonian path gives a record in \(\mathcal E_m\). A record reconstructs one triangulation. Thus for each of the \(k+1\) ranks \(b=k+1,\ldots,2k+1\), the ensemble has at least \(\exp(k\log k-O(k))\) records with group \(F_b\). These are closed manifolds, so \(c=m+v\ge g\), despite their positive first Betti number.

**Separated subgroup counts.** Every transitive \(F_b\)-action on \(d\) letters has \(d!\) extensions to \(F_{b+1}\). Consequently
\[
 a_d(F_{b+1})\ge d!\,a_d(F_b),\qquad e_D(F_{b+1})\ge2e_D(F_b)>0. \tag{10}
\]
Choose \(r+1\) available ranks, giving \(x_{i+1}\ge2x_i>0\). Their Lagrange coefficients at zero satisfy
\[
 |\ell_i(0)|\le\prod_{j=1}^i(2^j-1)^{-1}
                  \prod_{j=1}^{r-i}(1-2^{-j})^{-1}
              \le4\,2^{-i(i-1)/2}.
\]
The second product is less than 4: the first two direct factors multiply to \(3/8\), and the remaining direct product is at least \(1-\sum_{j\ge3}2^{-j}=3/4\). Also \(\sum_{i\ge0}2^{-i(i-1)/2}<3\). Hence \(\sum_i|\ell_i(0)|<12\). Interpolation of any degree-\(r\) polynomial with \(p(0)=1\) forces \(\max_i|p(x_i)|\ge1/12\). One whole factorial-sized rank class contributes at least its normalized mass divided by 144 to (3), proving (9).

The same interpolation also treats any polynomial f(e_D) of degree at most k with f(0)≥1 and nonnegative values on every record: some selected rank has f(x_i)≥1/12. Thus its normalized aggregate is factorially large. In particular the even Bonferroni majorants in the transfer note fail throughout that degree range as well.

This concerns scalar polynomial majorants on the unrestricted strip ensemble. It is not a sphere lower bound or a limitation on arbitrary subgroup methods. It does not exclude moments conditioned on homology, and identifies the conditioning needed before pursuing these particular bounds further.

## Ordinary index-five subgroups after integral homology conditioning

Let \(P\) be the Poincaré homology sphere. On \(M_m=\#^mP\) the number of actual subgroups of index five is
\[
 a_5(\pi_1M_m)=(121^m-1)/24.
\]
Indeed \(\pi_1P=\mathrm{SL}_2(5)\) has exactly \(121\) maps to \(A_5\), the trivial map and the \(120\) automorphic images of its central quotient map. Homomorphism counts multiply under the fundamental-group free product. Every permutation action on five letters has perfect image inside \(A_5\), whose proper subgroups are solvable. Thus precisely the nontrivial actions are transitive, and dividing by \(4!\) gives the number of actual index-five subgroups. The corresponding count by simple quotient kernels instead divides by \(120\). [Simple-quotient calculation](simple-quotient-sphere-sieve.md#obstructions-to-the-even-bonferroni-upper-sums)

Triangulating the connected sum of \(m\) copies of one fixed triangulation and applying the [one-vertex Hamiltonian recoding](dual-hamiltonian-subdivision.md#preserving-the-single-vertex) after the [one-vertex reduction](sphere-reduction.md#the-reduction-with-size-control) gives a native strip of size \(g=\Theta(m)\). The direct construction uses \(O(m)\) tetrahedra. Conversely the \(121^m\) homomorphisms to \(A_5\) require at least \(m\log 121/\log 60\) generators, and the strip presents this group on \(g\) generators. Here \(c=g\) and integral homology is that of the sphere.

For any cutoff \(D\ge5\) put \(e=e_D(\pi_1M_m)\ge(121^m-1)/24\). For even \(j\) with \(2\le j\le \exp(\eta m)\), where \(0<\eta<\log121\) is fixed, the Bonferroni upper weight on this one record is
\[
  \sum_{i=0}^j(-1)^i\binom ei
  =\binom{e-1}{j}\ \ge\ \left(\frac{e-1}{j}\right)^j
  \ \ge\ \exp(\Omega_\eta(mj)).
\]
The estimate holds for sufficiently large \(m\). Its \(B^c\) circuit factor cancels the normalization \(B^{-g}\); the determinant-square weight of the [graded leading coefficient](graded-strip-homology-transfer.md) is at least one here as well. All even Bonferroni weights are nonnegative. Consequently these ordinary-subgroup upper sums remain superexponential along this sequence for every growing even depth in the displayed range, even with exact integral homology imposed.

The lower bound holds with the inputs restricted further to closed hyperbolic integral homology spheres. Apply the [linear hyperbolic transfer](linear-hyperbolic-homology-sphere-transfer.md) to \(M_m\). It gives an \(O(m)\)-tetrahedron hyperbolic integral homology sphere \(X_m\) and an epimorphism \(\pi_1 X_m\twoheadrightarrow\pi_1M_m\). Inverse images of distinct index-five subgroups are distinct index-five subgroups. Strip recoding preserves the group, and the same lower bound on its number of generators gives \(g=\Theta(m)\). The depth estimate therefore survives the restriction to hyperbolic inputs.
