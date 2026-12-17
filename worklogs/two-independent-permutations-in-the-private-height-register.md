# Two independently permuted lists in the private height register

Write the three block names of index \(i\) as \(A_i,Q_i,R_i\), with \(\pi\) taking them cyclically in that order. There are \(k\) indices, \(k\) odd. Each block still consists of three consecutive phases of \(K\). Choose a permutation \(\alpha\) of the indices and a partition into sets \(E,M\) with every cycle of \(\alpha\) meeting \(E\). Form a cyclic order \(X\) by concatenating the following triples, in increasing \(i\) modulo \(k\).
\[
\begin{array}{c|c}
 i\in E & R_i,Q_i,A_{\alpha i}\\
 i\in M & R_i,A_{\alpha i},Q_i
\end{array}
\]
Use as numerical block successor the permutation \(S\) given by \(S(b)=X(\pi^{-1}b)\). Thus the chronological composition of \(\pi\) and \(S\) is \(X\), as required for the exterior phase of the [private triple construction](the-height-ribbon-and-private-three-cycle-returns.md).

In fact \(S\) is a full cycle. From \(R_i\) with \(i\in M\) it goes immediately to \(R_{i+1}\). For \(i\in E\), let \(d\ge1\) be least with \(\alpha^d i\in E\). From \(R_i\) to \(R_{i+1}\) the intervening entries are
\[
 A_{\alpha i},A_{\alpha^2i},\ldots,A_{\alpha^di},
 Q_{\alpha^di},Q_{\alpha^{d-1}i},\ldots,Q_{\alpha i}.
\]
This follows successively from \(S(R_i)=X(Q_i)\), \(S(A_j)=X(R_j)\) and \(S(Q_j)=X(A_j)\). The stretches cover every \(A\) and \(Q\) once because every orbit meets \(E\).

Use this \(S\)-order to number the physical blocks. On their phases use the original \(V(b,f)=(\pi b,f-1)\), and choose the odd square root separately on each orbit of \(VF\). Its phase-zero square is \(X\). The phase-one and phase-two squares are still \(\pi\). The planar return calculation applies since the blocks of \(K\) are consecutive in the resulting numerical order.

Both private product batches on the fixed-site phases of \(FK^{-1}\) remain available. On the numerical disk each single-band height circuit for \(A_j\) runs between the corresponding sites \(A_j,Q_j\). These pairs are nested within each displayed stretch and separate between stretches, so all singleton circuits are compatible. The pairs of consecutive ports at a site have exactly the same signs and ordering as in the [height-ribbon trace](verify_private_triple_height_ribbon.py). The native relations give
\[
 h_{A_j}=1,\quad h_{Q_j}=x_j,\quad h_{R_j}=x_j^{-1}.
\]
On the exterior \(X\)-circle every triple now contributes \((x_i^{-1},x_i,1)\) or \((x_i^{-1},1,x_i)\). The whole product is 1 and the height prefixes lie at distance at most one from their root. Each private orbit still gives one involution. Thus the actual group is \(F_k* C_2^{*(2k+1)}\) after the private batches. Arbitrary subsets of unit relations on the free heights have the same group effect as in the [partial-height transfer](partial-height-fillings-retain-a-partial-permutation.md).

For \(k=2m+1\), take the even indices for \(E\), the odd for \(M\), and distinguish \(e_*=2m\). Choose independent bijections
\[
       \lambda:E\setminus\{e_*\}\longrightarrow M,\qquad
       \rho:E\longrightarrow E .
\]
Put \(\alpha i=\lambda i\), \(\alpha(\lambda i)=\rho i\) for \(i\ne e_*\) in \(E\), and \(\alpha e_*=\rho e_*\). The nonexceptional \(E\) stretches have precisely four interior blocks, whose \(Q\)-labels are \(\rho i,\lambda i\) in that order. The exceptional stretch has one \(Q\)-label. Thus the numerical positions of all three block types are fixed throughout this stock. The fully pinned [two-arm register](two-registered-arms-on-the-private-triple-sheets.md) matches the numerical site of each \(Q_j\) to the numerical site of \(R_j\); the earlier flag computation on phases one and two depends only on the private \(\pi\)-cycles. The \(R\)-sites occur in increasing order, so these contacts recover both \(\lambda\) and \(\rho\). This gives \(m!(m+1)!\) inputs before further caps, with bounded nesting depth for the private singleton circuits.

## A two-band path around a one-band cut

The following general observation is useful for testing further height caps. In an actual frontier disk \(U\), suppose a distinct band \(e_j\) has a source inside a private boundary interval \(I_j\) and an end outside every private interval. Let its oriented word be \(x_j\). Suppose two further ends in \(I_j\) straddle that source and run by distinct bands to an independent disk \(B_j\). Both read the same word from \(U\) to \(B_j\). Require the intervals, the paired bands and the intermediate disks to be distinct between indices. The two-band path through \(B_j\) has word 1. A narrow strip about this path can be added to \(U\) as an orientable band. Its two attachment ends are consecutive around the protected source when all other faces are ignored. Taking all such strips gives a disk with one hole per index. The selected source of \(e_j\) is on the \(j\)-th inner boundary circle, and all of the other selected ends are on the outer circle.

In this punctured disk there are simultaneous disjoint arcs joining each source to its prescribed end. One proof joins any prescribed inner and outer endpoint by a proper simple arc and cuts along it. This leaves a connected planar surface whose boundary contains all previously unused outer endpoints on its distinguished outer circle. Induction handles the other pairs. All loops of this punctured disk have trivial voltage, since it retracts to \(U\) with one zero-word path attached per hole. Using the original \(U\) framing, the new cap on \(e_j\) therefore reads \(x_j\). The same argument can be applied sequentially: cutting the one-band curve in \(U\) and reconnecting its split pieces by the two-band path leaves the local straddling interval for every unused index intact.

This proves compatibility for any diagram presenting these intervals. The tetrahedron count for a large family also needs the *material cost* of routing the arcs across the marked punctured disk. A disk collar can be coned between its old and new subdivisions. For a punctured disk, each inner hole has its own prescribed through-registration; a cone on the outer rim alone loses these registrations. Successive forest contractions can likewise introduce seams in the next large disk. The number of new nonzero-band crossings by itself does not bound those seams. The general construction above proves the factorial inventory and the private height relations; it does not assert a uniform material bound for the additional units.

[Two-list census and native checks](verify_two_permuted_private_height_lists.py)
