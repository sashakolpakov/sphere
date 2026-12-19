# Reordering intervals at fixed sites of a single cubic clock

Let \(M\) be a partial matching and \(L\) a full numerical cycle. Use left function composition and put
\[
  Z=ML,\qquad Y=LML^{-1},\qquad W=YZ .
\]
A passing chart here has a trivial native group and satisfies \(c(Y)+c(Z)+c(W)=n+2\), where \(n\) is the number of sites and \(c\) counts cycles including singletons. Cut the clock immediately **after** any nonempty subset of the fixed sites of \(M\). The result below permits any positive number of resulting intervals per matching component.

If the matching connects all \(t\) intervals, **at most \(4^t\) external cyclic orders** can give a passing chart, even with every interval individually named and all interior data fixed. For a disconnected matching the general result is a tree description with one edge per cycle of an explicit permutation. With two intervals per matching component, every matched pair of intervals must belong to at least one of two noncrossing matchings of the external circle.

## The open interval convention

Write the intervals as nonempty linear lists \(I_j\), \(1\le j\le t\). Their last sites \(e_j\) are fixed by \(M\). Consecutive cuts may produce a one-site list. For any permutation \(\lambda\) of the lists, let \(L_\lambda\) go to the next site inside a list and take \(e_j\) to the first site of \(I_{\lambda j}\). A full cycle \(\lambda\) gives one clock. Other permutations will be used as tests. Write \(L_1\) for the closure that sends each last site to the first site of its own list, and \(\widehat\lambda\) for the permutation of the last sites with the prescribed action \(e_j\mapsto e_{\lambda j}\), extended by the identity. Then
\[
 L_\lambda=L_1\widehat\lambda,\qquad
 Y=L_\lambda M L_\lambda^{-1}=L_1 M L_1^{-1}.
\]
Indeed \(\widehat\lambda\) permutes sites fixed by \(M\). Equivalently, both successors of each nonfixed pair of \(M\) are internal successors, independent of the external order. The first site of an interval can itself be matched. No fixed site is required at the beginning.

It follows that \(Z_\lambda=Z_1\widehat\lambda\) and \(W_\lambda=W_1\widehat\lambda\), with \(Z_1=ML_1,\ W_1=YZ_1\). On the \(t\) last sites, let \(P,Q\) be the first returns of \(Z_1,W_1\), respectively. Join two intervals when an \(M\)-pair has one end in each. Call each connected component of this graph a tile, including isolated intervals. The permutations \(P,Q\) preserve the tiles. Write \(m\) for the number of tiles. On tile \(g\) let \(P_g,Q_g\) denote their restrictions, let \(t_g\) be its number of intervals, and let \(k_g\) be its number of transpositions of \(M\), including pairs internal to an interval. Let \(a_g\) count the cycles of \(Z_1\) and \(W_1\) there that do not meet any last site.

For every closure, the first returns are \(P\lambda,Q\lambda\). From \(e_j\) the first step is the old step out of \(e_{\lambda j}\), and all subsequent steps before the next last site are unchanged. All cycles missing the last sites persist. Thus
\[
 c(Z_\lambda)+c(W_\lambda)=\sum_g a_g+c(P\lambda)+c(Q\lambda).       \tag{1}
\]

## A separate test for each tile

For any permutation \(L\), including a closure with several cycles, \(L^2=YLZ\). The native group has one word \(x_i x_{Li}=x_{Zi}\) per site. In the variables \(s_i=x_{L^{-1}i}\) its words become \(s_i s_{Li}=s_{LMi}\). A fixed point of \(M\) gives \(s_i=1\). The two equations of a nonfixed pair imply \(s_{Mi}=s_i^{-1}\) and reduce to a single equation from either end. This is the [signed matching presentation](an-involution-and-short-cycles-in-the-universal-twisted-square.md). Only successors of nonfixed sites occur in the retained equations, so these words are independent of \(\lambda\). Each uses letters in just one tile. The native group is therefore the free product of the tile groups. If one chart passes, each tile group is trivial in **every** closure.

Triviality alone implies that \(L\) preserves the coefficient orbits of \(\langle Y,Z\rangle\). For any rational function \(v\) constant on these orbits, set \(x_i=v(Li)-v(i)\). This satisfies every additive word since \(L^2=YLZ\). Triviality forces all differences to vanish. As \(M=ZL^{-1}\), the coefficient orbits then coincide with the \(\langle L,M\rangle\)-orbits. Within a single tile the latter action is transitive for any closure of its intervals. Every interval lies in one \(L\)-orbit and the edges of \(M\) connect the intervals.

Put \(D_g=Q_gP_g^{-1}\), and \(D=QP^{-1}\). Close tile \(g\) alone using \(\lambda_g=P_g^{-1}\). Its first returns are the identity and \(D_g\). The transitive permutation Euler inequality gives \(c(Y)+c(Z)+c(W)\le n_g+2\) on its \(n_g\) sites. Since \(c(Y)=n_g-k_g\), this proves
\[
         a_g+t_g+c(D_g)\ \le\ k_g+2.                                \tag{2}
\]
This test does not require the separate closure to have one clock or to satisfy equality in advance.

## The tree and the connected-case bound

Suppose now that \(\lambda\) is a full cycle giving a passing chart. Set \(U=P\lambda,\ V=Q\lambda\), so \(VU^{-1}=D\). Let \(o\) be the number of \(\langle U,V\rangle\)-orbits on the intervals. The Euler equality of the chart and (1) give
\[
 c(U)+c(V)=2+\sum_g(k_g-a_g)
              \ \ge\ t+c(D)-2(m-1)
\]
by (2). On the interval set the ordinary permutation Euler bound gives \(c(U)+c(V)+c(D)\le t+2o\). Together these imply \(o\ge c(D)-m+1\).

Form a bipartite graph on the \(m\) tiles and the \(o\) orbits, with one edge for each \(D\)-cycle. Its ends are the tile and orbit containing that cycle. This graph is connected because a union of its connected components is preserved by \(P\) on the tile side and by \(U\) on the orbit side, hence by the full cycle \(P^{-1}U=\lambda\). Therefore \(c(D)\ge m+o-1\). Equality throughout gives all three conclusions below.

* Every tile satisfies equality in (2).
* The pair \(U,V\) attains permutation Euler equality on every orbit.
* The bipartite graph along the \(D\)-cycles is a tree.

Conversely, for trivial tile groups and a full external cycle, these three conditions imply the coefficient Euler equality by the same identities. Coefficient transitivity follows from triviality and transitivity of \(L_\lambda\).

For one tile, the tree forces each \(D\)-cycle to be its own \(\langle U,V\rangle\)-orbit. On such a cycle of length \(r\),
\[
        c(U)+c(DU)=r+1
\]
with both counts restricted to that cycle. Thus \(U\) is a noncrossing permutation in the given \(D^{-1}\) cyclic order. Equivalently, \(U\) is a prefix of \(D^{-1}\) in transposition length. There are at most \(4^r\) possibilities. Multiplying over the named cycles and recovering \(\lambda=P^{-1}U\) proves the bound \(4^t\).

For several tiles the tree also gives an encoding up to relabelling. Supply the tile records and the anonymous plane permutation pairs \(U,V\) on the orbit vertices. Root the tree, distinguish the parent \(D\)-cycle on each new record, and describe its children in the local order of its other \(D\)-cycles under a fixed canonical numbering of the record. Each attachment requires just the phase between corresponding \(D\)-cycles of equal length. This reconstructs \(P,Q,U\) on the same intervals and hence the external order. The ordering of children, parent marks, and phases cost at most exponentially many choices in the total size **once the vertex records are supplied in traversal order**. Plane permutation pairs themselves have an exponential encoding by rooted plane maps. In particular a bounded collection of bounded-size tile types has at most exponential total inventory. Distinct large tile records still have to be counted.

## The two-interval case

Suppose every tile consists of two intervals. Each of \(P_g,Q_g\) either fixes or exchanges them. Let \(\epsilon_g,\eta_g\in\{0,1\}\) be their exchange indicators. Closing tile \(g\) alone with its two intervals on one clock gives
\[
                       a_g+\epsilon_g+\eta_g\le k_g .
\]
On the global circle \(P,Q\) are two partial matchings, so
\(c(P\lambda)\le1+\sum\epsilon_g\) and \(c(Q\lambda)\le1+\sum\eta_g\). Global equality in (1) forces equality in both bounds and in each tile bound. Thus the exchanged pairs in \(P\) and in \(Q\) are each noncrossing in the \(\lambda\) circle. If both indicators were zero in a tile we would have \(a_g=k_g\), contradicting (2), since then \(t_g=c(D_g)=2\). Every paired set of intervals is therefore visible in at least one of the two noncrossing matchings. This gives an exponential bound on the coarse pairings in a fixed interval order independently of the interior sizes.

The verifier checks the native presentations and compares passing and failing orders for a connected four-interval tile, a disconnected assembly containing a singleton interval, and three two-interval tiles realizing all three possible exchange types. [Interval reordering checks](verify_reordering_intervals.py)
