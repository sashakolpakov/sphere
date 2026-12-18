# Cubic coset ports with compensating one-sheet ports

There is a native Schreier table with \(24k\) sheets in which *every* permutation of \(k\) cubic ports extends to a successful registration of the cut arrows. The construction uses one-sheet ports to compensate the changes. We calculate the simultaneous conjugacy that absorbs this factorial choice. We also calculate the residual group when a second \(A\)-permutation directly pairs each one-sheet guard with its cubic partner. This gives a test on the full free group, including for permutations moving only a small fraction of the ports.

## A donor with an arbitrary cycle at its ports

Let \(I\) be a finite set and \(s\) a permutation with \(k\) cycles. At each \(i\) take four sites \(z_i,u_i,v_i,x_i\). Fix all \(z_i\) by \(A\), swap \(u_i,v_i\), and send \(x_i\) to \(x_{si}\). Let \(q\) permute \(I\) and \(h\) commute with \(s\). Set
\[
 Tz_i=u_i,\quad Tu_i=v_i,\quad Tv_i=x_{hi},\quad Tx_i=z_{q s^{-1}i}.
\]
Changing \(h\) changes the targets of whole \(A\)-cycles on the \(x\) sites. The native permutation \(W=TAT^{-1}AT\) satisfies
\[
 Wu_i=u_i,\quad Wv_i=v_{si},\quad Wz_i=x_{hi},\quad Wx_i=z_{qi}.
\]
Relabelling \(x_j\) by \(x_{h^{-1}j}\) conjugates the whole action to the one with \(h=1\) and \(q\) replaced by \(Q=qh\). All other sites keep their names.

Here is its filled group. Work after that relabelling. Collapse the three internal \(T\)-arrows \(z_i,u_i,v_i,x_i\) to one object \(i\) for each \(i\). The \(A\)-edge from \(u_i\) to \(v_i\) is a loop \(y_i\) whose mate is its inverse by the \(A\)-return. The single \(W(u_i)\) row kills \(y_i\). The \(A\)-arrows on the \(x\)'s run around the \(s\)-cycles and their full products are killed. The \(W(v)\) rows repeat those products. A transition from \(x_i\) via \(z_{Qi}\) to \(x_{Qi}\) reads the \(A\)-arrow from \(i\) to \(si\) followed by the remaining \(T\)-arrow out of \(x_{si}\). Replace that latter arrow in the presentation by the product. The new arrows form \(Q\)-cycles, whose products are exactly the remaining \(W\)-returns. Filling a single permutation cycle leaves unique internal paths between its sites. Thus the complete groupoid has the loop groups of the bipartite incidence graph of \(s,Q\), with sites as edges. In particular, a connected table has group
\[
                         F_{\,|I|+1-k-c(Q)} .
\]
This gives a successful single \(d\)-cycle donor at \(q=h=1\), for every \(d\).

If \(s\) has \(k\) cycles all of the same size \(d\ge3\) and the incidence graph of \(s,q\) is a tree, the only successful connected registration is \(h=1\). To prove this, use \(|v|=|I|-c(v)\) for transposition length. Here \(|q|=k-1\). Split each \(q\)-cycle into a tree of transpositions on its sites. Their projections to the \(s\)-cycles form a connected graph of \(k-1\) edges, hence a tree. Let \(p\) be the induced permutation of the \(s\)-cycles under \(h\). While multiplying \(h\) by those successive transpositions, at least \(c(p)-1\) join two previously separate unions of \(p\)-orbits of blocks and increase the length. Consequently at most \(|p|\) steps decrease it. For \(hq\) to have the same length as \(q\), precisely \(|h|/2\) decreases are needed. Since \(|h|\ge d|p|\), this forces \(p=1\) and then \(h=1\). The [two-sheet construction](noncrossing-switches-of-two-sheet-coset-ports.md) exhibits the different behaviour at degree two.

## Factorial registrations of mixed port sizes

Start on a set \(U\) of \(3k\) sites with \(s\) a product of \(k\) triples. Choose any \(q_0\) for which the incidence graph of \(s,q_0\) is a tree. For instance, take one site from each triple as a \(k\)-cycle of \(q_0\) and fix all the others. Adjoin to \(I\) a disjoint copy \(\bar U\) on which \(s\) acts trivially. Insert \(\bar i\) immediately after \(i\) in each \(q_0\)-cycle, so
\[
                       q(i)=\bar i,\qquad q(\bar i)=q_0i.
\]
This adds only leaves to the incidence tree.

Choose any \(h_3\) commuting with \(s|_U\), including any permutation of the \(k\) triples in a common phase convention. Set
\[
           h(i)=h_3i,\qquad
           h(\bar i)=\overline{q_0^{-1}h_3^{-1}q_0i}.
\]
The first return of \(hq\) on \(U\) is exactly \(q_0\). Each intermediate site is a distinct \(s\)-singleton, so the incidence graph of \(s,hq\) is again a tree. Conjugating by \(h\) identifies this last pair with \(s,qh\). The group calculation gives success for all \(3^k k!\) labelled choices. Furthermore \(s,hq\) is conjugate to the *original* \(s,q\) by a relabelling of the one-sheet sites alone, since the only change is which distinct leaf follows each \(i\). Using the explicit \(x\)-relabelling above, and then relabelling all four roles together, shows that on this fixed input all the compensated charts represent **one** conjugacy class.

## Pairing each guard to its cubic partner

Change the donor by letting \(A\) swap \(z_i,z_{\bar i}\) for each \(i\in U\). Keep the \(u,v,x\) actions as before. After absorbing \(h\) on the \(x\)-sites, the remaining \(T\)-step goes from \(x_i\) to \(z_{\bar{a i}}\), and from \(x_{\bar i}\) to \(z_{b i}\), where
\[
                      a=h_3s^{-1},\qquad b=h_3^{-1}q_0.
\]
In particular \(as=sa\). We calculate a free factor of the resulting group.

Again collapse the three internal \(T\)-arrows at every site of \(I\). Denote the \(u\)-to-\(v\) loops by \(y_i,y_{\bar i}\). The \(W(v_{\bar i})\) singleton kills \(y_{\bar i}\) because \(s\) fixes \(\bar i\). The \(W(u_i,u_{\bar i})\) relation then kills \(y_i\), since the other two letters are the two reverse \(A\)-arrows between \(z_i,z_{\bar i}\). All remaining \(W(v)\) relations now repeat the \(A(x)\)-cycles. Collapse the \(z\)-pairs and the paths in each filled \(s\)-cycle. This leaves one object for each cubic block. Write \(U_i\) for the remaining \(T\)-edge from block \([i]\) to \([a i]\), and \(V_i\) for that from \([i]\) to \([b i]\).

The successive \(W\)-steps alternate \(z\) and \(x\), with the \(z\)-to-\(x\) step now empty. From \(x_i\) on the active side the row advances \(i\mapsto a i\) and reads \(U_i\). The intermediate reverse and forward \(V_{b^{-1}a i}\) cancel because \(s\) fixes that one-sheet site. From \(x_{\bar i}\) the row advances \(i\mapsto s b i\) and reads
\[
                    V_i U_{a^{-1}b i}^{-1}U_{s a^{-1}b i}.
\]
These are all remaining relations, taking the product on each indicated cycle. Each \(V_i\) occurs just once. Omit one \(V\)-edge in each \(sb\)-cycle. The presentation row containing it gives an alternative walk using its other edges, so connectivity is preserved. Choose a spanning forest in the \(U\)-graph and extend it to the resulting graph. Eliminating those omitted \(V\)'s by their rows leaves every component group of the \(U\)-graph as a free factor of its full component group. The \(U\)-graph components are the cycles of the block permutation \(p\) induced by \(h_3\). Every \(U_i\) occurs just once in the \(a\)-cycle rows. The sum of the free ranks after these last rows is
\[
           |U|-k+c(p)-c(a)=|a|-|p|\ \ge\ 2|p|.
\]
The block graph is connected here. The \(U\)-edges realize the block permutation of \(h_3\), and the \(V\)-edges then supply the block adjacencies of \(q_0\), whose incidence with the blocks is connected. In fact every remaining \(U\)-row can also eliminate one edge in its own cycle, by choosing the original spanning forest to avoid one per cycle. Thus the full group is free of exact rank \(2|U|-k+1-c(a)-c(sb)\). For success the free-factor estimate forces \(p=1\), then \(|a|=0\), and hence \(h_3=s\). Conversely this choice gives \(a=1,\ sb=q_0\), for which the exact rank vanishes. The direct guard pairing retains exactly one successful registration among the \(3^k k!\) compensated choices. The [native word check](verify_cubic_compensating_ports.py) compares both rank formulas with the uncontracted two-return matrix through 312 sheets, including nontrivial block permutations.
