# Masking a successor in the interval-pivot presentation

Use the three banks and left compositions of [the interval-pivot reduction](two-tree-returns-and-interval-pivots-in-the-double-matching-mother.md). Write $n$ for their common size, $S$ for a subset of the inner names, and $U=S^c$. Replace the successor $t$ by

$$t'=t\prod_{i\in S}(B_{\psi i},D_i).$$

The first two plane pairs stay connected and planar if $\psi^{-1},f\le\lambda$, where $f=v\rho^{-1}$. Indeed the comparison of $q$ and $t^{-1}pt$ has one hub on the latter shore and one leaf from each $p$-fixed site. Each $q$ triple has precisely one leaf and two hub ports. The switch exchanges the leaf and one hub port in its triple. After deleting the leaf, the rotation on the two surviving ports is unchanged.

Write $a_i,b_i,d_i$ for the site letters and $x_i=b_i^{-1}d_i$. The unchanged $A$ row gives $a_i=d_i b_{\rho i}^{-1}d_{\lambda\rho i}$. At an unswitched $D$ row, $b_{\psi i}=d_i x_{vi}$, and at a switched one $b_{\psi i}=d_i$. In the latter case the corresponding $B_{\psi i}$ row changes from $a_i=b_{\psi i}$ to $a_i=b_{\psi i}x_{vi}$. Thus $a_i=d_i x_{vi}$ still holds everywhere. Eliminating the $a$'s gives exactly

$$d_{\lambda i}=d_i x_i^{-1}x_{fi},\qquad
  d_{\psi i}=d_i x_{vi}^{[i\in U]}x_{\psi i}.$$

With $f$ rotating intervals of $\lambda$ as in the previous reduction, the equations on the interval representatives $z$ and the remaining $x$'s are $x_i x_{vi}^{[i\in U]}=z_{I(i)} z_{I(\psi i)}^{-1}$. In particular, with $\psi=1$ and $S$ meeting every $v$-cycle the group is trivial for **any** $f\le\lambda$, even if its cycles are nested. The second transport gives $x_i x_{vi}^{[i\in U]}=1$ directly, so backwards propagation kills every $x$, and the first transport makes all $d$ equal to the pin.

## Exact remaining distance

Write $\operatorname{ret}_P(D)$ for first return on $D$, extended by the identity outside $D$. Put

$$X=v^{-1}\psi,\qquad Y=\psi^{-1}\rho v,\qquad
  Z=\operatorname{ret}_X(U)\operatorname{ret}_Y(S).$$

Let $u$ count $Y$-cycles disjoint from $S$, and $h$ count $X$-cycles contained in $S$. On any finite-group stock the final plane pair can be obtained by some $\alpha$ if and only if

$$                         |Z^{-1}\lambda\rho|=u+h-1. \tag{1}$$

Here $|P|=n-c(P)$. To prove this, $t'q^{-1}$ has $u$ cycles disjoint from $A$ and first return $\alpha\psi\operatorname{ret}_Y(S)$ on $A$. From a selected $A_i$ its path follows the old $B,D$ return from $B_{\psi i}$ to the next selected $B_{\psi j}$, then enters $A_{\alpha\psi j}$. At an unselected $A_i$ it goes straight to $A_{\alpha\psi i}$.

For $t'^{-1}p^{-1}$, any cycle missing $A$ consists entirely of $B$ sites, since all $D$ sites jump to $A$. Before returning via a $D$ site, the path on $B$ follows $\psi v^{-1}$ as long as its image belongs to $\psi S$. Thus there are $h$ internal cycles, and the first return on $A$ is $\rho^{-1}\lambda^{-1}\operatorname{ret}_X(U)\psi^{-1}\alpha^{-1}$.

For permutations $P,Q$ of $n$ names, the maximum of $c(\alpha P)+c(Q\alpha^{-1})$ over $\alpha$ is $n+c(QP)$ by transposition distance, attained at $\alpha=P^{-1}$. Here the maximum cycle sum including internal returns is $u+h+2n-|Z^{-1}\lambda\rho|$. The required sum is $2n+1$. Finiteness ensures the final pair is connected for *every* $\alpha$: in the [matched potential presentation](double-quadrangulations-and-the-two-wheel-pairing-systems.md), setting all potentials on the first shore to one gives an independent generator on every orbit of the second rotation with the matching except the pin orbit. The first two numerical pairs and the square group are independent of $\alpha$. Thus connected Euler bounds the maximum by $2n+1$, proving (1).

## Eliminating the free full clock

Take $\psi=1$ and $S$ meeting every $v$-cycle, so finiteness already holds. Fix $f,v,S$ but allow any full $\lambda$ with $f\le\lambda$, and set $R=vZ^{-1}$. The exact criterion for existence of a full clock and a passing $\alpha$ is

$$                 c(f)+c(R)+u+h=n+2o(f,R),                     \tag{2}$$

where $o$ counts joint orbits. Indeed $K=\lambda f^{-1}$ must join the $f$-cycles by $c(f)-1$ transpositions. In such a factorization at least $o(f,R)-1$ transpositions join different current $R$-cycles: they must join the initially separate common orbits, and the first such joins necessarily merge cycles. Thus

$$\min |RK|=|R|-c(f)+1+2(o(f,R)-1).$$

For attainment, inside each common orbit join its $f$-cycles by a tree of adjacent pairs of sites from the cyclic $R$ lists. This is possible since the quotient of those adjacency edges on the $f$-cycles is connected. These chosen transpositions can all split $R$: on each $R$ cycle they are a proper subset of its cyclic adjacencies since they project to a forest. Order the edges of each consecutive run to cut off its sites successively. Every transposition simultaneously joins different $f$-cycles because the chosen edges project to a forest. Finally join the common orbits by a tree; each such transposition joins two remaining $R$-cycles. On the $f$ side this yields a full product, with $K$ shortest. Left or right multiplication on the $R$ side gives the same minimum, by reversing the split order if needed: one may track partial products $R K_j$ and $f^{-1}K_j$ by right multiplication; $f^{-1}$ has exactly the original $f$-cycles. The resulting $K$ connects the $f$-cycles by a tree so $Kf$ also has one cycle. Since $|Z^{-1}\lambda\rho|=|R K|$, (1) gives (2).

The numerical minimum (2) also applies with arbitrary $\psi^{-1}\le f$ and $S$ meeting every $v$-cycle, using the general $X,Y,Z,R$ above. In this case every full $\lambda$ above $f$ is above $\psi^{-1}$. The group remains trivial for each such $\lambda$. Indeed on the $\lambda$-interval strictly between $i$ and $fi$, complete $f$-blocks occur in noncrossing order. Their product of letters $x_j^{-1}x_{fj}$ is the identity, by first telescoping the innermost blocks. Hence $d_{fi}=d_{\lambda i}=d_i x_i^{-1}x_{fi}$, including a singleton $f$-cycle (where one may go once around $\lambda$). On each $f$-cycle the expression $d_i x_i^{-1}$ is constant. As $\psi$ preserves these cycles, the second transport reduces to $x_i x_{vi}^{[i\in U]}=1$. The same telescoping around all of $\lambda$ permits reconstruction of $d$ from any such $x$ and its pin.

Return now to $\psi=1$. There is an equivalent local test. Form the two rotations

$$
 B'=\operatorname{ret}_Y(S)^{-1}Y,\qquad
 A'=X\operatorname{ret}_X(U)^{-1}.
$$

An orbit of $B'$ is a $Y$-segment starting at a site of $S$ and continuing through consecutive $U$ sites, or a whole $Y$-cycle in $U$. An orbit of $A'$ is a $v$-segment starting at a site of $U$ and continuing through consecutive $S$ sites, or a whole $v$-cycle in $S$ (the rotation runs backwards along the segment). In their bipartite incidence graph orient an $S$ edge out of its $B'$ vertex and a $U$ edge out of its $A'$ vertex. Each vertex has outdegree at most one. The $u+h$ sinks account for exactly $u+h$ tree components. All other components have a unique undirected circuit. A tree has one cycle of the product of its rotations and a connected unicyclic graph has two, by deleting pendant edges and then following the two sides of the circuit. This includes a two-edge circuit. Now $B'A'$ is cyclically conjugate to $f^{-1}R$ since $YX=f^{-1}v$. Thus, writing $d$ for the number of unicyclic components, $c(f^{-1}R)=u+h+2d$. Permutation Euler gives

$$c(f)+c(R)+c(f^{-1}R)\le n+2o(f,R).$$

Consequently (2) holds precisely when the directed graph is a forest and $(f,R)$ is planar on every component.

## The successor cannot permute the planar components of a pass

Give each joint orbit of $f,R$ a distinct integer and denote the value at site $i$ by $z_i$. Put

$$\delta_i=z_{vi}-z_i=z_{Zi}-z_i,\qquad
  e_i=\delta_{vi}+[i\in U]\delta_i.$$

The first identity uses $v=RZ$. Also $z_{Yi}=z_{v^2i}$ since $Y=f^{-1}v^2$. In a $v$-segment starting at $u_0\in U$, let $u_1$ be the next $U$ site. The sum of the $e$'s is $z_{vu_1}-z_{u_0}=0$ since $Zu_1=u_0$. A whole $v$-cycle inside $S$ also has sum zero. In a $Y$-segment from $s_0\in S$ up to the next $s_1\in S$ (exclusive), summation gives $z_{s_1}-z_{v s_0}=0$ since $Zs_0=s_1$. A whole $Y$-cycle in $U$ again telescopes. Thus the incident edge values $e_i$ sum to zero at every vertex in the graph of the preceding section. On a forest successive leaves give $e_i=0$ everywhere. In particular $\delta_{vi}=0$ on $S$ and $\delta_{vi}=-\delta_i$ on $U$. As every $v$-cycle meets $S$, all $\delta$ vanish. Therefore $v$ preserves every joint orbit of $f,R$. Arbitrary joins between these components cannot register an additional permutation carried between them by $v$.

[Checks of both first returns, the optimal clock distance, forest Euler and component preservation](verify_permuted_square_rows.py)
