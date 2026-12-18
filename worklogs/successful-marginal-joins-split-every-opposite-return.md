# When successive marginal joins preserve the filled stabilizer

Fix regular six-sheet \(S_3=\langle B,C\rangle\) blocks and write \(P=A^{-1}C,\ K=CB\), so \(A^{-1}B=PK\). Start from a connected coset action with the \((P,C)\)-marginal planar on each component. Change \(P\) by successive right transpositions, choosing sites \(x,y\) in **different current \(\langle P,C\rangle\)-orbits**. Darts may be reused at later steps. The two matchings and the sheet set stay fixed.

**Theorem.** The final action succeeds precisely when the original one succeeds and every step splits a cycle of the current \(PK\). In that event every intermediate action has the same filled stabilizer. From a fixed successful action on \(n\) sheets all possible sequences together have at most
\[
             \prod_{\gamma\ {\rm cycle\ of}\ P_{\rm initial}K}
                       \mathrm{Cat}_{|\gamma|}\le4^n
\]
successful named endpoints.

## Tracking the seam letters

Use the [incidence graph and last-return formula](discarding-idle-sheets-in-the-two-word-coset-test.md). A transposition \(P\mapsto P(x\,y)\) joins the two marginal components at vertices of their dual maps. This vertex sum preserves planarity. In the incidence graph it identifies the corresponding marginal nodes, equivalently adding a seam edge between them and contracting that edge. Over the original marginal nodes all seams form a forest since each join is between distinct current components. One can leave these edges uncontracted without changing the filled group.

At \(i=K^{-1}x\) the old return took the \(B\)-step and its arm pair, ending in the component of \(x\), then used the continuation from \(x\) to \(Px\). The new return traverses the seam to the component of \(y\) and uses the old continuation from \(y\) to \(Py\). At \(K^{-1}y\) the opposite traversal is inserted. Inductively one may attach each new seam at the original nodes of \(x,y\); they map to the required current nodes after the older seams are contracted. The switch exchanges entire previous continuation paths, inserting its own seam once in either direction. Earlier seam occurrences are carried along intact. The return permutation changes by right multiplication by \((K^{-1}x\,K^{-1}y)\).

The old incidence graph is connected. After killing its fundamental group, the seam edges independently generate a free group before the last rows are imposed. Group old return cycles into clusters whenever a switch uses continuations in two different clusters. Within a final cluster write \(v\) for its number of old cycles, \(h\) for the number of switches and \(f\) for its number of final cycles. In its \(h\) seam coordinates the \(f\) rows have sum zero over the integers. No other row touches those coordinates. Triviality of the filled stabilizer therefore requires \(h\le f-1\).

Every switch either splits one cycle or merges two. At least \(v-1\) were mergers, since the first connection between two previously separate clusters uses different current cycles. Consequently \(f\le v+h-2(v-1)=h+2-v\). These bounds force \(v=1\) and \(f=h+1\) in every cluster. Every switch was a split. In fact this direction requires only zero rational first Betti number at the endpoint.

Conversely a split adjoins one free generator by its seam edge, and splits the old affected word into two words that traverse the new seam once in opposite directions. Eliminating the new generator from one gives precisely the old unsplit word in the other, up to conjugacy; all other words are unchanged. Thus at each split the entire filled group is preserved.

## Counting the endpoints

Splitting a cycle by a transposition cuts its two cyclic arcs into two new cycles with inherited orders. Iterating on a given initial cycle therefore gives a noncrossing partition, with the cyclic order on each block determined. There are at most the Catalan number of such permutations, including when a dart is used more than once. Different initial cycles stay separate. Since \(K\) is fixed, the final \(PK\) determines \(P\), proving the bound.

[Checks of the signed stabilizer and the rational obstruction under successive joins](verify_successful_marginal_joins.py)
