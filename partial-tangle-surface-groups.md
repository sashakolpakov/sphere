# Surface groups after attaching one meridian system

Consider any connected degree-d action of the fixed tangle exterior F(a,t), with meridians t and R=at⁻¹ata⁻¹t. A full a-cycle is not required. Let Y_R be the compact three-manifold obtained by attaching the lifted R-meridian two-handles, while retaining the lifted t-arcs as drilled arcs. Its full group has an explicit graph-of-groups decomposition with surface vertex groups and infinite cyclic vertex and edge groups. The surface groups inject, Y_R is aspherical, and a normal cover of degree at most six makes every edge inclusion into a cyclic vertex an isomorphism. The associated cellulations and covering data have linear size and can be constructed in O(d) time from the generator permutations.

## The exact graph of groups

Use the free basis U=a²t⁻¹ and V=at⁻¹, with a=UV⁻¹ and t=V⁻¹UV⁻¹. Put P=U² and Q=V³. Then
\[
 R=(VU^{-1})(PQ^{-1})(UV^{-1}).
\]
Replace the rose for F(U,V) by the graph of spaces on a path with vertex groups ⟨U⟩, F(P,Q), ⟨V⟩ and edge groups ⟨P⟩,⟨Q⟩. The outside inclusions are P↦U² and Q↦V³. Eliminating P,Q recovers F(U,V). All edge maps are injective, so this is an aspherical model for the same free group. [Earlier quotient argument](hall-tangle-star-and-near-star.md#a-bound-after-attaching-the-meridian-disks)

In its degree-d cover the vertices are the U-cycles, the V-cycles, and the orbits O of ⟨P,Q⟩. Its edges are the P-cycles and Q-cycles. Replace the rose at a middle vertex by the corresponding cover of a pair of pants, with oriented peripheral words P,Q⁻¹ and (PQ⁻¹)⁻¹. Attaching the actual R-return disks caps precisely the third boundary circles, after the displayed conjugacy relabels their starting sheets. The resulting middle surface Σ_O has
\[
 b_O=c_O(P)+c_O(Q)\ge2,\qquad
 2g_O+b_O=|O|+2-c_O(PQ^{-1}).
\]
The remaining boundary circles are the edge spaces. They inject into π₁(Σ_O), since each surface has at least two boundary components, including the possible annulus case.

For a U-cycle of length u, the incident P-cycles number gcd(2,u), and each attaches to its cyclic vertex with degree 2/gcd(2,u). For a V-cycle of length v the corresponding numbers are gcd(3,v) and 3/gcd(3,v). These are the complete attachment degrees, with signs fixed by the oriented boundary words. Thus every vertex and edge group is torsion-free, and every stated vertex inclusion is injective by Bass–Serre normal form.

The graph of aspherical surface and circle spaces with injective edge maps is aspherical. Replacing the original free-group spine by its graph-of-spaces model and attaching the homotopic meridian loops preserves the homotopy type of the two-handle complex. This is a spine for Y_R. Consequently Y_R itself is aspherical, and in particular irreducible by the sphere theorem and Poincaré. Its Euler characteristic is c(R)−d. No restriction on branching orders, support overlaps or completed-source homology was used.

This is the standard operation of joining boundary subgroups of surface groups to cyclic groups, sometimes by adjoining roots. Such operations are studied, for example, in the literature on surfaces with sockets. The present decomposition also allows several boundary circles at one cyclic vertex. [Guirardel–Levitt–Sklinos, §§5–6](https://doi.org/10.1090/tran/7392)

## A normal cover of degree at most six

Define χ:F(U,V)→ℤ/6 by χ(U)=3 and χ(V)=2. Both P,Q and R have image zero. Therefore χ restricted to the exterior stabilizer descends through all actual R-return relations to π₁(Y_R). Its kernel gives a normal cover of degree e≤6.

A middle surface group has zero image, so every surface lifts as e disjoint copies. Every edge group likewise has zero image. The generator U^u at an outside vertex has image of order 2/gcd(2,u); V^v has image of order 3/gcd(3,v). Passing to the kernel multiplies that vertex's cycle length by exactly its former attachment degree. Hence all new cyclic-vertex inclusions have degree one. Each lifted U-vertex has valence two, and each lifted V-vertex has valence three.

One can construct the cover directly using U(i,j)=(U(i),j+3) and V(i,j)=(V(i),j+2) on the original sheets times ℤ/6, taking the connected component of a chosen root. Its size is ed. The t-word changes j by −1. Its return disks therefore need a separate test before this ordinary cover of Y_R extends over the remaining completion; this step does not preserve the final source automatically.

## A necessary normal-generation inequality

Let h be the first Betti number of the incidence graph, G=Σ_O g_O, A₂ the number of odd U-cycles, and A₃ the number of V-cycles whose lengths are not divisible by three. Kill all the boundary subgroups of every middle surface. The resulting quotient is
\[
 F_h *\Bigl(*_O\pi_1(\overline\Sigma_O)\Bigr)
       *\Bigl(*^{A_2}C_2\Bigr)*\Bigl(*^{A_3}C_3\Bigr),
\]
where the bar caps the remaining surface boundaries. Attaching the c(t) actual t-return disks imposes that many further relations. For the completed source Y this gives
\[
 b_1(Y;\mathbb Q)\ge h+2G-c(t),\quad
 b_1(Y;\mathbb F_2)\ge h+2G+A_2-c(t),\quad
 b_1(Y;\mathbb F_3)\ge h+2G+A_3-c(t).
\]
In particular all three right-hand sides are nonpositive for a ball. This retains the page genera omitted by the earlier quotient to the incidence graph alone. The remaining t-return words in this exact graph of groups, rather than these necessary homology inequalities, determine full normal generation.

All cycles, ⟨P,Q⟩-orbits, surface cellulations and bounded-degree attachments are obtained by cycle traversals and graph searches on O(d) entries. The O(d) claim concerns these combinatorial models; it does not require expanding every loop in a globally chosen free basis. This provides an unrestricted algebraic model for studying the interacting actions in L1.

The closest socket models in Guirardel–Levitt–Sklinos use one compact hyperbolic surface. Section 6, Figures 1 and 3, treats separate roots at its boundary circles and then the case where all roots lie in a common cyclic vertex. Propositions 6.6–6.8 determine when that second graph admits a noninjective preretract. The graph for Y_R can contain several surfaces and several cyclic vertices, including annular middle surfaces. In degree one it gives the trefoil group ⟨U,V | U²=V³⟩. The common central power has infinite order by abelianization, and UV has infinite order modulo that power by the normal form in C₂*C₃. Together they generate ℤ², ruling out word hyperbolicity even in this first example. The authors’ Theorem 7.1 gives infinitely many normal finite-index subgroups distinguished by elementary equivalence under hyperbolic hypotheses. Counting ball completions would require an estimate by degree with the remaining lifted t-returns normally generating the entire graph group. [Preprint, §6 pp. 10–13 and §7, Theorem 7.1](https://arxiv.org/pdf/1701.08853v1#page=10)

## The integral boundary matrix

Let M be the number of middle surfaces. Define an integer matrix D with one row per such surface and one column per outside U- or V-cycle. At each oriented cuff add its edge degree to the respective U entry, or subtract that degree in the respective V entry, using the positive P and negative Q orientations. A U column sums to 2, with at most two nonzero entries. A V column sums to −3, with at most three nonzero entries. The matrix can be assembled with O(d) increments.

In integral homology, each edge relation identifies its own surface boundary variable with a signed multiple of its outside circle variable. Eliminate every boundary variable this way. Each surface leaves one relation, the oriented sum of all its cuffs, while its 2g handle generators remain free. The h stable letters from the incidence graph also remain free. Thus
$$ H_1(Y_R;\mathbb Z)\cong \mathbb Z^{h+2G}\oplus\operatorname{coker}(D^{\mathsf T}). $$
For every field F this gives
$$ b_1(Y_R;F)=d+M+1-c(R)-\operatorname{rank}_F D. $$
Indeed, if e counts all cuffs, then h=e−M−c(U)−c(V)+1 and the Euler formulas for the middle surfaces give 2G=d+2M−c(R)−e.

For any ball-source action the Euler condition c(R)+c(t)=d+1 holds. Attaching the c(t) remaining t-meridian disks must kill the entire first homology over every field. It follows that D has rank M over every field. Equivalently the rows form a basis of a primitive rank-M sublattice, by the integral Smith normal form. In that case the partially completed source has free abelian first homology of rank c(t); geometrically it is the exterior of those c(t) proper arcs in the ball, with their meridians an integral homology basis. This necessary test applies with arbitrary a and meridian cycle types. The O(d) bookkeeping bound concerns matrix construction.
