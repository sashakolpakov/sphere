# A strict upper exponent for generalized closed 3-manifold triangulations

Let \(U_N\) count connected unlabelled face pairings of \(N\) tetrahedra whose quotient is a closed 3-manifold, allowing both orientabilities. An absolute \(\epsilon>0\) satisfies

\[
U_N\le e^{O(N)}N^{(1/2-\epsilon)N}.
\]

One explicit choice is \(\epsilon=1/3000\), giving coefficient \(1499/3000\). The encoding records walks of total length at most \(6N\). All constants are independent of the triangulation.

## Circuits in the dual graph

Write \(G\) for the dual four-valent multigraph. Loops and parallel edges are allowed. Each primal edge gives a cyclic walk on \(G\) whose consecutive dual edges use two *distinct halfedges* at the intervening tetrahedron. The six unordered pairs of its four halfedges are precisely its six primal edge corners. Across the whole collection of walks each such turn is used exactly once. Every dual edge is traversed three times in total, once per side of the corresponding triangular face. The total length of the walks is \(6N\). There are \(E=N+V\) walks by the closed manifold Euler characteristic, where \(V\) counts primal vertices.

Keep every primal edge circuit that visits each of its dual vertices just once, allowing a dual loop as a simple circuit of length one, and two different parallel edges as a circuit of length two. Call these original circuits. For each of the other edge walks choose two elementary fragments. To do so, split the walk at two distinct visits to the same tetrahedron. Both parts are nonempty closed walks without an immediate reversal in their interior. In each, choose a shortest contiguous interval between equal vertices. Its interior vertices are distinct. An interval of length two cannot be an edge immediately traversed in reverse. Each chosen interval is therefore a simple circuit, which we call an elementary fragment of the given primal edge walk. Its turns away from the vertex at which it closes are inherited from the primal walk. The two fragments have disjoint occurrences of dual edges. In particular the total length of all selected circuits is at most \(6N\), and a dual edge occurs on at most three selected circuit objects, counted even if their supports coincide.

## Exposure and local weights

Give the paired triangular faces independent continuous uniform priorities, revealing the gluings in increasing order. For a fixed face \(f\), let \(q_f\) be the probability that it occurs last on the support of at least one selected circuit through it. A circuit of length \(a\) contributes a last-face event of probability \(1/a\). For several circuits containing \(f\), the intersection of their events has probability the reciprocal of the size of the union of their supports. Write \(w_f\) for the sum of \(1/(2a)\) over original circuits of length \(a\) on \(f\) and \(1/(4a)\) over the fragments on it.

For any such selection \(q_f\ge w_f\), including if further arbitrary simple fragments are added using still available occurrences. The only assumptions are the three-occurrence capacity and the special turn property of the originals. Two distinct originals through \(f\) have an intersection of supports that is a matching. Indeed, a simple circuit visits a tetrahedron only once, so sharing two incident dual edges would require both circuits to use the same turn. If the lengths are \(a\le b\), the intersection has at most \(a/2\) members. Consequently the union probability for the two events is at least

\[
\frac1a+\frac1b-\frac1{b+a/2}
\ \ge\ \frac23\left(\frac1a+\frac1b\right).
\]

The latter inequality follows by multiplying through by the positive denominators, since \((b-a)(2b-a)\ge0\). With two originals set \(X=1/a+1/b\) and let \(t\) be the remaining fragment's marginal (zero when absent). The union probability is at least \(\max(2X/3,t)\ge X/2+t/4\). With one original or none, the weights of the at most three marginal probabilities sum to at most one, so their weighted sum is bounded by the largest marginal.

For three originals write \(a\le b\le c\) for their lengths. The pair intersections \(p_{12},p_{13},p_{23}\) are bounded by \(a/2,a/2,b/2\), and the triple intersection is bounded by \(a/2\). In the inclusion–exclusion formula, first increase the triple intersection to \(a/2\); this decreases the triple probability. Then increase each pair intersection to its cap. This decreases the result, because the negative derivative of its reciprocal pair-union term dominates the positive derivative of the triple-union term. Throughout the box of substitution the triple-union denominator is at least each pair-union denominator. For example, its excess over the \(13\)-union denominator is \(b-p_{12}-p_{23}+a/2\ge b/2\); the other two excesses are also strictly positive. Thus \(q_f-w_f\) is bounded below by

\[
\frac12(1/a+1/b+1/c)-\frac2{a+2b}
 -\frac2{a+2c}-\frac2{b+2c}+\frac2{a+b+2c}.
\]

This rational expression is positive except at \(a=b=c\), where it is zero. For an algebraic check set \(h=b-a\), \(j=c-b\) and multiply by \(2abc(a+2b)(a+2c)(b+2c)(a+b+2c)\). The numerator's coefficients, grouped by powers \(a^i\) with the remaining monomials ordered by descending \(h\) power, are

| \(i\) | Coefficients from \(h^{6-i}\) to \(j^{6-i}\) |
|---:|---|
| 5 | 39, 30 |
| 4 | 203, 240, 92 |
| 3 | 409, 683, 378, 72 |
| 2 | 401, 883, 654, 184, 16 |
| 1 | 192, 530, 514, 200, 24, 0 |
| 0 | 36, 120, 148, 80, 16, 0, 0 |

For equality when \(a=b=c\), all three pair intersections and their common intersection must have size \(a/2\). They are the same matching. The \(a/2\) matching edges cover all \(a\) visited tetrahedra of each circuit. At each such tetrahedron the three circuits use distinct turns through the matched edge, accounting for its three other incident halfedges. Their neighbors all belong to the same \(a\) tetrahedra, so connectedness forces \(N=a\).

The same polynomial comparison gives a quantitative gap when the lengths differ. Write \(P\) for the displayed numerator and \(Q=2abc(a+2b)(a+2c)(b+2c)(a+b+2c)\). In the same order of monomials as above, the coefficients of \(Q(c-a)/(ac)\) are respectively

| \(i\) | Coefficients |
|---:|---|
| 5 | 216, 216 |
| 4 | 882, 1278, 396 |
| 3 | 1428, 2724, 1536, 240 |
| 2 | 1146, 2722, 2168, 640, 48 |
| 1 | 456, 1300, 1324, 560, 80, 0 |
| 0 | 72, 240, 296, 160, 32, 0, 0 |

They are at most eight times the coefficients of \(P\). Hence when \(c>a\) the local surplus is at least \((c-a)/(8ac)\ge1/[8a(a+1)]\). When all lengths equal \(d<N\), there must be a deficit in an overlap. If a pair overlap is less than \(d/2\), start at the caps and decrease that pair overlap first. The increase in the surplus per unit decrease of the overlap \(p\) is

\[
(2d-p)^{-2}-(5d/2-p)^{-2}\ge9/(100d^2).
\]

The deficit is at least \(1/2\). Decreasing the other overlaps later cannot undo this gain by the earlier monotonicity. If every pair is at its cap, the triple overlap must be deficient by at least one; its denominator falls from \(2d\) to at most \(2d-1\), adding at least \(1/(4d^2)\). In either case the surplus is at least \(9/(200d^2)\).

## Strictness at a face with a short circuit

For the initial selection of two elementary fragments per nonsimple primal edge, call a face exceptional when it carries one original and two elementary fragments and all three consist of that same dual loop. Fix \(M\ge1\) and suppose \(N>M\). At every nonexceptional face carrying a selected circuit of length at most \(M\), the surplus \(q_f-w_f\) is at least

\[
\eta(M)=\frac1{27M(M+1)}.
\]

The preceding three-original estimates are larger than \(\eta(M)\). For two originals without a fragment, the two-original inequality gives surplus at least \(1/(6M)\). Now let the originals have lengths \(a\le b\) with events \(A,B\), and let the fragment have length \(c\) and event \(C\). When \(a\ge3c/2\), the largest marginal \(1/c\) alone leaves surplus at least \(1/(12c)\), with \(c\le M\). Otherwise \(a\le3M/2\). If \(a<b\), the excess of \(\Pr(A\cup B)\) over \(2X/3\) is at least

\[
\frac{(b-a)(2b-a)}{3ab(2b+a)}\ge\frac1{9a(a+1)}.
\]

Weighting \(\Pr(A\cup B)\) by \(3/4\) and \(\Pr(C)\) by \(1/4\) transfers at least \(1/[12a(a+1)]\) to \(q_f-w_f\). This is at least \(\eta(M)\). If \(a=b\) and the fragment support is contained in the intersection of the original supports, then \(c\le a/2\) and the largest marginal alone leaves at least \(1/(2a)\). Otherwise choose an original support \(S\) missing some member \(g\) of the fragment support. The probability that \(f\) is last in \(S\) and \(g\) comes later is \(1/[a(a+1)]\). In that event \(A\cup B\) holds and \(C\) fails. The union probability exceeds the weighted average \((3/4)\Pr(A\cup B)+(1/4)\Pr(C)\) by at least one quarter of this probability, giving the desired bound.

With one original and two fragments, if the three supports differ, choose a shortest support \(S\) of size \(a\le M\) and another support containing \(g\notin S\). The same ordering event has probability \(1/[a(a+1)]\). The weight of the missing marginal is at least one quarter, giving surplus at least \(1/[4a(a+1)]\). Identical support of length at least two would make an elementary fragment share an inherited turn with the original simple circuit of that support. Only the exceptional loop survives. In the remaining cases there is no original, or there is one original with at most one fragment. The weights sum to at most \(3/4\), so the largest marginal gives at least \(1/(4M)\) surplus.

## Exceptional loops and primal vertices

Let \(L\) be the number of exceptional faces and \(o\) the number of initially selected circuit objects outside those exceptional loops. Every simple circuit has length at most \(N\), and at most six have length exactly \(N\), since the total length is at most \(6N\). Omit these from this estimate, leaving \(o'\ge o-6\) outside objects of length \(d<N\). Every incident face of an outside object is nonexceptional. At such a face the surplus is at least \(1/[27d(d+1)]\), by the preceding inequality with \(M=d\). Each face occurs on at most three selected objects. Charge a third of this lower bound to each incidence between an outside object of length \(d<N\) and one of its \(d\) faces. It follows that

\[
\sum_f(q_f-w_f)\ \ge\ \frac1{81}\sum_{d\ {\rm retained}}\frac1{d+1}
\ \ge\ \frac{(o')^2}{81(6N-3L+o')}.
\]

The last inequality is Cauchy–Schwarz and uses \(\sum d\le6N-3L\), because each exceptional face carries three length-one objects. The initial weights sum to \(E/2\). The total number of objects is at least \(E\ge N\), so \(3L\ge N-o\). Put \(\alpha=o/N\). If \(\alpha\ge199/500\) and \(N\ge6000\), then \(o'/N\ge\alpha-1/1000\). Consequently

\[
\frac1N\sum_f(q_f-w_f)\ \ge\
\frac{(\alpha-1/1000)^2}{81(5+2\alpha-1/1000)}
\ >\ \frac1{3000}.
\]

Here \(x^2/(5+\alpha+x)\) increases in \(x>0\), and the displayed lower bound increases with \(\alpha\ge199/500\); direct substitution gives the strict inequality at its lower endpoint.

Suppose \(\alpha<199/500\). There are \(2L\) elementary fragments on exceptional loops. If \(B\) nonsimple primal edges have both fragments on exceptional loops, the others contribute at most \(o\) single exceptional fragments, by pairing each one with its nonexceptional mate. Therefore \(B\ge L-o/2\ge N/3-5o/6\ge N/600\).

For each of these \(B\) edges remove the two selected occurrences of its loops from its cyclic walk. Whenever the graph on its remaining occurrences supports a simple circuit in the original dual multigraph, choose one such circuit as a third fragment. Distinct edges retain disjoint occurrence budgets. If there is no such circuit, the remaining support is a forest (multiple traversals of the same dual edge do not make two different parallel edges). The two portions of the walk between the loops are internally nonbacktracking paths in that forest. They are inverse paths. Length at least two would duplicate an unordered turn at an internal vertex. Length zero would put both loops at the same tetrahedron. For \(N>1\), two different dual loops there would exhaust all four halfedges and disconnect it from the rest. Two occurrences of the same loop with empty intervening paths would either immediately backtrack or use the same turn twice. The remaining support is a barbell graph consisting of two distinct loops at distinct tetrahedra connected by one dual edge \(h\), which the primal walk traverses in both directions.

Each such edge gives a distinct primal vertex. To check this from the face maps, label each end tetrahedron so that its folded faces are 0 and 1 and its face at \(h\) is 2. The original circuit of length one on the folded faces is the local edge 23, and no edge of a manifold triangulation is inverted. Thus the fold is the permutation \((01)\) fixing 2 and 3. In face 2 the two sides 03 and 13 are identified under the fold. They are exactly the two sides traversed by the primal edge under consideration as it passes through \(h\), traverses the loop, and returns through \(h\). The gluing at \(h\) must match these pairs of sides, hence their common apex 3 maps to the corresponding apex \(3'\) at the other end. Each of these two corners only meets its folded faces and \(h\). They therefore form a global vertex already closed off by those two tetrahedra. Distinct exceptional primal edges of this form use distinct \(h\), as each consumes two of its three side occurrences. Distinct \(h\) also give distinct closed corner classes: the designated corner at a looped tetrahedron belongs to just one of its two external faces. This proves that at most \(V\) such edges lack a third fragment.

With at least \(\max(0,B-V)\) third fragments added, the local nonnegative weight inequality is still valid. Summing it now gives

\[
\sum_f q_f\ \ge\ \tfrac12 E+\tfrac14\max(0,B-V)
\ \ge\ \tfrac12 N+\tfrac14 B\ \ge\ (\tfrac12+\tfrac1{2400})N .
\]

The two cases together show that one of the selections satisfies \(\sum_f q_f\ge(1/2+1/3000)N\). The selections may depend on the completed triangulation.

## From priorities to an unlabelled count

Set \(m=\lfloor(1/2+1/3000)N\rfloor\). A uniformly random priority order on the \(4N\) labelled face occurrences, exposing the earliest remaining occurrence with its partner, induces a uniformly random order on the \(2N\) actual face pairs. As in [the face-priority counting argument](priority-exposure.md), at least \(1/(2N)\) of these orders have at least \(m\) steps witnessing a selected circuit.

For a fixed priority order, consider each labelled gluing with at least \(m\) witnessed steps. Mark \(m\) such steps. At each marked step \(f\), choose a witnessing circuit. Its remaining edges form an already exposed dual path from the source tetrahedron of \(f\) to its partner tetrahedron. Encode the path by the local exit-face number at each successive tetrahedron, followed by a terminator and the local face number of the target. A dual loop uses an empty path. The decoder follows the path in the already exposed partial labelled graph. The paths of different marked steps come from distinct circuit objects, since each circuit has just one last face. Their combined length is at most \(6N\). The paths, terminators, destination face numbers and choices of marked steps therefore cost at most \(e^{O(N)}\). This statement allows shared edges of different paths, whose separate occurrences are already included in the length budget.

At the remaining steps use at most \(4N\) choices of partner, and at all steps record one of at most six face maps. Thus for every fixed priority order the relevant labelled gluings number at most \(e^{O(N)}(4N)^{2N-m}\). Averaging over the orders costs at most the factor \(2N\) above. Dividing by at least \(24^NN!/(24N)\) labellings per connected class proves the claimed exponent. Finitely many \(N<6000\) are absorbed in the exponential factor.

The [finite verifier](verify_fragments.py) constructs the two elementary fragments directly on face tables, checks the marginal inequalities in exact arithmetic, selects third circuits, and checks the actual closed corner classes for the remaining barbells. Running the Schreier enumerator with \(\texttt{--emit}\) as input at four tetrahedra checked all 33,778 rooted oriented manifold tables. Of these, 19,380 exhibited exceptional loops, 6,923 selected a third fragment, and 1,580 exhibited a pair of corners in such a barbell graph.
