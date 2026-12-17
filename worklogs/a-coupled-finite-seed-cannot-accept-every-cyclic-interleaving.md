# A coupled finite Schreier seed cannot accept every cyclic interleaving

Fix a seed with \(q\ge2\) marked ports, in one cyclic order. Take \(n\) identical copies. One permutation runs through all \(qn\) ports in one cyclic order whose restriction to each individual copy is the marked order. Call each step between consecutive ports a bank edge, directed from the copy of its starting port to the copy of its ending port. There are \(qn\) bank edges, with each copy having indegree and outdegree \(q\). Distinguish parallel edges in this graph.

Suppose the construction satisfies the following bounded-word hypotheses.

* Every edge of the actual Schreier skeleton projects to a walk of length at most \(b\) in the bank graph, with the correct endpoints. The number of sites is at most \(a n\). The list of mother words to be filled is fixed, with sum of lengths \(s\).
* Any pair of ports in the same copy can be joined in the actual skeleton by a path with a projected walk of length at most \(b'\). For every bank edge, there is an actual path between its specified ports whose projected walk has length at most \(b'\).

For example, the second condition holds when cutting the bank leaves a connected finite seed and the bank permutation and the retained motions are bounded words in the original generators, with the first condition giving their projections. It is important to have the two directions of realization. An auxiliary permutation used only to name a construction need not have either property.

**For some legal interleavings the native first homology has positive rank.** Indeed one can attain a lower bound \((q-1)n+1-asbn/L\) for every fixed \(L>b'+1\), on a sequence of numbers of copies.

Construct a finite group quotient of the free group of rank \(q\) in which no nonempty reduced word of length at most \(L\) vanishes. One elementary construction for a single word restricts the labelled regular action to the finite set of vertices along its path and extends each partial generator injection to a permutation of this set. Its initial and terminal vertices stay distinct. Taking the product over the finite word list gives the quotient. Quotients of unbounded size with the same short-word property are obtained by also using arbitrary large cyclic quotients.

Form its directed Cayley graph on \(n\) vertices with the \(q\) positive generator arrows. Its undirected multigraph has girth greater than \(L\). It is connected and balanced at every vertex, hence admits a directed Euler tour. On each visit to a vertex assign the next port of its copy in the given cyclic order. The Euler tour thereby gives one of the stipulated interleavings, with exactly this Cayley graph as its bank graph.

A projected within-copy path as in the hypothesis is a closed walk of length at most \(b'\), so it freely contracts. A projected realization of a bank edge agrees with that edge up to homotopy, since following it by the reversed edge makes a closed walk of length at most \(b'+1\). Realize the edges of any closed bank walk in turn and use the within-copy paths to join their actual endpoints. This proves surjectivity of the skeleton onto the bank graph in first homology. The latter has rank \(qn-n+1\).

A mother word of length \(u\) gives total boundary length \(u\) times the number of sites when summed over all its first-return disks. The sum over all words projects to total walk length at most \(asbn\). Every boundary with a nonzero homology image must have projected length greater than \(L\). At most \(asbn/L\) such images occur. Quotienting by all of them proves the bound. Taking \(L>asb/(q-1)\) gives positive rank, independent of any presentation simplification.

For a raw movable edge-voltage in the [regular quaternion construction](two-clock-comparisons-in-the-regular-quaternion-parent.md), keep all uncut transitions private to each copy. Every skeleton edge then projects to a bank step or to a constant. When the retained subcomplex joins its ports, the theorem applies directly. For a single port per retained seed, a cyclic interleaving of copies of that one seed has only one unmarked cyclic order. A selected proper subfamily of interleavings, or a seed whose size grows with the number of copies, requires a separate argument.
