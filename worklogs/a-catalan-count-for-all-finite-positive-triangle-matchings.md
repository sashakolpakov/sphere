# Exact finite-group criterion for the positive triangle matchings

Use the [ring construction with \(6n\) tetrahedra in the sphere cover](positive-triangle-words-in-a-parity-switching-matching.md). Set \(B=S\pi\), \(a=\pi^2 B\), and \(k=a^{-1}\pi\), where \(S\) is the specified full cycle. Require \(c(a)+c(Sa)=n+1\). The actual return group satisfies
\[
 Q_\pi\text{ finite}\quad\Longleftrightarrow\quad Q_\pi=C_3
 \quad\Longleftrightarrow\quad c(k)=1\text{ and }3\nmid n.                  \tag{1}
\]
The count is at most \(\mathrm{Cat}_n\), even before forgetting the cyclic marking.

## Two words of the mother group

Write \(b=(Sa)^{-1}=k^2 a k\), so \(ab=S^{-1}\). In the Schreier graph of the free mother group on \(A,K\) acting by \(a,k\), fill every first-return cycle of \(A\) and \(K^2 A K\). The resulting based group is exactly \(Q_\pi\).

Indeed introduce \(b\)-arrows by their defining word. The incidence graph of the \(a\)-cycles and \(b\)-cycles, with one edge per site, is connected since \(ab\) is a full cycle. The cycle-count condition makes it a tree. After filling these cycles one can gauge all \(a,b\)-transports to the identity simultaneously, propagating first around a cycle and then to the next cycle across their unique shared site. Reading the definition of \(b\) leaves the three \(k\)-letters at \(j,akj,kakj\) in that order. Since \(\pi=ak\) and \(B^{-1}=kak\), these are the positive triangle relators up to reindexing and cyclic rotation.

Conjugating a word gives conjugate first returns based at the corresponding new sites. Replace \(K^2 A K\) by \(K^3 A\), put \(h=k^3\) and \(b'=ha\), and introduce the mother generator \(D=K^3\). Thus \(c(a)+c(b')=n+1\).

## A finite-group test

Form a bipartite multigraph \(I\) on the orbits \(U\) of \(\langle a,h\rangle\) and the cycles of \(k\), with one edge per \(h\)-cycle joining its two containing parts. It is connected. At a \(k\)-cycle of length \(l\) the degree is \(d=\gcd(3,l)\). An incident \(h\)-return reads its \(k\)-cycle generator to the power \(3/d\).

Take the local Schreier presentation for \(A,D\) on each \(U\), filling the \(a,b'\) returns. Take one infinite cyclic group per \(k\)-cycle. Each edge of \(I\) identifies the local \(h\)-return with the indicated power of the cyclic generator. Choose a tree in \(I\) for basing; edge identifications outside the tree use one new conjugating letter each. This presentation follows by taking two copies of each site, one in each part, and joining the copies by an identity arrow. The relations \(D=K^3\) propagate the joining arrow around an \(h\)-cycle. One joining arrow and the full-return relation remain per \(h\)-cycle before choosing the tree.

Write \(u,v,w\) for the numbers of \(U\)-vertices, \(k\)-vertices and edges. Let \(v_1,v_3\) count the two possible \(k\)-degrees. Killing all local \(U\)-groups gives the quotient
\[
                       F_{w-u-v+1} * \bigl(*_{v_1} C_3\bigr).
\]
Finiteness forces \(I\) to be a tree and \(v_1\le1\).

On \(U\) of size \(s\), let \(A_U,B_U,H_U\) be the respective cycle counts of \(a,b',h\). The filled local group is free of rank \(s+1-A_U-B_U\). Indeed \(A,DA\) are a free basis, and after filling their cycles the group is that of their bipartite incidence graph. The homology classes of the \(H_U\) boundary words sum to zero: \(D=(DA)A^{-1}\), and summing the arrows uses each \(DA\)-arrow positively and each \(A\)-arrow negatively. Both totals die under their cycle fillings. Kill all \(k\)-groups, all conjugating letters and all other local groups. Finiteness now requires \(s+1-A_U-B_U\le H_U-1\), or the remaining abelianization has positive rank. The reverse inequality follows from \(A_U+B_U+H_U\le s+2\), the Euler inequality for the connected permutation pair \(b',a^{-1}\) whose product is \(h\).

Summing these equalities over \(U\) gives \(w=2u-1\). The tree identity then gives \(u=v\). Since \(w=v_1+3v_3=2(v_1+v_3)-1\), we have \(v_1=v_3+1\). Thus \(v_1=1,v_3=0\), and \(k\) is a single cycle of length coprime to three. Conversely for such \(k\) its cube is a full cycle. There is a single local group, of rank \(n+1-c(a)-c(b')=0\). Its sole edge imposes the cube relation on the sole \(k\)-generator, proving (1).

## Exact count after relabelling

At \(3\nmid n\), fix any named full cycle \(K_0\) on the \(n\) sites. The exact answer for the original specified \(S\) is
\[
 \#\{a\in S_n:\ c(a)+c(K_0^3 a)=n+1,\quad c(a K_0^2 a K_0)=1\}.          \tag{2}
\]
The answer is zero at the other sizes. Count \((a,k)\) before fixing \(S\). The second test says exactly that \(S=(a k^2 a k)^{-1}\) is full. Conversely \(\pi=ak\) gives back \(a=\pi^2 S\pi\). All \((n-1)!\) choices of \(k\) give equal counts under simultaneous conjugation, as do all \((n-1)!\) specified values of \(S\). The factors cancel. Since \(K_0^3\) is full, the first test in (2) alone has exactly \(\mathrm{Cat}_n\) solutions. These are the noncrossing partitions of its cyclic order, with each block read in reverse cyclic order. This proves the bound at growing rank.

The [checker](verify_positive_triangle_permutation_family.py) compares the original rule, the full-cycle criterion and the relabelled count and checks the literal sphere covers. This computation concerns the positive three-letter family. The full inverse-conjugate sum includes more local phases and other face-pairing graphs.

## Arbitrary site matchings in the uniform phase

Finiteness also forces the parity assumption. Start with any perfect matching \(E\) on a single ring \(R=(0\,1\,\ldots\,2n-1)\). At every \(F\)-pair use phase 1 and at every \(M\)-pair use the terminal-preserving phase with matching \(H=ER^{-1}ERE\). The three-crossing paths use every \(F\)-passage. After eliminating the \(M\)-letters by the terminal comparisons, the \(n\) remaining generators have at most \(c(RH)\) relators. A crossing \(H\) has \(c(RH)\le n-1\) and gives positive rational first Betti number. For noncrossing \(H\), all \(M\)-letters die and the three-crossing words individually give the remaining relations.

Give the \(F\)-letter out of site \(i\) the value \(1+i+Ei\bmod2\), unchanged at \(Ei\). On the three-crossing path to \(Hi\) its sum is \(3+i+Hi=0\bmod2\): the two intermediate ring steps contribute even total parity and noncrossing \(H\) pairs unlike parities. Thus any same-parity \(E\)-pair gives a surjection onto \(C_2\).

In its two-sheeted Schreier diagram take at each original site \(i\) the lift with sheet \(i\bmod2\) as \(A_i\), and put \(B'_i=R A_i\) in the same sheet. Every lifted \(F\)-pair exchanges the two signs by its assigned voltage. The positive-letter calculation now has \(2n\) indices, \(S=R^2\) with two cycles and \(\pi=R^{-1}E\). Here \(a=R^{-1}H\), \(k=\pi^{-1}S^{-1}\pi^{-1}=E R^{-1} E R\). Each ring has its own base vertex. The incidence graph of the \(a,b\)-cycles on each parity class is a tree by the same noncrossing condition on its ring. Gauging these two trees gives the two-vertex positive Schreier presentation for the index-two subgroup. The new mother action is transitive: \(\langle a,k\rangle=\langle S,\pi\rangle\), and some value of \(\pi=R^{-1}E\) crosses the parity classes.

Now \(c(a)+c(b')=2n+2\). Finiteness would give \(w=2u-2\), \(w=u+v-1\), and \(v_1\le1\) by the preceding proof. Hence \(v_1=v_3=1\). But \(k=E(R^{-1}ER)\) is a product of perfect matchings. On every alternating component it has two cycles of equal length, including two singletons for a common pair. It cannot have precisely two cycles with different divisibility by three. Thus (2) exhausts uniform phase 1 for arbitrary \(E\). Uniform phase 2 gives the same result by reversing the ring and exchanging its two rail slots. [General one-ring chart](a-double-ring-with-a-square-or-cube-at-maximum-chord-genus.md)
