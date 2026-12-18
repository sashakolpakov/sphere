# Cyclic power controls with two independent permutation registers

Let \(T,P\) be permutations on \(d\) indices, with \(T\) a full cycle. Use letters \(a_i,b_i,c_i\) and positive cyclic words
\[
 R_i=a_i b_i c_i^{e_i},\qquad
 S_i=a_i b_i c_{Pi}^{h_i},\qquad Z_i=b_i a_{Ti}.
\]
At one index replace \(Z_i\) by \(a_{Ti}\). There are two ways to choose the positive exponents giving the trivial nonabelian group for **every** \(P,T\).

* Put all exponents equal to one except for a single \(e_i=2\) in each \(P\)-cycle.
* In each \(P\)-cycle put \(e_i=2\) in one position and \(h_j=3\) in any position, with all other exponents one. The two distinguished positions may coincide.

Indeed, the first two rows give \(c_i^{e_i}=c_{Pi}^{h_i}\) exactly by cancellation of their common prefix. In the first scheme all \(c\)'s on a packet become one element satisfying \(u^2=u\). In the second scheme the two residual equations read \(v=u^2\) and \(v=u^3\) when the marked positions differ, or just \(u^2=u^3\) when they coincide. Thus every packet control vanishes. Now \(a_i b_i=1\); the remaining \(Z\) equations identify consecutive \(a\)'s on the opened \(T\)-cycle, whose initial value is one. All the letters die. This argument uses feedback around every packet. In particular the second scheme has a cyclic unimodular power comparison, with no singleton occurrence of the packet control.

The old cyclic words retain both registers. A bounded set of role flags distinguishes the three row types and their natural first positions. The pair \(a_i,b_i\) in each \(R_i\) marks the index. Its appearance in \(S_i\) identifies the image \(Pi\) by comparison to the \(c\) at each \(R\)-row. The \(Z\)-rows give \(T\); the one missing arrow is filled uniquely since \(T\) is a permutation. At fixed full \(T\), even the choices of \(P\) restricted to perfect matchings give at least \((d-1)!!/d\) flagged inputs up to renaming. All words have bounded length, so forgetting the flags costs at most \(C^d\). This proves superexponential size for the **group test** of the [positive-returns model](an-exact-commutator-test-for-positive-returns-in-the-nielsen-mother.md). Its commutator condition is essential.

## What the return count records for a uniform choice of rotations

For the first scheme one uniform choice of cyclic orders on all occurrences leads to a precise obstruction. Temporarily use the unshortened \(Z\)-rows. On a block of eight sites give the undoubled rows the roles \((0_i,1_i,2_i),(3_i,4_i,5_i),(6_i,7_i)\). The row permutation \(t\) rotates each of these lists. Take the letter permutation \(v\) to have cycles
\[
   (0_i,3_i,7_{T^{-1}i}),\qquad
   (1_i,6_i,4_i),\qquad (2_i,5_{P^{-1}i}).
\]
Let \(X\) contain one marked position from each \(P\)-cycle, with \(k=|X|=c(P)\). For \(i\in X\) insert the extra occurrence of \(c_i\) directly after \(2_i\) in **both** lists. No choice of numerical names for the sites is assumed.

For the resulting commutator one has the exact formula
\[
            c(t^{-1}v t v^{-1})=d+2k+c(\alpha\eta).
\]
Here \(\alpha\) is the involution pairing \(F_i\) with \(B_{T^{-1}i}\) on \(2d\) labels. On both labels above \(i\), \(\eta\) takes the subscript to \(P^{-1}i\); it interchanges \(F,B\) exactly when \(i\in X\).

For verification, initially the commutator on roles \(0,3,7\) gives \(d\) three-cycles, and its restrictions to roles \(1,5\) each give \(P\) or \(P^{-1}\). On the remaining roles, take first return on \(F_i=4_{T^{-1}i}\), \(B_i=6_i\), suppressing role 2. The return sends
\[
    F_i\longmapsto B_{T^{-1}P^{-1}i},\qquad
    B_i\longmapsto F_{TP^{-1}i}.
\]
When the extra site \(s\) is inserted after \(2_i\) in both rotations, the new commutator is the old one times
\((s,C^{-1}2_i)(s,vt^{-1}2_i)\), where \(C\) is the old commutator extended by fixing \(s\). The two old ends are \(4_{T^{-1}i}\) and \(6_i\). Thus suppressing \(s\) interchanges the departures at \(F_i,B_i\). All such endpoint pairs are disjoint. This proves the formula.

The permutation \(\eta\) has one \(2\ell\)-cycle per \(\ell\)-cycle of \(P\), because there is one switch in that packet. Its \(\ell\)-th power identifies \(F_i,B_i\) as opposite positions. The cyclic orders \(\eta\) and edge pairs \(\alpha\) give a connected orientable map with \(k\) vertices, \(d\) edges and \(c(\alpha\eta)\) faces. Connectedness follows by continuing through opposite positions, which follows the full circuit \(T\). Its genus \(g\) therefore gives
\[
          c(t^{-1}v t v^{-1})=2d+2+k-2g.
\]
The same opposite-position rule recovers the original Euler circuit \(T\) up to reversal. The vertex rotation on its visits recovers \(P^{-1}\); choosing which visit was doubled costs at most \(2^d\).

Shortening one \(Z\)-row removes one site in both permutations. This changes the commutator cycle count by at most three: adding the site back extends the old commutator by one fixed point and then applies four transpositions incident to that point, by expanding the two gap insertions; the first such transposition merges a cycle. The shortened sphere test requires \(2d+1+k\) cycles. Hence any passing uniform input has \(g\le2\). The number of rooted maps with \(d\) edges and this bounded genus is exponential. For instance, encode a spanning tree and a dual spanning tree by their plane-tree traversals, leaving at most four edges to specify by their two ends in the traversal. The full circuit and the packet order are recovered with exponential inventory as above. Thus the uniform rotations cannot realize the factorial register. Other cyclic orders of the repeated \(c\)-occurrences and the mixed powers \(2,3\) have distinct commutator tests; the normal-generation proof applies unchanged.
