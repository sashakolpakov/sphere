# Normal generation on the other bank of the factorial family

The [simultaneous-substitution family](two-simultaneous-return-substitutions-and-their-relations.md#a-factorial-family-with-an-exactly-prescribed-remaining-free-rank) has \(5b\) sheets after its first substitution. Take \(b=2j\) and let \(f\) be any perfect matching of the \(b\) column indices. Its quotient at this stage is \(F_j\). The following second substitution works on some crossing matchings, gives an exact group test for each candidate, and yields a finite census of which named inputs it finishes.

## The second substitution

Use the negative bank \(E_{a_i},E_{b_i}\) in the order \(a_0,b_0,a_1,b_1,\ldots\), and now subdivide the \(x\)-arrows. The first substitution affected the outgoing \(y\)-arrows on the positive bank and left the outgoing \(x\)-arrows on the negative bank intact. On the negative bank \(xy^{-1}\) advances in the displayed order \(\pi\). The \(xz^{-1}\) return acts as \(\tau^{-1}\pi\), exchanging \(a_i,a_{f(i)}\) and \(b_i,b_{f(i)}\).

On the fresh sites put \(z^{-1}=Q\), where \(Q\) performs these two exchanges for every pair of \(f\). On each pair of columns select one or both of its exchanges. Set \(y^{-1}=P\) to any noncrossing perfect matching on the selected endpoints in their induced \(\pi\)-order, fixing the unselected sites. The two single-family cycle conditions hold, and the two fresh involutions have trivial local vertex groups. This second step uses at most \(2b\) fresh sheets; using all the negative sites as written gives exactly \(7b\) sheets overall.

On the selected sites let \(\mathcal L\) be the alternating circuits of \(P,Q\), counting a doubled edge as one circuit. Form a graph with one vertex for each circuit and one extra vertex \(\ast\). For each \(f\)-pair put in a single edge. One end of this edge goes to the vertex containing its \(a\)-exchange and the other goes to the vertex containing its \(b\)-exchange. An omitted exchange gives an endpoint at \(\ast\).

**The final six-word quotient is trivial exactly when this graph is a forest, with loops and parallel edges counted in the cycle test.**

To prove this, use the groupoid at the end of the first substitution. Its vertices are the pairs \([i]=\{i,f(i)\}\), with an edge \(d_{a_i}:[i-1]\to[i]\). The remaining full relation is the word around this cyclic walk. Define \(H_i\) to be the path from the base of the walk through \(d_{a_i}\), taking \(H_{b-1}=1\). Equivalently present the groupoid by \(H_i\) with \(d_{a_i}=H_{i-1}^{-1}H_i\). Normalizing one \(H_i\) per pair, including the specified base, shows that the differences \(H_iH_{f(i)}^{-1}\), one orientation per pair, freely generate \(F_j\).

The \(\pi\)-prefix at both \(a_i,b_i\) on the negative bank is \(H_i\). Indeed a step to \(k\) reads \(d_k\), and the \(d_{b_i}\) were contracted in the first substitution. All the other return paths run through old \(x,z\) arrows and have identity transport. Thus after multiplying each spoke by its \(H_i\), a \(P\)-edge identifies its two spoke values and a \(Q\)-edge compares its values by the corresponding free generator, with sign determined by direction. Spanning-tree elimination on these fresh paths and circuits gives one word per selected circuit. That word reads its \(Q\)-edges in order, with the signs just described. Unselected paths give no relation. Each free generator has two possible occurrences, one for each of its two exchanges.

Over \(\mathbb F_2\) the relator matrix is exactly the incidence matrix of the graph above with the \(\ast\) row omitted. Its nullity on the columns is the cycle rank, including for disconnected graphs, since in each component the sum of its rows vanishes. A graph with a cycle leaves positive mod-two homology. In a tree component root at \(\ast\) if present, or anywhere otherwise. The relator at each nonroot leaf has just one remaining generator occurrence with exponent \(1\) or \(-1\). Successive elimination kills every generator. This proves the nonabelian sufficiency.

## Exact census of the specified substitutions

| Columns \(b\) | Named input matchings | Inputs with a forest witness |
|---:|---:|---:|
| 2 | 1 | 1 |
| 4 | 3 | 3 |
| 6 | 15 | 15 |
| 8 | 105 | 95 |
| 10 | 945 | 673 |

These are counts of input permutations admitting this repair. At \(b=2\) the group calculation still applies; the long-cycle decoder of the first substitution was stated for \(b\ge3\). For instance all three mutually crossing chords on six columns admit a witness. The census enumerates the three choices of retained exchanges per column pair and all noncrossing matchings on their selected sites. It stops at the first witness for each input. [Census code](verify_alternate_bank_forest.cpp)

## How much of the original matching a certificate records

For this particular operation one can encode every successful \(f\) at exponential cost in \(b\), even though arbitrary \(f\) have factorial count. Specify \(P\) on the doubled numerical order, including its fixed sites. There are at most \(3^{2b}\) choices, by writing the opening, closing or unused symbol at each site. Root each forest component as in the elimination proof. For each column pair, its edge has a child vertex which is an actual circuit. Mark the site at one end of that edge's \(Q\)-occurrence in the child circuit. Store the number of \(Q\)-exchanges around that circuit. The marked sites are distinct and the lengths sum to at most \(b\) because the child circuits are distinct.

These data reconstruct \(f\). From a marked site walk the circuit in the direction beginning with \(P\), reserving its unknown closing \(Q\)-exchange for last. If all earlier \(Q\)-steps in the prescribed length can be followed from already reconstructed column pairs, the final required step determines a new pair and both its exchanges. Whenever unfinished pairs remain, a leaf of the remaining forest supplies such a walk. Every completed walk follows the true prescribed circuit, so the order of successful reconstructions is immaterial. The subset of marked sites and their lengths in numerical order each take \(\exp(O(b))\) possibilities. This inverse accounts for why substantial finite success in the table gives only an exponential family under this test. Permutations \(P\) with longer cycles give different relators and are outside this inverse.
