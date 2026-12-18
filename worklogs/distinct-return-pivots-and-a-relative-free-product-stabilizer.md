# Distinct return pivots in a trivalent mother chart

Use the [three-involution presentation](pairing-triples-in-the-modular-schreier-count.md), with native edge involution $e$, rotation $r$ and reversing involution $t$. One generator labels each exchanged pair of rotations, with reciprocal labels on the two rotations. Rows are words on the $te$-returns. One can first [smooth all self-reflected rotations](smoothing-the-self-reflected-rotations-of-the-mother.md).

Any pair of rotations of common length at least four can be replaced by two mirror copies of a trivalent tree with the same external ports in their original circular orders. At every corresponding vertex exchange the rotations by $t$ according to the reflection. Put one $e$-edge on each copy of an internal tree edge. On original darts the successor $te$ and all original returns persist, with the labels on the new pieces. The four darts over each internal tree edge give the two reverse readings of the bigon equating the labels on its two ends. Eliminating those bigons gives precisely the previous presentation. The trees fit in the original native rotations, so the planar embedding and the linear size are preserved. Previously smaller rotations may be retained.

Suppose all active rotations are now triples, with $k$ exchanged pairs. If the filled group is finite, the rational exponent matrix of the return rows has rank $k$. Choose one nonsingular minor and a nonzero permutation term in it. For every generator select a traversed $t$-edge contributing to its assigned row. Every chosen return has exactly **one distinguished edge**, since each selected row is used once and each generator marks just one edge. We use here unoriented alternating components of the involutions $e,t$. The two permutation-orbit readings on a cyclic component are inverse to one another and give one matrix row up to sign. An alternating path with fixed ends reads a word and its inverse and has zero exponent. Thus rows of the nonsingular minor really come from distinct cyclic components.

Mark the corresponding port on each of the $2k$ rotations. This costs at most $3^{2k}$ choices before testing. Removing all the distinguished edges from the involution $t$ opens their alternating return components into disjoint paths. The first-return matching between the exposed ends, using only the remaining $e$- and $t$-edges, must give exactly the vertex pairing at the marked ports. The action on the two undistinguished ports already gives that vertex pairing: rotation reversal sends the port just after the mark on each vertex to the port just before the mark on its partner. This is an equality of two matchings on all $2k$ marked ends. There are at most $2k$ undistinguished $t$-edges on all the $k$ selected paths together. The equality and average length constraint are necessary; the determinant term alone need not survive cancellation in the whole determinant.

## A regular case with an exact group test

Assume $e$ pairs every mark to an undistinguished port, with precisely one such receiving port (the boundary port) at each vertex. Call the other port internal. Suppose each selected path uses exactly two undistinguished $t$-edges. Write $P$ for the permutation taking vertex $v$ to the vertex of the boundary port connected to its mark, and $Q$ for the perfect matching on the internal ports, indexed by their vertices. These are fixed by the native table and marks. In this subsection assume $Q$ fixed-point-free and the native chart connected, equivalently $\langle P,Q\rangle$ transitive.

Write $F$ for the unknown fixed-point-free matching between rotation vertices. The length condition requires $t$ to send boundary at $v$ to internal at $Fv$ and conversely. This has to respect the actual cyclic orders: whether the boundary port is immediately after the mark is constant on an $F$-pair. With left function composition, the exposed path starting at the mark of $v$ follows the vertices
```
P v,  F P v,  Q F P v,  F Q F P v,  P⁻¹ F Q F P v
```
at its boundary, internal, internal, boundary and terminal mark. Hence the cutting equality is exactly
```
P F P⁻¹ = F Q F .
```
Conversely this equality and the port-order condition give all the asserted length-three return components. Writing $Y_{Fv}=Y_v^{-1}$ at the exchanged rotations, the new rows read
```
Y_v Y_(PFv) Y_(QFPFv) = Y_v Y_(PFv) Y_(FPv) = 1,
                       or Y_(Pv) = Y_v Y_(PFv).
```
The reverse row comes from $Fv$ and there are no other darts left for further returns.

There is a fixed group inclusion describing this test. Let $G=\langle p,f\mid f^2=1\rangle$ and $H=\langle p,q\rangle$ where $q=fpfp^{-1}f$. The latter subgroup is itself $\mathbb Z*C_2$, by free-product normal form: in a reduced alternating word in powers of $p$ and occurrences of $q$, adjacent substituted copies of $q$ are separated by nonzero powers of $p$, and their bordering letters are both $f$. The data $P,Q$ give its fixed transitive action. Each allowable $F$ gives a transitive $G$-extension, with $p=P,f=F$. Fix a vertex $o$. The filled group is exactly
```
Stab_G(o) / normal closure in Stab_G(o) of Stab_H(o).
```
To see this, give every $p$-step label one and every $f$-step from $v$ the label $Y_v$. The latter are reciprocal on reversed steps. Requiring that every $q$-step reads one is exactly the displayed list of rows, up to cyclic inversions: starting at $FPFv$, the three $f$-steps in the $q$-path read $Y_{PFv}^{-1},Y_v^{-1},Y_{Pv}$. Thus the labelled reading of a path based at $o$ induces a homomorphism from the stated stabilizer quotient. Conversely choose an $H$-path from $o$ to each vertex. Adjoining the $f$-step $v\to Fv$ between the two chosen paths, traversing the second backwards, defines $Y_v$ in the stabilizer quotient. Changes of the chosen $H$-paths multiply by killed $H$-loops. This kills the stated rows and is inverse to path reading, since every $p$- and $q$-step between chosen paths gives an $H$-loop.

Both stabilizers here are free of rank $k+1$: all conjugates of the involution generator act without fixed points, and each transitive action has $2k$ vertices, $2k$ directed $p$-edges and $k$ undirected involution edges. Finite success therefore requires an algebraic inclusion of these free groups. Indeed a proper free factor containing the smaller stabilizer would leave a nontrivial free quotient after the indicated normal closure. Full rank of the abelianized triangular rows and algebraicity are only necessary tests. The general marked paths can have other lengths and their internal or boundary port counts can vary.
