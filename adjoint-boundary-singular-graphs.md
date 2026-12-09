# Euclidean boundary signatures and adjoint cohomology for sphere point stabilizers

Fix \(L\ge7\), \(G_L=[3,3,L]^+\), and \(\lambda=\operatorname{lcm}(2,3,L)\). Let \(X\le G_L\) have finite index \(a\), with one boundary component whose underlying surface is a sphere. Consider a doubly transitive degree-\(m\) action of \(X\) whose point stabilizer has rational first Betti number zero and exactly one boundary component, also a sphere. These conditions hold for every natural alternating or symmetric step in the [one-boundary sphere criterion](one-boundary-sphere-tower-target.md), including steps from parents with singular vertices. Set
\[
 V=\mathbb Q^m/\mathbf1,\qquad D=\dim H^1(X;\operatorname{End}V).
\]
The following bounds are uniform in \(X\).

* If \(m\ge64\lambda\) and \(D+m\le m^2/(32\lambda)\), there are three or four selected boundary cone points, with orders \(d_i\) forming one of
\[
             (2,3,6),\quad (2,4,4),\quad(3,3,3),\quad(2,2,2,2).
\]
Assign \(d_i=1\) at every other point. Each \(d_i\) divides the corresponding meridian image order. The sum of the supports of the permutations \(\sigma_i^{d_i}\) is at most \(4L(D+m)/m\).
* If \(m\ge64\lambda\) and \(D<m/3-32L\), all these powers are **identities**. The complete boundary permutation action then factors through one of the four Euclidean sphere orbifold groups. In this range there are at most \(C(a+1)^4m^2(1+\log m)\) possible boundary actions up to sheet relabelling fixing the base sheet, for an absolute \(C\).
* For \(m\ge192\lambda\), every such action has \(D\ge m/6-12\). In particular, vanishing of the adjoint cohomology is impossible for these primitive steps, even when their parent has singular vertices.

The support estimate concerns meridians at the actual boundary cone points. The proof imposes no parity condition on the number of boundary cone points of each order.

## Riemann–Hurwitz and the defect in the meridian orders

Index the boundary cone points individually. Let \(q_i=\operatorname{ord}(\sigma_i)\) and \(u_{it}=|\operatorname{supp}(\sigma_i^t)|\), with the average \(\langle\cdot\rangle_i\) over \(t\bmod q_i\), including the identity power. Each \(q_i\) divides one of \(2,3,L\). Write \(o\) for the number of boundary orbits on ordered distinct pairs and \(g_2\) for the total genus of their boundary covers. The point boundary action is transitive. Riemann–Hurwitz on the two actions gives
\[
    \sum_i\langle u_{it}\rangle_i=2m-2,\qquad
    g_2=o-(m-1)+R,\quad R=\tfrac12\sum_i\langle u_{it}(m-u_{it})\rangle_i .
\]
Indeed the ordered-pair index of \(\sigma_i\) is \(\langle u_{it}(2m-1-u_{it})\rangle_i\); boundary cone points occur individually in these formulas. The full action on ordered pairs is transitive. Shapiro and \((\mathbf1+V)^{\otimes2}\) show that the rational first Betti number of its point stabilizer (the stabilizer of an ordered pair) is \(D\): the point-permutation cohomology and that of the trivial module vanish by the point-stabilizer hypothesis and transfer. Finite local isotropy has zero image in rational abelianization, so this Betti number also computes the underlying ordered-pair manifold's. Duality gives \(D\ge g_2\), in particular \(R\le D+m\). [Ordered-pair homology calculation](adjoint-boundary-count.md#the-boundary-of-the-ordered-pair-cover)

In the small quadratic range of the first assertion each \(\min(u_{it},m-u_{it})\le4q_iR/m\le m/8\). The powers with small support form a subgroup, since multiplying two of them moves at most \(m/4\) sheets and every large power moves at least \(7m/8\). Let \(d_i\) be the subgroup index in the image of this meridian. Rounding the small supports to zero and the large supports to \(m\) gives
\[
 \left|\sum_i(1-1/d_i)-(2-2/m)\right|\le4R/m^2.
\]
Every summand belongs to \(\lambda^{-1}\mathbb Z\), so the sum equals 2: its distance from 2 is at most \(2/m+4R/m^2<1/\lambda\). Each nonzero summand is at least one half and strictly less than one. Four of them force four twos; three give \(d_1^{-1}+d_2^{-1}+d_3^{-1}=1\), whose positive integer solutions with \(d_i\ge2\) are the three triples listed above. The support sum of the selected powers is at most \(L\sum_i\langle\min(u_{it},m-u_{it})\rangle_i\le4LR/m\). If the actual boundary orders admit none of the four divisor signatures, the small quadratic range is empty.

For the stronger conclusion set \(A=\frac12\sum_i\langle u_{it}\mathbf1_{d_i\mid t}\rangle_i\), \(B=\frac12\sum_i\langle(m-u_{it})\mathbf1_{d_i\nmid t}\rangle_i\), and \(W=\frac12\sum_i\langle\min(u_{it},m-u_{it})^2\rangle_i\). The rounded sum is 2, so the first Riemann–Hurwitz equation gives \(B-A=1\). Burnside's lemma on each small-power subgroup gives
\[
 T=2A=\sum_i\frac{\operatorname{ind}(\sigma_i^{d_i})}{d_i},
 \qquad \operatorname{ind}(\pi)=m-\#\operatorname{cycles}(\pi).
\]
Since \(R=m(A+B)-W\), we have the exact identity \(g_2=o+1+mT-W\). For \(D\le m\) the small quadratic range applies, \(A+B\le2R/m\le4\), and \(\max\min(u_{it},m-u_{it})\le8L\), giving \(W\le32L\). If \(T>0\), then \(T\ge1/3\). Indeed the possible \(d_i\) are \(1,2,3,4,6\); for even \(d_i\) the power permutation is even and any positive index is at least two. Thus \(D<m/3-32L\) forces \(T=0\), which means that every \(\sigma_i^{d_i}\) is the identity. The sphere relation for the boundary generators now gives the asserted Euclidean quotient.

Each of the four Euclidean groups \(\Delta\) has translation subgroup \(A_0=\mathbb Z^2\) with cyclic quotient of order \(h\le6\), as follows from the square or hexagonal translation-lattice models and the inversion model for \(h=2\). In a transitive action its image has \(s\le h\) orbits of equal length \(m/s\). On each orbit this abelian image acts through a regular quotient. Among ordered pairs whose two entries lie in the same such orbit, there are \(s(m/s-1)=m-s\) translation orbits. The cyclic quotient joins at most \(h\) of these per full orbit, so \(o\ge(m-s)/h\). For \(T=0\), \(q_i=d_i\le6\), \(A+B=1\), and \(\max\min(u_{it},m-u_{it})\le12\). Hence \(D\ge o+1-W\ge m/6-12\). For \(m\ge192\lambda\), positive \(T\) gives \(D\ge o+1+m/3-32L\ge m/6-12\); cases with \(D>m\) already satisfy the same bound.

To count the exact boundary actions, at most \(3a\) cone points occur: the single boundary covers the ambient \((2,3,L)\) turnover with degree \(a\). After choosing and ordering at most four of them, count the actual index-\(m\) subgroups \(J\) of the indicated \(\Delta\). The projection of \(J\) to \(C_h\) has index \(s\mid h\); put \(t=m/s=[A_0:A_0\cap J]\). There are \(\sum_{d\mid t}d\le t(1+\log t)\) sublattices of that index by Hermite normal form. For each, a lift of a generator of the specified cyclic image is determined modulo the sublattice by at most \(t\) choices, and this lift and the sublattice generate \(J\). This proves the polynomial bound for based boundary actions. It counts restrictions to the boundary group; extensions to \(X\) may differ. [Bonk–Meyer, Euclidean crystallographic group models](https://livrepository.liverpool.ac.uk/3014259/1/1009.3647v3.pdf#page=68)

## Interior vertices when the singular graph is a forest

Suppose the abstract singular locus of the parent is a forest of proper arcs and trivalent trees, with all leaves on the boundary. At a trivalent vertex the three outward meridians have product one after compatible choices of base paths and orientations, by the sphere link. Consequently the meridian of the entering edge of a rooted branch is a product of conjugates of the outgoing boundary leaf meridians or their inverses, using each once. Induct along that branch, regardless of its knotting. If the branch has one selected leaf, its entering permutation is within unnormalized Hamming distance at most the sum of the supports of the *other* leaf meridians from a conjugate of the selected meridian or its inverse. This follows by deleting those factors in a bi-invariant metric.

Write \(k=\sum_i|\operatorname{supp}(\sigma_i^{d_i})|\). In the small quadratic range, assume also \(Lk<7m/8\), as holds for instance when \(D+m<m^2/(8L^2)\). A component with exactly one selected leaf is impossible: its meridian is expressed by all other leaves in that tree, of total support at most \(k\), whereas the selected meridian moves at least \(7m/8\) sheets. If there were three selected leaves they would therefore belong to one tree. Consider the unique branching fork in its minimal subtree spanning them. Let \(r_1,r_2,r_3\le L\) be the actual orbifold orders at this vertex. The permutation of its \(j\)-th outward edge is within \(k\) of a conjugate of the corresponding selected leaf meridian or its inverse. Its \(r_j\)-th power is the identity, so the \(r_j\)-th power of that leaf meridian moves at most \(r_j k<7m/8\) sheets. It is a small power, hence \(d_j\mid r_j\). The spherical vertex link has \(\sum_j1/r_j>1\), contradicting \(\sum_j1/d_j=1\). Thus the four-involution signature is forced in this sector for forest parents, even with trivalent vertices. If \(T=0\), edges outside the minimal selected subtrees have trivial image. Suppressing bivalent vertices in the remaining active subgraph leaves either two disjoint strands or one four-ended tree with two vertices of type \((2,2,r)\) in the effective labels. If the central edge of that tree is killed, the two strands suffice. Components containing cycles in the singular locus need not be controlled by this pruning proof.

## The ambient parent

For \(X=G_L\) itself the boundary has only the orders \(2,3,L\). The small quadratic regime therefore requires \(6\mid L\) and the rounded triple \((2,3,6)\). In the exact regime the action factors through \(G_6=[3,3,6]^+\), since the order-\(L\) boundary meridian \(p\) is the varying Coxeter rotation and the added relation is \(p^6=1\). Thus Euclidean boundary monodromy can leave a finite-volume hyperbolic three-orbifold quotient.

If the point subgroup is also eligible and gives a one-vertex sphere triangulation with \(N\) tetrahedra in this exact sector, all edge degrees divide six. There are \(N+1\) edges, and their degrees sum to \(6N\). The deficits from six are among \(5,4,3,0\) and sum to six, forcing exactly two degree-three edges and all others degree six. In the regular ideal tetrahedral structure the two degree-three edges have isotropy of order two, yielding two proper singular arcs in the truncated ball. The double defined by the mod-two character sending both meridians to one is nonsingular and tiled by regular ideal tetrahedra. It has one torus cusp: its boundary is the connected double of a sphere branched at the four ends. [Coxeter rotation and edge degree dictionary](sphere-coxeter-quotient.md) · [Double along the two active arcs](adjoint-boundary-count.md#the-double-cover-of-the-two-remaining-strands)
