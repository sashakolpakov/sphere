# One fixed parent and natural monodromy for the full sphere count

The [degree-one marked-graph construction](degree-one-marked-graph.md#a-fixed-parent-in-the-original-order-180-coxeter-group) realizes the same comparison at parameter 180. The construction here uses only degree-nine marked edges and serves as the independent parameter-1620 proof.

Let \(G=[3,3,180]^+\), \(G_*=[3,3,1620]^+\), and \(T(J)=\langle x\in J:x\text{ has finite order}\rangle\). There is one fixed eligible sphere parent \(X_*=T(X_*)\le G_*\), of index \(a_*=12t_*\) with \(t_*\le2\,211\,840\), such that the following are equivalent:

1. The number \(s(N)\) of connected oriented uncoloured triangulations of \(S^3\) with \(N\) tetrahedra is at most \(C^N\).
2. The number \(F_*^S(m)\) of actual index-\(m\) subgroups \(L\le X_*\) satisfying \(L=T(L)\) with natural coset image \(S_m\) is at most \(C_S^m\).
3. The analogous count \(F_*^A(m)\) with natural coset image \(A_m\) is at most \(C_A^m\).

The parent, marked graph and branching orders are independent of \(N,m\). Parameter 1620 allows branching order 180 on a base edge of degree nine. Both Coxeter groups are quotients of the same tetrahedral group \(A_4*_{C_3}S_3\). The result applies to original stabilizers with arbitrary finite-factor restrictions and to actions beyond those obtained from a link orbifold.

Write \(t_G(n)\) for all actual torsion-generated index-\(n\) subgroups of \(G\). The comparisons for \(n\ge7\) are
\[
 t_G(n)\le F_*^S(n+1),\qquad t_G(n)\le F_*^A(2n+3),\qquad
 F_*^P(m)\le a_*m\,s(t_*m)\quad(P=A,S).
\]
The [recoverable retriangulation and subgroup theorem](sphere-subgroup-towers.md) identifies exponential growth in the upper-bound sense for \(t_G\) with assertion 1. The inequalities leave the exponential estimate open and reduce it to either one of the fixed-parent counts.

## The orbifold group of a marked tetrahedral graph

Double a tetrahedron along its boundary. Its underlying space is \(S^3\), and its six edges form the planar tetrahedral graph \(K_4\) in the gluing sphere. Number each vertex by its opposite face. Give its edges the following labels.

| Edge | 01 | 02 | 03 | 12 | 13 | 23 |
|---|---:|---:|---:|---:|---:|---:|
| Order | 180 | 2 | 3 | 2 | 2 | 3 |

Delete open balls at the four vertices, retaining six properly embedded singular arcs. The orbifold group of this compact marked manifold is \(G\). Indeed these labels are the orders of the products of the complementary face reflections in \([3,3,180]\). Take the orientation double of the four-mirror Coxeter chamber with its ultraideal vertex truncated. Its truncation boundary is the turnover of signature \((2,3,180)\); keep this boundary. At each of the other three corners the local group \(D\) is a finite rotation group. The inclusion of the link orbifold \(S^2/D\) into the ball orbifold \(B^3/D\) induces an isomorphism of orbifold fundamental groups, since both uniformizing spaces are simply connected. Removing those three corner balls preserves the group and gives exactly the marked manifold above. [Compact Coxeter chamber and truncation](sphere-coxeter-quotient.md#boundary-genus-and-the-rank-in-the-virtually-free-group)

Every torsion element of \(G\) is conjugate to a power of a meridian of one of the six arcs. In the convex chamber development a finite-order element fixes a point. At a finite spherical corner a nonidentity rotation fixes an axis and points of that axis away from the corner, where the local stabilizer is cyclic. On the truncation boundary its stabilizer is cyclic as well. Thus the six meridians suffice, including the rotations that originated in noncyclic vertex groups. Also \(G=T(G)\), since its Coxeter rotation generators have finite order.

## One eligible sphere parent

In \(\partial\Delta^4\) take \(K_4\) on the boundary of a tetrahedral facet. In the second barycentric subdivision there is a tetrahedron wholly inside the original open facet: take a flag of faces in the first subdivision starting at the original facet barycentre. The boundary of one triangular face of this interior tetrahedron is a split unknot \(O\). The triangulation has \(5\cdot24^2\) tetrahedra and carries the subdivided planar graph as well.

Take one more barycentric subdivision. Each tetrahedron contains at most one edge of the subdivided marked graph \(K_4\sqcup O\): a flag has only one rank-zero/rank-one pair. For each marked segment \(e=vw\) choose an incident tetrahedron \(\tau_e\); these choices are therefore distinct. Apply the [dual-polygon retriangulation with an inner polygon](bounded-edge-retriangulation.md#a-smaller-fixed-quotient-and-preservation-of-a-knot). It gives at most \(32\cdot5\cdot24^3\) tetrahedra with edge degrees \(4,5,6,9\). In the two dual balls at \(v,w\), replace each \(e\) by the radial path \(v,t_e,w\), where \(t_e\) is the dual vertex at \(\tau_e\). Both segments have degree nine. Each replacement is isotopic across its triangle in \(\tau_e\); for distinct marked edges the triangles have disjoint interiors and meet only at shared endpoints. They thus give a PL isotopy of the whole graph, including its trivalent nodes. Fix the resulting sphere triangulation, marked graph and an oriented flag.

Every edge degree divides 1620, giving its eligible subgroup \(X_*\le G_*\). Its underlying compact manifold caps to \(S^3\), so \(X_*=T(X_*)\). Each marked edge has residual rotation order \(1620/9=180\). Along \(K_4\) retain the orders in the table, along \(O\) retain order ten, and set all off-graph orders to one. This gives a fixed epimorphism
\[
                        \eta:X_*\twoheadrightarrow G*C_{10}.
\]
Indeed, after truncating the triangulation vertices and removing its open edges, the dual graph group presents the exterior. Imposing the appropriate power of each edge meridian gives the orbifold group of the truncated manifold with those edge orders. Starting at \(X_*\), reducing the orders therefore imposes only powers of its finite-order edge meridians. The extra punctures away from the marked graph have ordinary spherical links. At every new bivalent marked vertex the two cone orders are equal, and the boundary orbifold with two labelled points and the ball containing a single unknotted singular arc have the same cyclic orbifold group, via inclusion. Capping these auxiliary punctures accordingly leaves the group unchanged. Keep the four node punctures of \(K_4\). The splitting sphere between \(K_4\) and \(O\) gives the free product of the graph group \(G\) and the order-ten unknot group \(C_{10}\). [Edge-meridian presentation](sphere-coxeter-quotient.md) · [Split link and subgroup conventions](borromean-natural-point-stabilizers.md#realizing-the-parent-and-reading-the-topology)

The kernel of \(\eta\) is normally generated by torsion of \(X_*\), by this presentation. Every torsion element of \(G*C_{10}\) has a torsion lift: a finite-order element of a free product is conjugate into a factor, the torsion classes in \(G\) are powers of the six meridians up to conjugacy, and \(C_{10}\) is generated by the unknot meridian. All these meridians lift to torsion in \(X_*\), and conjugators lift by surjectivity. Consequently for **every** subgroup \(V\le G*C_{10}\), its full inverse image \(V_*=\eta^{-1}(V)\) satisfies
\[
                         V_*/T(V_*)\ \cong\ V/T(V).
\]
Each conjugate of an imposed edge power lies in the kernel and is torsion, so the kernel lies in \(T(V_*)\). The torsion lifts give \(\eta(T(V_*))=T(V)\), proving the identity. This argument handles original actions having nonfree restrictions to the two finite factors.

## Natural monodromy and recovery

Let \(H\le G\) have index \(n\), and take its based transitive coset action. For the symmetric construction, add one new sheet on which \(G\) acts trivially and let the generator \(z\) of \(C_{10}\) exchange it with the old base sheet. The action of \(G*C_{10}\) is transitive and contains all transpositions from the new sheet, by conjugating \(z\) by \(G\). Its image is \(S_{n+1}\). Keep the old base sheet as the distinguished sheet.

For the alternating construction take two copies of the based \(n\)-sheet \(G\)-action and three new sheets on which \(G\) is trivial. Let \(z\) act by a single five-cycle involving the two base sheets and the three new sheets. This action is transitive, and every generator is even. Its five-cycles obtained by conjugation by \(G\) share the three new sheets and together cover all \(2n+3\) letters. In any system of nontrivial blocks a single five-cycle must be supported inside one block (acting nontrivially on the blocks would move five whole blocks). Hence all the conjugate supports would have to lie in the same block, a contradiction. The action is primitive, and the five-cycle fixes at least three letters. Jordan's theorem gives \(A_{2n+3}\). Distinguish the base sheet in the first copy. [Jordan's theorem, Jones, Theorem 1.1](https://arxiv.org/pdf/1209.5169#page=1)

Let \(V\) be the resulting sheet stabilizer in the free product. In the Bass–Serre quotient graph the vertices are the separate \(G\)- and \(C_{10}\)-orbits, joined by one edge per sheet. The graph is a tree in both constructions. Its one nontrivial \(z\)-orbit meets each \(G\)-orbit exactly once, and each other \(z\)-orbit is a singleton leaf. The stabilizers of the edges are trivial. Kurosh's theorem now gives
\[
   V/T(V)\cong
   \begin{cases}
      H/T(H)&\text{in the symmetric construction},\\
      (H/T(H))*(H/T(H))&\text{in the alternating construction}.
   \end{cases}
\]
Indeed the old transitive \(G\)-orbits contribute \(H\) before killing torsion, the new fixed \(G\)-orbits contribute \(G=T(G)\), and all \(C_{10}\)-stabilizers are finite. Thus either construction yields \(V_*=T(V_*)\) exactly when \(H=T(H)\). The rooted \(G\)-orbit of the distinguished sheet recovers the original based action and hence the actual \(H\). Full inverse image under the fixed epimorphism is injective on subgroups. This proves both lower comparisons with no relabelling factor. [Free-product counting series](torsion-generated-free-product-series.md)

Conversely a torsion-generated index-\(m\) subgroup of \(X_*\) has index \(a_*m\) in \(G_*\). Eligibility passes to subgroups. By the sphere subgroup dictionary its \(G_*\)-conjugacy class is an oriented sphere triangulation with \(a_*m/12=t_*m\) tetrahedra. Such a class has at most \(a_*m\) actual subgroups; the natural-image restriction only decreases the number. This proves both upper comparisons.

In particular, for a fixed original parent \(X=T(X)\le G\) of index \(a\) and its natural index-\(m\) point stabilizers \(L\), put \(d=[L:T(L)]<\log m\), \(m\ge7\). Each such \(L\) is recovered from \(\Delta=T(L)\) by \(L=N_X(\Delta)\): the normalizer contains the maximal subgroup \(L\), and normality in \(X\) would force the natural quotient containing \(A_m\) to have order at most \(md<|A_m|\). Thus the number of these original \(L\) at fixed \(a,m,d,X\) is at most
\[
                  \min\{F_*^S(amd+1),\ F_*^A(2amd+3)\}.
\]
This includes the full terminal permutation kernels. A uniform exponential estimate for either single fixed-parent \(d=1\) count would therefore yield the required uniform bound for every old small-\(d\) step. The proof changes the fixed Coxeter quotient from parameter 180 to 1620; it establishes no analogous claim about a single eligible parent inside the parameter-180 quotient alone.
