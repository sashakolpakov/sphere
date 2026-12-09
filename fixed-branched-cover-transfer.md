# Transferring actual subgroups through a fixed branched cover

The fixed-cover construction in Hilden–Lozano–Montesinos gives an injection from the Borromean subgroup problem into the figure-eight knot subgroup problem, preserving the entire completed source manifold and multiplying the degree by a fixed constant. This is a counting consequence of their construction, not a new universality theorem or an evaluated superexponential lower bound.

## A general transfer lemma

Let \(f:S^3\to S^3\) be a fixed degree-\(D\) branched covering with branch set contained in a link \(L\). Suppose \(J\) is a specified sublink of \(\widetilde L=f^{-1}(L)\). Fix basepoints and paths once. Put
\[
 G_L=\pi_1(S^3\setminus L),\qquad
 K=f_*\pi_1(S^3\setminus\widetilde L)\le G_L,
 \qquad P_J=\pi_1(S^3\setminus J).
\]
Then \([G_L:K]=D\). Restoring the components of \(\widetilde L\setminus J\), equivalently meridional Dehn filling of their exterior boundary tori, induces a surjection \(q:K\twoheadrightarrow P_J\).

For every actual index-\(n\) subgroup \(U\le P_J\), define \(H_U=q^{-1}(U)\le K\le G_L\). These are distinct actual subgroups of index \(Dn\). Their canonical branched completions have exactly the same source manifold as the cover associated to \(U\). Indeed the latter is a map \(g_U:M_U\to S^3\) branched only over \(J\); the composite \(f\circ g_U\) branches only over \(L\), and its restriction to complements is the subgroup just specified. No assumption of regularity is involved.

In particular, if \(b_n(J)\) counts actual subgroups whose completion is \(S^3\), then
\[
                         b_{Dn}(L)\ge b_n(J).
\]
The same inequality holds for any prescribed property of the completed source manifold, including a prescribed homeomorphism type. For a link group, the fundamental group of that completion is the subgroup modulo the normal closure of all lifted meridian returns. Thus this transfer preserves the full normal-generation condition, not merely its image in a finite quotient. On conjugacy classes, the passage from actual subgroups loses at most the index \(Dn\).

Suppose additionally that all local degrees of \(f\) divide \(m\), and the meridian cycle lengths for \(U\) divide \(q_0\). Local degrees of the composite are products of the two local degrees, so all its meridian cycle lengths divide \(mq_0\). The resulting action therefore factors through
\[
               G_L/\langle\!\langle\mu_i^{mq_0}:i\rangle\!\rangle.
\]
Distinct actual subgroups remain distinct in this quotient, since each contains its kernel. This is an assertion about the action: the local covering model supplies the cycle-length bound.

## The fixed figure-eight transfer supplied by the literature

Hilden–Lozano–Montesinos, *On knots that are universal*, describe the following sequence of self-covers of \(S^3\). The five-sheet irregular dihedral cover over the figure-eight knot has the Roman link as inverse image. Their Theorem 1 then uses covers of degrees \(4,6,3,3\), the first three dihedral and the last cyclic, to make the inverse image contain the Borromean rings. Each successive branch set is a sublink of the preceding inverse image. Thus their composite has degree
\[
                       D=5\cdot4\cdot6\cdot3\cdot3=1080.
\]
The degree sequence is stated explicitly in the proof. [Hilden–Lozano–Montesinos, §§2–3, pp. 499–502](https://doi.org/10.1016/0040-9383(85)90019-9) · [Accessible transcription, including the degree sequence](https://doczz.net/doc/8304419/on-knots-that-are-universal)

Let \(U_4\) denote the order-four Borromean orbifold group. Set \(m=\operatorname{lcm}(1,\ldots,1080)\), a sufficient common multiple of all local degrees of the fixed cover, and let \(V_{4m}=\pi_1(S^3\setminus4_1)/\langle\!\langle\mu^{4m}\rangle\!\rangle\). Applying the lemma to inverse images of subgroups of \(U_4\) gives an injection
\[
 \{A\le U_4:[U_4:A]=n\}
       \longrightarrow
 \{H\le V_{4m}:[V_{4m}:H]=1080n\}
\]
that preserves the underlying closed three-manifold. This deliberately coarse order bound uses only the verified total degree; optimizing the local degrees would require the permutation labels in the paper's figures. The full inverse image of the branch link can have many additional components; restoring those components is precisely why the surjection \(q\), rather than an embedding of the Borromean link group, occurs.

Stronger *universality* was already known: the figure-eight orbifold of order twelve is universal. Montesinos's survey attributes this to Hilden–Lozano–Montesinos's 1993 paper *Universal 2-bridge knot and link orbifolds*. That existence statement by itself gives no injection of all degree-\(n\) Borromean actions with bounded degree multiplier. Extracting such a transfer from the stronger construction would require inspecting its maps. [Montesinos, *Around the Borromean link*, Theorem 5 and reference 11](https://rac.es/ficheros/doc/00380.pdf#page=6)

## Tetrahedron cost and the remaining counting task

For any one fixed link \(L\), choose a triangulated pair \((S^3,L)\) with \(t\) tetrahedra and \(L\) a subcomplex. A degree-\(d\) link cover lifts each open tetrahedron \(d\) times. Completing its transverse disk models at the branch edges gives a generalized triangulation of the source with exactly \(td\) tetrahedra. At a branch vertex its link is a sphere covered with branching over two points, so no further tetrahedra are needed. A fixed subdivision can be used if simplicial triangulations are desired.

For an unlabelled output triangulation, a projection to this fixed base is determined by one source tetrahedron over a prescribed base tetrahedron and a vertex correspondence. Propagate across faces: the branch set has codimension two, so the adjacent target tetrahedron and its vertex map are forced. Connectedness makes the propagation unique. There are at most \(24td\) choices, including the distinguished lift of a basepoint in the prescribed tetrahedron. Therefore
\[
                          b_d(L)\le24td\,S_{td}.
\]
This argument uses the triangulation lifted from the fixed base. It does not assert that arbitrary triangulations of the same topological sphere admit such a projection.

An evaluated family of \(\exp(\omega(d))\) sphere-producing subgroups in either fixed link group would therefore settle the superexponential lower direction for triangulations and the original amalgam. The transfer preserves an existing growth rate up to a constant change of index; it supplies no multiplicative family by itself. Its images are imprimitive when \(n>1\), with \(1080\) blocks of size \(n\), so it also does not solve the primitive-action subproblem. No linear-degree representation of every sphere triangulation over the Borromean or figure-eight knot is claimed here.
