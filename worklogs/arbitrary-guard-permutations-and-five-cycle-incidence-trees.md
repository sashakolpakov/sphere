# Arbitrary guard permutations and five-cycle incidence trees

In the [four-role native table with an inactive bank](the-exact-filled-group-of-partial-schreier-guard-matchings.md), allow the \(z\)-permutation \(g\) to be completely arbitrary on \(U\sqcup\bar U\). This includes cycles with any number of visits to either bank. Successful connected actions still have exponential inventory. More precisely, they are characterized by a tree on five explicitly computable permutations of \(U\).

Use \(n=|U|\). The four \(T\)-steps are \(z_j\to u_j\to v_j\to x_j\to z_{rj}\), where \(r(i)=\bar i,\ r(\bar i)=ci\). The permutation \(A\) acts by \(g\) on \(z\), exchanges \(u_j,v_j\), and acts on the \(x\)-sites by \(\widetilde s\), equal to \(s\) on \(U\) and identity on \(\bar U\).

## Decomposing the arbitrarily interleaved \(g\)-cycles

Let \(\delta\) be the first return of \(g\) on the guard sites, in their \(U\)-coordinates. Let \(\gamma\) retain the purely active cycles and close each maximal contiguous active run of a mixed \(g\)-cycle back to its own start. For every guard site \(\bar i\) followed immediately by an active site, set \(\eta i=g(\bar i)\). This is a partial injection \(F\to H\). Put \(P\) equal to its path closure as in the partial-matching formula, and write \(J\) for the number of its retained cycle components before closure. Then
\[
 c(g)=c(\delta)+c(\gamma)-|F|,\qquad |P|=|F|-J.
\]
Indeed each mixed cycle gives one guard return cycle and one extra closed active run for each of its transitions from guard to active. To recover \(g\), start with \(\delta\) on the guards and \(\gamma\) on the actives and exchange the two target heads \(\overline{\delta i},\eta i\) for all \(i\in F\).

Put
\[
                     \Phi=s\delta P^{-1}\gamma c.
\]
The action is connected exactly when \(s,\gamma,\delta,P,\Phi\) act transitively. For connectivity, the internal \(T\)-paths and the step \(i\to\bar i\) identify banks and roles. The remaining generators are \(s,c\) and the projected \(g\)-moves. The latter generate the same equivalence relation as \(\gamma,\delta,P\). Their component on each \(g\)-cycle connects every projected site of that cycle, so it contains the moves of each closed run, the guard returns and every \(\eta\)-arrow. The reconstruction of \(g\) gives the converse. Finally \(\Phi\) and \(c\) determine one another given the first four permutations.

For a connected table the necessary and sufficient condition for success is
\[
                  |\gamma|+|\delta|+|P|+|\Phi|=c(s)-1.             \tag{1}
\]

## The private arrows and the remaining presentation

Collapse the three internal \(T\)-arrows at each index. Write \(U_i,V_i\) for the last \(T\)-arrows from active and guard indices respectively, and \(y_j\) for the \(A\)-arrow from \(u_j\) to \(v_j\), whose mate is inverse. Form the inner presentation with the \(g\)- and \(\widetilde s\)-arrows and their cycle relations, the \(y_j\)'s, and the \(W(u),W(v)\)-rows. It has \(m\) components, the orbits of \(\langle g,\widetilde s\rangle\).

The only other \(W\)-rows alternate the \(z\) and \(x\) roles. A \(z\)-to-\(x\) step stays at the same index, reading \(y_j^2\). For an active \(x_i\), the initial \(T\)-step uses \(U_i\). If \(i\in F\), the next \(g\)-step enters the active bank. The reverse \(T\)-step reaches a guard where \(\widetilde s\) fixes the site, so the reverse and subsequent forward arrows cancel after killing that singleton \(A\)-return. This transition goes to active \(\eta i\) and uses only \(U_i\) among the outer arrows. If \(i\notin F\), the \(g\)-step reaches guard \(\delta i\) and the transition ends at guard \(s\delta i\).

At guard \(x_{\bar j}\), every transition uses \(V_j\) once at its start. If \(\gamma cj\in H\), then \(g(cj)=\overline{\delta\eta^{-1}\gamma cj}\), giving a direct return to guard \(s\delta\eta^{-1}\gamma cj\). The reverse and final arrows in this case are active \(U\)-arrows. Otherwise \(g(cj)=\gamma cj\) is active. The reverse arrow and forward arrow cancel at its intervening fixed guard \(x\)-site. Starting at the active index \(\gamma cj\), follow its path under \(\eta\) to the terminal site \(P^{-1}\gamma cj\), and then return to guard \(s\delta P^{-1}\gamma cj\). Thus the full guard first return is \(\Phi\). Active-only rows traverse precisely the \(J\) cycles of \(\eta\).

Each \(V_j\) now occurs in just one row and just once. Each active-only row contains a nonempty set of \(U\)-arrows used singly there, disjoint from those in other active-only rows. Choose one \(V\)-arrow to omit per guard row, then one \(U\)-arrow per active-only row. At each stage the rest of that row gives connectivity without the omitted arrow. Choose a spanning tree in the remaining graph of inner components. Solving the guard rows for the omitted \(V\)'s, then the active-only rows for the omitted \(U\)'s, proves that the entire group is the free product of the inner component groups and
\[
                             F_{\,2n-m+1-c(\Phi)-J}.
\]

The inner component groups are all trivial exactly when the incidence graph of the cycles of \(g,\widetilde s\), with one edge per sheet, is a forest. For necessity kill every \(y_j\). The \(W(u)\)-rows traverse \(g\)-cycles and the \(W(v)\)-rows traverse \(\widetilde s\)-cycles, so this gives a retraction onto the loop groups of that incidence graph. For sufficiency take a forest and collapse its component paths. The remaining \(W(u),W(v)\) equations read a product of \(y_j^{-1}\)'s once around each \(g\)- and \(\widetilde s\)-cycle respectively, up to cyclic starting point. In particular, each leaf gives the single letter of its incident edge. Deleting successive leaves kills all letters. In the forest case
\[
                   m=c(g)+c(\widetilde s)-2n=c(g)+c(s)-n .
\]
Substituting the cycle counts above into the free rank proves that success implies (1).

## Why the numerical condition suffices

Form the incidence graph with one site vertex per \(i\in U\), one coloured cycle vertex per cycle of each of \(s,\gamma,\delta,P,\Phi\), and five incidences per site. For a connected action, (1) says exactly that this graph is a tree.

Delete all \(\Phi\)-vertices and their incident edges. Contract each remaining subtree consisting of the \(\gamma,\delta,P\)-incidences and their sites. The resulting forest records the \(s\)-cycles against the orbits of \(\langle\gamma,\delta,P\rangle\), with one edge per active site. Every active first-return cycle of \(g\) is contained in such an orbit, by the projected move calculation. Splitting the contracted vertices according to these active return cycles leaves a forest. A cycle after splitting would project to a nonempty closed trail of distinct edges in the earlier forest. The incidence graph of \(g,\widetilde s\) simply adds singleton guard leaves to these active vertices and adds one star for each guard-only cycle. Hence the inner groups vanish. Substitution in the free rank now gives zero, proving sufficiency.

Root the five-colour incidence tree, use the given cycle orders at cycle vertices and the fixed colour order at site vertices. This encodes the five permutations up to conjugacy in \(O(n)\) bits. A further \(n\)-bit domain mask recovers \(\eta=P|_F\); the swaps above recover \(g\), and \(c\) is read from \(\Phi\). This proves the exponential bound for all successful connected tables of this type.

There is also an integral rank test. Let \(\beta\) be the cycle rank of the \(g,\widetilde s\) incidence graph, and \(\epsilon\) the cycle rank of the five-colour incidence graph. Abelianizing the inner presentation first leaves the free cycles of the \(g,\widetilde s\) graph. The other abelian generators are the \(y_j\). Their \(W(u),W(v)\) relations sum the \(y_j\)'s at each vertex of this bipartite graph, since the \(g,\widetilde s\) contributions around a cycle sum to zero by the original \(A\)-returns. Negating the rows on one shore gives its signed incidence matrix, whose nonzero Smith entries are all one by spanning-tree elimination. Thus the inner component groups together have free abelianization of rank \(2\beta\). Adding the outer free rank above gives free abelianization of rank \(\beta+\epsilon\). In particular the mod-two vanishing test is exact for triviality in this family. The [native rank check](verify_arbitrary_guard_permutations.py) compares both incidence counts with the uncontracted native rows, including a successful cycle with two distinct active runs.
