# Ordered-pair covers and small adjoint cohomology

Let \(K\) be the orbifold group of an oriented ball with finitely many disjoint proper singular arcs. Assume their orders are at most \(L\), where \(L\ge6\). This includes eligible one-boundary sphere parents in \([3,3,L]^+\). Consider a doubly transitive action on \(m\) sheets whose point stabilizer \(H\) has \(b_1(H;\mathbb Q)=0\) and whose underlying boundary cover is a single sphere. Every one-boundary sphere cover with natural alternating or symmetric monodromy satisfies these hypotheses in the doubly transitive degrees. Put \(V=\mathbb Q^m/\mathbf1\) and \(D=\dim H^1(K;\operatorname{End}V)\).

For \(m\ge 8L\), at least one of the following statements holds.

* \(D\ge m^2/(8L)-m\).
* There are two distinct arcs with meridian permutations \(x,y\) of even order. The sum of the supports of \(x^2,y^2\) and the meridians of **all** other arcs is at most \(2L(1+D/m)\). Both \(x\) and \(y\) move more than \(3m/4\) sheets when \(D+m<m^2/(8L)\).

### The boundary of the ordered-pair cover

Choose one meridian permutation \(\sigma_i\) per arc, of image order \(q_i\), including order one. At the two endpoints the inertia permutations are conjugate up to inversion. Let \(u_{is}=|\operatorname{supp}\sigma_i^s|\), for \(0\le s<q_i\), and let \(I_j(\sigma_i)\) denote the degree minus the number of cycles in the action on points (\(j=1\)) or on ordered distinct pairs (\(j=2\)). Burnside's lemma gives
\[
 I_1=q_i^{-1}\sum_s u_{is},\qquad
 I_2=q_i^{-1}\sum_s u_{is}(2m-1-u_{is}).
\]
Riemann–Hurwitz for the original connected sphere boundary gives \(\sum_i I_1(\sigma_i)=m-1\). Write \(o\) for the number of orbits of the **boundary** group on ordered distinct pairs. Summing Riemann–Hurwitz on those \(o\) surface covers gives their total genus
\[
 g_2=o-m(m-1)+\sum_i I_2(\sigma_i)=o-(m-1)+R,
 \qquad R=\sum_i q_i^{-1}\sum_s u_{is}(m-u_{is}).
\]
The full group is transitive on ordered pairs. The underlying compact oriented ordered-pair cover has rational first Betti number at least its total boundary genus, by Poincaré–Lefschetz duality. Passing from the orbifold group to the underlying fundamental group kills torsion, preserving rational abelianization. Transfer gives \(b_1(K)=0\). Decomposing the point and ordered-pair permutation modules and applying Shapiro gives \(D=b_1(K_{1,2})\), where \(K_{1,2}\) fixes an ordered pair. In particular \(R\le D+m-1-o<D+m\). [Shapiro calculation](acyclic-standard-deformations.md) · [Normal-core genus calculation](one-boundary-quotient-obstruction.md#boundary-genus-and-the-rational-first-betti-number-of-the-normal-core)

### Powers of meridians

Assume \(D+m<m^2/(8L)\). Since \(\min(u,m-u)\le2u(m-u)/m\), each power has either support less than \(m/4\) or support greater than \(3m/4\). In each cyclic group the small powers form a subgroup: inverses have equal support, and the support of a product of two small powers is less than \(m/2\). Let \(d_i\) be its index in \(\langle\sigma_i\rangle\). Replacing each support by its nearest value in \(\{0,m\}\) changes the **sum** of the averaged supports by at most \(2R/m\). Thus
\[
 \left|\sum_i(1-1/d_i)-(1-1/m)\right|\le 2R/m^2<1/(4L).
\]
Every \(d_i\) lies between 1 and \(L\). A single nontrivial term sums to at most \(1-1/L\). Three or more sum to at least \(3/2\). Two terms sum to one precisely when both indices are two, and otherwise they sum to at least \(7/6\). For \(m\ge8L\) only the two indices of order two are possible. In each of these two cyclic groups the generator is large and its square is small. In every other group all powers are small. Select the two squares and the other original meridians. Their total support is bounded by \(L\sum_i q_i^{-1}\sum_s\min(u_{is},m-u_{is})\le2LR/m\), as claimed.

### An exponential count with a hypothesis on the two surviving arcs

Fix the ball tangle and a real constant \(A\). Count actual index-\(m\) subgroups as above for which \(D\le A m^2/\log(m+1)\) and the two selected arcs give a virtually free orbifold group when their orders are reduced to two and all other arcs are erased. Their number is at most \(\exp(C_{K,A}m)\). In particular, the hypothesis holds if the two arcs form a rational tangle: a homeomorphism of the ball, allowed to move its boundary, takes this pair to two trivial vertical arcs, whose orbifold group with both orders two is \(C_2*C_2\).

Indeed, for large \(m\) the small-support alternative applies. For each of the finitely many pairs, add the relators \(x^2,y^2\) and all other original meridians to a fixed presentation of \(K\). The resulting quotient is exactly the orbifold group of the indicated two arcs, by the exterior meridian presentation. The total support of those added relators in the original action is \(O_{K,A}(1+m/\log(m+1))\), and \(b_1(H;\mathbb Q)=0\). The exponential-times-power bound near a virtually free quotient now gives the assertion. Its input from Lazarovich and Levit is linear permutation stability of each **fixed** virtually free quotient. Finite small degrees can be absorbed in the constant. [Counting theorem and proof](homology-near-virtually-free-quotients.md) · [Lazarovich–Levit, Remark 7.1](https://ems.press/content/serial-article-files/30267?nt=1#page=16)

The one-boundary identity for \(R\) applies without a virtually free quotient. General two-string tangles can have non-virtually-free order-two orbifold groups. The estimate also leaves the quadratic-adjoint sector open, even though its standard cohomology vanishes. This distinction concerns Weil's adjoint local rigidity criterion. [Weil, *Remarks on the cohomology of groups*](https://doi.org/10.2307/1970495)

### Every sufficiently large one-boundary action has nonzero adjoint cohomology

In fact **every** action in the initial hypotheses satisfies
\[
                         D\ge (m-3)/2\qquad(m\ge16L).
\]
No hypothesis on a two-string quotient is required. This lower bound concerns cohomology. A nonzero tangent space alone does not establish an actual complex deformation.

Suppose to the contrary that \(D<(m-3)/2\). Then \(R<3m/2<m^2/(8L)\) and the preceding two-index description applies. Let \(E\) be the sum, over the arcs, of the averaged supports of the small powers, assigning zero to large powers. Let \(F_0\) be the corresponding sum of fixed-point counts of the large powers, assigning zero to small powers, and put \(W=\sum_i q_i^{-1}\sum_s \min(u_{is},m-u_{is})^2\). Rounding the supports gives total \(m\), so the original Riemann–Hurwitz equality is \(m-1=m+E-F_0\). Therefore
\[
        F_0-E=1,\qquad E+F_0\le 2R/m<3,\qquad
        g_2=o+1+2mE-W .
\]
The small powers of each exceptional generator are precisely its even powers. Consequently
\[
        E=\sum_{i\ne x,y} I_1(\sigma_i)
                   +\tfrac12\bigl(I_1(x^2)+I_1(y^2)\bigr)
             \in \tfrac12\mathbb Z.
\]
Since \(E<1\), its only possible values are \(0,1/2\). If \(E=1/2\), the total averaged minimum \(E+F_0\) is two. Each individual minimum is at most \(2L\), giving \(W\le4L\). Hence \(D\ge g_2\ge m+2-4L\), contradicting the assumed bound.

If \(E=0\), only two meridians are nonidentity and both are involutions. Their fixed counts sum to two, so \(W\le2\). The boundary image \(B\) is a transitive, faithful permutation quotient of the four-cone sphere group \(\mathbb Z^2\rtimes C_2\) with the inversion action. The abelian subgroup image acts freely: the cyclic subgroup generated by any of its elements is normal in \(B\), and if that element fixes a sheet it fixes the entire transitive orbit. Hence \(|B|\le2m\). It follows that \(o\ge m(m-1)/|B|\ge(m-1)/2\) and \(D\ge g_2\ge o-1\ge(m-3)/2\), the final contradiction. [Four-cone group calculation](one-boundary-quotient-obstruction.md#boundary-genus-and-the-rational-first-betti-number-of-the-normal-core)

All the boundary estimates above assume one connected spherical boundary cover over the one boundary sphere of the parent and a fixed upper bound on inertia orders. The construction transferring the unrestricted sphere count to a single fixed eligible parent permits multiple boundary components. The separate criterion using one-boundary subgroups of a fixed Coxeter group allows varying and noneligible intermediate parents, with singular vertices. The present estimates apply to the arc-tangle parents under their stated hypotheses. [Fixed-parent construction](fixed-parent-sphere-count.md) · [One-boundary primitive criterion](one-boundary-sphere-tower-target.md)

### The double cover of the two remaining strands

For an actual ball point cover \(Y\), the character of \(K\) sending the two selected meridians to \(1\in\mathbb Z/2\) and the others to zero exists by mod-two linking number in the tangle exterior. Their original orders are even, so the character descends to the orbifold group. The underlying pullback over \(Y\) is a double cover ramified along the lifts of these two arcs with odd local degree. Each fixed sheet supplies one such arc, and each odd cycle of length at least three moves sheets under the square. Fixed counts for the two generators and supports for their two squares are all among the distinct weighted minima used above. The number \(s\) of branch arcs is thus at most \(2LR/m\).

If \(Y\) is a mod-two homology ball, its double branched on \(s\ge1\) such arcs has first mod-two Betti number \(s-1\). Indeed triangulate with branch subcomplex \(A\). Over \(\mathbb F_2\) there is a short exact sequence of cellular chain complexes
\[
 0\longrightarrow C_*(Y,A)\longrightarrow C_*(\widetilde Y)
                \longrightarrow C_*(Y)\longrightarrow0 .
\]
The first map takes a cell off \(A\) to the sum of its two lifts, and the second is projection. Consequently \(H_1(\widetilde Y)\cong H_1(Y,A)\cong\widetilde H_0(A)\); connectedness follows from ramification. With no branch arcs a double cover of a mod-two homology ball splits.

In the exact case with two active involutions the sum of their fixed counts is two. Erase the other labels and use order two on those two arcs. The upstairs double is an ordinary connected degree-\(m\) cover of the downstairs double branched along the two-string tangle. It is a mod-two homology solid torus: its boundary is the connected double of the sphere branched at the four arc ends, and its first mod-two Betti number is one. Thus a subgroup count for one-cusped mod-two homology-solid-torus covers of a fixed hyperbolic two-string tangle double would apply to this exact sector. Conversely, an individual ordinary cover of that tangle double need not descend to a sphere cover. For counting, the original sheet action restricted to the index-two subgroup is transitive here. For a fixed unlabelled restriction the possible extensions differ on one outer coset representative by the centralizer of that restriction, of order at most \(m\). Marking a sheet costs at most a further \(m\).

The figure-eight knot exterior is an explicit hyperbolic example of a double branched cover of a two-string tangle in a ball. More generally every strongly invertible knot exterior admits this description. Hence hyperbolic tangle doubles genuinely occur in this residual topological problem. [Kotelskiy–Watson–Zibrowius, *Thin links and Conway spheres*, figure-eight example](https://doi.org/10.1112/S0010437X24007152) · [The quotient tangle for a strong inversion](https://msp.org/obs/2022/5-1/obs-v5-n1-p10-p.pdf#page=5)

The exponential count for \(D\le A m^2/\log(m+1)\) extends to every selected pair whose double branched cover is Seifert fibered, including nonrational tangles. The whole order-two tangle orbifold group is then virtually \(\mathbb Z\times F_r\). A normal infinite cyclic subgroup with virtually free quotient, or the low-rank virtually polycyclic case, gives the required sparse-relator estimate on the original sheet action. [Cyclic extensions and the finite-extension argument](homology-near-cyclic-extensions.md#finite-extensions-and-seifert-fibered-tangle-doubles)

### Graph-manifold doubles for sphere point covers

For actual sphere point covers the same exponential count holds whenever the two selected arcs have a graph-manifold double admitting the Seifert-piece decomposition of the [graph-manifold near-quotient theorem](homology-near-graph-manifolds.md). It suffices here that the **ordinary** sign double has the indicated decomposition. The involution on this decomposition need not be controlled.

More precisely, suppose the underlying point manifold \(Y\) has connected spherical boundary and rational first Betti number zero, and put \(b_2'=b_1(Y;\mathbb F_2)\). Under the preceding small-support alternative set \(h=2L(1+D/m)\). The number of actual index-\(m\) subgroups with \(h\le h_0\) and \(b_2'\le b_0\), for a fixed parent and a pair satisfying the graph-manifold hypothesis, is at most
\[
                    \exp(C_Km)(m+1)^{2b_0+C_K h_0}.
\]
To see this, let \(R\) be the kernel of the character supported on the selected pair. The normal generators \(W\) added to \(K\) (the two squares and all other meridians) lie in \(R\). With \(u\in K\setminus R\), their normal closure in \(K\) equals the normal closure of \(W\cup uWu^{-1}\) in \(R\). Hence the quotient of this fixed finitely presented \(R\) by those specified words is precisely the ordinary double's manifold group. In the restricted \(R\)-action on the original sheets their total support is at most \(2h\).

There are at most two \(R\)-orbits. The total rational first Betti number of their stabilizers equals the sum of the underlying Betti numbers of the components of the sign pullback over \(Y\), since killing local finite isotropy preserves rational abelianization. Its mod-two first Betti number is at most \(2b_2'+s\), where \(s\le h\) counts the odd-width lifted branch arcs. Indeed the cellular exact sequence above bounds this Betti number by \(b_1(Y;\mathbb F_2)+\dim H_1(Y,A;\mathbb F_2)\le2b_2'+s\); it applies to the whole pullback, connected or disconnected. Thus the [graph-manifold count](homology-near-graph-manifolds.md) on the separate \(R\)-orbits, with their Betti and defect budgets summed, bounds the number of possible unlabelled restrictions by the displayed expression. The at most two orbit sizes and budget allocations cost only exponentially since all the actual budgets are \(O_K(m)\). Fixing a numbered representative, the possible images of an element of \(K\setminus R\) differ by a permutation centralizing the restricted action. Its centralizer has order at most \(2m^2\), since each of at most two transitive orbits is determined by the image of one point and a permutation of the orbits. One more sheet mark specifies an actual subgroup. There are finitely many pairs for the fixed parent.

In particular, for an underlying ball \(b_2'=0\). Bounds \(D\le Am^2/\log(m+1)\) give an exponential estimate for this graph-manifold-double sector, including all nonnormal sphere actions. The same conclusion holds with \(b_2'=O(m/\log(m+1))\). A rational homology ball alone need not have this mod-two homology bound. The earlier one-boundary universal criterion established by recoding concerns the fixed ambient group and all its possible intermediate parents, including parents with singular graph vertices. [One-boundary primitive criterion](one-boundary-sphere-tower-target.md)
