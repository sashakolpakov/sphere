# A fixed chronological register with one visible handle per receipt

Use the coherent terminal sphere and slot names \(X_a,L_a,Y_a,K_a\) of [the four-switch calculation](dihedral-hub-switch-groups.md#four-sphere-switches-preserving-two-long-material-circuits). Reserve disjoint consecutive pairs \(h,i\) of real root representatives in both original large hubs. The second member \(i\) of each pair is a source. The targets belong to a separate set of root representatives. They retain their two private satellite sites.

At both \(s=h,i\) insert a \((0,D)\)-dipole on the \(A,B\) edges starting at \(K_s\). These two edges are on the same \(AB\)-circuit since they issue at the same black vertex. This proper dipole addition costs two tetrahedra. In the table with the identity matching fixed, the formula is
\[
 A'=AT,\qquad B'=BT,\qquad D'=D,\qquad
 T=\prod_s (K_s\,n_s),
\]
with all old permutations extended to fix the fresh slots \(n_s\). The material circuits become \(\beta'=T\beta T,\ \gamma'=T\gamma,\ \delta'=T\delta\). In particular \(n_s\) is a singleton of \(D'\) and is inserted just before \(K_s\) in its old \(\gamma,\delta\) lists.

For each pair perform a right switch of \(B\) at \(L_h,L_i\), then a right switch of \(D\) at \(n_h,n_i\). Both preserve the sphere. For the first, the two high \(B\) and \(\beta'\) lists are shared, and the high \(\delta'\)-circuits at different indices are distinct. The switch separates the consecutive site \(i\) in the \(B\) hub and gives a private \(\beta'\)-cycle \((X_i,L_i)\). It also joins the two \(\delta'\)-circuits containing \(n_h,n_i\). These two ports are still distinct \(D'\)-singletons and lie on the same long \(\gamma'\)-circuit. The second switch consequently has type \(\rho_2\) as well. In \(\gamma'\) it separates the segment on \(n_i,K_h,Y_i\). The unprocessed pairs remain consecutive in the surviving high lists. At each unprocessed index the high \(\delta'\) circuit retains its own guard, since the changes there have disjoint index pairs. This proves the preparation for all designated sources in any order.

Before recording any assignment, the three true vertex residues incident to the \(B\) face at \(X_i\) are distinct from the corresponding residues at every unused target \(X_j\).

* In \(0AB\) the source \(i\) has its own six-slot component on the two signs of \(U,V,W\) at site \(i\). The low \(B\)-pairs and \(A\)-triples on it are intact and its \(V\)-hub has just been separated.
* In \(0BD\) the old six-slot satellite component at \(t i\) is unchanged. It contains \(X_i\) and both parallel paths across that private high bin. These components are distinct for different representatives.
* In \(ABD\) the component of \(X_i\) has exactly the seven slots
\[
 X_i,\ L_i,\ W_{(t^{-1}i)^+},\ V_{(ti)^+},\ Y_i,\ n_i,\ K_h,
\]
Here \(X_i,L_i\) form the short \(\beta'\)-cycle. The old short \(\gamma\)-cycles connect \(X_i,L_i\) to \(W_{(t^{-1}i)^+},V_{(ti)^+}\). The corresponding \(\beta'\)-pairs reach \(Y_i,n_i\), while \(K_h\) is a \(\beta'\)-singleton. The three-slot \(\gamma'\)-cycle above closes this list.

Now choose distinct targets for the sources and switch \(B\) at each \(X_i,X_j\). All three true vertices differ, so the switch adds one orientable handle. Its reverse is a \(\rho_3\) whose output is connected. Under this operation the three pairs of corresponding vertex residues merge. An unused source retains all three of the private components just described. Its target's satellite component also remains unused. This certifies each successive handle addition, including when the chosen pairs interleave in the original chronological order. The final manifold for \(s\) assignments is \(\#^s(S^2\times S^1)\), with full group the free group of rank \(s\). [Handle addition test](one-colour-sphere-switch-action.md#returning-through-manifolds-with-handles)

The large \(D\)-hub retains the original cyclic ordering of all root representatives and the marked start. The \(K_s\) identify the representatives in that order. From \(K_i=U_{(ti)^-}\), follow its small \(B\)-cycle to \(W_{(ti)^-}\), passing its marked guard when present. The low \(D\)-pair of that slot reaches \(V_{i^-}\). The \(A\)-triple there reaches \(W_{i^+}\). Thus all these \(W\) slots can be individually indexed in the original order with a constant number of role flags per row. The low \(B\)-switches give four-cycles \(U_{i^+},W_{j^+},U_{j^+},W_{i^+}\) in some cyclic order; in fact the square of \(B\) interchanges \(W_{i^+}\) and \(W_{j^+}\). This reads the actual assignment. At \(s\) sources and \(s\) targets it gives \(s!\) marked tables of linear size up to exponential decoration cost. The reverse handle deletions at the low \(B\) receipts erase those assignments. No comparable sphere family is established here.

