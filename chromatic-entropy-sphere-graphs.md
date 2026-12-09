# Chromatic entropy and the sphere graph counting problem

For a graph with a chosen vertex order, its edges form a circle graph: two edges are adjacent in this auxiliary graph precisely when their endpoints alternate. Proper colour classes are the noncrossing pages of a book layout. The standard **chromatic entropy** of this circle graph, with the uniform distribution on its vertices, is a sufficient counting parameter. Bounded entropy gives exponentially many unlabelled graphs of bounded degree. It permits arbitrarily many pages and is not a claim that every sphere graph has such an order.

## The parameter and the direct counting bound

First let \(G\) be a simple graph on \(n\) vertices with \(m>0\) edges, of maximum degree at most \(\Delta\). Fix an order \(\sigma\) of its vertices. Write \(C_\sigma(G)\) for the graph on \(E(G)\) in which two edges are adjacent when their four endpoints alternate in \(\sigma\). Edges sharing an endpoint are not adjacent. To obtain a usual chord representation with distinct endpoints, replace each vertex by consecutive small slots. Put its left-neighbour slots before its right-neighbour slots, ordering each group by decreasing position of the other endpoint. This prevents crossings between incident edges and preserves alternation between disjoint edges.

For a partition into noncrossing pages \(E_1,\ldots,E_q\), put \(m_i=|E_i|\) and
\[
 H(E_1,\ldots,E_q)=\sum_i\frac{m_i}{m}\log_2\frac{m}{m_i}.
\]
Minimizing over proper colourings gives the chromatic entropy \(H_\chi(C_\sigma(G))\); minimizing also over \(\sigma\) defines the parameter used below. Chromatic entropy and minimum entropy colouring are established terminology, originating in Alon–Orlitsky and developed in Cardinal–Fiorini–Joret. They are different from the relaxed graph entropy defined using arbitrary distributions on independent sets. [Definitions and references, §4](https://arxiv.org/pdf/1008.2928#page=7)

**Counting statement.** For fixed \(\Delta\), the number of unlabelled \(n\)-vertex, \(m\)-edge graphs admitting an order and page partition of entropy at most \(B\) is at most
\[
                       \exp(O_\Delta(n))\,2^{2mB}.
\]
In particular \(B=O(1)\) gives \(\exp(O(n))\), and \(B=o(\log n)\) gives \(\exp(o(n\log n))\).

To prove this, use spine positions as the vertex names in the record; no permutation of external vertex labels is stored. Record degrees and local slot orders in \(\exp(O_\Delta(n))\) choices. Number the pages by nonincreasing size, breaking ties in any fixed way. There are at most \(2^m\) possible positive size vectors, even if all compositions are allowed. For a specified vector, assign the page labels to the \(2m\) slots. Their multiplicities are \(2m_i\), so the multinomial bound gives at most
\[
                \frac{(2m)!}{\prod_i(2m_i)!}\le 2^{2mH}
\]
choices. In each page, the matching of its slots is noncrossing and has at most \(4^{m_i}\) possibilities, encoded by balanced parentheses. The record reconstructs \(G\). Summing the degree and size records proves the assertion. The same proof handles bounded-degree multigraphs by choosing local slots that nest parallel chords and make loops local; alternatively private subdivision vertices and finite marks reduce them to the simple case with linear overhead.

The [native cubic predicate](three-four-strand-sphere-graphs.md) has only \(\exp(O(N))\) decorations over a graph on \(2N\) vertices. Hence a uniform constant bound on this minimum-over-orders chromatic entropy for native sphere graphs would prove the requested exponential sphere count. It is enough to find one such split and order for each sphere table: the successful graphs in the entropy-bounded class still recover every table with exponential multiplicity. The exact sphere indicator remains normal generation of the blue returns. Entropy is a sufficient enlargement to count, not a replacement recognition criterion.

## Equivalent dyadic deletion condition in one order

For the fixed order \(\sigma\), let \(d_j\) be the least number of edges whose deletion leaves a graph admitting at most \(2^j\) noncrossing pages in that same order, and put
\[
                         D_\sigma=\sum_{j\ge0}d_j.
\]
The sum is finite since \(d_j=0\) for \(2^j\ge m\). Then
\[
 mH_\chi(C_\sigma(G))-2m\ \le\ 2D_\sigma
       \quad\hbox{and}\quad
 D_\sigma\le m\bigl(H_\chi(C_\sigma(G))+1\bigr).
\]
Thus \(m+D_\sigma\) and \(m(1+H_\chi(C_\sigma(G)))\) are comparable. In particular a linear total deletion budget is sufficient for exponential counting. The order must be common to every level.

For the second inequality, take an optimal colouring and sort its class sizes. Deleting all but its first \(2^j\) pages is an admissible choice. A page of rank \(i\) is discarded for \(\lceil\log_2 i\rceil\) levels, with rank one discarded for none. Since its mass \(p_i\le1/i\), summing these costs gives at most \(m(H_\chi+1)\).

Conversely choose an optimal retained edge set at every level, without assuming these sets are nested. Assign each edge to the first level at which it is retained and to one page in that level's layout. Restriction to newly assigned edges preserves noncrossing. There are at most \(2^j\) pages of level \(j\). Give them distinct binary prefix codewords of length \(2j+2\), possible since
\[
                 \sum_{j\ge0}2^j2^{-(2j+2)}=\tfrac12.
\]
If \(a_j\) edges first occur at level \(j\), the number not yet assigned after level \(j\) is at most \(d_j\), and therefore \(\sum_j ja_j\le D_\sigma\). Entropy is at most average prefix length, yielding \(mH_\chi\le2m+2D_\sigma\). This proves the first inequality without requiring compatibility between the optimal retained sets.

## A polynomial-time approximation when the order is supplied

Repeatedly remove a maximum noncrossing subset of the remaining edges and make it a page. Its entropy \(H_{\rm greedy}\) satisfies
\[
 H_\chi(C_\sigma(G))\le H_{\rm greedy}
      \le H_\chi(C_\sigma(G))+\log_2 e.
\]
This is the minimum entropy set-cover estimate applied to independent sets. For an optimal colour class of size \(a\), the product of the greedy class sizes assigned to its vertices is at least \(a!\). The optimal product is \(a^a\), and \(\log_2(a!)\ge a\log_2 a-a\log_2 e\). Sum over the optimal classes and divide by \(m\). [Cardinal–Fiorini–Joret, Theorem 1 and Lemma 3](https://arxiv.org/pdf/1008.2928#page=3)

The maximum independent set problem for a circle graph is polynomial-time solvable. Here the chord representation is already supplied, so one can use a direct interval recurrence. Number its distinct endpoints \(1,\ldots,2r\), let \(k\) be the mate of endpoint \(j\), and let \(A(i,j)\) be the maximum noncrossing subset wholly inside that interval. If \(k\notin[i,j-1]\), skip endpoint \(j\). Otherwise
\[
 A(i,j)=\max\{A(i,j-1),\ 1+A(i,k-1)+A(k+1,j-1)\},
\]
with empty intervals worth zero. The alternatives omit or retain the chord \((k,j)\). An \(O(r^2)\) table supplies a largest page. Repeating at most \(m\) times gives an \(O(m^3)\) implementation, sufficient here without optimizing it. Thus an alleged constant-entropy order can be checked up to a constant additive error in polynomial time. Finding a suitable order, and proving its existence for all successful inputs, remain separate problems. [Gavril, circle graph algorithms](https://doi.org/10.1002/net.3230030305)

The relaxation to ordinary graph entropy needs care: the cited survey's \(H+\log(H+1)+O(1)\) comparison is stated for **perfect graphs**. General circle graphs need not be perfect. That comparison is not used here.

## Allowing stack and queue classes together

The same counting and approximation bounds hold if each class may independently be a stack or a queue in the common order, where a queue has no independent pair with nested endpoints. Record one type bit per nonempty class. On the ordered slots of a queue, the opening/closing word determines its matching by first-in-first-out pairing; for a stack use last-in-first-out pairing. There are at most \(4^{m_i}\) such words in either case. Local slot orders can be chosen per class and combined, at bounded cost per vertex. Thus the graph count is still \(\exp(O_\Delta(n))2^{2mB}\).

For greedy approximation, remove a largest remaining stack or queue at each step, whichever has more edges. A largest stack uses the interval recurrence above. For a largest queue, sort edges by increasing left endpoint and then increasing right endpoint, and take a longest nondecreasing subsequence of right endpoints. Equal endpoints are allowed. This selects exactly a maximum set with no independent nested pair. The same factorial argument gives additive error at most \(\log_2 e\) relative to the optimal mixed partition. This is a minimum entropy set-cover instance with two types of permitted sets; it need not be called the chromatic entropy of one circle graph. On an Euler-tour chord representation of a native dual it is another explicit sufficient condition, permitting a whole pairwise-crossing chord family as one queue.

## Relation to subdivisions and the next mathematical target

The unequal-depth version of the Dujmović–Wood construction gives
\[
       s_3(G)\le n+2m\bigl(1+H(E_1,\ldots,E_q)\bigr)
\]
for any page partition, using a binary prefix tree for the page masses. [Weighted construction](weighted-book-subdivisions.md) Consequently the entropy condition supplies the previously requested linear-size three-page encoding. A converse estimate on the original graph's entropy after suppressing subdivision vertices has not been proved and is not assumed.

For \(k\) exceptional edges added to a bounded-page layout in the same order, keep the old pages and put each exceptional edge on its own page. If \(m=O(n)\), the entropy cost \(mH\) is \(O(n+k\log(k+1))\). This also follows by splitting off the exceptional mass and using \(k\log(n/k)=O(n)\). The [arbitrary-edge addition theorem](sparse-edge-changes-in-sphere-book-layouts.md) works more generally over a linear-size book subdivision, without fixing its original order.

The next target is to use full native normal generation to produce either a uniformly bounded chromatic-entropy order, a linear dyadic deletion sum in one order, or a controlled routing into a graph with a linear-size book layout. Each supplies a counted enlargement. None currently covers all sphere triangulations. In particular, polynomial-time evaluation for a supplied order is not a polynomial-time sphere-recognition algorithm. A superexponential normally generating family remains a possible outcome of the main problem.
