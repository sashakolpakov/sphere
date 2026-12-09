# Opposite Borromean voltages and planar dessin sphere fillings

The opposite-corner construction extends from plane trees to all
connected planar bipartite maps. Wrapping longitude components supply
exactly the additional face cancellations. In this two-voltage stratum
positive genus is also a genuine obstruction: a closed surface group
survives every Dehn filling, not just the displayed cancellation scheme.

The geometric input and peripheral conventions are those of
[rectangle peeling](rectangle-peeling-sphere-fillings-in-the-borromean-commutator-cover.md):
the standard Borromean commutator picture gives literal four-step
rectangle itineraries in a cover of \(K_{4,4}\). This note does not
replace geometric intersections by freely reduced word lengths.

## All sixteen longitude words

Orient the edge \(e_{ab}\) from \(X_b\) to \(Y_a\), with
\(a,b\in\mathbb Z/4\). Its rectangle, starting at \(Y_a\), has word
\[
 r_{ab}=e_{ab}^{-1}e_{a+1,b}
                     e_{a+1,b+1}^{-1}e_{a,b+1}.
\]
Put voltage \(P\) on \(e_{00}\), voltage \(Q\) on \(e_{33}\), and
identity on the other fourteen edges. Composition below is read in
the order of traversal. The table is
\[
\begin{array}{c|cccc}
 a\backslash b&0&1&2&3\\ \hline
0&P^{-1}&1&1&P\\
1&1&1&1&1\\
2&1&1&Q^{-1}&Q\\
3&P&1&Q&Q^{-1}P^{-1}
\end{array}.                                                   \tag{1}
\]
There are nine identity types, three pure \(P\) types, three pure
\(Q\) types, and one mixed product type. The mixed type is
\((PQ)^{-1}\), not a commutator in this gauge.

The fourteen identity edges form a connected graph. Therefore the
degree-\(16s\) cover is connected precisely when
\(\langle P,Q\rangle\) acts transitively on the \(s\) sheets.

## Seven ordinary relations and the residual graph

Use the following spanning tree in the base identity graph:
\[
         e_{01},e_{02},e_{03},e_{10},e_{20},e_{30},e_{11}.
\]
The seven nonwrapping rectangles
\[
 \mathcal R=\{(0,1),(0,2),(1,0),(1,1),(1,2),(2,0),(2,1)\}
\]
have upper-right pivot edges
\[
                    e_{12},e_{13},e_{21},e_{22},
                    e_{23},e_{31},e_{32}.
\]
Each has \(s\) one-sheet elevations. Its other pivot edges are
lexicographically earlier. Killing these seven types reduces the
base graph group freely to the two generators \(e_{00},e_{33}\);
all fourteen other edge generators become trivial in the displayed
tree gauge. Thus (1) is also the exact reduced word table, not only
the permutation-value table.

Upstairs the residual graph has \(s\) vertices, one directed
\(P\)-edge and one directed \(Q\)-edge out of each vertex, and rank
\(s+1\). Give it the rotation inherited from the usual two-loop
spine of a pair of pants. Its face boundaries are exactly the cycles
of \(P\), of \(Q\), and of \(PQ\), with the mixed boundaries oriented
oppositely. Capping these boundaries gives a connected oriented
surface \(\Sigma_g\), where
\[
                2-2g=c(P)+c(Q)+c(PQ)-s.                         \tag{2}
\]
Equivalently, contract the pure-cycle disks to obtain the usual
bipartite map with \(s\) edges, vertex rotations \(P,Q\), and face
permutation \(PQ\).

## Actual sphere fillings for every planar pair

Assume \(g=0\). Choose a spanning tree \(T_S\) of the residual
sheet graph. The edges outside \(T_S\) are the edges of the dual
spanning tree of its planar cellular embedding. Root that dual tree
at any one face, and omit its longitude component.

For the other faces select these original, actual third-cusp
components:

* pure \(P\) faces: their elevations of rectangle \((0,0)\);
* pure \(Q\) faces: their elevations of rectangle \((2,2)\);
* mixed faces: their elevations of rectangle \((3,3)\).

Order the selected faces outward from the root in the dual tree.
Pair a face with the cotree edge separating it from its parent.
Its actual attaching circle traverses that edge once. The only
other selected face that can traverse this edge is its parent,
which has already been processed; the root was not selected.
Hence every later selected component avoids the paired belt sphere.
This remains true before eliminating any of the ordinary pivot
edges: those extra detours do not add any \(P\)- or \(Q\)-edge
visits.

For the full lifted graph \(G\), take the spanning tree comprising
the \(s\) copies of the seven-edge base tree, together with the
\(s-1\) \(P/Q\) edges of \(T_S\). Its cotree consists of the
\(s+1\) residual \(P/Q\) edges and the \(7s\) ordinary pivot edges.
After the preceding \(s+1\) cancellations, cancel the \(7s\)
ordinary rectangle components in reverse lexicographic pivot
order. They avoid every \(P/Q\) edge, and each later ordinary
component avoids the current pivot.

This is a literal geometrically triangular system of
\[
                            (s+1)+7s=8s+1
\]
attaching circles, exactly the rank of \(G\). The 1/2-handle
cancellation criterion from the rectangle-peeling note gives
\(S^3\), independently of integer framings. All other cusp
components receive their canonical meridians.

The selected longitudes have total rectangle-itinerary length
at most \(12s+28s=40s\): at most \(4s\) in each of the pure-\(P\),
pure-\(Q\), and mixed types, and \(28s\) in the ordinary types.
Lifting the fixed exterior mesh and adding the actual fillings
therefore costs \(O(s)\). No intermediate Kirby-diagram
triangulation and no freely reduced-word geometry is assumed.

The plane-tree case has \(c(P)+c(Q)=s+1\) and one mixed face.
The present theorem allows \(c(P)+c(Q)<s+1\): the additional
mixed faces are genuine extra handle-cancelling components.

## Positive genus survives all peripheral fillings

Let \(\Gamma\) be the Borromean link group, and use the quotient
\[
 \Gamma\longrightarrow Q=C_4*C_4,\qquad z\longmapsto1.
\]
The covering group maps onto the corresponding graph subgroup
\(H\le Q'\). The first two peripheral families have trivial image
in \(H\): their lifted meridians are conjugates of \(x^4,y^4\),
and their longitudes become trivial when \(z=1\). The third-family
meridians also map to \(1\), while their longitudes are precisely
the rectangle elevations.

Kill **all** the images of these third-family longitudes. First
use the seven ordinary types above. Their lifts give the residual
two-generator Schreier graph. By (1), the remaining relations are
duplicates or conjugates of the pure-\(P\), pure-\(Q\), and
mixed-\(PQ\) boundary cycles; the identity types add nothing.
The resulting quotient is exactly
\[
                              \pi_1(\Sigma_g).
\]
Every peripheral subgroup maps trivially to this quotient.
Consequently every Dehn filling of the exterior cover, with any
slopes on any of its cusps, still surjects onto
\(\pi_1(\Sigma_g)\). If \(g>0\), no filling can give \(S^3\).

Thus within this precise opposite-corner stratum, sphere-fillability
is equivalent to the genus-zero condition (2).

## Counting scope

Simultaneous conjugacy classes of the transitive pairs \((P,Q)\)
are exactly the connected oriented bipartite maps in this
description. The successful pairs are the planar ones. They
provide the ordinary exponential planar-map supply, not
superexponentially many subgroup classes. Numbering the \(s\)
edges contributes no subgroup entropy: it is the simultaneous
sheet relabelling being quotiented out.

## The discrete integral has an exact surface meaning

For a sheet x let Lσ(x) be the length of its σ-cycle. Then

    ∑_{σ=P,Q,PQ} ∫₀¹ #{x : 1/Lσ(x) ≥ t} dt − s = 2 − 2g.

The sum has three slots, retaining multiplicities if two permutations agree. The integral counts each cycle once after summing over sheets. This is the Riemann–Hurwitz formula for the degree-s map from the capped surface to the sphere branched over three marked points. The local ramification contribution is L−1 at a point of period L. Composing Q with a transposition also composes PQ with a transposition, while fixing P. Each affected slot joins two cycles or splits one cycle. Thus a single edit changes the integral by −2, 0, or 2. When both actions remain transitive, its change in genus has magnitude at most one.

In this stratum the equality g=0 certifies an actual sphere filling by the cancellation proof. A positive-genus source cannot attain it by changing slopes in the same exterior. This interpretation comes directly from the branched surface and its Euler characteristic.
