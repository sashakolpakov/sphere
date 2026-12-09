# Extending the primal forest cannot increase the number of free factors

Fix a face-pairing table of a closed connected orientable three-manifold and a dual-tree opening. For each primal forest \(F\), form the [corner presentation](corner-potentials-and-alignment-count.md)

\[
 G_0(F)=F_{x(F)}*(C_2)^{*y(F)}
\]

before imposing the target cycle words. If \(F\subseteq F'\) are primal forests, there is a natural surjection \(G_0(F)\to G_0(F')\), obtained solely by identifying signed generators or setting them equal to one. Consequently

\[
 x(F')\le x(F),\qquad x(F')+y(F')\le x(F)+y(F).
\]

There is no homology or sphere assumption.

## Proof

Keep every physical corner and every residual face-corner edge named. Extending the forest adds only marked primal rungs to the common graph \(I\). No residual link edge is added to or removed from \(I\). Its old connected components therefore merge into the new ones. The new target multigraph \(P(F')\) is exactly the vertex quotient of \(P(F)\) under those mergers, retaining all \(3(N+1)\) residual face-corner edges, including newly created loops and parallel edges.

Before imposing triangle constraints, use one symbol for each directed edge of the simplified target graph, with inverse symbols for opposite directions and value one on loops. On identifying target vertices, an old edge may become a loop, setting its symbol to one. Several old edges may acquire the same ordered endpoints, identifying their symbols; reversing the ordered endpoints identifies a symbol with an inverse. Every new symbol has an old preimage. These operations give a surjection of the groups on edge symbols.

The three physical corners of every boundary triangle remain the same, so their equality relations map to exactly the new triangle relations. Taking the quotient by these relations gives the asserted surjection of pregroups. Both pregroups are free products of infinite cyclic groups and groups of order two, by the signed-component calculation. Their rational first Betti numbers are \(x\), and their first Betti numbers over \(\mathbf F_2\) are \(x+y\). A surjection cannot increase either number, proving both inequalities.

## Consequences for the counting target

Every forest in the connected primal graph extends to a spanning tree. Hence the minimum

\[
 \xi(T)=\min_{\text{dual openings and primal forests }F}x(F)
\]

is unchanged if only full primal spanning trees are allowed. In particular every witness to the bound \(\xi(T)\le X\) has a spanning-tree witness at the same tetrahedron count. This does not say that every spanning tree minimizes \(x\), or that exchanges between two spanning trees are monotone.

For a full primal spanning tree the target graph \(P\), and its simplification \(U\), are connected. Under the mod-two homology-sphere hypothesis, delete the original involutory letters as in the [involution quotient theorem](involution-quotients-of-homology-spheres.md), and label the directed edges of \(U\) by the resulting letters of \(F_x\), allowing the identity. Choose a base vertex and let

\[
 L=\operatorname{image}\bigl(\pi_1(U)\longrightarrow F_x\bigr).
\]

Then the exact sphere predicate is

\[
                     M\cong S^3
             \quad\Longleftrightarrow\quad
              \langle\!\langle L\rangle\!\rangle_{F_x}=F_x.
\]

Collapsing identity-labelled edges and folding gives the based Stallings graph of this subgroup, with an input graph of size \(O(N)\). A change of base vertex conjugates \(L\) and does not affect its normal closure. The normal-generation condition must not be replaced by ordinary equality \(L=F_x\).

At one true vertex the primal spanning tree is empty already, so this normalization does not remove the remaining opening or counting problem. No bound on \(\xi(T)\) for arbitrary sphere triangulations follows from monotonicity alone.

Independent audit: root and group, 5 December 2026.
