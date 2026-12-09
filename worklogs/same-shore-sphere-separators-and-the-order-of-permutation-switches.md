# Reducing sphere growth to pieces without same-shore vertex separators

For a bipartite, properly four-coloured sphere graph on \(2n\) chambers, call a piece primitive here if it has no two-edge cut and no separating pair of vertices on either one shore. Use rooted, colour-named tables. Let \(P_n\) count these pieces and \(s_n\) count all native spheres. Then \(s_n\) is exponentially bounded if and only if \(P_n\) is exponentially bounded. The reduction charges the sum of the original primitive sizes exactly. It allows overlapping separator pairs and nonunique decompositions.

## Existence of a decomposition at additive size

First cut the sphere on two-edge separators into sphere atoms, using the [two-triangle sphere seam](four-colour-sphere-atom-series-and-the-radius-gap.md). Each join restoring these graphs exchanges one colour between the black endpoints of two edges in distinct inputs. A connected graph with no two-edge cut is four-edge-connected here, by parity.

Inside an atom, delete a separating pair of vertices on a common shore. The [tetrahedral cap lemma](two-face-splicing-inside-four-edge-connected-spheres.md) gives exactly two components. Each exposes four triangles, one of each facet colour, forming an embedded tetrahedral boundary sphere. Cap each side by one chamber of the deleted shore. Both new tables are four-edge-connected spheres and their sizes sum to the original size. The original is recovered by exchanging a pair of colours at the two cap chambers. The colour-balance and link proof is invariant on exchanging black and white. At each step both resulting sizes are positive and smaller; continuing on either shore terminates in the stated primitive stock.

## One encoding for all orders of the joins

Fix any binary reconstruction obtained by this procedure. Initially name the chambers inside disjoint copies of its primitive blocks. A join only changes face targets. Its two same-shore endpoints retain their names. Represent the colour-\(c\) matching by a bijection from all named black chambers to all named white ones. A join at two black chambers composes the selected matchings on the right by their transposition. A join at two white chambers composes on the left. Other matchings stay fixed. This remains true even when previous joins have altered every face of a selected chamber.

Connect the two original blocks owning the chosen endpoints by a tree edge labelled by the shore and selected colour set. Each join connects two previously disjoint aggregates. Induction therefore makes these edges a spanning tree on the initial blocks. At each named chamber, record the chronological order of just its incident joins. Every join appears once at each of its two endpoints. The resulting order constraints are acyclic because an actual history realizes them. Any two linear extensions differ by swaps of adjacent incomparable events. Two such events on the same shore have disjoint transpositions, and therefore commute on each matching. Opposite-shore events commute even when they modify the same colour, by associativity of left and right composition. Thus any linear extension reconstructs exactly the same complete face table. Every edge order of a tree still joins distinct current components when that edge is used. This describes a surjection from valid codes to all sphere outputs.

## Counting the descriptions

Root the tree at the original owner of the output's black root. Root that seed at the requested chamber. In every other seed choose a black root to canonically address its \(2n_i\) chambers, for example its parent contact chamber if black or its parent contact's seed colour-zero neighbour if white. A black-rooted colour-named graph has no nonidentity rooted automorphism. Order the children of each seed by the addresses of their local attachment sites, then by the recorded chronology at each site. The resulting plane tree with \(k\) vertices costs at most \(4^k\) choices. The \(k\)-term composition \((n_i)\) of \(n\) costs at most \(2^n\), and \(k\le n\).

At a seed with \(d_i\) children, a weak composition over its \(2n_i\) chamber sites describes all child attachments in that order. This costs at most \(2^{d_i+2n_i}\) choices. The incident parent edge at a nonroot seed is placed at one of its \(2n_i\) sites and among the corresponding child joins; at most \(2n_i(d_i+1)\) choices suffice. Their product over the tree is exponential in \(n\), using \(\sum_i n_i=n,\ \sum_i d_i=k-1\). The shore and colour-set labels have constant alphabet. The two endpoint lists now give exactly the order constraints described above. Decoding may reject inconsistent data. Thus, for an absolute \(C\),
\[
 s_n\ \le\ C^n\,\max_{\substack{n_1+\cdots+n_k=n\\n_i\ge1}}\ \prod_{i=1}^k P_{n_i}.
\]
The opposite bound \(P_n\le s_n\) follows by inclusion. The [barycentric transfer](../positive-dipole-descendants.md) gives the same exponential-versus-superexponential equivalence for uncoloured generalized triangulations.

The rooted descriptions keep the full generators as edge colours. They count the resulting Schreier graphs once or more as required for the inequality. Discarding generator names in the native tables costs only the usual polynomial factor. Any superexponential supply must already persist among pieces without two-edge cuts and without separating pairs of either single shore.
