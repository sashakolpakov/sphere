# One factorial for the active hexagons of the quartic mother

In the [fixed dihedral normalization of the \(C_4*S_3\) coset test](one-quartic-permutation-on-a-fixed-dihedral-schreier-cycle.md), let \(U_{k,t}\) count the successful named permutations with \(k\) quartic cycles and \(t\) hexagonal orbits of \(\langle B,C\rangle\). For an absolute constant \(L\) and \(t>0\),
\[
                       U_{k,t}\le L^k (t-1)!.
\]
A direct choice of unordered triples of edges of one planar marginal costs two factorials at leading order. The one-factorial bound uses both planar marginals and the rank of the group remaining after their identical moves are identified.

## Matching connected pieces

Take the two oriented permutation maps with vertex rotation \(A\) and dart matchings \(B\) and \(C\). Each has planar components in a success, by the native group criterion. Mark in both maps every edge on which \(B=C\). The common subgraph contains all vertices with their full cyclic orders of four dart positions, all marked edges, and all unpaired dart positions. Its connected pieces include single vertices. Write \(s\) for their number and \(u,v\) for the numbers of components of the two maps. Form the bipartite graph \(J\) with one vertex per map component and one edge per common piece, joining its two occurrences. Transitivity implies connectedness. Its cycle rank is \(r=s-u-v+1\).

The inventory up to simultaneous renaming for specified \(r\) is at most \(e^{O(k)} r!\). A rooted connected oriented planar map with marked edges has exponential inventory in its size, by the rooted plane spanning-tree encoding and noncrossing pairing of its remaining edge ends. For a rooted map component fix the order on its common pieces by first dart in a rooted traversal. Choose a spanning tree of \(J\) with a rooted component. Describe the pieces of each visited map as parent, child or surplus. Starting at the root, visit children in first-dart order. For a newly reached map, record its planar description at this visit and mark its parent piece. This determines all identifications along tree edges at the level of pieces. On the two shores exactly \(r\) surplus pieces remain; their arbitrary bijection costs at most \(r!\). Giving the list of sizes as a composition and marking roles costs only exponentially many choices in total.

On each registered connected piece one dart image determines the whole identification. The propagation steps are the cyclic order at a vertex and crossing an identical marked edge. If a piece has \(d\) dart positions, at most \(d\) choices occur. Their product is at most exponential since the sizes on one shore sum to \(4k\). All dart and edge identifications between the two charts have thereby been recovered. The alternating numerical cycle has at most \(4k\) choices of starting sheet, absorbed by the exponential factor.

## The actual group and the dependence among its short rows

The six-return presentation before imposing the \(B,C\) comparisons is the union of the two planar marginal complexes. Each component of each complex is simply connected. Their intersection initially consists of disks of individual \(A\)-returns. Individual \(B,C\) returns allow each transposition to be read as a single unoriented edge. At an identical pair the mixed digon identifies the two copies of that edge relative to their ends. After these digons have been filled, the old complexes consequently meet in components indexed by the connected common pieces above. Their internal cycles have trivial image on both sides since the marginal components are simply connected. Van Kampen gives the free group of the incidence graph \(J\); one can equally keep separate vertex spaces and attach cylinders for the intersection components. [Marginal group calculation](two-planar-permutation-maps-and-the-remaining-sphere-relators.md)

Each remaining hexagon supplies one relation. The two cycles of \(BC\) on its six sheets traverse its alternating edges in opposite directions after the involution returns have been imposed. In \(J\) the relation traverses the six common pieces at its six successive sheet positions, with alternating directions: a \(B\)-edge lies on its own marginal, and the next \(C\)-edge lies on the opposite one. This also gives an explicit presentation for every pair of planar marginals admitting the required hexagons.

Over the binary field the sum of the \(t\) rows is zero, already in the full edge space of \(J\). Indeed each active dart occurs once across all hexagons. A common piece comprising \(m\) quartic vertices and \(l\) identical edges has \(4m-2l\) active darts. Thus its coefficient in the sum is even, including when the piece has no active darts. Triviality forces \(r\le t-1\). Substitution in the inventory bound and absorption of the at most \(2k+1\) possible ranks proves the inequality. More precisely, if the filled quotient has binary first Betti number \(b\), the same calculation gives \(r\le t-1+b\) for planar marginals.

[Independent native-rank and parity checks](verify_quartic_hexagon_registration.py)

## Recovering some of the remaining registrations from the hexagons

For each fixed \(\varepsilon>0\) the successful count satisfies the stronger bound, for \(t>0\),
\[
 U_{k,t}\le L_\varepsilon^k
     \left\lfloor(5/6+\varepsilon)(t-1)\right\rfloor! .
\]
Choose a spanning tree of \(J\) as above. A binary cycle is determined by its values on the \(r\) cotree pieces. Its hexagon matrix on these columns has rank \(r\). Choose \(r\) rows giving a nonsingular minor, and use a nonzero determinant term to assign the rows distinct pivot columns: the row assigned to a piece \(e\) traverses that piece oddly many times. Point a directed arrow from \(e\) to every other pivot traversed in its assigned hexagon, counting even multiplicities as well. Outdegree is at most five.

Assign every pivot an independent uniform level in \(\{1,\ldots,M\}\). Keep each that has strictly smaller level than all its out-neighbours. A pivot with outdegree \(d\) is kept with probability \(M^{-1}\sum_{i=0}^{M-1}(i/M)^d\), which is at least \(1/(d+1)-1/M\), by comparing rectangles with the integral. Thus some choice keeps at least \((1/6-1/M)r\) pivots. Record which pieces are kept on each shore, their levels on both shores, and all other registrations. Choosing \(M\ge 1/\varepsilon\) costs \(O_\varepsilon(k)\) bits besides the residual factorial.

Decode the kept levels in decreasing order. The assigned hexagon of a current pivot \(e\) traverses no other still unknown registration. Cut its cyclic path at every crossing of \(e\). There are an odd number of cut ends on each shore, so one remaining segment connects opposite shores. Every crossing inside that segment already has its registration. Record its endpoint dart in the first marginal using one global bitmap, and if needed its traversal direction. The other end is found without the hidden partner: follow the appropriate matched edge on the current shore, cross at the next common piece whenever already registered, and stop at the first missing crossing. The segment so traced ends at the partner of \(e\) in the opposite marginal. The component isomorphism still costs at most one dart image, as before. Distinct current pivots have their endpoints on distinct pieces. All starts and directions together cost \(O(k)\) bits, and no ordering within a level is required. The unpaired lists used by the initial code therefore had at most \(\lfloor(5/6+\varepsilon)r\rfloor\) explicitly registered surplus members. Since \(r\le t-1\), the bound follows.
