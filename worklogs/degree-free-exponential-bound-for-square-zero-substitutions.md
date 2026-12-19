# A degree-free exponential bound for square-zero substitutions

Use the [four-block action](a-universal-four-block-quotient-with-one-full-return.md)
with permutations acting on the right. Fix a transitive plane pair
$P,X$ on $d$ darts, so $c(P)+c(X)+c(PX)=d+2$. Consider $Q$ with
$$
  S=QX\text{ full},\qquad Q'=PQP^{-1},\qquad
  c(Q)+c(X)=c(Q')+c(Q'^{-1}S)=d+1 .
$$
Use the [tree substitution](first-returns-for-square-zero-tree-substitutions.md)
on the free group $F$ of differences in independent letters $z_V$
indexed by $X$ cycles. Write $v(i)$ for the cycle of $i$,
$a(i)=v(iP^{-1})$, and
$$
  \Phi(z_{v(i)}^{-1}z_{v(iQ)})=z_{a(i)}^{-1}z_{a(iQ)} .
$$

**Theorem.** There are at most $\exp(O(d))$ such $Q$ with
$\Phi^2(F)=1$, with no bound on the degrees $|V|$ and no restrictions
on supports. More generally, for each fixed $\epsilon>0$, the same
conclusion holds when
$$
            t=\operatorname{rank}\Phi^2(F)
                 = O\big(d/\log^{3+\epsilon}(d+1)\big).            \tag{1}
$$
The count includes inputs before the normal generation test. It
also bounds anonymous triples since the initial plane pair costs
$O(d)$ bits. The argument below proves the square-zero case first.

## The two orders needed at one stage

We identify each $X$ cycle in the given chart with its copy in the
second chart $X,Q'$, including cyclic phase. Once all identifications
are known, we read $Q=P^{-1}Q'P$. Each connected component $J$ of
the second chart means an orbit of $\langle X,Q'\rangle$. Its named
vertices are initially unknown. The cycles of $X$ and those of $Q'$
are each noncrossing forward partitions in $S$, by the cycle counts.
Consequently the bipartite rotation $X,Q'^{-1}$ is plane on each
$J$. Draw the two partitions on opposite sides of the circular
order, with one edge through the circle at each dart. An anonymous
rooted component costs $O(|J|)$ bits by these two partitions in the
restricted order. Equivalently one can send its plane rotation.

At a stage with threshold $D\ge2$, suppose that all vertices of
degree $>D$ have been identified and all components containing
any of them have been sent. Call these vertices high. Select one
terminal dart in each vertex above the **next**, lower threshold,
including the already identified vertices. Use the least named
dart there. Let $h$ be the number of terminals and $g$ the number
of high vertices.

We will obtain a permutation of the $h$ named terminals such that

1. all terminals in any $J$ belong to one cycle of the permutation,
2. each cycle has the forward order induced by $S$.

We first show why this suffices to identify the new vertices. Only
components with terminals matter. On first encountering a component
send its rooted chart and mark at each of its $X$ vertices the dart
corresponding to that vertex's least named dart. These marks take
$O(|J|)$ bits once. Define a second order on its terminals by the
contour of a deterministic spanning tree of its rooted rotation.
Use a short leaf at each marked position to specify where to read
it in this contour, keeping only leaves at the selected degrees.
More explicitly, at the $X$ endpoint of the marked edge insert
the leaf immediately before that edge, then retain the spanning
tree edges and the leaves. Choose the tree by traversing from the
root in the rotation orders.

On each cycle of the first permutation give also the second cyclic
orders, one per incident $J$. This costs in total
$$
                    O(h\log(2+d/h))                              \tag{2}
$$
bits, interpreted as zero at $h=0$. Indeed the union of the two
permutations on that cycle is a connected graph of degree at most
four, with directed edges of two colours. It has a drawing with
$O(\sum_J |J|)$ crossings. Draw the first cycle as a circle in
the restricted $S$ order including the intervening darts from
these components. Draw the bipartite rotations as above. Trace
each tree contour in a thin neighbourhood of its edges, going out
to each selected dart along the short leaf extended beside its
marked edge to the circle. Each tree edge crosses the circle once
and is followed twice, and the leaves can run beside the edges in
their rotation slots. Thus the contours are mutually disjoint
and meet the circle only linearly many times. Suppress all points
except terminals. The [bounded-degree crossing count](crossing-budget-entropy-of-bounded-degree-graphs.md#proof-of-the-upper-bound)
applies after forgetting loops and collapsing parallel edges, since
orientations, multiplicities, loops and colours cost constant bits
per vertex. Root at the least named terminal of the first cycle.
Its directed order then recovers all names. Summing over cycles
gives (2) by concavity.

Read the second cycles in order of their least named terminals.
If a cycle contains a previously identified terminal, that terminal
specifies the component and phase of its second order. Otherwise
send a new component now, rooted at the least named terminal of
this cycle. The second order identifies all its selected markers.
One marked dart specifies phase at each selected vertex. In
particular a component is sent only once even when arbitrarily
many degree thresholds are used.

## A fixed network for the first order

Use the Cayley tree $U$ and primitive returns $\tau,\lambda$ of
[the two-return calculation](compressing-both-returns-in-the-four-block-mother.md#two-primitive-returns).
Briefly the contour has steps
$$
             i^-\to(iQ)^+,\qquad i^+\to(iX)^-,
$$
reading $z_{a(i)}^{\pm1}$ at the indicated signs. Immediately before
$i^-$ the state is $F_{v(i)}=\Phi(z_o^{-1}z_{v(i)})$ for one fixed
vertex $o$. The closed walk uses a finite subtree $U$. From a negative
or positive position the shortest trivial prefix ends at the opposite
traversal of that same edge, at $(i\tau)^+$ or $(i\lambda)^-$
respectively. Both permutations preserve $a$.

Take a first set of wires $i^+\to(iX)^-$ in the named chart. Put the
terminal for $i$ on the wire ending at $i^-$. In the second chart use
wires $j^-\to(jQ')^+$ in the components already sent. Connect as
follows.

* At a high vertex join the two charts directly, matching $i^-$ to
  $j^-$ and $j^+$ to $i^+$ for $j=iP^{-1}$. These connections are
  known because the high vertex and its phase are known.
* At a remaining vertex allow an arbitrary local bijection from
  incoming to outgoing wires in each chart separately. The true
  choices on the first side are $i^-\to(i\tau)^+$ and on the
  second side $j^+\to(jP\lambda P^{-1})^-$.

These choices produce directed circuits. Read the terminals on
each circuit in order. To check the result, keep just the high
edges of $U$, retaining isolated vertices. Every component $C$
with negative positions gives one circuit on the first set of
wires, in the order of $S$ on the positions whose states belong
to $C$. Indeed after a high step the walk stays within $C$.
After a low step it must return over the same edge before seeing
$C$ again. The two local turns skip precisely these excursions.
This proves property 2. For square-zero, every $J$ has a single
state, since $F_{a(i)}^{-1}F_{a(iQ)}\in\Phi^2(F)$ and $X$ preserves
the state. This proves property 1.

### Size and rotation of the routing graph

Write $h_r$ for the number of degree $r$ vertices. The fixed
network embeds as a bounded-degree graph of orientable genus at
most $g$, with
$$
             n=O(C_D),\qquad C_D=d+\sum_{r\le D} r^2 h_r.         \tag{3}
$$
The graph includes every local switch setting. To see the rotation
on the first side, in the plane bipartite chart of $P,X$ replace
each $P$ node by the polygon connecting its consecutive slots.
This supplies a link from the $X$ slot $i$ to the $X$ slot
$j=iP^{-1}$, also for lengths one and two. Double each link to
carry both signs. At its source end the two wires occur as
$-,+$ in forward $X$ order. Join each positive to the following
negative in a ring to form the $X$ wires. The doubled target ends
continue inward past this ring, crossing it only $O(1)$ times
per slot, and occur centrally as $+,-$ pairs in forward $X$ order.
Replace any fixed crossings by degree-four vertices with a fixed
through connection.

On the second side use the plane chart $X,Q'^{-1}$. Double its
links. At each $Q'^{-1}$ node the slots are ordered backwards
around $Q'$, with signs $-,+$ in each, so that $j^-$ joins
$(jQ')^+$ by consecutive turns. At each $X$ node the signs are
again $+,-$ in forward order. Thus at every high vertex the two
central port circles agree up to cyclic phase. Reversing the
orientation of the entire second chart allows pairing them by
the indicated wires without any twist. Each such join contributes
at most one to orientable genus, as also follows by splicing two
rotation vertices in opposite orders.

At every remaining central circle of $2r$ ports put a fixed
plane network on $O(r^2)$ vertices that realizes all its bijections.
One can bring the inputs to one side of a rectangle and outputs
to the other using fixed crossings, then use the adjacent comparators
of bubble sort as two-way switches. Sorting the desired destination
indices realizes every permutation. All these choices of underlying
wires are deterministic from the data so far. This proves (3).

### Cost of a terminal permutation

A fixed bounded-degree network of size $n$ and orientable genus
at most $g$ can be cut at
$$
                        O(\sqrt{gn}+n/\sqrt M)
$$
wires into pieces of at most $M$ vertices. For example use
[Hutchinson and Miller, Theorem 1](https://www.cs.cmu.edu/~glmiller/Publications/Papers/HuMi86.pdf#page=2)
to planarize by deleting $O(\sqrt{gn})$ vertices and then recurse
with planar separators. In the planar recursion each scale of
pieces with size between $k$ and $2k$ costs $O(n/\sqrt k)$ by
balanced splitting. Delete incident wires at the removed vertices,
which have bounded degree. For disconnected networks use component
genera and Cauchy–Schwarz. One may subdivide loops or parallel edges
at constant cost. The decoder can choose a minimum cut with a fixed
tie rule, so no cut list is needed.

Cut also at the $h$ terminal marks. Within each piece send the first
exit of each entering wire, ignoring closed circuits with no cuts or
terminals. The number of available exits in a piece is $O(M)$.
The exit tables determine the terminal permutation after restoring
the cut wires. Taking $M=D^4$, the cost is
$$
            O\big((h+\sqrt{g C_D}+C_D/D^2)\log D\big).          \tag{4}
$$

## Choosing the thresholds

For each integer $k\ge1$ set $D=2^k$, $g_D=\sum_{r>D}h_r$.
Geometric sums give
$$
       \sum_k 2^k g_{2^k}=O(d),\qquad
       \sum_k 2^{-k} C_{2^k}=O(d).
$$
Thus $\sum_k\sqrt{g_{2^k} C_{2^k}}=O(d)$ by Cauchy–Schwarz.
In each interval $2^j\le k<2^{j+1}$ take a minimizer of this
last summand, breaking ties deterministically. For the retained
indices,
$$
                   \sum k\sqrt{g_{2^k} C_{2^k}}=O(d).             \tag{5}
$$
Start at a retained threshold at least $d$, with no high vertices
and no components yet sent. Process thresholds in decreasing order,
taking the next lower retained threshold as the cutoff for terminal
selection. In the last stage select every vertex.

At consecutive retained indices $k>k'$ we have $k\le4k'$ and
$h\le d/2^{k'}$. Thus $\sum kh=O(d)$ including the last stage,
and the same geometric estimate gives a total $O(d)$ in (2)
since $h\log(2+d/h)$ increases with $h$. Also $C_D\le 2dD$, so
the last term of (4) sums to $O(d)$. Together with (5) and the
once-only component records, this proves the square-zero bound.

## Allowing a small second-image rank

For $K=\Phi^2(F)$ a component $J$ has a single left coset
$F_{v(i)}K$. At threshold $D$ the circuit orders above may need
to be merged to obtain property 1. We prove that combining them
in the true restricted $S$ order costs at most
$$
                       O(t D^2 \log(d+1))                        \tag{6}
$$
additional bits. There is no change to the network.

Use the [suppressed arcs of the folded graph of $K$](compressing-both-returns-in-the-four-block-mother.md#lifting-the-suppressed-arcs).
There are at most $3t-1$ arcs when $t>0$. Contract all high-edge
components of $U$ to nodes of a tree $U_0$. For each suppressed arc
containing a low letter, link the nodes of $U_0$ containing the
ends of every occurrence of its word in $U$. There are at most
$D$ occurrences per arc since the edge at one low position determines
the translated path and the letter has degree at most $D$.
Hence at most $O(tD)$ nodes are incident to links. Two states in
one left coset project into one connected component of the link
graph, since their reduced difference is a based loop comprising
whole arcs, and high-only arcs remain at a node.

For each link component group its nonempty terminal lists, supplying
their names by any one terminal each. This costs $O(tD\log(d+1))$
bits for nonsingleton groups. To recover the joint order of $b$
such lists recursively split their nodes by an edge of $U_0$
separating them into two nonempty parts. This gives a binary merge
tree with $b-1$ joins. Each cut edge is a low edge of $U$ traversed
at most $D$ times in each direction. Hence in the restricted $S$
order of the two child lists there are at most $2D$ alternating
runs. Send the successive run starts, which determine the order
from the two cyclic lists. A binary tree and all its instructions
cost $O(bD\log(d+1))$ bits. This proves (6).

To sum the costs for (1), put $m=\lceil\log_2\log_2(d+2)\rceil$
and fix $0<\eta<\min(1/2,\epsilon/2)$. Choose the top $k$ minimizing
$\sqrt{g_{2^k} C_{2^k}}$ over $m\le k\le (1+\eta)m$. Thus its
term in (5) costs $O_\eta(d)$. Before this stage identify every
vertex of degree $>2^k$ directly. Send components containing them,
and give each such vertex a dart address and phase at cost
$O((d/2^k)\log(d+1))=O(d)$. Use the previous dyadic selection
for intervals entirely below $m$, discarding any incomplete interval.
Consecutive indices still differ by at most a constant factor, so
(2) and (4) sum as before. Now the sum of $D^2$ over all retained
stages is $O(\log^{2+2\eta}(d+2))$ by geometric decay. Equation
(1) pays for all of (6), completing the proof.

[Checks of the circuit orders, component assignments and low-edge merges](verify_degree_free_square_zero.py)
