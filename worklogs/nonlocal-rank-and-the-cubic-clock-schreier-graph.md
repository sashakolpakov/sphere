# Nonlocal rank and the cubic clock Schreier graph

In the [one-matching reduction for the cubic mother](one-perfect-matching-on-the-full-cubic-clock.md), form the graph $G$ with vertices the cycles of $F=LM$ and edges the pairs of $M$. The slots at each vertex have their $F$ order. Equivalently contract the $F$ circuits in the Schreier graph on the clock sites, keeping the matching edges. This graph is connected, has $k$ edges, and can be taken to have maximum degree twelve in the universal reduction since $F$ is conjugate to $Z=ML$.

Let $H$ be the signed successor matrix and $P=H^{-1}-H^{-T}$ over $\mathbb F_2$. Write $\mathcal C$ for the space of circulations, the binary edge vectors with even sum at every vertex. For $D\subseteq E(G)$ let $\mathcal C_D$ consist of the circulations vanishing on $D$. Say a bilinear form is local if it is a sum of alternating forms on the individual vertex stars, evaluated on the incident edge values. The summands are completely arbitrary, including at vertices of degree greater than three.

**Counting theorem.** Fix a maximum degree $\Delta$ and a nonnegative integer $s$. Count passing numbered clocks for which, after deleting some $b$ edges, the restriction of $P$ to $\mathcal C_D$ differs from a local form by rank at most $s$. There are at most
$$
                            C_{\Delta,s}^{2k}\,b!                       \tag{1}
$$
such clocks with $k$ pairs. Hence $b=O(k/\log(2k))$ suffices for an exponential bound. The local form need not come from a permutation or a chosen order. In particular for $s=0$ it suffices that off-diagonal entries of $P$ supported on disjoint pairs of edges can all be covered by $b$ exceptional edges.

## A rank witness on six branch vertices

For a circulation $u$ write $u_i$ for the value on the edge of slot $i$. Use any origins in the vertex orders and set
$$
           \Phi(u,v)=\sum_f \sum_{i<_{f}j} u_i v_j+\sum_e u_e v_e .
$$
The [circulation calculation](independent-terminal-sources-in-a-four-copy-cubic-clock.md#a-planar-decoding-of-the-linear-test) gives $\mathcal C=\operatorname{im} I$ and $\Phi(Ix,Iy)=x^T I y$, with $I$ the binary interlacement matrix. Thus the [successor identity](the-successor-matrix-and-signed-interlacement-on-the-cubic-clock.md) says precisely that on a pass
$$
                       \Phi(u,v)=u^T P v\quad (u,v\in\mathcal C).
$$
Both the form and the cyclic orders restrict to a subgraph by setting the other edges to zero.


Consider a subdivision of $K_{3,3}$ in $G-D$. At a vertex of degree two in the subdivision the local even-sum space is one-dimensional. Every alternating form on it vanishes. At a branch vertex the same space has dimension two. Over $\mathbb F_2$ it has just two alternating forms. Besides zero the other form is exactly the change in $\Phi$ from reversing that vertex order. Indeed swapping the second and third slots adds $u_2v_3+u_3v_2$, which is nonzero on that space.

Consequently subtracting **any** local form from $\Phi$ on the flows of this subdivision gives the form of some rotation of the subdivision. Suppress degree-two sites without changing the form, since each removed two-slot term cancels the extra copy of the edge dot product. On $K_{3,3}$ no rotation has zero form. The rank is the permutation Euler deficit by the [tree-contraction proof](independent-terminal-sources-in-a-four-copy-cubic-clock.md#a-planar-decoding-of-the-linear-test). Zero would require $9-6+2=5$ product cycles. Each product cycle uses at least four slots by bipartiteness, absence of parallel edges and the cubic rotations. There are only eighteen slots. This proves rank at least two, since the form is alternating.

There is also an explicit binary witness. Number the two classes of $K_{3,3}$ by $1,2,3$. Use the rectangle flows $a,b,c,d$ for $(1,1),(1,2),(2,1),(2,2)$ respectively, completing each rectangle with row and column three. On every such subdivision a pass must satisfy
$
                            a^T P d + b^T P c=1.
$
Indeed the functional on alternating forms given by these two entries vanishes on all six local flips. At each of the first two rows and columns only one member of either tested pair occurs. At the base row and column the two local determinants are both one. In increasing orders, the two global entries of $\Phi$ are respectively one and zero by substitution, giving the formula.

For $j$ pairwise vertex-disjoint such subdivisions the restrictions are a direct sum. Cross terms of $\Phi$ and of any local form vanish between different subdivisions. Hence every residual rank is at least $2j$. In particular $G-D$ excludes as a minor the disjoint union of $\lfloor s/2\rfloor+1$ copies of $K_{3,3}$. For this last inference, a minor model of a cubic graph gives a subdivision by joining the three attachment sites inside each branch set to their common median in a tree. This also works for coinciding attachments.

## Counting after deletion

For the fixed excluded minor, [Norine, Seymour, Thomas and Wollan](https://www.math.mcgill.ca/snorin/papers/smallfam.pdf) give at most $C_s^v v!$ labelled simple graphs on $v$ vertices. Each connected graph of maximum degree $\Delta$ has at most $v(\Delta!)^v$ automorphisms. The image of one vertex and the local permutations of the neighbour lists determine the map by propagation. Dividing the labelled estimate by the resulting lower bound for an orbit gives an exponential count of connected unlabelled components. Loops, multiplicities and cyclic orders of edges cost at most exponentially many choices by bounded degree. Listing components with their sizes in any order still costs exponentially many choices.

Place the $2b$ deleted ends back into the orders, including isolated vertices. The number of choices is exponential in $k$ by the degree bound. Pair those ends at cost at most $2^b b!$. This recovers $M$ and $F$, hence the entire numbered order $L=FM$ upon giving its origin. This proves (1). Taking $\Delta=12$, a superexponential sequence of the universal matchings must therefore retain unbounded residual rank after deletion of any $O(k/\log(2k))$ edges.


## A second bound via paths in a plane graph

There is a useful graphic interpretation of the full successor matrix, even at rank above the range of (1). Let $\partial$ be the binary incidence matrix of $G$ with rows indexed by $F$-cycles, and write $[i]$ for the cycle of $i$. Define a second graph $G'$ on the **same vertices** with one edge $e$ per pair $i,Mi$, now joining $[L^{-1}i]$ to $[L^{-1}Mi]$. Its incidence matrix satisfies
$$
                          \partial'=\partial H .
$$
Indeed column $e$ of $H$ is the sum of $e$ and the two edges at the predecessor sites $L^{-1}i,L^{-1}Mi$. The first predecessor edge joins $[L^{-1}i]$ to $[i]$ since $ML^{-1}=F^{-1}$, and likewise at the other end. This gives a three-edge walk, with any repeated edges counted modulo two.

In fact the equation is integral for the signed matrix. For a positive site $i$ with negative mate $j$ use $\partial e=[i]-[j]$ and the same orientation for $\partial'e=[L^{-1}i]-[L^{-1}j]$, viewing vertex names as unit vectors. In column $e$ the predecessor coefficients are $\epsilon_{L^{-1}i}$ and $-\epsilon_{L^{-1}j}$, so the two internal vertices cancel with signs. The group test makes $H$ unimodular.

The rotation on $G'$ is $LFL^{-1}$ on its slots. It has the same degree list as $G$. Invertibility of $H$ gives connectedness by the incidence identity, and the product with $M$ is $LWL^{-1}$ for $W=YZ$. Thus on a pass $G'$ is a connected plane permutation pair. It follows also that $H$ carries the circulation space of $G'$ isomorphically onto $\mathcal C$.

For a fixed degree bound, there are at most $C_{\Delta}^{2k+B}$ passing clocks for which the edges of $G$ can be installed one at a time as follows, at total cost at most $B$.

* Begin with the connected plane graph $G'$ and no installed $G$ edges.
* For the next edge of $G$, use any path in $G'$ and the previously installed edges joining its two vertices. Charge one plus the path length.

To justify the order cost, choose a numbering of the vertices by a rooted traversal of $G'$. At each vertex give numbered slots for its two kinds of edges, using their own rotation orders. For each $G$ edge place its path instructions at one of its two slots. They specify the successive edge kinds and local slot indices to follow, and the final slot to join. Each step costs a bounded number of bits. There is no need to name the installation order. Repeatedly execute any stored instruction whose entire path has been installed, starting each instruction at its own vertex. By induction each successful read gives the intended edge. An admissible order guarantees progress by taking the earliest still missing edge in that order. Together with the rooted plane record, the slot data, code delimiters and final numerical origin, this proves the bound.

For example, for an edge $e$ take any binary vector $x$ such that $Hx$ is $e$ plus a sum of previously installed edges. The $G'$ edges of $x$ and those earlier $G$ edges have total boundary $\partial e$. Thus a path exists of length at most $4|\operatorname{supp}x|$, using the three-entry column bound for $H$. The choice $H^{-1}e$ is always available. The adaptive choice permits shorter paths even with a dense inverse. This is a sufficient criterion. The incidence equation by itself gives no linear bound on the total charge.

## An integral basis of walks with each edge used at most six times

Delete one of the product circuits of the plane pair on $G'$. The others give an integral basis of its circulation lattice. Indeed their signed edge sums are the incidence rows of the connected graph of circuits, and their number after one deletion is the cycle rank by Euler equality. Restricting to a spanning tree of the circuit graph gives a unit minor, so their span is saturated. Substituting the three-edge walks from the unimodular $H$ therefore gives an integral basis of the circulation lattice of $G$. Each edge occurs at most six times across the entire list, counting repetitions before binary cancellation. It occurs in the middle of its own walk and at the two predecessor positions prescribed by the successors of its slots, and each $G'$ edge is used at most twice. This conclusion needs neither an exceptional set nor a small residual rank.

A [weakly fundamental basis of linear total length](recovering-dual-graphs-from-short-ordered-cycle-bases.md) would suffice by the earlier path decoder starting with a tree. These walks can repeat edges. Their integral independence does not supply an order in which each adds a private edge. The decoder above instead starts with the plane graph $G'$ on the same vertices.

[Checks of the local parity obstruction and both incidence matrices](verify_cubic_nonlocal_rank.py)
