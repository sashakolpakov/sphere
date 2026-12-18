# Cutting the cubic returns on several clock cycles

For the [split cubic action of the flag mother](commutators-splitting-the-cubic-return-into-many-cycles.md), write \(K=d\), \(T=Q^{-1}P\), \(H=Q^{-1}K^{-1}Q\) and \(S=T^{-1}H\), using right actions. We compute the native group after cutting the \(T\)-cycles. A tree condition gives triviality with one cut per cycle. With two cuts the words can retain an arbitrary pairing in a presentation that provably gives the trivial group. The shortest factorizations impose a lower bound on the number of cycles in another return. It excludes both constructions at growing coefficient length.

## The exact reduction for any number of cuts

Take a set \(D\) containing the support of \(S\) and the distinguished site 0. Put \(U=DQ\), and suppose it meets each \(T\)-cycle. One can always add fixed sites of \(S\) to arrange this. On \(U\), let \(\phi\) be first return under \(T\) and \(\sigma=Q^{-1}SQ\) restricted to \(U\). Label an arc by its last site \(u\in U\); it runs from the site immediately following the previous mark through \(u\). Write \(h(u)\) for the label of the arc containing \(uQ^{-1}\). These arc labels refer to actual sites, so \(h\) is a function and need not be invertible.

Set \(j=iP\) in the ordinary row. Since \(iK^{-1}Q=iQH=jS\), it reads
\[
                     z_j z_{jP}=z_{jS}z_{jSQ}.
\]
At \(j=0\) omit the first factor, since \(0P=0\). For \(j\notin D\) the row identifies the letters at \(jQ\) and \(jP=jQT\). These are exactly the uncut clock edges. Contracting them is a Tietze elimination, leaving one generator \(x_u\) per arc. The remaining relations are
\[
                 x_{h(u)} x_{\phi(u)}
                    = x_{h(\sigma(u))} x_{\sigma(u)}
                    \qquad(u\in U),                                 \tag{1}
\]
with the first factor on the left omitted at \(u=0Q\). In particular \(h(0Q)=\phi(0Q)\) because \(0P=0\).

There is a numerical counterpart. Put \(R=KT^{-1}\), extend \(\sigma=Q^{-1}SQ\) to all sites, and write \(W=UQ\). With \(j=iP\) as above, we have
\[
     (jQT)Q=iT^{-1},\qquad (jSQ)Q=iK^{-1}.
\]
Hence \((\sigma^{-1}T)Q=QR\). Each arc of \(T\) on \(U\) maps under \(Q\) to an arc of \(R\) on \(W\) in its given order. The first return of \(R\) on \(W\) is the transport of \(\sigma^{-1}\phi\) under this same restriction of \(Q\). In particular every \(R\)-cycle hits \(W\).

## The cycle count forced by both shortest factorizations

Let \(L=b K c=f h_0 g\) be shortest, \(u=b^{-1}fb\), \(H=u h_0u^{-1}\), and \(T=u f^{-1}L\). Use \(c(\cdot)\) for the number of cycles and \(|\cdot|\) for transposition length. Every such action satisfies
\[
      c(K^{-1}T)\ \ge\ |K|+1,\qquad c(H^{-1}T)\ \ge\ |H|+1 .
\]
Indeed \(b^{-1}L=(b^{-1}f)b^{-1}(b^{-1}f)^{-1}T\). Inserting a conjugate of \(b^{-1}\) into a product changes its cycle count by at most \(|b|\). Shortness therefore gives
\[
 |K|+|b|+1=c(K^{-1}b^{-1}L)\le c(K^{-1}T)+|b|.
\]
For the other bound, conjugate \(f^{-1}L\) by \(u\) to get \(T u^{-1}\), with \(|u|=|f|\). Apply shortness in the same way. Because \(KT^{-1}\) has the same cycle count as \(K^{-1}T\), the return in the previous section satisfies
\[
                c(\sigma^{-1}\phi)\ge |K|+1 .
\]
Here the cycle count on the left is taken on \(U\). Also \(H^{-1}T=S^{-1}\), giving \(|S|+|K|\le n-1\) on \(n\) sites.

Passing also forces \(\langle\sigma,\phi\rangle\) transitive on \(U\), for any choice of cuts as above. In the ordinary abelianization, the row vectors of (1) sum to zero separately on every orbit: the first terms cancel by \(\sigma\) and the last terms by \(\phi,\sigma\). These disjoint dependencies give ordinary nullity at least the number of orbits. Changing one row can reduce nullity by at most one. The transitive permutation Euler inequality gives
\[
 c(T)+(|U|-|S|)+c(K^{-1}T)
    =c(\phi)+c(\sigma)+c(\sigma^{-1}\phi)\le |U|+2.
\]
It follows that \(|S|\ge c(T)+|K|-1\). Combining the two bounds proves
\[
                    \boxed{2|K|\le n-c(T)=|T|}.
\]
This also gives \(c(T)\le n/3+2\) since the [zero triple-sum character calculation](triples-in-the-opposite-conjugation-equation.md#the-range-in-which-the-marked-cycles-can-vary) gives \(|K|\ge n-1-a-b\) for \(a,b\) genuine triples of \(P,Q\), and \(a+b\le2n/3\). That character calculation uses the ordinary rows and a single shortened site, and applies without a full \(T\).

More precisely, put \(p=c(H^{-1}T)-|K|-1\), \(q=c(K^{-1}T)-|K|-1\), and let \(2g=|U|+2-c(\phi)-c(\sigma)-c(\sigma^{-1}\phi)\). On every pass these three nonnegative quantities satisfy
\[
                     p+q+2g=|T|-2|K|.
\]

## A tree joining two planar systems on every pass

In fact both cycle-count inequalities above are equalities on **every** pass, even if \(\langle P,Q\rangle\) has multiple orbits. The proof uses the fixed origin from the split cubic test.

First put \(J=\langle T,K,H\rangle\). For any binary function \(f\) constant on \(J\)-orbits, define
\[
           \lambda_i=f(iQ)-f(i)=f(iP)-f(i).
\]
The second equality holds since \(P=QT\). Summing along either triple, including fixed points with multiplicity three, gives zero. Also \(\lambda_{iK^{-1}}=\lambda_i\) by \(K^{-1}Q=QH\). Both pair sums in the ordinary row therefore equal \(-\lambda_i\), and \(\lambda_0=0\) since \(0P=0\). This solves the shortened row as well. Consequently on a pass every such function is invariant under \(Q\), so \(Q\) preserves each \(J\)-orbit individually, as does \(P\). If there were more than one \(J\)-orbit, assigning zero on the orbit of the origin and one on another whole orbit would itself give a nonzero solution to all the shortened equations. Hence \(J\) is transitive.

Let \(t=c(T)\), \(a=o(T,K)\) and \(b=o(T,H)\), where \(o\) denotes the number of joint orbits. The ordinary permutation Euler inequalities give
\[
       c(T)+c(K)+c(K^{-1}T)\le n+2a,\qquad
       c(T)+c(H)+c(H^{-1}T)\le n+2b .
\]
By the shortest-factor lower bounds, \(2a,2b\ge t+1\). Form a bipartite graph with the \((T,K)\)-orbits on one side, the \((T,H)\)-orbits on the other, and one edge per \(T\)-cycle joining the orbits containing it. It is connected by transitivity of \(J\), so \(a+b\le t+1\). Everything is therefore sharp:
\[
  a=b=(t+1)/2,\qquad
  c(K^{-1}T)=c(H^{-1}T)=|K|+1 .
\]
Both permutation maps \((K^{-1},T)\), \((H^{-1},T)\) are planar on every component, and their bipartite incidence graph of components is a tree. In the cut formula this sets \(p=q=0\) and yields \(2g=|T|-2|K|\).

The abstract triple \((T,K,H)\) up to simultaneous relabelling consequently admits an exponential code in \(n\), independently of the choice of the external clock. Root the component tree at a marked site and record each rooted planar permutation map with its two distinguished vertex colours. Use the order in a fixed rooted traversal to name its \(T\)-vertices. At each such vertex other than the parent attachment, record the child map attached there. The shared cyclic word is the same \(T\)-cycle in both maps; its alignment costs at most its length (or root the child map at its aligned first site). The sum of map edge counts is \(2n\), the sum of the shared cycle lengths is \(n\), and rooted plane maps and ordered trees each have an exponential inventory. The additional conjugating action \(Q\) is not determined by this code.

## Reconstruction from a third permutation

Use all the sites as cuts, so \(\phi=T\), \(h=Q^{-1}\) and \(\sigma=Q^{-1}SQ\). For fixed \(T,K,H\), **each numerical \(\sigma\) admits at most one passing \(Q\)**, including when \(T\) has several cycles. Here the sites and the distinguished origin are named.

Put \(M=KS\), \(M_1=H^{-1}\sigma\). Since \(H=Q^{-1}K^{-1}Q\), we have \(M_1=Q^{-1}MQ\). Also \(P=K^{-1}QS^{-1}\), so conjugating \(P\) by \(K\) gives \(QM^{-1}\). Expanding its cube and using \(Q^3=1\) gives
\[
       M_2=Q^{-1}M_1Q=(M M_1)^{-1}.
\]
On a pass the group \(\langle S,M_1\rangle\) is transitive. Indeed the ordinary rows (1) hold if labels agree along both pairs of arrows
\[
        \sigma(u)\longrightarrow T(u),\qquad
        h(u)\longrightarrow h(\sigma(u)).
\]
These arrows give respectively \(\sigma^{-1}T=M_1^{-1}S^{-1}\) and \(S\) on the label names. Set the component of \(h(0Q)\) to zero and set any other component to one in the additive group of order two. This also satisfies the shortened row, contradicting a pass. Therefore the source pair \((S,M_1)\) is transitive, and \(Q\) must carry this pair to \((\sigma,M_2)\). Starting at \(0Q=0T^{-1}\), simultaneous transport along the two generators recovers every entry of \(Q\).

The same connectivity bound gives \(c(M)\le n-2|K|\) on a pass. In fact the two edge permutations \(S,\sigma^{-1}T\) each have \(|K|+1\) cycles and their product is conjugate to \(M_1^{-1}\). Apply the connected permutation Euler inequality. In the saturated case \(2|K|=n-1\), this forces \(M\) full and the earlier bound forces \(T\) full. Then \(c(\sigma)+c(\sigma^{-1}T)=n+1\): \(\sigma\) is a noncrossing prefix of the specified cycle \(T\). Thus even when the split coefficients vary, the entire saturated sector has an exponential upper bound. Each shortest factorization of the fixed external cycle has at most \(4^{2n}\) choices; after specifying the two of them, there are at most \(4^n\) possibilities for \(\sigma\), and the inverse above has no choice of alignment.

More generally, put \(d=n-1-2|K|=c(T)-1+2g\) on a pass. The number of passing split inputs at fixed \(n,d\) is at most
\[
                         C^n(d+1)!
\]
for an absolute \(C\). To see this, first record the two shortest factorizations as above, determining the numerical \(T,K,H\). The pair \((\sigma^{-1},T)\) is a connected bipartite permutation map of genus \(g\) with \(n\) edges. Its rooted, unlabelled inventory is at most \(C_0^n(4g-1)!!\), with \((-1)!!=1\). Indeed, delete the edges of a dual spanning tree, leaving a connected one-face map. Keep a primal spanning tree of that map; precisely \(2g\) edges remain outside it. Record the rooted plane tree, the ordered locations of \(4g\) extra ends in its vertex rotations, and their matching. The locations cost exponentially many choices by stars and bars, counting also the rooted single-vertex case. This restores the one-face map. In its face, the deleted dual edges form disjoint arcs, encoded by their endpoint locations and a noncrossing matching with exponential inventory. Root locations and the two vertex colours cost at most exponentially many choices. This proves the inventory by constructing a code for every map.

To register this map on the specified \(T\), biject its \(t=c(T)\) distinguished-colour vertices to numerical cycles of matching lengths. There are at most \(t!\) choices, followed by at most the product of cycle lengths for their cyclic alignments. The latter is at most exponential in \(n\). The inverse then recovers \(Q\). Finally \((4g-1)!!\le 2^{2g}(2g)!\) and \(t!(2g)!\le(t+2g)!=(d+1)!\). In particular, allowing an arbitrary number of split return cycles still gives an exponential bound whenever \(d=O(n/\log n)\). This leaves room for superexponential registrations when \(d\) is larger.

## Two spanning trees for the group presentation

For arbitrary cuts as in (1), introduce one generator \(t_u\) per mark and write
\[
       t_u=x_{\phi(u)} x_{\sigma(u)}^{-1}
          =x_{h(u)}^{-1} x_{h(\sigma(u))}.
\]
Only at \(u=0Q\), replace the initial \(h(u)\) on the right by a new vertex \(*\) with \(x_*=1\). Draw the first edge from \(\sigma(u)\) to \(\phi(u)\) and the second from \(h(u)\) (or \(*\)) to \(h(\sigma(u))\). The first set forms circuits of \(\tau=\sigma^{-1}\phi\). The second is the image of the circuits of \(\sigma\) under \(h\); one of those circuits has been opened at \(*\). Repeated endpoints and loops cause no change in the following argument. The combined edge graph on \(U\cup\{*\}\) must be connected on a pass: setting all \(t_u=1\) gives a free quotient on its components other than the component of \(*\).

Remove one edge occurrence on each complete circuit, replacing its edge equation by the relation on its \(t\)-labels around that circuit. For a first circuit take the product in reverse traversal order, and for a second circuit take it in traversal order, as dictated by the two displayed products. In each circuit this replacement is reversible by the other edge equations on the now open path. It preserves connectivity of the combined graph. There is one relation per circuit of \(\tau\) and one per circuit of \(\sigma\) other than the broken one. Form a bipartite graph on these two sets of circuits, keeping the broken circuit as a vertex, and for each mark connect the two circuits carrying its two edge occurrences. This graph is connected by transitivity of \(\langle\tau,\sigma\rangle=\langle\phi,\sigma\rangle\) (mark \(u\) occurs in the first circuit of \(\sigma(u)\) and second circuit of \(u\)). Root a spanning tree at the broken circuit. Working upward, solve each nonroot circuit relation for the letter on its parent edge. Each such letter occurs once there and has no occurrence in any earlier child subtree. This removes all pure circuit relations. A spanning tree of the remaining label-vertex graph, rooted at \(*\), then eliminates all \(x\)-letters.

On a pass the resulting ordinary presentation has the same number of generators and relations, namely
\[
       |U|+1-c(\sigma)-c(\tau)
       = c(T)-1+2g = n-1-2|K|.
\]
In the first equality use the Euler identity for \((\sigma,\phi)\); in the second use the split coefficient tree. This reduction also supplies a sufficient group test when \(2|K|=n-1\): if the two graphs required for the eliminations are connected and the indicated cycle counts hold, the presentation eliminates completely. This test addresses the native ordinary group; the split realization also has the separate full-cycle requirement.

## One cut per cycle

Suppose \(U\) is a transversal and \(S\) is a single cycle on \(D\). Thus \(\phi=1\). Suppose that the arrows \(u\mapsto h(u)\) give a rooted tree with a loop at the root \(0Q\). This condition can always be arranged at the level of the group test when \(\langle T,Q\rangle\) is transitive. On the \(T\)-cycles draw the arrows from the cycle of \(j\) to the cycle of \(jQ\). The resulting directed graph is connected and each vertex has equal indegree and outdegree, so it is strongly connected. Take one incoming arrow for every nonroot vertex along a spanning tree directed away from the root, and use \(j=0\) for the root loop. Their sources give \(D\); an arbitrary full order on \(D\) can now be tried for \(S\).

The unshortened rows equate all products \(x_{h(u)}x_u\) around the cycle \(\sigma\). Removing just the root comparison leaves those products equal along a spanning path of that cycle. The shortened row gives \(x_{0Q}=x_{0Q}^2\). Induction from the root now kills every generator. The same conclusion holds for the single-site cycle.

For fixed numerical \(T,K,H\), and with \(D\) supplied if necessary, the entire one-cut tree family has only exponentially many different \(Q\). Record \(U,W\) as two bitmaps. The permutation \(R=KT^{-1}\) is full because \(\sigma^{-1}T\) joins the cycles of \(T\) at a transversal using one full cycle. Its first return on \(W\) is transported from \(S^{-1}\) on \(D\) by \(d\mapsto dQ^2\). One cyclic alignment therefore gives the entire latter map. At the root \(0Q=0T^{-1}\), and its \(Q\)-image is known from the alignment. Knowing \(Q\) at the last mark of an arc gives it on the whole arc by tracing backwards along \(T\) and \(R\). Here each arc is a whole \(T\)-cycle. Whenever a recovered cycle contains \(d\in D\), we know its child mark \(dQ\) and that mark's image \(dQ^2\). Propagating down the specified tree completes the table. In the full split test the two shortest factorizations themselves cost only exponentially many choices: each consists of two successive noncrossing prefixes and a forced complement, and a prefix of a permutation is noncrossing separately on its cycles. The cycle-count bound gives the stronger necessary condition \(K=1\) here, since \(R\) is full.

## Two cuts and a signed pairing

Suppose \(\phi\) and \(\sigma\) are fixed-point-free involutions whose paired edges give one alternating circuit. Write its sites in the order for which
\[
      \phi=(a_i\ b_i)_{i\bmod r},\qquad
      \sigma=(b_i\ a_{i+1})_{i\bmod r}.
\]
For each \(i\) assume \(h\) carries \(a_{i+1},b_i\) to the two sites of the pair \(a_{\pi(i)},b_{\pi(i)}\), in this order if \(\epsilon_i=1\) and in the opposite order if \(\epsilon_i=-1\). Here \(\pi\) can be any permutation. A direct sufficient arrangement for this matching of pairs is two marks \(U\) per \(T\)-cycle, one site of \(D\) in each of its two arcs, with \(S\) exchanging those two sites on every cycle.

**If \(\sum_i\epsilon_i=1\) or \(-1\), (1) presents the trivial group.** At the two rows of the \(i\)th pair, before shortening, one has
\[
  x_{a_{i+1}} x_{a_i}^{-1}
    =x_{h(a_{i+1})}^{-1}x_{h(b_i)}
    =x_{b_{i+1}}x_{b_i}^{-1}.
\]
Omit the pair containing the shortened row for this first comparison. The remaining path still shows that \(x_{a_i}^{-1}x_{b_i}=w\) is independent of \(i\). On every pair, including the exceptional pair, at least one intact row then gives
\[
           x_{a_{i+1}}=w^{\epsilon_i}x_{a_i}.
\]
Indeed the letters evaluated at \(\pi(i)\) cancel in their original order. Following the whole circuit gives \(w^{\sum_i\epsilon_i}=1\). The exponent hypothesis kills \(w\) and makes all letters equal. The shortened row kills their common value. This argument imposes no ordering condition on \(\pi\) at the word level. In this sector \(R\) has exactly two cycles, by the first-return calculation. Consequently the shortest factorizations give \(|K|\le1\). More generally, if the two matchings have \(c\) alternating components, their product has \(2c\) cycles and \(2c\ge |K|+1\). But ordinary nullity one forces their joint action connected, even if the function \(h\) is arbitrary. Thus two cuts per cycle together with a matching on the cuts always gives \(|K|\le1\) on a pass.

The existing [seven-residue construction with linearly many cycles](linearly-many-product-cycles-in-passing-cubic-actions.md) uses a different distribution. There \(T^{-1}H\) induces \((1\ 2)(3\ 4\ 5\ 6)\) on residues and fixes residue zero, with transport \(\ell^{-1}I\) there. Thus for \(D=\operatorname{supp}(S)\cup\{0\}\), every short triple of \(T\) has all three sites in \(U\), every fixed point has its one site there, and the large cycle has at least \(2m\) cuts. Its six local eliminations identify further letters after the initial arc contractions.

[Ordered-word, numerical first-return, and multiple-cut checks](verify_cut_cubic_returns.py)
