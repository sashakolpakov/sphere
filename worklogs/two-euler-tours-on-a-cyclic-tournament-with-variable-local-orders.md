# Simultaneous Euler tours with independently variable local orders

Take odd $d\ge3$, $q=2d+1$ and $g=qd$. There is a single simple directed graph with $g$ edges, already routed as disjoint donor arcs at cost $O(g)$, on which at least
$$
                  \left(\frac{2(d-1)!}{d+2}\right)^q               \tag{1}
$$
distinct permutations in $S_g$ occur as the relative orders of two directed Euler tours. At every vertex the relative turn on the incoming edges is the same *fixed* $d$-cycle throughout the whole stock. Only the assignment of the outgoing tips varies. The loss from the raw $(d!)^q$ possible assignments is at most $\exp(O(q\log d))=\exp(o(g))$. Realizing the selected outgoing permutations in the boundary patches is a separate geometric cost.

## A seed that works at every odd degree

Use the cyclic tournament on $\mathbb Z/q$. Its directed edges $(x,j)$ run from $x$ to $x+j$ for offsets $j=1,\ldots,d$. On the edge set define
$$
           T_0(x,j)=(x+j,j+1),\qquad S_0(x,j)=(x+j,j-1),
$$
taking offset indices cyclically in $1,\ldots,d$. Each successor follows the given edge direction. After $d$ steps either rule returns to its original offset and translates the tail by $U=d(d+1)/2$. Both $d$ and $d+1$ are relatively prime to $2d+1$, which is odd, so this translation visits all $q$ tails. Both tours are single $g$-cycles. At a vertex the two local maps from incoming offsets to outgoing offsets are $j\mapsto j+1$ and $j\mapsto j-1$. Their relative permutation on incoming offsets is addition by $2$ or $-2$, depending on reading direction. It is a single $d$-cycle.

Let $M$ independently permute the outgoing edges at each vertex, and form $T=MT_0$ and $S=MS_0$. Each vertex still has exactly one alternating circuit of the two sets of turns since the outgoing relabelling cancels in their local relative permutation. When $T,S$ are both single tours, start both at edge $(0,1)$, number edges in $T$ order, and read those names in $S$ order as a permutation $\rho$.

The permutation $\rho$ recovers the directed graph and the tours. Give each donor distinct entrance and exit sites. Draw a turn from its exit to the entrance of each of its two successors. Components of the turn graph are the original vertices by the local single-cycle property. Each donor runs from its entrance component to its exit component, recovering all directed edges. The start identifies the tail $0$. In the subtournament on the out-neighbours of $x$, the vertex $x+1$ beats every other vertex there and is the unique vertex with that property. This recovers the whole numbering, hence every offset and the local maps $M$. The graph is simple, so no permutations of indistinguishable parallel edges enter the count.

## The two tour conditions cost only a subexponential fraction

Process the $q$ vertices in any fixed order. At a stage retain only prefixes for which the two global tours are single when all later local maps are the identity. For either tour its first return to the $d$ outgoing edges at the next vertex is a $d$-cycle. Denote these two returns by $t,s$. Inserting $\eta\in S_d$ at that vertex changes the respective returns to $\eta t,\eta s$; departures outside this set keep their old successors until they re-enter the set. Every old orbit meets the set and no new closed orbit disjoint from it can be formed.

As $\eta$ varies the number of permitted changes is exactly the number of factorizations of $t^{-1}s$ into two full cycles. Indeed put $h=\eta t$; the second return is $h(t^{-1}s)$ and must also be full. The residual is even because $t,s$ are full cycles of the same length. The lower inequality in Zagier's estimate gives at least $2(d-1)!/(d+2)$ possibilities at *each* surviving prefix. Multiplying and applying the inverse proves (1). This uses the actual returns at the current prefix, which need not agree at different vertices. [Zagier, inequality (7)](https://people.mpim-bonn.mpg.de/zagier/files/tex/CyclesOfElemsSymmGroups/fulltext.pdf)

There is also a statement for an arbitrarily restricted library $\mathcal T$ of cheap $d$-strand permutations. At each stage try $\eta=xy^{-1}$ with $x,y\in\mathcal T$. Comparing the two first-return cycles as functions of the two factors gives a successful diagonal $x=y$. Cyclically permuting the factors gives the two tests $txy^{-1}$ and $sxy^{-1}$. The determinant estimate therefore permits at least $|\mathcal T|^2/4^{d-1}$ ordered pairs at each prefix. Each $\eta$ accounts for at most $|\mathcal T|$ of them. With one representative per distinct $\eta$, distinct final tuples again give different $\rho$. Thus at least
$$
       \max\!\left\{1,\frac{|\mathcal T|}{4^{d-1}}\right\}^{q}
$$
relative orders occur using only products of a cheap room and a reversed cheap room at each patch. The identity keeps every prefix alive. [Determinant sewing estimate](cross-sewing-registered-pieces-with-full-cycle-tests.md)

## Which geometric cost remains

Arrange $q$ boundary patches in cyclic vertex order. In each put the local seed turn circle, alternating an incoming tip $I_j$, the outgoing tip $O_{j+1}$ and then $I_{j+2}$. The cyclic offsets visit every tip since $d$ is odd. Route the seed directed edges by a rectangular transpose of the $q$ packets of $d$ tips. There is now one row of $q$ departures for each offset. In row $j$ connect departure $x$ to arrival $x+j$ by a cyclic shift and transpose back. A shift of any size exchanges two consecutive packets and costs $O(q)$ in that row. The offset order can be taken in steps of two throughout the array. The incoming and outgoing orders in a patch differ only by a cyclic shift in this ordering, also a two-packet exchange. Gathering the two alternating types and returning them to the same boundary patches costs $O(g)$ by a stable two-list interleaving. Equivalently, reserve two lanes at each tip packet, take the transposed rows within a ball and pair the departures and arrivals at their far ends. All arcs then return to the designated patches on its actual outer sphere. The total cost is $O(g)$, including the boundary chart. [Rectangular array and ordered banks](rectangular-permutation-products-in-sphere-tangles.md#the-relative-construction) · [Prepared packet exchanges](prepared-strands-for-composition-and-cabling.md)

To change $M$ at one patch first gather the alternating tips into two consecutive banks by one stable binary shuffle. Insert a permutation tangle on the outgoing bank with an identity bypass on the incoming bank, and undo the gather. The physical offset order advances by two. A library with numerical offset indexing can be put in that order and restored by odd/even stable shuffles at $O(d)$ cost per patch. Traversing either old turn then leads to its $M$-specified physical edge. The boundary still carries the literal seed turn polygon. Installing local rooms of sizes $b_v$ and closing the registered ball thus costs $O(g+\sum_v b_v)$, with all $g$ donors simultaneously routed. On the opposite side, cap and do the donor belt-sphere cancellations, or extract a two-list tangle by using parallel copies of the routed edges for the two tours and a rung at each donor. Both constructions retain the two orders. The root and the two directed curves, donors and turn roles use a finite palette. [Sphere by full donor routing](lowering-bouquet-genus-by-partial-spatial-routing.md) · [Two-tour port extraction](bi-eulerian-enrichment-of-registered-permutation-tangles.md)

For a precise remaining target, suppose a fraction $e^{-L_d}$ of the successful tuples counted in (1) admit simultaneous rooms of total cost $B_d$. Some single unmarked sphere size $N=O(g+B_d)$ then has log count at least
$$
   q\log(d!) - O(q\log d) - L_d - O(g+B_d).
$$
This follows by the inverse, the finite-palette marking bound, and pigeonholing sizes. The generic guarantee for unrestricted rooms is $B_d=O(g\log d)$, of the same order as the log count in (1). Showing that $B_d=o(g\log d)$ while keeping $L_d\le(1-\epsilon)q\log(d!)$ for a fixed $\epsilon>0$ would prove superexponential sphere growth. The simple graph, both global tour conditions, and recovery after renaming are accounted for at every odd degree.

The native check compares each first-return decision with the global tour decomposition and decodes every accepted permutation using just the two recovered words. It tests several successive variable patches at $d=3$, two at $d=5$, and every single-patch permutation at $d=7$. [Exact tour and inverse check](verify_cyclic_tournament_tours.py)
