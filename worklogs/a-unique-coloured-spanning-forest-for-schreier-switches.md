# A unique coloured spanning forest for simultaneous Schreier switches

Use the [neutral insertion in a passing strip](neutral-matching-batches-on-a-passing-strip-of-unbounded-genus.md). The anchors are the identity matching and a named full cycle \(t\) on \(n\) sites. The current terminal \(x\) is a fixed-point-free involution. Given a partial matching \(p\), insert \(xp,x\) after \(x\). Put \(\delta=t^{-1}x\).

Form a graph \(D\) on the cycles of \(\delta\). Each transposition of \(p\) gives an edge between its two incident cycles, with the cyclic orders inherited from \(\delta\). Require its components to be planar in these orders. In the separate graph of the two matchings \(x,p\), let \(\mathcal C\) be the closed alternating polygons, counting a shared pair as a two-edge polygon. Give every \(p\)-edge on a polygon its polygon's name as a colour. Leave edges on alternating paths uncoloured.

**The neutral ordering exists if and only if exactly one spanning forest of \(D\) uses one edge of each polygon colour and no uncoloured edge.** A spanning forest must connect each component of the full \(D\), including vertices touched by uncoloured edges. This gives a sufficient test for the filled point stabilizer to stay trivial.

## Necessity

Contract the pairs of \(x\) to vertices in the alternating graph, retaining the \(p\)-edges. Call this graph \(X\); its components are paths and polygons, including loops. A neutral ordering adds each edge as a join of components in exactly one of \(X,D\), by the [two-graph criterion](neutral-matching-batches-on-a-passing-strip-of-unbounded-genus.md). In \(X\) exactly the last edge of each polygon fails to join components. Therefore these last edges form the required spanning forest of \(D\). The other edges form a spanning forest of \(X\).

For any competing choice \(T\), its edges are independent in \(D\), and its complement is independent in \(X\). At every prefix of the neutral order the sum of the two graphic ranks equals the prefix length. Both independent subsets must therefore have their respective prefix ranks. Which rank increased at each edge uniquely determines its membership in \(T\).

## Sufficiency

Let \(T\) be the unique qualifying forest. For \(e\notin T\), let \(P_T(e)\) be the path between its endpoints in \(T\), empty for a loop. Put a directed graph on the edges of \(T\). If \(f\in T\) and \(e\ne f\) has the colour of \(f\), insert an arrow \(t'\to f\) for each \(t'\in P_T(e)\).

A shortest directed cycle would give a second qualifying forest. For each \(f\) on that cycle choose an alternative \(e_f\) witnessing the arrow from its predecessor. Its tree path crosses the predecessor and no other tree edge on the cycle, since an extra arrow would give a shorter cycle. This includes a single self-arrow. In coordinates on the forest edges over \(\mathbb F_2\), the column of \(e_f\) is the indicator of \(P_T(e_f)\). On the rows to be removed, the replacement columns form a permutation matrix. Replacing all cycle edges \(f\) by their \(e_f\) gives a spanning forest with exactly the same colours, contradicting uniqueness.

Take a topological order of this acyclic directed graph. Before each \(f\), add all the other edges of its polygon. Their tree paths have already been installed, so they join components in \(X\) alone. Now add \(f\); it closes its polygon in \(X\) and joins two components in \(D\). Indeed the already added edges outside \(T\) stay within the components of the installed part of \(T\). At the end add the uncoloured edges. They lie on paths in \(X\) and their endpoints are already joined in \(D\). This is a neutral ordering.

Equivalently, remove the uncoloured edges, weight each remaining edge by an indeterminate for its polygon, and take the spanning-tree polynomial on each **original** component of \(D\), zero if the deletion disconnects it. The coefficient of the squarefree product of all polygon variables in the product of those polynomials must be one. The side planarity test remains part of the construction.

## A lower bound with linear sheet cost

For the passing strip on three terminals \(y,x,z\) in the [seed construction](neutral-matching-batches-on-a-passing-strip-of-unbounded-genus.md), let \(\mathcal P_n\) be the named partial matchings satisfying the planar and unique-forest tests. The expanded terminal path is \(y,x,xp,x,z\). Its comparison graph has 15 edges, comprising one anchor edge, ten anchor-terminal edges and four terminal-terminal edges. With the identity fixed, relabellings preserving the full cycle \(t\) form a group of order \(n\); the expanded table reads \(p\) from its named positions. The [planar comparison transfer](the-k4-minor-threshold-for-pairwise-schreier-comparisons.md) therefore gives
\[
                  S_{120n}\ \ge\ \frac{|\mathcal P_n|}{2880\,n}.
\]
The seed has \(n=6g-2\) and \(g\) cycles of \(\delta\) for \(g\ge2\). The five local choices per block in the seed proof give \(|\mathcal P_n|\ge5^g\).

## The initial permutation and matching can be arbitrary

On any even \(n\ge2\), fix **any** permutation \(\delta\) and **any** fixed-point-free involution \(x\), with the sites named. Write \(M(\delta,x)\) for the number of partial matchings \(p\) that pass the specified-rotation planarity test on \(D\) and the unique-forest test. The lower-bound inequality is
\[
 \limsup_{N\to\infty}\frac{\log S_N}{N}
       \ \ge\  \frac{\log M(\delta,x)}{144n}.
\]
No restriction on the initial orbit structure, word lengths for reaching the state, or genus enters the right side.

Indeed the [one-face normalization](one-face-normalization-of-arbitrary-neutral-switch-wiring.md) retains every successful partial matching, by extending it as identity at the new sites. It gives a full cycle \(t'\) on \(n'\le3n\) sites and a matching \(x'\) at an [accessible terminal](neutral-strip-access-to-arbitrary-matching-states.md). Take any passing strip containing that terminal and write \(L\) for its number of terminal positions. Insert \(m\) independent excursions at this one occurrence. The \(m\)-tuple of partial matchings is recoverable from its positions up to at most \(n'\) simultaneous readings, by the centralizer of the named full cycle. The resulting comparison graph has \(e=3(L+2m)\) edges. All outputs have \(8en'\) tetrahedra and the forgetful multiplicity is at most \(192e\) more. Therefore
\[
 S_{24n'(L+2m)}
    \ \ge\ \frac{M(\delta,x)^m}{576n'(L+2m)}.
\]
First let \(m\to\infty\) for this fixed wiring. The full finite setup cost disappears and the rate is at least \(\log M(\delta,x)/(48n')\). Taking a supremum over \(n,\delta,x\) gives the assertion. A single sequence of permutation pairs with unbounded log count per site for this forest coefficient would prove the superexponential lower bound. The [direct check](verify_unique_schreier_switch_forest.py) compares the forest multiplicity with literal successive switches, including cases with zero, one and multiple qualifying forests.
