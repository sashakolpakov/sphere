# Repeated face joins raise the unrestricted sphere growth rate above 10.49241488

For unlabelled generalized triangulations of \(S^3\) with \(N\) tetrahedra, the unrestricted all-size growth rate satisfies
\[
                      \lim_{N\to\infty} S_N^{1/N}>10.49241488.
\]
The previous certificate gave \(9.8503547747\). All counts below use actual unequal-size spheres. First we feed counts obtained by joining spheres back into the bounds from Pachner and lune moves and conversely. Then we sum over face trees of every size and depth. The finite cutoff below applies to the one-vertex *pieces*. [Previous four-tetrahedron join](four-tetrahedron-joins-at-the-one-vertex-growth-rate.md) · [Existence of the unrestricted rate](../sphere-growth-alternatives.md)

## A prefix decision for which joined pieces to take out

Let \(a_n\) count fully flagged one-vertex spheres. Insert \(k\) ordered flagged guests into the face lists of a parent of size \(n\). Each guest of size \(m\) costs \(m+4\) and admits six assignments at its incoming bank. The possible guest regions in a flagged output form an inclusion forest. Each has five tetrahedra outside all its proper descendants, all away from the flagged tetrahedron. A choice of disjoint regions determines all input data in at most one way by flattening those regions and following the lists from the restored parent flag. [Private tetrahedra and inverse](four-tetrahedron-joins-at-the-one-vertex-growth-rate.md)

Read that forest from its maximal regions inward. At each reached region independently stop with probability \(p\), taking that region, or continue into its children. A prescribed valid selection of \(k\) guests has probability \(p^k(1-p)^b\), where \(b\) is the number of reached regions passed over. The five private cells of each such region lie in the surviving parent and avoid its flag. This includes regions containing a selected guest because their private cells avoid every proper descendant. Consequently \(b\le f(n)=\lfloor(n-1)/5\rfloor\). Selected guest configurations, including the empty configuration, are disjoint outcomes of this experiment. In particular the unrestricted guest series \(A(z)=\sum a_m z^m\) satisfies
\[
 \bigl(1-(1-p)^{f(N)}\bigr)a_N\ \ge\
 \sum_{\substack{k\ge1,\ n\ge1\\n+5k\le N}}
 (1-p)^{f(n)}(6p)^k {2n+k-1\choose k}
 a_n [z^{N-n-4k}] A(z)^k .
\]
The factor removed on the left is a lower bound on the probability of the empty reading. At \(p=1\) use \(0^0=1\). In particular all parents on at most five tetrahedra accept arbitrary unequal lists with a unique maximal-region reading across these parent sizes. The prefix decisions are made by a decoder on the finished triangulation, so they cost no new tetrahedra.

A second source of guests is the inventory of spheres with no visible join collar. At size \(N\), the number of flags on spheres with a collar is at most \(6N\sum_{i+j=N-4}a_i a_j\). This is the mass with a marked collar, multiplied by \(24N\) to flag the output. For \(8\le N\le15\) its right hand side has upper bounds from the census through size ten. Subtract this upper bound from the known lower flag count and use zero whenever it is stronger. Together with the exact collar-free counts through seven this gives a lower inventory for the positive reassembly formula with any number of primitive pieces. [Marked collar formula](rooting-a-sphere-inside-a-four-tetrahedron-join.md) · [Exact primitive reassembly](exact-reassembly-from-collar-free-spheres.md)

At each cutoff, take the coefficientwise maximum with these reassemblies and apply the prefix decision, the previous mixed-size joins, and the marked-edge inequalities repeatedly until the integer lower bounds stabilize. Each update at size \(N\) keeps the current bound and derives its other terms from smaller sizes. Induction on \(N\) shows this iteration terminates for every finite cutoff. In particular an output of one construction can serve as an input of either one on a later pass. We combine overlapping counts by taking maxima. [Marked-edge inequalities](reusing-lune-tetrahedra-and-folded-face-channels.md)

## Summing every six-tetrahedron face tree

Let \(A_0(X)\) be any finite polynomial of one-vertex flag lower counts. Write \(I,J\) for the face decoration weights, and \(D_0,D_1,D_2\) for the tetrahedron weights at corner types \(aaaa,aaab,aabb\), respectively. Use the previous stellar depth eight and its bare two- and five-tetrahedron cores. Set
\[
 X=z I^2D_0,\qquad Y=6z^6I^2J^{10}D_1^4D_2^2,\qquad
 \alpha=L\log X,\quad\beta=L\log Y,\quad L=\tfrac{1+u}{2}\partial_u .
\]
These weights and their logarithmic derivatives are enclosed with rational arithmetic. A six-tetrahedron tree with \(k\) pieces of combined size \(s\) has decoration proportional to \(X^sY^{k-1}\). Its contribution to the native flagged operator has a factor \(\alpha s+\beta(k-1)\). [Tree profile and labelled-tree count](stacking-six-tetrahedron-joins-on-all-sphere-faces.md) · [Decoration weights](multivertex-cores-in-the-sphere-growth-certificate.md)

The contribution of the whole tree inventory, including the one-piece term, is
\[
 \alpha A_0\!\left(\frac{X}{(1-w)^2}\right)+\beta\,\frac{w^2}{Y},
 \qquad w=YQ(w),\qquad Q(v)=\frac{1}{1-v}A_0\!\left(\frac{X}{(1-v)^2}\right).
\]
Use the least formal solution. To check the sum, let \(U\) be the mass of trees of at least two pieces before applying \(L\). The tree formula gives
\[
 U=2\sum_{k\ge2}\frac{Y^{k-1}}{k(k-1)}[v^{k-2}]Q(v)^k .
\]
Indeed extracting \(X^s\) from the last power leaves the placement coefficient \({2s+2k-3\choose k-2}[x^s]A_0(x)^k\). Lagrange inversion gives \(Y^2 U_Y=w^2\) and
\(U=2\int_0^w Q(v)\,dv-w^2/Y\).
Differentiating this identity at fixed \(Y\) cancels the two endpoint derivatives. Since \(2XQ_X(v)=\partial_v A_0(X/(1-v)^2)\), it gives \(XU_X=A_0(X/(1-w)^2)-A_0(X)\). Adding the old one-piece contribution \(\alpha A_0(X)\) proves the formula. The two small overlaps with the coarse two-vertex census remove 6,912 and 62,208 flags, respectively, exactly as in the finite tree calculation.

## Exact certificates

| One-vertex pieces through | Certified unrestricted base | Centre \(u\) | Spacing |
| ---: | ---: | ---: | ---: |
| 75 | 10.1719592 | 0.47399750 | 0.000001 |
| 125 | 10.34067042 | 0.46084815 | 0.000025 |
| 175 | 10.42397959 | 0.44140339 | 0.000001 |
| 250 | 10.49241488 | 0.40778422 | 0.000002 |

The same census through size ten underlies all four rows. For each row evaluate the decorated operator minus \(u\) at the centre plus \(-2,-1,1,2\) times the spacing. The lower and upper iterations of \(w=YQ(w)\) use outward rounding on a \(10^{-28}\) grid. A stationary upper-grid value is a supersolution of the true increasing map. The derivative term is evaluated as \(\beta Y Q(w)^2\), which is increasing in the enclosed inputs. The exact infinite tree sum is the positive sum of decorated flagged constructions, hence convex in \(u\) on its domain. The two outer secants give a positive lower bound on its difference from the diagonal over the entire nonnegative domain. For the last row the rational lower margin exceeds \(1.25\cdot10^{-7}\). The native fixed-point argument converts strict positivity into the strict growth bound. [Native fixed-point and flag argument](closed-sphere-cores-and-unrestricted-triangular-insertions.md) · [Executable certificate](verify_prefix_pruning_sphere_rate.py)

The gain with increasing cutoff has a combinatorial explanation. Each new positive one-vertex coefficient brings in fresh flagged configurations even if it is used only as a single piece. For instance, its two lists of native face decorations per tetrahedron give \(2(L\log I)a_n X^n\ge 6a_n z^{n+4}(1+u)^2\). Here \(L\log I=3(L\log J)z^2J^3/(1-z^2J^3)\), \(L\log J\ge z^2(1+u)^2\), and \(X\ge z\). All tree terms involving that size are additional. Thus successive inventories give strictly greater pressure at every interior \(z>0,u\ge0\). The sizes of the certified gains depend on the new coefficients. The four numerical witnesses establish finite thresholds; growth through every threshold would require estimates uniform in the proposed base.
