# Free red groups on several paired circles

The [ordinary returns of a repeated circle](repeating-a-paired-circle-in-the-free-mother.md)
also work with arbitrary circles, arbitrary registrations between
them and several components of both comparison graphs. We can
allow a free factor of a specified rank in the red group. No
distinguished cycle is required.

## Input and count

Let $H$ have $s$ cycles on $4r$ marks, $r\ge1$. Each red pair
$(p_i,u_i)$ belongs to one cycle. Each blue pair $(w_i,q_i)$
likewise belongs to one cycle, possibly a different one. Each
colour is noncrossing on each cycle. The cycles need not have
the same sizes or numbers of marks of either colour. Orientations
of the chord ends and the pairing of red chords to blue chords
are part of the input. The indices on pairs are only names.

Make a directed graph with the cycles of $H$ as vertices and an
edge $i$ from the cycle of its red chord to the cycle of its blue
chord. Require the graph to be connected, allowing loops. Define
$$
 \begin{aligned}
 P&=\prod_i(p_i\ w_i\ u_i\ q_i), & D&=P H,\\
 M&=\prod_i(p_i\ w_i)(q_i\ u_i),&
 N&=\prod_i(p_i\ q_i)(u_i\ w_i).
 \end{aligned}
$$
Write $t_M,t_N$ for the numbers of orbits of $(M,D)$ and $(N,D)$
respectively. In the red path group $Z$ use the same rule as for
[one circle](arbitrary-paired-noncrossing-chords-in-the-mother.md).
Take a generator $z_i$ per red chord, and set it equal to the
product of red jumps in the open forward interval of $H$ from
$w_i$ to $q_i$. The jumps at $p_j,u_j$ are $z_j,z_j^{-1}$
respectively. Each interval uses only its own cycle of $H$.

**Test.** Count an input if
$$
             c(D)=r-s+2t_N,\qquad Z\cong F_{t_N-1}.             \tag{1}
$$
Here $F_d$ is the free group of rank $d$, including the trivial
group for $d=0$. The number of these inputs up to renaming all
marks is at most
$$
                      48\cdot 2^{O(r)} S_{16r}.                 \tag{2}
$$
In particular this includes the one-circle case with $c(D)=r+1$
and trivial red group. The extra free rank is unrestricted. For
example a single circle listing $(p_i,q_i,u_i,w_i)$ consecutively
for $i=1,\ldots,r$, with the displayed registration, gives
$Z=F_r$. In $D$ all $p_i,q_i,u_i$ are fixed and the $w_i$ form a
cycle. The $N,D$ components consist of the $r$ pairs $p_i,q_i$
and the remaining marks. The example satisfies (1), without
giving the large number of registrations sought in (2).

## Signed walks

In forward order on each $D$ cycle use a negative traversal of
edge $i$ at $p_i,u_i$ and a positive traversal at $w_i,q_i$.
These are closed walks. In fact at any $t$ the traversal ends on
the cycle of $H$ containing $t$. The next mark $D t=P H t$
prescribes a traversal starting on that same cycle. Use the group
$Q$ obtained by pinning the arrows of a spanning tree and imposing
the walk products in traversal order.

At each source end rotate the occurrences as $(w_i,p_i,q_i,u_i)$,
and at the target as $(u_i,q_i,p_i,w_i)$. These are opposite
cyclic orders. For each vertex the turn graph is exactly its
$H$ cycle after identifying the two positions of every chord
on it. Indeed its link at $t\to H t$ goes from the occurrence
$t$ to the occurrence $P H t$. To check the orders, add the red
chord links on one side of the cycle and the blue chord links
on the other. Each family is noncrossing, so adding these links
splits rotation circuits on its own side. Contract all these
chord links. The incident ports at a red chord are the incoming
and outgoing cycle links at $p_i$, then those at $u_i$, giving
the indicated source order. At a blue chord the rotation reverses,
giving the target order. The turn graph is thus connected and
plane, also when chord contraction creates loops.

Consequently $Q=1$ suffices for the
[signed walk transfer](a-single-walk-group-in-the-three-layer-action.md#arbitrary-words-and-triangles)
at total length $4r$. To recover the input from any of its at
most 48 readings, restore an orientation for each edge and a
direction for each walk. Mark the four roles of each edge's
occurrences. The walks give $D$, the roles give $P$, and
$H=P^{-1}D$. The extra choices have at most exponentially many
possibilities in $r$.

## The necessary cycle counts

We prove that $Q=1$ is equivalent to (1). First
$\langle D,M,N\rangle$ is transitive. At every mark at least one
of $M D,N D$ acts as $H$ since $M P$ is the blue flip and $N P$
the red flip. Hence the joint orbits are unions of $H$ cycles
and are preserved by $P$. Now use connectivity of the input graph.

Noncrossing gives $c(M D)=c(N D)=r+s$. Since $M,N$ each have
$2r$ cycles, the permutation Euler bounds give
$$
             c(D)\le r-s+2\min(t_M,t_N).                         \tag{3}
$$
In the abelianized walk matrix, sum the rows in any one $M,D$
component. The sum is zero because $M$ pairs a positive use of
an edge with a negative use of the same edge. The same argument
applies to every $N,D$ component. As subspaces of functions on
the $D$ cycles, the two spaces of component constants intersect
in the constants by joint transitivity. Thus the rows have at
least $t_M+t_N-1$ independent dependencies over the rationals,
including after deletion of the tree columns. Triviality of $Q$
requires rank $r-s+1$, so
$$
                 c(D)\ge r-s+t_M+t_N.                           \tag{4}
$$
Together (3) and (4) force equality and $t_M=t_N$.
In particular every $N,D$ component is plane.

## Integrating in each component

Assume $c(D)=r-s+2t_N$. We show
$$
                         Z\cong Q * F_{t_N-1}.                  \tag{5}
$$
Write values $m_t$ on the cycles of $N D$, the red sectors of
the original circles. Use the equations
$$
                   m_u^{-1}m_p=m_w^{-1}m_q                      \tag{6}
$$
at each quadruple. Work up to multiplying all values on each
individual $H$ cycle on the left by a common factor there.
This is exactly the red presentation. The right jump at $p$
is $m_u^{-1}m_p$, at $u$ its inverse, and at blue marks there
is no change. Conversely the red running products close freely
and are constant on these sectors. The left factors are the
initial values of the products.

Set $d_t=m_{N t}m_t^{-1}$. By (6),
$d_p=d_u=d_q^{-1}=d_w^{-1}$, so the positive label on the edge
is $d_w$. The $D$ products telescope. Conversely every assignment
of labels on the edges satisfying the walk products comes from
these potentials. Apply the
[tree integration argument](repeating-a-paired-circle-in-the-free-mother.md#the-group-on-a-single-orbit)
on each plane $N,D$ component to $g_t=m_t^{-1}$. This gives
$d_t=g_{N t}^{-1}g_t$ with exactly one free initial $m$ value
in each component. Equalities of the two negative edge labels
are precisely (6).

A change $m_t\mapsto b_v m_t$ on the circle $v$ changes the
label of a positive edge $v\to v'$ by
$d_w\mapsto b_v d_w b_{v'}^{-1}$. Thus we may fix the left
factors uniquely by making all tree labels one and one selected
$m$ value one. Start with the latter condition and propagate
the factors on the tree. In the resulting coordinates the
edge labels have the presentation of $Q$ and the other
$t_N-1$ initial values are completely free. All the coordinate
changes and integrations use word substitutions with the given
inverses, proving (5).

If (1) holds, $Q$ is a free factor of a free group and has
abelianization of rank zero by (5). Being free, it is trivial.
The converse follows from (4) and (5), finishing (2).

For a fixed single block with assigned permutations of its copies,
the graph on the separate copies and the words on $D$ are exactly
the ordinary generator graph and first returns from the repeated
circle construction. This gives (5) also for that ordinary group
without requiring any full return. Formula (1) tests the separate
circles directly. Joining all the copies in a prescribed order is
an additional requirement treated in the repeated circle note.

[Verification of signed walks, component ranks and integration](verify_several_paired_circles.py)
