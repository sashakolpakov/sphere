# Registered triangular rows on a paired height rail

Let \(h=2k\), let \(D\) be an arbitrary perfect matching of \(h\) cyclically numbered stations, and introduce names \(E_i,O_i,S_i\). This gives a recoverable factorial family on a **connected plane cubic component** of the [native six-site face chart](suppressing-two-port-chains-in-the-sphere-face-chart-census.md). Its zero-shift group is exactly \(F_k\). Even allowing independent permutations of all six possible ways of gluing each pair of vertices, binary homology vanishes only if every station is matched to a cyclic neighbour, for \(h\ge4\). Consequently exactly this source of factorial growth is lost for successful tables.

### Construction and inverse

Let \(p=(E_0,O_0,S_0,E_1,O_1,S_1,\ldots)\), and let \(b\) interchange \(E_i,O_{Di}\) and fix \(S_i\). Set \(q=pb\), composing right to left. Place three darts, indexed by slots \(0,1,2\), at each of the positive and negative vertices associated to a letter. Start with the triangular cyclic rows
\[
                      x_t x_{pt}^{-1}x_{qt}.
\]
A positive letter departs from its positive vertex and arrives at its negative one, an inverse letter in the opposite direction. At each row corner the cubic edge involution \(s\) pairs the arrival dart to the next departure dart, at their respective occurrence slots. This uses every dart once. The gluing \(v\) pairs the positive darts of each letter to its negative darts by matching the slots. Each undirected alternating \((s,v)\) circuit is then precisely one displayed row, including its sign up to reversal. In a variation pair the three slots of each letter by any permutation.

The negative vertices form the cycle \(p\), and every negative vertex has one spoke to the positive side. In spoke coordinates on the negative cycle, the positive vertices form the cycles of \(T=q^2p^{-1}q^{-1}\): the spoke from positive \(j\) arrives at negative \(qj\), and the next positive vertex starting along its forward edge is \(qp^{-1}j\). Since \(p^{-1}Tp=(bp)b(bp)^{-1}\), the transported upper cycles are the digons joining \(O_i\) to \(E_{i+1}\), and loops at \(S_i\). Each digon can be placed in its own interval alongside the cycle, with the intervening \(S_i\) loop in a small disk. Thus this connected cubic graph is plane and its unglued abstract type is independent of \(D\). The uniform negative rotation of the slots and its opposite on the positive side give its baseline plane embedding. One may see this directly from the rotation along the consistently directed negative cycle and the parallel arms of the digons. The baseline gluing reverses these rotations. After marking the two vertex types, the slots, and a numerical origin, one recovers \(p\) along the negative cycle and \(q\) by travelling from a negative vertex to its positive gluing mate and taking that vertex's spoke. This also works after slot permutations if the original roles are marked. The material has \(18h\) darts. Removing the finite-palette roles and the root costs at most \(\exp(O(h))\).

The baseline rows reduce to
\[
 E_i O_i^{-1} S_{Di},\qquad O_i S_i^{-1} O_{Di},\qquad
 S_i E_{i+1}^{-1} E_{i+1}.
\]
First kill the \(S_i\), then eliminate \(E_i=O_i\). There is exactly one free generator for each \(D\)-pair. This construction accounts for \((h-1)!!\) named inputs at zero shift.

### Exposing a six-letter module

The following obstruction allows all \(S_3\) slot permutations, so it applies regardless of the plane embeddings used to realize them. Cut both cubic edges belonging to each numerical transition \(i\to i+1\). These two edges join the two signs of \(S_i\) to the negative vertex of \(E_{i+1}\), in slots 1 and 2 at that vertex. The third corner of the last displayed row, between the consecutive inverse and positive \(E_{i+1}\), is its positive-vertex loop and stays in place. What remains is a collection of identical two-station modules, one for each pair \(i,Di\). Each has six glued letters, some internal alternating circuits and four open alternating paths meeting the eight exposed ends. This applies also to neighbouring matched stations because all numerical transitions were cut, including those within a module.

For each module work in \(V=\mathbb F_2^6\). Read its letters on all \(v\) crossings. Let \(W\) be the span of its internal circuit rows. Its four open path rows have images in \(V/W\). A necessary condition for vanishing global binary homology is that they span \(V/W\), by projection of the full presentation onto the six module coordinates. The [finite verifier](verify_paired_triangular_height_rows.py) checks the following local classification directly from the displayed signed rows. It traverses four open paths first, then the remaining circuits, and uses elimination over two elements on their integer bitmasks. There are only \(6^6=46656\) cases, independent of \(h\).

| Internal rank | Nonzero open paths modulo internal rows | Number with full joint span |
|---|---|---:|
| 2 | 4 independent | 320 |
| 3 | 3 independent, one zero | 128 |

The numbers whose joint span has codimension \(1,2,3,4\) are respectively \(7392,23568,13392,1856\). To reproduce, run `python3 worklogs/verify_paired_triangular_height_rows.py`.

For a candidate with full binary rank, the nonzero open path vectors thus form a basis independently at every module and hence in their direct sum modulo all internal rows. Every external circuit reads the sum of the path vectors it visits, using each path exactly once across the collection of circuits. Two different nonzero paths occurring in the same circuit would have inseparable basis coordinates in the full row span. Each external circuit can therefore contain at most one nonzero path.

A numerical strand between two different modules must touch a zero path at one or both of its ends. Otherwise it joins two distinct nonzero paths into one circuit. Each module has at most one zero path with two ends, hence at most \(2k\) such strands can cross between modules. Let \(a\) count the matched station pairs which are cyclic neighbours. When \(h\ge4\), each contributes exactly one internal numerical transition. The number of strands between different modules is \(2(h-a)=4k-2a\). Consequently \(a\ge k\). All pairs are neighbours, leaving at most the two alternating adjacent matchings of the numerical cycle. The obstruction uses the exact registered circuit returns and applies before testing the full nonabelian group.
