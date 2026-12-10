# Exact three-choice fibres of a fixed tangle

The construction in [fixed-boundary sphere extensions](../fixed-boundary-sphere-extensions.md) leaves its basing paths unspecified. Specifying them as below gives a fixed five-string tangle with **exactly** \(3^q\) extensions of the displayed boundary action on \(d=6q+1\) sheets. Every extension is a ball cover. Its fixed mirror-double branch link has exactly \(9^q\) sphere-cover extensions of that boundary action, and precisely \(3^q\) of these factor through the specified fold-to-\(F_5\) quotient.

This is an exact exponential construction, not a superexponential bound. It also identifies the complete fibre for this particular boundary family: there are no further extensions mixing its six-sheet blocks. The geometric base is fixed, so a triangulation with \(t\) tetrahedra lifts at cost \(td\). No comparison of exponential rates per tetrahedron with the earlier unspecified base is asserted.

## A specified geometric boundary inclusion

Use left-acting permutations on \(1,\ldots,6\). The three-component unlink orbifold group is
\[
 J=\langle x,y,z\mid x^2=y^2=z^2=1\rangle.
\]
Start with its tree action
\[
 x_0=(23)(45),\qquad y_0=(34)(56),\qquad z_0=(12).
\]
Its five transposition edges form a path and its image is \(S_6\). Set
\[
 g_x=1,\qquad g_y=xzxyzxzx,\qquad g_z=xzxyx.
\]
The three conjugates \(g_xxg_x^{-1},g_yyg_y^{-1},g_zzg_z^{-1}\) act respectively as
\[
 \bar x=(23)(45),\qquad \bar y=(12)(56),\qquad \bar z=(34).
\]
Their colored graph is the symmetric path with colors \(y,x,z,x,y\).

Realize these **words**, not just their permutation values, by the basing-tube construction in the cited note. Take one short trivial arc from each unlink component, three disjoint terminal balls about them, and a disjoint hub ball. Run the three connecting tubes along paths whose based meridians are the stated conjugates. There is no requirement for those paths to be planar; finitely many PL paths in a three-manifold can be made interior-disjoint, keeping endpoints and homotopy classes. The arc bridge disks remain in the terminal balls away from their tube attachments. Their union with the hub and tubes is therefore a trivial three-string tangle ball \(B\). Its complementary tangle is denoted \(O\).

The old six-sheet unlink sphere cover restricts over \(B\) to a ball: the branched disk cover associated to the symmetric path has Euler characteristic one. Schoenflies gives a complementary ball over \(O\). This specifies an actual fixed tangle realizing the algebraic boundary inclusion. It does not claim that every geometric realization of the same three permutation values has the same extension fibre.

## Why three equations give the full extension fibre

Let \(S\) be the punctured boundary of \(B\). Its map to the trivial-tangle group is onto. Fix the entire action on \(S\) induced by \((\bar x,\bar y,\bar z)\). An action of the orbifold group of \(O\) extending it glues uniquely to this fixed action on \(B\), giving an action of \(J\), by van Kampen. Conversely a \(J\)-action with the three prescribed conjugate values restricts to the prescribed action on **every** element of \(\pi_1(S)\): the map from \(S\) factors through the three named generators of the trivial-tangle group. Thus the exact finite extension problem is
\[
 X=\bar x,\qquad
 g_y(X,Y,Z)Yg_y(X,Y,Z)^{-1}=\bar y,\qquad
 g_z(X,Y,Z)Zg_z(X,Y,Z)^{-1}=\bar z.
\]
The equations force \(Y\) to have two transpositions and \(Z\) to have one. There are \(45\cdot15=675\) candidates. Exhaustion gives exactly

| \(X\) | \(Y\) | \(Z\) |
|---|---|---|
| \((23)(45)\) | \((34)(56)\) | \((12)\) |
| \((23)(45)\) | \((12)(34)\) | \((56)\) |
| \((23)(45)\) | \((15)(26)\) | \((25)\) |

The [standalone verifier](verify_three_choice_tangle_fibre.py) enumerates the whole candidate set, evaluates the words, checks the three displayed solutions exactly, and checks that every solution's five action edges form a tree. Its [saved result](three-choice-tangle-fibre-verification.json) distinguishes this finite check from three-manifold recognition. The geometric tree-cover argument proves the sphere and ball assertions.

The restriction to \(O\) retains all three solutions. Indeed the group of \(O\) surjects onto \(J\) after adjoining \(B\), since the group of \(B\) already comes from the common boundary. The first two are the old reversal-related solutions. The third is a further extension.

## The full fibre on any number of blocks

Add the two split trivial arcs with meridians \(u,v\) exactly as in the cited construction. On \(q\) six-sheet blocks and one extra sheet \(*\), fix the old boundary action blockwise and take
\[
 u=\prod_{j=1}^{q-1}((j,2)\ (j+1,1)),\qquad
 v=(*\ (1,1)).
\]
This fixes the whole outer boundary action \(\lambda_q\). Its image is \(S_d\): the old boundary is transitive on each block, \(u\) connects the blocks, and conjugates of \(v\) give all star transpositions.

Consider **any** extension of \(\lambda_q\), and restrict it to the old \(O\) part. Fill with the fixed trivial \(B\) action as above. The resulting \(J\)-action has \(5q\) transposition edges on \(6q+1\) sheets. Hence its action graph has at least \(q+1\) components. On the other hand the prescribed old boundary subgroup has exactly \(q+1\) orbits: the six-sheet blocks and \(*\). Each action component is a union of those orbits, so there are at most \(q+1\) components. Equality follows. Every component is exactly one prescribed boundary orbit and every action component is a tree.

Consequently every old restriction is one of the three six-sheet extensions independently in each block, with the trivial one-sheet extension on \(*\). Its preimage of \(O\) is \(q+1\) balls. The fixed \(u,v\) additions join the balls by the incidence tree proved in the original note; the final source is a ball. This proves the exact labelled count \(3^q\). Since the full boundary image \(S_d\) has trivial permutation centralizer, these are also distinct unbased covers over the fixed tangle. There are no invalid extensions left in this fibre.

The two halves of the mirror double can now be chosen independently, giving exactly \(9^q\) extensions of \(\lambda_q\), all with source \(S^3\). Forgetting the fixed-base projection costs at most the fixed flag factor times \(d\), so these also give an exponential family of ordinary unmarked source triangulations at linear size.

For the particular epimorphism obtained by folding the double onto one half and then filling its old \(O\) part by \(B\), the image group is the ordinary free group \(F_5\). The action factors through this epimorphism exactly when the two half-actions agree: folding identifies their corresponding group elements, and every individual half-action already factors through that filling. Thus exactly the \(3^q\) diagonal pairs factor, while \(9^q-3^q\) do not. This is nonfactorization through this **specified** quotient; it says nothing about all possible free quotients.

## What positive genus permits

The component argument has a precise extension in this same geometric model. Suppose a prescribed action on the trivial \(r\)-tangle \(B\) has \(b\) components, each a handlebody, with total genus \(H\). Write \(d\) for its degree and \(E\) for the total number of transpositions in the \(r\) involutory meridians. The disk-cover product gives
\[
 H=E-d+b.
\]
Any extension across the complementary \(O\) fills to a cover of the \(r\)-component unlink. If its action graph has \(C\) components, their total free rank is
\[
 h=E-d+C=H-b+C\ge0.
\]
The boundary subgroup has the same \(b\) orbits, so \(C\le b\). Therefore
\[
 b-C\le H.
\]
Each independent merger of the prescribed components consumes one unit of the supplied total genus. At \(H=0\) mixing is impossible and the fibre factors over components. A connected filled unlink sphere must have \(C=1\) and \(H=b-1\). This last condition is necessary, not a construction of arbitrary gluings. Positive-genus pieces leave a genuine relative handlebody gluing problem; the ball-fibre tensor argument does not pay for it.
