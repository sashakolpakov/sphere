# Exponential bound for all involutive registrations with variable three-cycle phases

In the [degree-\(41k\) packet table](variable-phases-on-paired-three-cycles-of-the-nonlinear-clock.md), take a full numerical packet clock \(T\) and an arbitrary involution \(P\). Allow arbitrary phases on the packets, including distinct phases on the two ends of a transposition. There are \(\exp(O(k))\) choices of \(P\) and all phases giving a trivial filled stabilizer.

Let \(Y=TP\). Let \(I\) retain the transpositions of \(P\) on which the phases agree at 0 or at 1, and let \(J\) retain the remaining transpositions. Set
\[
                 D=YI=TJ,\qquad F=T^{-2}J.
\]
For a successful registration the bipartite incidence graph of the cycles of \(D^{-2}\) and \(J\), with the cyclic orders of those permutations, is componentwise planar. Each even cycle of \(D\) splits into two cycles of \(D^{-2}\). Joining the corresponding components, one edge per split, yields a tree. Both conclusions use only a necessary binary rank condition on the mother action.

## The surviving weights

Use the [square-root flow quotient](the-flow-quotient-of-permutation-square-root-registrations.md) over \(\mathbf F_2\). Give the two packets of a transposition of \(P\) the same weight and give every fixed packet weight zero. Require the sum of the weights on each cycle of \(Y\) to vanish. This kills every moving \(A\)-return regardless of the phase sum. On the \(B\)-shore every excursion through an \(I\)-pair reads both of its equal weights and gives zero. For a \(J\)-pair with equal phases 2, its two remote returns have zero weight and a slot-2 excursion reads the weight once. For unequal phases, the six-cycle of the local reflection alternates between its packets. Its two slot-2 visits are in opposite packets, so each of the two excursions has odd length and again reads the same weight modulo 2. All contributions at fixed packets vanish. Consequently the remaining tests are the sums around the cycles of \(F\), with one weight \(x_i\) at each packet \(i\) on a \(J\)-pair, and zero elsewhere.

As [proved for the actual returns](variable-phases-on-paired-three-cycles-of-the-nonlinear-clock.md), the \(I\)-edges form a forest on the \(Y\)-cycle vertices. A nonzero circulation in that graph would pass both shores. Each component of this forest corresponds to one \(D=YI\) cycle: adjoining each forest transposition joins two cycles. Solve the \(Y\)-sum equations for the \(I\)-weights from the leaves inwards. The solution is unique and exists exactly when the \(J\)-weights sum to zero on each \(D\)-cycle.

On the \(D\)-cycles the variables on \(J\)-pairs have the usual incidence matrix of a graph. This graph is connected because \(DJ=T\) is full. Writing \(|J|\) for the number of transpositions of \(J\), the space of remaining weight assignments thus has dimension
\[
                       r=|J|-c(D)+1.
\]
Each nonzero assignment annihilated by the \(F\)-rows would be a nonzero character of the filled stabilizer. This uses that the source \(b\) is full, so a charged \(r\)-step can be closed with neutral \(b\)-steps at any sheet.

## The component dependencies over the binary field

Put \(G=D^{-2}J\). Since \(T=DJ\), conjugation by \(JD\) takes \(G\) to \(F\). The \(F\)-rows in the new coordinates sum \(x_{JD i}=x_{D i}\) over the cycles of \(G\). Let \(O\) be any orbit of \(\langle D^{-2},J\rangle\). On an odd cycle of \(D\), the set \(O\) contains the entire cycle or misses it. On an even cycle it may contain just one parity class. In that case the two parity classes have the same weight sum over \(\mathbf F_2\), because the sum on the whole \(D\)-cycle is zero. Thus
\[
                     \sum_{i\in O}x_{D i}=\sum_{i\in O}x_i=0.
\]
The second equality holds since each \(J\)-pair in \(O\) contributes twice and every other site has zero weight. There is one independent dependency among the tests per orbit, since different orbits contain disjoint sets of \(G\)-cycles. If \(h\) is the number of orbits, success therefore implies \(c(G)-h\ge r\).

Let \(e\) be the number of even \(D\)-cycles, so \(c(D^{-2})=c(D)+e\). The permutation Euler formula on all \(h\) components gives the sum \(g\) of their genera as
\[
 2g=|J|-c(D)-e-c(G)+2h\le h-1-e .
\]
The graph with one edge for each split \(D\)-cycle on the \(h\) components is connected: rejoining the split cycles recovers the transitive pair \((D,J)\). Hence \(e\ge h-1\). All inequalities are equalities. This proves both planarity and the tree assertion.

## Counting and recovering the packet table

A connected planar permutation map on \(v\) darts has at most \(C^v\) possibilities up to rooted isomorphism, uniformly over its vertex degrees. Here an elementary code is obtained by taking a rooted spanning tree of the bipartite incidence graph, recording its ordered tree shape and marking the positions of all remaining edge ends on the boundary walk. The remaining ends are paired noncrossingly in that order. The bipartite vertex colours and a root corner cost at most exponentially many choices. This applies to multiple edges and to degree-one vertices.

Record the planar components as a rooted ordered tree, marking in each map the \(D^{-2}\)-cycles used to join its parent and its children. These marks are distinct. After rooting each component, order the child joins by the first occurrence of the marked cycles in its map code. There are exponentially many choices for the tree, its component sizes, the rooted component maps, the marked subsets, and the parent marks in total, since the sum of the component sizes is \(k\). Unjoined cycles have odd length and admit a unique restriction of \(D\), since squaring a full cycle of odd length is invertible on its cyclic group. Across a join, two cycles of the same length \(l\) must be interleaved. Choose the partner of one designated dart; the rest of the interleaving is forced by \(D^{-2}\). The product of the \(l\) choices over all joins is at most \(2^k\). This reconstructs \(D,J\) and the full cycle \(T=DJ\) up to simultaneous relabelling. A choice of numerical origin costs at most \(k\).

Finally \(D=TJ\) is now known, and \(Y=DI\). Success requires \(c(Y)=c(D)+|I|\). Thus the \(I\)-pairs split cycles at every insertion and give a noncrossing partial matching within each cycle of \(D\). There are at most \(3^k\) choices, by recording unmatched, left, or right at each site in its cycle. The phases contribute at most another \(3^k\). This proves the bound for the whole involutive packet family.
