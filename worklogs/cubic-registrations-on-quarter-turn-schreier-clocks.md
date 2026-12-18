# Trivalent registrations on quarter-turn Schreier clocks

In the [quartic test of the flag mother](a-quartic-permutation-equation-from-the-two-rails.md), set \(a=1\). There are \(\exp(k\log k-O(k))\) different registrations on \(32k+32\) sites satisfying both full-cycle tests, both noncrossing tests, exposure and the quartic permutation equation, for odd \(k\). The subgroup calculation below gives the full ordinary return presentation before the exposure adjustment. Its obstruction includes one independent rational edge flow per edge outside a spanning tree.

## From a pair of permutations to the numerical action

Use a set of \(3k\) edge names. Let \(P,M\) each consist of \(k\) triples and require \(MP\) full. Their cycles give the two vertex sets of a connected trivalent bipartite incidence graph. Give every \(P\)-cycle a circle of 15 sites and every \(M\)-cycle a circle of 17 sites. The permutation \(W\) advances by one on each circle. Put \(v=W^4\) on the first set and \(v=W^{-4}\) on the second, so \(v^4=W\). Use the following ports in the order of each corresponding triple. The table gives numerical site labels within a circle.

| Circle | Sources \(I\) | Targets \(J=vI\) |
|---|---|---|
| 15 | \(0,5,10\) | \(4,9,14\) |
| 17 | \(4,10,16\) | \(0,6,12\) |

Let \(\alpha\) transpose the two source ports of each edge and fix all other sites. Define
\[
 p=v^{-1},\quad b=\alpha,\quad \delta=v\alpha v^{-1},\quad R=\delta W.
\]
Then \(pRp^3=b\). On target ports the first returns of \(R\) take the successor edge around the current vertex and cross it to the other endpoint. Thus \(R\) is full precisely when \(MP\) is full. Every circle contains a target. Also \(Rp^2=\delta v^2\), and \(v^2\) is the square root of the local numerical clock on each circle. Its order on the three targets is determined by sorting \(2J\) modulo the circle length. This gives the reversed triple on every circle. Simultaneously reversing the two rotations preserves the single-face condition.

In the \(R\)-clock the interval from a positive source to its matched negative source runs along the interior of the positive interval, jumps to the negative target, and runs forward to the negative source. The intervals so obtained have disjoint sites on different edges. Therefore the transpositions of \(b\) are noncrossing and the doubled matching \(M(b)\) of the quartic test is noncrossing. Indeed the two doubled pairs at each transposition can be drawn nested in its own interval. The matching \(M(1)\) consists of adjacent pairs.

To guarantee exposure, subdivide one edge by a path of three edges, using one new circle of each type with just the first two ports in the table. The induced target order at either bivalent vertex is unique, so subdivision preserves both one-face tests. Take the origin at site 14 on the new positive circle. Its \(p\)-image is site 10. Both lie on the same unused gap after the target 9 and before the source 0, so the doubled adjacent pair at site 10 is exposed relative to the chosen origin. Reading the full clock \(R\) from there gives standard numerical names.

Conversely \(v=p^{-1}\), \(W=v^4\), and the two types of circles are distinguished by their lengths. Reading the transpositions of \(b\) in their numerical order on each original circle recovers the abstract ordered incidence graph. The two bivalent circles can be suppressed. Thus nonconjugate pairs \((P,M)\) give distinct numerical readings.

## Size of the inventory

For \(q=3k\), a random pair in the conjugacy class \(3^k\) has full product with probability \((2+O(1/k))/q\) for odd \(k\). Here is a direct estimate. Use the [exterior-power full-cycle indicator and scalar averaging](a-quartic-permutation-equation-from-the-two-rails.md#how-many-parity-exchanging-registrations-reach-the-quartic-test). On the \(j\)th exterior power of the sum-zero module the trace of a class element is the coefficient \(u_j\) in
\[
 (1+t^3)^k/(1+t)=(1-t+t^2)(1+t^3)^{k-1}.
\]
The mean action is scalar with trace \(u_j\), so independence makes the desired probability
\[
 \frac1q\sum_{j=0}^{q-1}(-1)^j\frac{u_j^2}{\binom{q-1}{j}}.
\]
For \(j=3s+r\), \(0\le r\le2\), the numerator is \(\binom{k-1}s^2\). Split the \(q-1\) sites into three sets of \(k-1\) and a final pair. Choosing \(s\) sites in each set and \(r\) in the pair shows the absolute summand before division by \(q\) is at most \(1/\binom{k-1}s\). The interior values \(1\le s\le k-2\) contribute \(O(1/k)\) in total, by bounding each middle binomial below by \(\binom{k-1}2\). The two extreme terms \(j=0,q-1\) each contribute 1 for odd \(k\), and the four adjacent terms contribute \(O(1/k)\). The class has size \(q!/(3^k k!)\). Dividing the labelled pair count by at most \(q!\) proves the stated inventory.

## The ordinary return group

On the original trivalent circles keep all four updates, including the one later suppressed at the exposed site. Write \(x_i\) for the site letters. The ordinary row at \(i\) is
\[
        x_{v\alpha i} x_i x_{v^{-1}i}x_{v^{-2}i}=1 .
\]
At a source call \(A_i=x_{vi}\) the actual next letter and \(Y_i=(x_i x_{v^{-1}i}x_{v^{-2}i})^{-1}\) the predicted one. A matched edge uses the two equations \(Y_i=A_{\alpha i}\) and \(Y_{\alpha i}=A_i\). All other updates occur locally in \(v\)-order.

Four consecutive ordinary steps restore the same ordered triple of letters. Indeed the recurrence appends the inverse of the current triple product and then repeats with period four. Removing these four steps is a Tietze substitution, since all appended letters are given by the three incoming ones. The \(v\)-coordinate of site \(i\) is \(4i\) modulo its circle length. On a positive circle the three successive source gaps are \(5,5,5\), so reduce to \(1,1,1\). On a negative circle the gaps are \(7,7,3\) up to rotation, so reduce to \(3,3,3\). In both cases the source order remains the specified triple.

On a positive triple let \(X_e=A_e\). These are free local letters and
\[
             Y_e^{-1}=X_{P^{-1}e}X_{Pe}X_e .
\]
On a reduced negative triple write \(A_j,U_j,V_j\) for the three successive letters immediately after source \(j\), with \(j\) cyclic modulo three. The two ordinary equations give
\[
 V_j=U_{j-1},\qquad A_j=U_j^{-1}U_{j-1}^{-1}U_{j-2}^{-1}.
\]
Consequently the prediction at source \(j\) is \(U_{j-3}=U_j\). This leaves three free local letters \(U_e\). The edge equations first identify \(U_e=X_e\), then give exactly
\[
 T_e=X_{P^{-1}e}X_{Pe}X_e=X_{Me}X_{M^{-1}e}X_e
 \qquad(e\text{ any edge}).
\]
Cyclic rotation of these words yields \(T_{Pe}=X_e T_e X_e^{-1}=T_{M^{-1}e}\). Transitivity of \(MP\) therefore identifies all \(T_e\) with one central element \(T\).

After imposing \(T=1\), the abelianization has rational dimension \(3k-2k+1=k+1\). Its equations are the edge sums at the vertices. Negating the equations on one side gives the oriented incidence matrix of a connected graph. Even in the nonabelian group, \(T\) and the individual \(X_e\) outside any chosen spanning tree normally generate. After killing them, each leaf relation kills its remaining tree edge.

The bivalent subdivision and single omitted update change the abelian estimate by only a constant. Relative to the original presentation, they introduce 32 site letters and 32 rows, replace the two rows at the old edge sources, and shorten at most one more row. Old and new presentations agree outside this list. In particular the rank obstruction remains unbounded. A construction that retains the arbitrary cubic registration must supply independent relations on its edge letters.

[Direct permutation and presentation checks](verify_cubic_quarter_turn_registrations.py)
