# The exact filled group of partial Schreier guard matchings

An arbitrary partial matching between the two banks in the [cubic-port registration](cubic-coset-ports-with-compensating-one-sheet-ports.md) admits an exact native first-return test. The partial matching can use any sites, and the active permutation can have arbitrary cycle sizes. The filled group is free. Its rank is a sum of two permutation lengths minus the number of active cycles, plus one. In particular the number of successful connected tables in this entire family, up to simultaneous conjugacy, is exponential in the number of sheets.

## The permutations that enter the formula

Take a finite nonempty set \(U\) and a disjoint copy \(\bar U\). Use sites \(z_j,u_j,v_j,x_j\) for \(j\in U\sqcup\bar U\), with \(T\) taking \(z_j\) to \(u_j\), then \(v_j\), then \(x_j\). On the final step let \(Tx_i=z_{\bar i}\) and \(Tx_{\bar i}=z_{ci}\) for any permutation \(c\) of \(U\). Labelling the guard bank by its incoming targets allows an arbitrary bijection between the two banks on that step.

Let \(s\) be a permutation of \(U\). On the \(x\)-sites let \(A\) act by \(s\) on the active side and fix the guard side. Interchange \(u_j,v_j\) for every \(j\). On the \(z\)-sites choose a partial injection \(\eta:F\longrightarrow U\), with image \(H\), and interchange \(z_{\bar i},z_{\eta i}\) for \(i\in F\). Fix the other \(z\)-sites. The directed graph of \(\eta\) is a union of paths, cycles and isolated sites. Form a permutation \(P\) by closing each path from its terminal site back to its initial site, keeping its cycles, and fixing its isolated sites. Write
\[
             X=sPs^{-1},\qquad Q=sc,\qquad Y=X^{-1}Q,\qquad k=c(s),
\]
where \(c(s)\) counts cycles including singletons. Use \(|v|=|U|-c(v)\) for transposition length.

The table is connected exactly when \(\langle s,X,Y\rangle\) is transitive. Indeed the three internal \(T\)-arrows identify all four roles for purposes of connectivity. The remaining \(T\)-arrows connect \(i\) to \(\bar i\) and \(\bar i\) to \(ci\), while the partial matching adds the \(\eta\)-arrows on the identified banks. The \(\eta\)-components are exactly the \(P\)-orbits. Finally \(\langle s,c,P\rangle=\langle s,X,Y\rangle\).

For a connected table the filled stabilizer for \(a,w=tat^{-1}at\) is
\[
                              F_{\,|X|+|Y|-k+1}.
\]

## Elimination in the first-return groupoid

Collapse the three internal \(T\)-arrows at each site \(j\). Write \(y_j\) for the remaining \(A\)-arrow from \(u_j\) to \(v_j\), whose mate is its inverse. At each guard the \(W(v_{\bar i})\) singleton kills \(y_{\bar i}\), since the guard's \(x\)-site is \(A\)-fixed. At an active site with an unpaired \(z_i\), the \(W(u_i)\) singleton kills \(y_i\). At a paired \(z_i\), the two-site \(W(u)\)-row kills \(y_i\) via the already trivial loop of its guard and the mutually inverse arrows of the \(z\)-pair. The other \(W(v)\)-rows repeat the filled \(A(x)\)-cycles. Contract the \(z\)-pairs and the internal paths of each filled \(s\)-cycle. There are \(k+|U|-|F|\) objects, one per active block and one per unattached guard.

Write \(U_i\) for the arrow of the last \(T\)-step from \(x_i\) and \(V_i\) for the one from \(x_{\bar i}\). The \(z\)-to-\(x\) step of \(W\) is now empty. To read successive \(x\)-to-\(z\)-to-\(x\) transitions only the following four rules are needed.

| Initial index | Condition | Next index | Word |
| --- | --- | --- | --- |
| \(i\) | \(i\in F\) | \(\eta i\) | \(U_i\) |
| \(i\) | \(i\notin F\) | \(\overline{si}\) | \(U_{si}\) |
| \(\bar j\) | \(cj\in H\) | \(\overline{s\eta^{-1}cj}\) | \(V_j U_{\eta^{-1}cj}^{-1}U_{s\eta^{-1}cj}\) |
| \(\bar j\) | \(cj\notin H\) | \(cj\) | \(V_j\) |

For example, in the first case \(U_i\) leads to guard \(i\). Its \(z\)-mate is active \(\eta i\). The reverse \(T\)-step then leads to a guard \(x\)-site where \(A\) is fixed, so the following \(T\)-step cancels that reverse step. In the second case the first \(U_i\) and its reverse cancel at an unpaired guard, and the active \(s\)-step changes the final arrow to \(U_{si}\).

The rows staying on the active side correspond exactly to the \(J\) cycle components of \(\eta\), each using its own nonempty disjoint set of \(U\)-arrows. All other rows visit guards. Their first return on guard indices is \(sP^{-1}c=Y\). If \(cj\in H\), its predecessor in \(P\) is \(\eta^{-1}cj\). If \(cj\notin H\), begin at the initial vertex \(cj\) of its path, follow active transitions to its terminal vertex, and apply \(s\). This terminal vertex is \(P^{-1}cj\), also for an isolated vertex.

Every \(V_j\) occurs just once, in its guard row. Omit one such arrow from each of these \(c(Y)\) rows, and one \(U\)-arrow from each of the \(J\) active-only rows. Connectivity survives. For a removed guard arrow the rest of its row gives a detour, which can be taken before removing any active arrows. For a removed active arrow its own active cycle gives a detour that uses none of the other omitted arrows. Choose a spanning tree in the remaining graph. Eliminate the omitted guard generators by their rows, then the omitted active generators by theirs. No relators remain. The rank is
\[
 2|U|-(k+|U|-|F|)+1-c(Y)-J
        = |Y|+|P|-k+1,
\]
since \(|P|=|F|-J\). This proves the formula in the free group.

## Recovering successful matchings from a tree

For success the three permutations \(s,X,Y\) must satisfy \(c(s)+c(X)+c(Y)=2|U|+1\). Form a vertex for each site and a vertex for each cycle of each of the three permutations. Join every site to its three cycle vertices. This connected incidence graph has \(3|U|\) edges and \(3|U|+1\) vertices, so it is a tree. Conversely every tree with these site incidences and cyclic orders at the cycle vertices yields a connected successful triple. The original partial matching must still supply the given \(X\).

Record the plane tree, the three colours of the cycle vertices and the fixed order of colours at each site. The cyclic orders at cycle vertices record the three permutations. Any root gives an encoding of \(O(|U|)\) bits. From \(s,X,Y\) read \(c=s^{-1}XY\) and \(P=s^{-1}Xs\). One bitmap records the domain \(F\), since \(\eta i=Pi\) everywhere on that domain. This reconstructs the entire table in a canonical numbering up to the chosen root, proving the exponential bound.

In the compensated construction \(Q\) itself gives a tree with \(s\), so \(|Q|=k-1\). Here the rank is exactly the excess
\[
                          |X|+|X^{-1}Q|-|Q|.
\]
Every geodesic choice of \(X\) and every domain giving its required completion succeeds. There is an explicit cubic lower family. Let \(U\) consist of \(k\) triples under \(s\). Fix one site per triple and call the section \(H\). Take \(Q\) to be a full \(k\)-cycle on \(sH\), fixing the rest. For every noncrossing partition along this cycle take \(X\) with the partition blocks as its cycles in the inherited order and fixing all other sites. Then \(|X|+|X^{-1}Q|=k-1\), by the noncrossing-permutation criterion. Use the full domain \(F=H\) for \(\eta=(s^{-1}Xs)|_H\), and set \(c=s^{-1}Q\). This realizes all \(\operatorname{Cat}_k\) choices.

In this family the active \(x\)-sites are intrinsic as the sites on 3-cycles of \(A\). Their inverse \(T\)-images through the three internal steps recover the other active roles, and their \(T\)-images identify the guard \(z\)-sites. Thus the chart recovers \(s,c,\eta\), and the cyclic order \(Q|_{sH}\). For \(k\ge2\) there are at least \(\operatorname{Cat}_k/k\) simultaneous conjugacy classes, since only cyclic changes of origin on that full cycle can identify two partitions. The [literal first-return check](verify_partial_schreier_guard_matchings.py) covers path closures, retained cycles and mixtures with fixed-site pairings in the full eight-role table.
