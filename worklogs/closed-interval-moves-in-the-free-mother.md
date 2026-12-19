# Closed interval moves in the free mother

Take $n\ge3$ names with initial cyclic order $B_0=(0,\ldots,n-1)$.
At time $i=1,\ldots,n-1$ cut out a nonempty proper interval $B_i$
in the current cyclic order and reinsert it in any gap of the
remainder. The interval may be cyclically shifted. Require the last
order to be the initial one. Put $M=\sum_{i=0}^{n-1}|B_i|$.
The following two tests for success are equivalent.

1. With one generator $x_s$ per name impose $\prod_{s\in B_i}x_s=1$
   in the cyclic order of each packet, including $B_0$. Require the
   trivial group.
2. With generators $z,u_1,\ldots,u_{n-1}$ impose
   $$
                 \prod_{i>0:\ s\in B_i}^{\longrightarrow} u_i=z
                 \qquad (0\le s<n)
   $$
   in increasing time order. Require the trivial group.

Both tests use ordinary groups. For successful moves the free mother
$F(p,q)$ acts transitively on **$M$ cosets** with the required trivial
stabilizer quotient. At fixed $n,M$, if $D$ different sets of cyclic
packet words occur among successes, then
$$
                         D\ \le\ 576 n S_{24M}.
$$
One can count ordered lists instead whenever consecutive packets
intersect. The gaps used to reinsert packets are never counted.

## The Schreier action

Use occurrences $(s,i)$, $s\in B_i$. At each name $p$ advances time
cyclically among the occurrences. At each time $q$ advances the name
in its packet. Both permutations have $n$ cycles. They are transitive
together since every name occurs at time zero.

Suppose either test succeeds. The incidence matrix of names against
packets has binary rank $n$, since the matrices of the two tests
are transposes up to sign. Expand every move to two transpositions
by inserting a phase with two cycles, the cut packet and its
complement. The full orders just before and after this phase are
obtained by exchanging the successors of two names. We have a
closed list of permutations $P_j$ with total consecutive distance
$2n-2$.

The differences $P_j^{-1}P_{j+1}$ act transitively. Indeed if $f$
is constant on their joint orbits, then $f(P_j^{-1}s)$ is independent
of $j$. The bits $f(s)-f(P_j^{-1}s)$ sum to zero around every cycle
of every phase. Full rank forces them all to vanish, and the full
initial cycle makes $f$ constant.

Keep the initial cycle and the cut cycles. These words have full
rank and connect the names. By [individual cycle thinning](individual-cycle-thinning-in-the-commutator-mother.md)
the point stabilizer modulo all first returns of $p,q,[p,q]$
with access paths has the first presentation. Also
$$
                c(p^{-1}q^{-1}p q)=M+2-2n.
$$
For the second presentation interchange $p,q$. This preserves the
return family and the cycle count. The graph with an edge per
occurrence from its outgoing packet to the incoming packet of its
$p$ successor is connected by the same rank argument as in the
thinning proof. The two rotations therefore satisfy the connected
cycle equality, so the return-word calculation there applies
directly. The positive word for each name starts with the generator
of packet zero, which we write as $z^{-1}$. This proves equivalence.

The unique longest $q$ cycle is $B_0$. Choosing its origin in $n$
ways names every $p$ cycle and thus all cyclic words. The $p$
cycles based at packet zero also give the order of all packets
sharing a name. Consecutive intersections force the entire order by
transitivity of these comparisons. The [free-mother transfer](origami-sphere-lifts-on-one-four-cube-base.md)
costs at most 576 readings, proving the bound.

## A path test in the second presentation

Use any directed tree on $n$ vertices with edges labelled by the
$n-1$ positive times. Suppose the visits to each name $s$, in
increasing order, form a directed path from $a_s$ to $b_s$.
An empty list gives a loop at any vertex. Form a second directed
multigraph $H$ on those vertices, with the $n$ arcs $a_s\to b_s$.

**Success is equivalent to connectivity of $H$ and signed sum
$\pm1$ on its unique undirected cycle.** Count $+1$ along an arc
and $-1$ against it, allowing loops and parallel edges.

Indeed pin $y_r=1$ at one tree vertex and substitute
$u_i=y_{\rm tail}^{-1} y_{\rm head}$ on the tree. This is invertible
by following the tree from the root. The relations become
$y_{b_s}=y_{a_s}z$. If $H$ is disconnected, taking $z=1$ leaves
a free choice on each component away from the root. Otherwise a
spanning tree of $H$ determines every $y$ as a power of $z$. Its
one extra arc imposes exactly $z^d=1$ for the signed sum $d$.

For instance take the tree $0\to1\to\cdots\to6$ with the natural
time labels. Each row gives the packet before the move and the
resulting cyclic order.

| Packet | Order |
|---|---|
| 012 | 0126345 |
| 1263 | 0631245 |
| 631 | 0245316 |
| 531 | 0245316 |
| 4531 | 0453126 |
| 453 | 0123456 |

The endpoint arcs in name order are
$(0,1),(0,5),(0,2),(1,6),(4,6),(3,6),(1,3)$.
The cycle $1,3,6,1$ has sum $1$. This uses 27 cosets.
The construction needs a growing supply of different records at
small total length to prove an unbounded rate.

[Checks of the two presentations, returns and decoder](verify_closed_interval_moves.py)
