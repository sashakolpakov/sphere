# Component cuts in a relative involution of the cubic mother

Use the [several-orbit formulation](counting-cubic-extensions-with-several-coefficient-orbits.md) for the cubic mother. Permutations act on the left. Fix $Y^2=1,Z$ on $n$ names. Write $[i]$ for the orbit of $i$ under $\langle Y,Z\rangle$ and $b$ for the number of these coefficient components. Suppose
$$
 Q^2=YQZ,\qquad K^2=YKZ,\qquad K=Q\pi,\qquad \pi^2=1,\qquad
 \langle K,Z\rangle\ \text{transitive}.
$$
For any permutation $P$ use the binary matrix
$$
                    (T_P u)_i=u_i+u_{Pi}+u_{Zi}.
$$
Our rank hypothesis is that $T_Q$ is invertible. This holds, for instance, when $Q$ is a disjoint union of passing single-component extensions. We impose **no rank test on $K$**. In the several-orbit group test one would allow $b-1$ independent binary characters before pinning a tree.

We prove two restrictions on mixing components.

* A binary matrix with one row per active circuit or path of one type has rank $b-1$. If $k$ is the excess of its **nonzero** rows over $b-1$, deleting at most $4k$ components leaves a graph assembled from cliques of size at most four along a tree. For components of bounded size $D$ the number of simultaneous conjugacy classes is at most $\exp(O_D(n+k\log(2n)))$.
* Suppose $A=Z^{-1}Q$ has no fixed points, every component has size at most eight and each satisfies the coefficient cycle equality. Then $b=1$. In particular, arbitrarily many copies of the [passing eight-site example](relative-involutions-over-a-passing-cubic-extension.md#an-active-eight-site-circuit-can-also-pass) cannot be linked by any relative involution. There is no assumption that the involution permutes copies as blocks.

## The cut matrix

For any binary colouring $f$ of the $b$ components, $w_i=f([i])+f([Qi])$ lies in $\ker T_Q$ by $Q^2=YQZ$. Thus $[Qi]=[i]$ for every $i$. The orbits of $\langle Q,Z\rangle=\langle A,Z\rangle$ agree with the coefficient components since $Y=Q^2 Z^{-1}Q^{-1}$.

As in the [relative equation](relative-involutions-over-a-passing-cubic-extension.md), put $C=Z^{-1}\pi Z$. Then $A,C$ are involutions,
$$
             \pi=(AC)^2,\qquad A\pi=CAC,\qquad CA=A\pi C,
$$
and $\pi$ commutes with $A,C$. The moving set of $\pi$ is a union of alternating orbits of $A,C$ of the following three types.

* There are $h$ paths on four sites with $C$ fixing the ends.
* There are $a$ paths on four sites with $A$ fixing the ends.
* There are $t$ circuits on eight sites.

The action of $\pi$ reverses each active path and exchanges antipodes on each active circuit. Let $B$ be the simple graph on coefficient components with an edge for every pair of distinct components joined by $\pi$. Using $K$ or $C$ gives the same graph since $Q,Z$ preserve each component. It is connected by transitivity. The set $S_j$ of components meeting any one active orbit $j$ forms a clique in $B$. Indeed, on an $a$ path the two middle sites form one $A$-pair, and the $C$ edges and outer $\pi$ pair give the triangle. On a circuit the four $A$-pairs are joined in cyclic order by $C$ and across the diagonals by $\pi$. An $h$ path has only two $A$-pairs.

Use one row $d_j$ on component colours per $a$ path and per circuit. On an $a$ path take the sum of the two endpoint colours. On a circuit take the sum of the four $A$-pair colours, once per pair even when components repeat. Define
$$
          u_i=f([i])+f([\pi i]),\qquad v_i=u_{Zi}=f([i])+f([Ci]).
$$
Here $u\in\ker T_K$ by the square equation and $[Ki]=[\pi i]$. The vector $v$ is constant on $C$-pairs. Since $A$ stays within components and $CA=A\pi C$,
$$
              (T_Q u)_i=u_i+v_i+v_{Ai}=u_i+u_{Ci}.                  \tag{1}
$$
On each $a$ path and circuit the right side equals $d_j(f)$ throughout. On an $h$ path the two $A$-pair colours each occur twice and $u$ is constant on the path. All remaining sites are fixed by $\pi$ in whole $A,C$ orbits. Thus the right side vanishes on both of these remaining types.

It follows that $\ker(d_j)_j$ consists exactly of the constant colours. Indeed, vanishing of all rows implies $u=0$ by invertibility, and then $f$ is constant on the connected graph $B$. Hence
$$
               \operatorname{rank}(d_j)_j=b-1,\qquad a+t\ge b-1.     \tag{2}
$$

## Localizing the cuts

Choose $b-1$ basis rows. For each nonzero row outside the basis delete all vertices of $S_j$ from $B$. Write $E$ for the union of the deleted vertices, so $|E|\le4k$. Identically zero rows require no deletions.

For each basis row $j$ take the colouring whose values on the basis are one at $j$ and zero elsewhere, fixing the colour of one root to zero. These colourings separate every two vertices, since they form a basis of the colourings modulo constants. For the colouring belonging to $j$, equation (1) vanishes outside the components in $E\cup S_j$. The inverse of $T_Q$ acts separately in each component. Thus $u$ vanishes on every component outside $E\cup S_j$. In the induced graph $B-E$ **both endpoints of every edge crossing this cut lie in the clique $S_j-E$**.

Here is a direct tree representation of any graph with these separating cuts. The same property holds on every induced subgraph by intersecting the cliques with it. Every clique has size at most four, since a nonconstant cut of a clique involves every vertex of that clique. We construct a tree of bags, each a clique, containing every clique in some bag and with the bags containing any vertex forming a connected subtree.

A clique needs one bag. For a disconnected graph join the trees on its connected components by arbitrary tree edges. Otherwise choose a cut separating two vertices, with the crossing edges contained in a clique $S$. If both sides have vertices outside $S$, recurse on each side enlarged by $S$, then join two bags containing $S$, one from each tree. No clique uses vertices outside $S$ on both sides. If one side is contained in $S$, it has no neighbours outside $S$. Recurse on the other side and attach the bag $S$ to a bag containing its intersection with that side. This proves the assertion by induction.

Contract adjacent bags when one contains the other, keeping the larger. In a rooted tree every nonroot bag now introduces a vertex absent from its parent. Each vertex is introduced just once, so at most $b$ bags suffice. An ordered rooted tree, at most four slots per bag and a partial bijection of slots along each tree edge describe the graph up to isomorphism. Identify matched slots and add the clique of each bag. The tree has an encoding by its contour and the remaining choices cost a constant per bag. Hence there are $\exp(O(b))$ possible graphs $B-E$ up to isomorphism, including the empty graph.

For components of size at most $D$, choose a representative of this graph, append $|E|$ numbered exceptional vertices and give each vertex its local permutations $Y,Z,Q$. This costs $\exp(O_D(n))$ choices. Specify the $\pi$ images at all sites of the exceptional vertices in at most $n^{D|E|}$ ways, also determining the inverse incidences. Every remaining site pairs to its own vertex or a neighbour in $B-E$. The degree in $B$ is at most $D$, giving at most $D(D+1)$ choices per site. This proves the stated conjugacy bound, also when the local coefficients vary. In particular $k=O(n/\log(2n))$ suffices for an exponential bound at bounded $D$.

## Fixed-point-free $A$ and components of size at most eight

Suppose $b>1$. Now $a=0$ and $t\ge b-1$. On each active $h$ path $C$ moves two fewer names than $\pi$, and on each active circuit they move equally many. As $C$ and $\pi$ are conjugate,
$$
                        8t+6h\le n\le8b.                           \tag{3}
$$
We use a consequence of (1). Write $\delta=T_Q u$. Suppose $\delta$ is identically one on all components outside a set of $s$ components. On each outside component $u=v=1$ by invertibility and $T_Q{\bf1}={\bf1}$. For every such site $i$, its $C$-neighbour has $u_{Ci}=0$ and $v_{Ci}=1$. These neighbours are distinct and lie in the $s$ components. In each component $v$ is a permutation of $u$, so the number of sites with $(u,v)=(0,1)$ equals that with $(u,v)=(1,0)$ and is at most four. In particular
$$
            \#\{\text{sites in the outside components}\}\le4s.     \tag{4}
$$

If $h=1$, (3) gives $t=b-1$. There are two or four inactive sites, with just one $C$ transposition on them. On these sites $A,C$ commute, so this transposition is an $A$-pair $X$. There may also be a $C$-fixed $A$-pair $L$. Each component has equally many $C$-fixed and $\pi$-fixed sites since $Z$ preserves components. Cancelling $L$ if present shows that the two ends of the $h$ path are in the component containing $X$. Thus the whole path is there. If $L$ were elsewhere, $Z$ would map $L$ onto itself by the same fixed-site comparison. It would be a whole component under $A,Z$ and isolated in $B$. Hence all noncircuit sites lie in one component. By (2) the $t$ circuit rows can all be set to one. This violates (4) since $n-8\ge8b-10\ge6$.

Thus $h=0$. Now $\pi,C$ have the same moving set, preserved by $Z$ and by $A$. It is nonempty, and transitivity of $K,Z$ forces it to be the whole set. If $t=b-1$, all rows can again be set to one, violating (4) with $s=0$. Therefore $t=b$, all components have eight sites, and each contributes four $A$-pairs. The circuit rows sum to zero and by (2) this is their only dependence. Their image is the even-weight subspace. In particular $b$ is odd since otherwise all rows could be set to one.

Choose any circuit $j$ and set all rows except $j$ to one, with row $j$ zero. For $s=|S_j|$ inequality (4) gives
$$
                             8(b-s)\le4s.
$$
Since $s\le4$, we have $b=3$ or $5$.

If $b=3$ and $s=2$, equality forces four sites of each touched component to have $(u,v)=(0,1)$ and four to have $(1,0)$. Thus $v=1+u$ there and $\delta=u$ there by (1) and $A$-invariance of $u$. Each of the two components contributes exactly four sites to $j$, making its row identically zero. This contradicts the unique dependence. Hence every circuit touches all three components. Each contains one component twice among its four $A$-pairs and the others once. Each component is doubled in just one circuit, since it has four pairs altogether. In that circuit its two occurrences are adjacent or opposite. Adjacency gives one internal $C$ transposition in this component and no internal $\pi$ transpositions. Opposition gives none for $C$ and two for $\pi$. All other circuits give none for either. Both cases contradict conjugacy by $Z$ within the components.

## Five components force an impossible tournament

For $b=5$ every circuit touches four distinct components. Each component is omitted once. Index the circuits by the omitted component. Every pair of distinct components occurs in three circuits. If opposite in $r$ of them, it has $2r$ transpositions of $\pi$ between its components and $3-r$ of $C$. Thus $r=1$.

Label the components by $\mathbb F_5$. Up to relabelling the opposite pairs of circuit $j$ are $\{j+1,j-1\}$ and $\{j+2,j-2\}$. Indeed, start with $14,23$ in circuit zero. Swapping $2,3$ if needed gives $02,34$ in circuit one. Avoiding previous pairs successively forces $04,13$ then $01,24$ then $03,12$.

Orient each circuit so its four $A$-pairs are in the order
$$
                         j+1,\ j+2,\ j-1,\ j-2.
$$
Call the two sites of each pair even and odd, so $C$ connects each odd site to the next even site. Then $\pi$ preserves parity. For distinct $u,v$ put $m=(u+v)/2$ in $\mathbb F_5$. There are two $C$ edges between these components, in circuits $m+(u-v)$ and $m+(v-u)$. The two $\pi$ edges are in circuit $m$, one of each parity. Let $b_{uv}$ be the parity of the image under $Z$ of the $C$ edge in circuit $m+(u-v)$. Thus $b_{uv}+b_{vu}=1$ as ordinary integers. Direct the edge from $u$ to $v$ when $b_{uv}=1$.

In component $u$ write $(x,e)$ for the site of parity $e$ in circuit $u+x$, with $x\ne0$. The $C$ neighbours of $(x,0),(x,1)$ are in components $u+x/2,u-x$ respectively, from the cyclic order above. Consequently
$$
 \begin{aligned}
 Z(x,0)&=(-x,\ b_{u,u+x/2}),\\
 Z(x,1)&=(2x,\ 1-b_{u,u-x}).
 \end{aligned}                                                     \tag{5}
$$
The four bits in order of offsets $1,2,4,3$ determine the local permutations. Rotating this word amounts to multiplying offsets by $2$. The six cases up to rotation give the following cycle counts, by (5), $A(x,e)=(x,1-e)$, $Q=ZA$ and $Y=(QZ)A(QZ)^{-1}$.

| Bits | $c(Z)$ | $c(YZ)$ |
|---|---:|---:|
| 0000 | 3 | 1 |
| 0001 | 2 | 2 |
| 0011 | 1 | 3 |
| 0101 | 3 | 3 |
| 0111 | 2 | 4 |
| 1111 | 1 | 5 |

Here $c$ counts cycles including fixed points. Since $c(Y)=4$, the coefficient equality $c(Y)+c(Z)+c(YZ)=10$ requires outdegree at least two. The total outdegree is ten, so every vertex has outdegree two. Only the alternating pattern remains. At each $u$ the two neighbours $u\pm1$ must therefore be both outgoing or both incoming. This alternates the two possibilities along the five consecutive edges, impossible on an odd cycle.

This proves the second assertion. In the eight-site example $A=(0\,1)(2\,3)(4\,5)(6\,7)$ and $Z=[2,4,0,7,3,5,1,6]$. The single-copy group check gives invertibility, and a disjoint union preserves it. In fact a relative involution on any such union preserves every copy even without transitivity, by applying the assertion separately on each orbit of $K,Z$.

[Check of the cut identities, a family of nontrivial cuts, the five-component formulas and the repeated base](verify_component_cut_localization.py)
