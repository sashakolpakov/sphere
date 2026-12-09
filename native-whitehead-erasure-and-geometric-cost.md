# What generator erasure preserves in a sphere presentation

## A true first splice can destroy virtual geometricity

There is a one-vertex three-tetrahedron triangulation of \(S^3\) with a marked dual tree and a true first face pair whose installation leaves the nonplanar cubic Whitehead graph \(K_{3,3}\). Its three-generator projected multiword normally generates, yet is not virtually geometric. Here virtual geometricity means that all elevations of the conjugacy classes can be realized as disjoint curves on the boundary of a handlebody corresponding to some finite-index subgroup. Manning's Theorem 4.1 excludes this when the reduced Whitehead graph is nonplanar, \(k\)-regular and \(k\)-edge-connected. His splice construction for a finite-index lift assembles graphs from different copies. Killing a generator in one tuple joins two spots of the same chart, an operation to which the finite-cover conclusion does not transfer. [Manning, §§3–4, especially Theorem 4.1](https://arxiv.org/pdf/0904.0724#page=7)

Start with the plane tetrahedral graph on \(A,B,C,D\), and truncate its two vertices \(A,B\). The six new spots are named by the truncated vertex and its old neighbour. In the dual boundary triangulation each truncation stacks one tetrahedron, so the chart bounds a three-tetrahedron stacked ball. The cyclic orders below specify its oriented rotation.

| Spot | Neighbours in cyclic order | Spot | Neighbours in cyclic order |
|---|---|---|---|
| AB | BA, AD, AC | BC | C, BD, BA |
| AC | C, AB, AD | BA | AB, BC, BD |
| AD | D, AC, AB | BD | D, BA, BC |
| C | AC, D, BC | D | AD, BD, C |

Each row of the next table pairs two boundary triangles. Its last column names one port alignment. Reverse cyclic order determines the other two alignments, hence the entire affine map. Read a positive generator on entering its first listed spot and a negative generator at its mate.

| Generator | Paired spots | Aligned ports |
|---|---|---|
| \(x_1\) | AB, BC | BA, C |
| \(x_2\) | AC, C | C, AC |
| \(x_3\) | BD, D | D, BD |
| \(x_4\) | AD, BA | D, BD |

Following each strand from entrance to matched exit and then along its known edge gives the four cyclic words
\[
 x_2x_1^{-1}x_4^{-1}x_1x_4^{-1}x_2x_3^{-1}x_1^{-1},\qquad
 x_2^{-1},\qquad x_3^{-1}x_4^{-1},\qquad x_3^{-1}.
\]
They account for all twelve turns. The singletons kill \(x_2,x_3\), the doubleton then kills \(x_4\), and the long word kills \(x_1\). The truncated orientable face table is the genus-four dual handlebody with these four two-handles attached. It is simply connected with Euler characteristic one. Its boundary has genus zero on every component by the half-lives theorem, and its total boundary Euler characteristic is two, so there is exactly one spherical link. Capping gives a one-vertex triangulation of \(S^3\). [Native face-table dictionary](sphere-whitehead-presentations.md)

Install \(x_1\) first. The newly joined ports give edges BA–C, AD–BA and AC–BD. Together with the old surviving edges they form the complete bipartite graph with shores \(\{C,AD,BD\}\) and \(\{D,AC,BA\}\). All projected words are cyclically reduced (the graph has no loops), so Manning's hypothesis holds in the displayed basis. The opposite choice of order is instructive: installing \(x_2,x_3,x_4,x_1\) uses a singleton witness at every stage after the earlier erasures and free reduction of the final one-generator word. This example concerns a prescribed first pair. It leaves open existence of a good elimination order, including for this type of sphere coding.

## The exact cost of retaining a prescribed word tuple

Fix ordered generator disks and a list of reduced cyclic words with unimodular exponent matrix. A purely combinatorial optimization gives the least actual red–blue intersection count among Heegaard diagrams reading those conjugacy classes in this disk basis. Start with the tuple and insert adjacent inverse pairs, including at cyclic seams. Minimize the resulting total length subject to the following test. The resulting raw Whitehead multigraph must admit a spherical drawing with vertex disks in which the turn ends at every two mate disks correspond in opposite cyclic orders under their prescribed occurrence bijection. Use slots even for loops, multiple edges and repeated letters. This is a test of the specified cyclic orders when they are supplied, and an existence condition on the orders otherwise.

Cutting any realization along its complete red system gives such a drawing, and free reduction exhibits its insertions in reverse. Conversely remove the spot disks from a sphere and identify the mate boundaries according to the compatible rotations. The resulting genus-\(g\) surface carries the complete red system and the disjoint blue circuits with exactly those raw crossings. Loops or coincident types use their separate physical strands. Unimodularity implies that the \(g\) blue classes are independent in the surface homology, since their pairings with the red curves are independent. A disjoint independent family of \(g\) classes is a complete cut system. Thus the curve systems define a closed Heegaard manifold with the given group. If the words form a free basis, it is \(S^3\). This extends the elementary literal-rotation test by allowing exactly the missing cancellation pairs and charging two intersections per insertion. [Geometric Whitehead criteria and the role of minimization, Cashen §5A](https://msp.org/agt/2016/16-2/agt-v16-n2-p01-s.pdf#page=43)

In particular, for \((x_1,\ldots,x_r,zw)\) with any reduced word \(w\) on the first \(r\) generators, existence of some sphere realization follows from the handlebody automorphism \(z\mapsto zw\) fixing the other generators. The minimum is at least \(r+1+|w|\), with equality exactly under the literal rotation test. The earlier triangular geometric count applies to the entire tuple, even for long \(w\): after reduction the singletons and then the unique \(z\) are successive pivots. Hence at actual intersection budget \(M\) there are at most \(\exp(O(M+r))\) unlabelled diagrams in this family. The normal generation holds for every word here; the cost of retaining the word in its named basis is essential to the estimate. [Hensel, Theorem 6.3](https://www.math.lmu.de/~hensel/papers/hno4.pdf#page=21) · [Triangular geometric counting theorem](triangular-heegaard-geometric-cost.md)

## A treewidth lower bound for actual intersections

Start with disjoint curves on the boundary of a genus-\(g\) handlebody and a complete marked cut system. Let \(M\) count the actual intersections. Project the resulting cyclic words by killing \(k\) specified generators and freely and cyclically reduce. From the resulting tuple, or any subtuple, form its Whitehead graph \(X\). Suppose that each surviving generator occurs at most \(D\) times in this reduced subtuple. Write \(t=\operatorname{tw}(X)\) for the treewidth of its underlying graph. Then
\[
 M\ \ge\ c_D\,t\left(1+\log\left(1+\frac{t}{k+1}\right)\right).
\]
This estimate permits arbitrary signs and arbitrary additional crossings cancelled by free reduction. It refines the partial-cut method previously used for triangular presentations. [Earlier geometric estimate](triangular-basis-expander-crossings.md)

Let \(r\) be the number of generator names appearing in \(X\). Write \(l_i\) for the actual crossing loads. At threshold \(d\) leave uncut the \(k\) specified disks and the \(h=h(d)\) other disks with load greater than \(d\). Cut the others and cap their spots. The resulting surface has genus \(k+h\). Put \(A(d)=\sum_{i\text{ cut}} l_i^2\). The turns on the capped surface before cancellation give an embedded graph of strands. Every edge of \(X\) with both terminals low now has an edge-disjoint turn trail. To verify this precisely, take the reduction sequence giving the target tuple after the prescribed erasures. Project this sequence further by deleting the high letters. A cancellation at a deleted letter becomes an equality, and a cancellation at a low letter is still a valid cancellation. Stop after reproducing this sequence; there is no requirement to perform any *additional* cancellation created by high-letter deletion. Each low cancellation discards its middle loop and concatenates two strands at the very same signed spot, preserving edge disjointness. Every consecutive pair of low letters in the target still occurs consecutively in this unreduced projection, with its specified signs. Empty projected words require no terminal.

Delete at most \(2h\) high signed vertices from \(X\). In each low spot disk draw the paired strand ends by chords, with the actual terminal of the guest connected to the ends of its trails. A generic choice costs \(O(l_i^2)\) crossings. The planarized drawing on the genus-\(k+h\) surface has \(O_D(r+A(d))\) vertices, suppressing unnecessary degree-two segments. The bounded-genus separator theorem recursively gives treewidth \(O(\sqrt{(k+h+1)(r+A(d))})\). A bag of this decomposition yields a bag of \(X\) by inserting the endpoint labels of each path meeting a vertex of the bag. Crossings involve two paths, and each original terminal is incident with at most \(D\) paths. The bags of each guest terminal remain connected because its incident paths meet at that terminal. Restoring the high vertices to all bags proves
\[
 t\le 2h+C_D\sqrt{(k+h+1)(r+A(d))}.
\]
[Gilbert–Hutchinson–Tarjan, bounded-genus separator theorem](https://doi.org/10.1016/0196-6774(84)90019-1)

We may assume \(t>0\). Since \(X\) has at most \(2r\) nonisolated vertices and at most \(M\) edges, \(r\ge t/2\) and \(M\ge t\). Use dyadic \(d\) in \([8M/t,M/(k+1)]\). Then \(h\le M/d\le t/8\), and at least \(r-h\) active names are low, giving \(A(d)\ge r-h\ge3r/4\). Thus \(t\le C_D\sqrt{(k+h+1)A(d)}\) at each such scale. Their sums satisfy
\[
 \sum_d d(k+h(d)+1)\le4M,\qquad
 \sum_d A(d)/d\le2M.
\]
The first follows by summing each high load over scales smaller than that load, and by the upper endpoint of the interval. For the second, each load contributes \(l_i^2/d\) only at scales at least \(l_i\). Cauchy–Schwarz now pays at most \(O_D(M)\) for the sum of the identical left sides. If \(t/(k+1)\) is large there are \(\Omega(\log(t/(k+1)))\) scales. Bounded ratios are covered by \(M\ge t\).

For a concrete factorial population, take any connected cubic bipartite expander \(X\) on two shores of size \(r\), allowing multiplicities. Use a bijection between its shores to write their vertices as \(x_i^-,x_i^+\). Orient its edges from minus to plus and identify each spot with its mate to get a connected directed multigraph of in- and out-degree three at every vertex. An Euler circuit gives a positive cyclic word \(w\) with precisely three occurrences of each \(x_i\): passing from \(i\) to \(j\) reads the turn \(x_i^-x_j^+\) in the Whitehead graph convention. The graph of \(w\) is exactly \(X\). Select an origin for \(w\) and form the genus-\(r+1\) sphere basis \((x_1,\ldots,x_r,zw)\). After erasing the one private generator \(z\), use just the word \(w\) in the theorem. Expansion gives \(t=\Omega(r)\), so *each* marked realization costs \(\Omega(r\log r)\) actual crossings. Distinct unlabelled input graphs give distinct cyclic systems up to signed generator permutations: the singleton relators distinguish the \(x_i\), and deleting \(z\) recovers the graph. For all sufficiently large \(r\) there are at least \(r!\exp(-O(r))\) such graphs by the three-matching random-lift construction and its label normalization. This tests a single private long word while retaining three occurrences in that word per original generator. It leaves open different recoverable markings for sphere triangulations. [Bordenave, Corollary 24](https://arxiv.org/pdf/1502.04482#page=32) · [Expansion and unlabelled normalization](triangular-basis-expander-crossings.md#the-presentations-and-their-realizations)
