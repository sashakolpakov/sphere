# The port quotient for independently matched folded blocks

Use the [folded comparison tree](free-words-on-a-folded-mother-group-comparison-tree.md) in the three-involution mother. Suppose its edge sites form \(\{\ast\}\sqcup E_1\sqcup\cdots\sqcup E_k\), with \(C\) fixing \(\ast\) and preserving each nonempty \(E_i\). The black hub is a cycle of \(S\) meeting each \(E_i\) at a single site \(s_i\), in the order \((\ast,s_1,\ldots,s_k)\). The white hub is a cycle of \(U\) meeting each \(E_i\) at a single site \(v_i\), in the order \((\ast,v_{\lambda(1)},\ldots,v_{\lambda(k)})\). Every other \(S\)- and \(U\)-cycle stays within one block. Extend \(\lambda\) by \(\lambda(0)=0\). Assume the \(S,U\) incidence graph is the required tree, both \(\langle S,C\rangle\) and \(\langle U,C\rangle\) are transitive, and \(r=g\) in the folded formula. Thus the folded graph is a dipole, and the edge of the singleton cycle \(\{\ast\}\) is a spanning tree.

Let \(\theta\) be the first return of \(B=S^{-1}CU^{-1}\) to the white ports, numbered \(0,\ldots,k\) in their white cyclic order. Then the filled stabilizer maps onto a free abelian group of rank \(k+1-c(\theta)\). At zero rational Betti number the matching \(\lambda\) must identify the white cyclic order with the reverse black cyclic order. For Betti number at most \(d\) the possible named \(\lambda\)'s number at most
\[
                       4^{k+1}(1+(k+1)^2)^d (k+1)^{d+1}.
\]
These bounds hold even if the interior diagrams and their power relators depend on \(\lambda\).

To see the quotient, give every cotree generator from one block \(E_i\) the same additive value \(Z_i\), with \(Z_1,\ldots,Z_k\) independent, and put \(Z_0=0\). Every \(Z_i\) occurs, so the free folded group maps onto this lattice. The literal \(B\)-step at \(x\) reads \(z_{[x]}z_{[U^{-1}x]}^{-1}\). The only contributions are at white port \(j\), where the weight is
\[
                        Z_{\lambda(j)}-Z_{\lambda(j-1)}
\]
with indices modulo \(k+1\). Each orbit of \(\theta\) imposes its sum of these weights. The \(k+1\) weights are the successive differences around one circle and have precisely one linear dependence, their total sum. Moreover any \(k\) generate the whole integral lattice. Quotienting by the orbit sums consequently gives the free abelian group of the stated rank: in the lattice on \(k+1\) formal weights the orbit sums are disjoint primitive vectors and their sum is the original single relation.

Starting at white port \(j\), the \(U^{-1}\)-step enters block \(\lambda(j-1)\). Until the next white port, only \(S^{-1}\)-steps at black ports can change the block, each advancing one unit backwards in black order. This includes a visit to the common port \(\ast\), which has its own block label zero. Let \(e_j\) count those black moves up to and including arrival at the next white port. The segments partition disjoint steps of \(B\)-cycles, and \(CU^{-1}\) is a permutation, so \(\sum e_j\le k+1\). In black indices,
\[
                \lambda(\theta j)=\lambda(j-1)-e_j\pmod{k+1}.
\]
If \(\theta=1\), successive white labels are distinct. Thus every \(e_j\ge1\), forcing every \(e_j=1\). The common origin then determines the reversed registration.

In general \(|\theta|\le d\). With \(T\) the white numerical successor, choose \(\theta\) in at most \((1+(k+1)^2)^d\) ways, by padding a swap factorization. The permutation \(\theta T\) has at most \(d+1\) cycles. Choose the vector of nonnegative \(e_j\)'s, in at most \(\binom{2k+2}{k+1}\) ways. Give the initial black index for one representative per \(\theta T\)-cycle. Walking these cycles then recovers \(\lambda\) by the displayed formula. This proves the inventory.

For a direct instance, take each \(E_i=\{s_i,v_i\}\), let \(C\) exchange its two sites, and fix all non-hub sites in their respective \(S,U\) permutations. The original incidence graph is a double star joined by the central edge. Each planar marginal is a hub with subdivided spokes. For this template every cotree name already is a block name and every port-to-port segment has one black move. In particular the reverse registration gives actual singleton difference relations along the white clock, which normally generate the full free group. Gluing identical successful two-variable power diagrams by one port on each side still requires passing the same block quotient.

[Port traces, group ranks and reverse registration on the native template](verify_independent_folded_ports.py)

The same result holds without the dipole condition if, for each \(i\), the edges from \(E_i\) in the folded bipartite graph contain a path from the common black hub to the common white hub. Keep \(r=g\) and the central edge. Before choosing a tree gauge, give every folded edge from \(E_i\) the value \(Z_i\) in its black-to-white direction, and give the central edge value zero. The indicated path has odd length and alternates traversal directions, so its sum is exactly \(Z_i\). Returning on the central edge realizes that value on a based loop. These assignments therefore still give a surjection on the free folded graph group. Gauge the edges of any spanning tree to zero. The \(B\)-rows have unchanged sums under this gauge. Indeed each \(k\)-factor traverses \([k]\) forward and \([U^{-1}k]\) backward at their shared white end, while \(Bk=S^{-1}CU^{-1}k\) starts at the same black vertex where that factor ended. The port calculation and the inventory then apply verbatim.

In particular the path condition holds if each \(E_i\) consists of a black-rooted tree arm and a white-rooted tree arm in the original comparison tree, and some \(C\)-cycle contains an edge of each of those arms. The arm images are connected, share the folded edge corresponding to that cycle, and between them contain both distinguished hubs. Additional unmarked leaves, private vertices and extra mixed power words within those arms do not remove this quotient.
