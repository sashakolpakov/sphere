# Three return families after eliminating any first state

Four compatible circuit partitions on an arbitrary binary directed graph now have a [linear-size imprimitive realization](from-four-circuit-partitions-to-an-imprimitive-coset-action.md). The following elimination works even when **each** supplied state has many circuits. In every successful table two of the three remaining families can be replaced by ordinary graph generators of explicitly given subgraphs. Only the last family requires its actual boundary words.

Use the four supplied partitions after any allowed circuit exchanges. Fix a first state. Make a multigraph \(L\) with one vertex per circuit of that state; each binary site is one edge between the circuits of its two visits, possibly a loop. Record at each vertex the cyclic order of its visits. Unary sites just pass through. For each other state \(i\), let \(S_i\) be the set of switches at which it differs from the first. The missing two-against-two pattern lets us name the three states so that \(S_1\cap S_2\subseteq S_3\). Write \(L_i=L[S_i]\) for the spanning subgraph with these edges.

After imposing the first state the exact group is the free graph group \(\pi_1(L)\). Indeed split each binary site into its two visits and insert an auxiliary edge between them. Collapsing all auxiliary edges recovers the original graph. In the other direction the first-state circuits are disjoint circles, which its relators kill separately. Contract them after these relations, leaving \(L\). In each \(L_i\) follow the recorded cyclic order, jumping across precisely the edges in \(S_i\) at their visits. The resulting walks are all the remaining relators. Each included edge occurs twice overall in opposite directions. Basepaths to these walks matter only up to conjugacy.

## A binary form in the original visit orders

Let \(V=Z_1(L;\mathbb F_2)\), the even edge sets of \(L\), and \(V_i=Z_1(L_i;\mathbb F_2)\) embedded there. For \(x\in V\) start with zero at an origin of each circuit, and change the running bit by \(x_e\) at each visit of edge \(e\). Each circuit returns to its starting bit. For edge \(e\) with visits \(i,j\) let \(\lambda_e(x)\) be the sum of the two bits just **before** those visits plus \(x_e\). Set

\[
             \beta(x,y)=\sum_e y_e\lambda_e(x).
\]

Changing any initial bits adds a graph cut to \(\lambda\), invisible on \(y\in V\). This bilinear form is alternating. If a circuit has \(2t\) active visits of \(x\), their preceding bits sum to \(\binom{2t}{2}=t\bmod2\). Summed over circuits this gives \(|x|\bmod2\), precisely canceled by the contribution from \(x_e^2\).

For any switch set \(S\), the span of its binary boundary words is exactly the radical of \(\beta\) restricted to \(V_S=Z_1(L[S];\mathbb F_2)\). To mark a union of its circuit walks, the running bits must be consistent with exchanging continuations at each switched site. This requires the bit before the first visit to equal the bit after the second. The other direction gives the same condition. Thus for \(x\in V_S\) these are precisely the equations \(\lambda_e(x)=0\) on \(S\), after adjusting the origin bits. Such an adjustment exists exactly when \(\lambda(x)|_S\) is a cut of \(L[S]\), equivalently when it pairs to zero with \(V_S\). This computes the word span including loops and repeated edges.

## Two families are forced to kill all their graph loops

Let \(K_i=\operatorname{rad}(\beta|_{V_i})\). Triviality requires \(V=K_1+K_2+K_3\) by binary abelianization. Under that necessary hypothesis,

\[
V_3=K_3+(K_1\cap V_3)+(K_2\cap V_3).
\]

Indeed the supports of vectors of \(K_1,K_2\) are disjoint outside \(S_3\), so for a vector in \(V_3\) both contributions vanish separately there. In the nondegenerate alternating space \(V_3/K_3\), the last two summands have isotropic images and together span. Each has exactly half the dimension and equals its own orthogonal complement. Every vector in \(V_1\cap V_3\) is orthogonal to the first image, hence maps into it. It follows that \(\beta\) vanishes on \(V_1\cap V_3\). For \(x\in V_1\) the same decomposition on edges outside \(S_3\) gives \(x-k_1\in V_1\cap V_3\) for some \(k_1\in K_1\). Therefore \(\beta|_{V_1}=0\). The argument also gives \(\beta|_{V_2}=0\).

When the form vanishes on \(V_i\), the boundary words of \(L_i\) normally generate the full free graph group of each of its components, already over the integers and nonabelianly. To check this directly, contract a spanning tree in a component, splicing the two cyclic orders at every contracted edge. The boundary words retain their order with just those tree letters deleted. One circle remains with a pair of visits per cotree edge. The boundary-word span has full rank in this basis. The [one-circle calculation](four-euler-switch-states-on-an-alternating-path.md) forces the cotree chords to be noncrossing, and leaf elimination then kills every generator. Components of cycle rank zero require no relators.

The resulting exact test is as follows. Compute the binary span and reject if it is deficient. Otherwise select free graph bases in the components of \(L_1,L_2\). In \(\pi_1(L)\) impose these bases, based by paths, together with the cyclic words of \(L_3\). Triviality of this last presentation is equivalent to spherehood. The binary span alone does not prove its triviality in the multiple-circuit case. With a single first circuit the [stronger enumeration theorem](overlapping-euler-switch-states-and-their-chord-orders.md) applies.

## Only one family of words remains to be evaluated

There is a direct presentation after the first two graph bases have been imposed. Let \(L_{12}=L[S_1\cap S_2]\), let \(W\) consist of the edges outside both \(S_1,S_2\), and write \(c_1,c_2,c_{12}\) for the component counts of the indicated spanning subgraphs, including isolated vertices. Make a graph \(J\) with one vertex per component of each of \(L_1,L_2,L_{12}\), keeping the three sorts distinct. For each component of \(L_{12}\) add one edge to its containing component of \(L_1\) and another to its containing component of \(L_2\). Add each edge of \(W\) between the \(L_{12}\) components of its two ends. Then the residual group before reading the third family is free of rank

\[
                    |W|+c_{12}-c_1-c_2+1 .
\]

Indeed, after all graph loops in a component of \(L_i\) are killed, any two paths within it with the same endpoints give the same transport. Introduce a hub for that component and route its steps through the hub. Each connected component of \(L_{12}\) identifies its vertices by these paths for both colours; one incidence edge to each hub records the two remaining transports. Equivalently, the union of the two component systems is a graph of spaces with vertex spaces the \(L_i\) components and an edge cylinder for each component of their intersection. The vertex and edge groups all become trivial after the imposed relations. This gives the incidence graph above; adding the edges of \(W\) gives \(J\). It is connected, and subtracting its vertex count from its edge count and adding one gives the formula.

To read the actual remaining words, an \(L_3\) step on a shared edge stays in its \(L_{12}\) component. A step belonging to just one of the two colours routes between its endpoint components through that colour's hub. A \(W\) step uses its own edge of \(J\). Choose a spanning tree of \(J\), erase its letters, and read the third-family walks on the cotree generators with signs. Their full normal generation is the remaining counting condition. The presentations and rank calculation keep components that attach only at individual vertices.

**A sufficient test using only two forests and binary rank.** For each edge of \(L_3\), take one orientation and record its path in \(J\), freely removing immediate backtracks. Mark the edges of \(J\) used more than once in the combined list, counting with multiplicity and ignoring direction. If the marked edges form a forest, choose a spanning tree containing them. Under the full binary span condition the table is then a genuine sphere. Indeed every surviving generator is used at most once in the list, and occurs in the actual relators twice with opposite signs since the two sides of each original edge have opposite orientations. It must occur at all since the binary row span is full. Make a second graph whose vertices are the remaining relator words and whose edges are the generators, joining the two words containing their occurrences. A pair in the same word gives a loop. The binary relator matrix is the incidence matrix of this graph. Full generator rank makes its columns independent, so the graph is a forest. A leaf word kills its only remaining generator, irrespective of its sign. Repeating kills the entire free group. This gives a sufficient combinatorial event to count directly on four-state graphs of linear physical size. It requires no bounded word lengths before choosing the first forest.

An independent binary check compares the dart rows before and after removing the first state, then reads the last family through the hubs. It checked 11,053 compatible choices. All 4,549 connected full-rank cases in this finite run passed the two-forest certificate, including 3,752 with multiple circuits in the first state. The choices include exhaustive small degrees and a seeded sample at larger degrees. They are named inputs and give no asymptotic incidence estimate. [Verifier](verify_residual_circuit_incidence.py)
