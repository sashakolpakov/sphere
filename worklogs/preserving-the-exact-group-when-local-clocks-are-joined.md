# Joining partial clocks preserves their exact filled group

Use the [physical nine-comparison mother](nine-permutation-comparisons-in-the-quaternion-mother.md). Fix three permutations \(p,u,v\) on the sites. Choose a fourth permutation \(r\) and call its cycles packets. Assume that \(u,v\) act within each packet as noncrossing permutations in the cyclic order of \(r^{-1}\). A packet may contain several distinct joint orbits of \(u,v\).

Form a groupoid on the packets, with an arrow \(A_i:[i]\to[p i]\) for each site. Impose the positive cycle words in these arrows for the four permutations
\[
                    p,\qquad u^{-1}p,\qquad v^{-1}p,\qquad rp.
\]
A step starting at \(i\) reads \(A_i\) in every family. The next site is in the target packet, so each word is a loop in the indicated groupoid. Assume its underlying undirected graph is connected. There exists a full cycle \(s\) preserving the two noncrossing-prefix conditions for which the nine-comparison filled stabilizer is **isomorphic** to the vertex group of this packet groupoid.

Choose two sites \(x,y\) in different packets on a single \(rp\)-cycle. Such a pair exists whenever more than one packet remains: connectivity gives an arrow \(A_i\) with different end packets, and the step from \(i\) to \(rp i\) crosses between those same packets. Set \(r'=(x\ y)r\). This concatenates the two packet orders. Each preserves its earlier order as a cyclic interval, so the two noncrossing conditions persist. The shared \(rp\)-cycle splits into two cycles of \(r'p\).

Write its old word, starting at \(x\), as \(PQ\), where \(P\) is the segment ending at \(y\) (the last arrow starts immediately before arrival at \(y\)). The new rows are \(P\) and \(Q\), now loops at the identified packet vertex. Replacing \(PQ\) by \(P,Q\) therefore adds just the relation \(P=1\) after the two packet vertices are identified. Equivalently adjoin a fresh arrow \(t:x_*\to y_*\) between the two old packet objects and impose \(t=P\). This is a generator with a defining relation. Contracting the edge \(t\) identifies the objects and gives exactly the new presentation. Contraction is a spanning-tree change of base for the connected groupoid. The vertex group is preserved throughout. After finitely many steps there is a single packet; the [full-clock reduction](two-geodesic-prefixes-in-the-nine-comparison-mother.md#consequences-for-full-base-clocks) identifies its four families with the physical filled stabilizer. This proves the claim.

The new row can consequently kill generators of the original four-row action *before* the full clock is assembled. The argument neither requires the original group trivial nor incurs a new sheet per merger. Forgetting the clock recovers the original three permutations up to simultaneous conjugation.

## Killing unbounded old free rank at linear degree

For every \(m\ge1\) there is a connected example on \(5m\) sheets whose original four-row group is free of rank \(m\), and whose added clock kills the whole group. Index the five sites of a packet by \(0_i,\ldots,4_i\), for \(1\le i\le m\). In each packet let \(u\) have transpositions \((0_i,1_i),(2_i,3_i)\), and let \(v\) have \((1_i,2_i),(3_i,4_i)\). Let \(p\) have the transposition \((0_i,2_i)\) in each packet. Between successive packets put \((4_i,3_{i+1})\) in \(p\) for \(i<m\). Unspecified sites of each permutation are fixed.

In the original table the three-row chart on \(1,u,v\) is simply connected on each packet. Its two matchings together form a path on five vertices. Equivalently the chart has Euler characteristic \(3+3+1-5=2\). After this chart is collapsed, the \(p\)-returns kill each fixed loop and make the two directions of each transposition inverse. The remaining comparisons with \(u,v\) impose trivial words. Indeed the simple graph of the transpositions of \(p\) together with either one of \(u,v\) is a forest: each interpacket edge is a bridge, and the edges within a packet form paths. A closed alternating comparison walk therefore freely cancels after the fixed steps and the previously collapsed anchor edges are suppressed. The groupoid left is the graph of the \(m\) packet vertices, joined in a path by the interpacket edges, with one independent \(p\)-loop at each vertex. Its vertex group is \(F_m\).

Choose on each packet the preliminary clock
\[
                    r_i=(0_i\ 1_i\ 3_i\ 4_i\ 2_i).
\]
Both matchings are noncrossing in this order and its reverse. The raw \(rp\)-return at \(0_i\) is a singleton because \(p(0_i)=2_i\) and \(r(2_i)=0_i\). Its one arrow is precisely the independent loop at packet \(i\). Thus the local-clock word system kills all \(m\) old generators independently. The remaining interpacket graph is a tree. The exact merger theorem now supplies a full clock producing a trivial filled stabilizer. The native inverse and its constant degree multiplier are those of the nine-comparison transfer.

This provides a linear-cost normal-generation mechanism. The explicit path of packets has no superexponential input parameter. To use this mechanism for the lower bound, a family of packet groupoids with the same triviality property must retain superexponentially many distinct triples \((p,u,v)\), or superexponentially many inequivalent full-clock completions.
