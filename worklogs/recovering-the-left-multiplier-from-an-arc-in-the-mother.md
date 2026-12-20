# Recovering the left multiplier from an arc in the mother

Use the [positive lists of the free mother](paired-shortest-flags-and-minimal-positive-tours.md)
$F(t,p,q)$ with returns $t,p,q,pt,qt,qp^{-1}$. Fix a cyclic list
$K_0,\ldots,K_{s-1}$ on $n$ names, $s\ge 2$, whose right differences
$D_i=K_i^{-1}K_{i+1}$ generate a transitive action. Suppose
$$
     \sum_i |D_i|=2n-2,\qquad |U|=n-c(U),\qquad d(U,V)=|U^{-1}V|.
$$
Vary $g$, write $Q_i=gK_i$ and require that the cycle indicator rows
of all $Q_i$ span the binary space of dimension $n$. This is necessary
for triviality of the quotient by the positive cycle words.

Allow each endpoint $U,V$ to be chosen anywhere on any shortest
transposition path between consecutive $K_i$. They may depend on $g$.
Put
$$
 h(U,V)=\frac{d(U,g^{-1})+d(g^{-1},V)-d(U,V)}2,\qquad
 T=\sum_{i:|D_i|>0}|D_i|\log_2\frac{2n-2}{|D_i|}.
$$

**The number of passing $g$ with some $h(U,V)\le H$ is at most**
$$
                         2^{O(n+T)} H! .                         \tag{1}
$$
Here $H$ is a nonnegative integer. For bounded $s$ the prefactor
is $C_s^n$. For original endpoints a single arc suffices and the
entropy sum can be restricted to that arc. In particular the four
lists of the two-matching test admit this bound even after the
endpoints are chosen separately for each multiplier.

## Two trees for each pair

Start with distinct indices $a,b$. Let $I$ be the arc from $a$ to $b$
and $J$ the other arc. Both contain both endpoints. For an arc $I$
write $r_I$ for the number of joint orbits of its differences and $t_I$
for the number of joint orbits of its $Q$ lists. Put $d=d(K_a,K_b)$
and $w_I=\sum_{i\to i+1\text{ in }I}|D_i|$.

First, make a bipartite graph on the $r_I+r_J$ difference orbits with
one edge per cycle of $K_a^{-1}K_b$ between its containing parts. It is
connected by transitivity. Closing each arc with the inverse of its
product gives
$$
           w_I+d\ge 2(n-r_I),\qquad w_J+d\ge 2(n-r_J).
$$
Indeed on each orbit the transposition expansion of a product equal
to one must join cycles at least once per first connection between
components and split equally often. Adding the inequalities yields
$r_I+r_J\ge n-d+1$. There are $n-d$ edges, so the graph is a tree and
both inequalities are equalities.

Second, on the $t_I+t_J$ orbits use the **joint orbits of $Q_a,Q_b$**
as edges. This graph too is a tree. To see this, use the
[cycle dependence calculation](removing-phases-from-the-positive-return-tour.md#dependencies-of-the-cycle-vectors).
Take one vertex per orbit of each adjacent pair $Q_i,Q_{i+1}$.
Each cycle of $Q_i$ joins its two containing vertices. The graph
is connected since the differences act transitively. Each vertex
gives a dependency. The cycle inequalities
$$
              c(Q_i)+c(Q_{i+1})\le |D_i|+2o(Q_i,Q_{i+1})
$$
and full binary rank force equality throughout and make the cut
space the whole dependency space. Here $o$ counts joint orbits.
Removing the edges of lists $a,b$ leaves $t_I+t_J$ components, since
each internal list identifies exactly the two copies of each of its
cycles. Dependencies supported on $a,b$ therefore have dimension
$t_I+t_J-1$. Directly their dimension is $o(Q_a,Q_b)$, one common
constant on each joint orbit. This proves the edge count and the
second graph is connected since all $Q_i$ together act transitively.

## Exact cost of the arc

Use the subgraph of adjacent pairs along $I$ with only the internal
list edges. Let $V_I,E_I$ be its vertex and edge counts. Its cycle
rank $e_I=E_I-V_I+t_I$ is the rank lost on deleting the internal
lists from the full test, since projection of the dependency space
to these edges is the cut space of this subgraph. Summing the
adjacent equalities gives
$$
        2E_I+c(Q_a)+c(Q_b)=w_I+2V_I.
$$
Consequently **either arc gives the same charge**
$$
          e_I+r_I-t_I=E_I-V_I+r_I
            =\frac{2n-c(Q_a)-c(Q_b)-d}{2}=h(K_a,K_b).            \tag{2}
$$
The terms are nonnegative since each difference orbit lies in one
list orbit on the arc. More precisely, put
$2G=d+2o(Q_a,Q_b)-c(Q_a)-c(Q_b)$. Then the tree identities give
$$
             h=G+(r_I-t_I)+(r_J-t_J),\qquad e_I=G+r_J-t_J .
$$

For four lists and an arc consisting of two steps this identifies the
[deletion charge](deleting-a-list-from-a-four-term-permutation-tour.md)
directly in the transposition metric.

## Decoding with sparse steps

A vertex of the arc graph records a connected plane pair by the
adjacent equality, using the first rotation and the inverse of the
second. Its incident cycles have definite slots in the decoded pair.
Endpoint lists give unpaired slots. Gluing the internal slots with
an offset for each shared cycle identifies the names from step to
step in common working coordinates.

Write $l=|D_i|$ at a step. Suppress a vertex whose orbit consists
of an identical cycle on both sides, continuing the slot through it.
A chain crossing the whole arc unchanged becomes an isolated component
with one cycle of specified length. Suppression preserves the circuit
rank. No chain can close since it advances strictly along the arc.

At a changed vertex keep first only the sites moved by $D_i$, taking
first returns in both rotations. All other successors agree. Thus
each kept site is preceded by the same string of unmoved sites in
either permutation, up to the previous kept site. Indeed any unmoved
predecessor is common to both and one can iterate backwards. Each cycle meets the kept
set by the definition of a change. The reduced pair has exactly the
original incident slots. It is connected and plane, also seen by
erasing parallel edges in opposite orders at their ends. Record its
rooted map in linearly many bits in the kept size by a plane spanning
tree, counts of additional ends in its corners, their noncrossing
pairing in contour order and the two colours.

There are at most $2l$ kept sites across that step. Record the step
of each changed vertex by a prefix code of length at most
$2+\log_2((2n-2)/l)$, using the prescribed weights. Record the
string lengths before the kept sites by self-delimiting integers
using $O(1+\log_2(1+b))$ bits for length $b$. They sum to at most
$n$ on this step. There are at most $4l$ incident slots including
boundary slots, with lengths summing to at most $2n$. Charging
each cyclic offset to one such slot costs at most
$O(l+l\log_2(1+n/l))$ bits per step by concavity, as do the strings.
The isolated components cost $O(n)$ in total. Thus these data cost
$O(n+T_I)$ bits, where $T_I$ restricts the sum to the arc.

Choose a spanning forest of the suppressed graph. Order components
by the least original name in each. Root each tree, mark the parent,
boundary and omitted slots and visit children in the resulting slot
order. This uses $O(n)$ more bits. The remaining internal slots
match in $e_I!$ ways at most, each edge going from an earlier to a
later step with one slot of each polarity. Expand the unchanged
chains between the recorded steps by transporting cycles identically.
Offsets already supplied give the net alignments. One obtains all
arc permutations in working coordinates.

The right differences on the arc are prescribed. Their $r_I$ orbits
refine the $t_I$ components. Give the set of the least original
names of the components and mark those names in working coordinates.
This fixes one orbit per component by propagation. Match the other
orbits in at most $(r_I-t_I)!$ ways. The image of one name fixes a
whole orbit, so the remaining offsets cost at most the product of
orbit sizes, at most $2^n$. Reading $Q_a K_a^{-1}$ now gives $g$.
By (2) the two factorials together are bounded by $h!$.

## Choosing endpoints after the multiplier

Delete consecutive repeated phases first, retaining at least two
entries in the singleton case. Every allowed insertion has at most
$4^n$ choices, since a prefix of a permutation splits its cycles
into oriented noncrossing partitions. For endpoints in different
gaps insert both. The length and transitivity conditions persist
and appending rows preserves full rank. Splitting a weight into two
increases $T$ by at most that weight. The two insertions and choice
of gaps thus fit (1).

Two endpoints in the same gap could be on different shortest paths.
Put $X=Q_i^{-1}$ and write $U=K_i A,V=K_i B$ with $A,B$ prefixes
of $D_i$. Write $L(P)$ for the span of binary differences within
cycles of $P$. For two prefixes $A,B$ of the same permutation,
$$
         d(A,B)=|A|+|B|-2\dim(L(A)\cap L(B)).
$$
This is the [two-prefix identity](paired-shortest-flags-and-minimal-positive-tours.md#the-length-identity)
on each cycle. The same equality holds for $X,D_i$ by the adjacent
cycle equality and for $X,A$ and $X,B$ by inserting each separately.
Indeed $d(X,A)=|Q_i A|$ and the orbits of $X,A$ are those of
$Q_i,Q_i A$. With spaces abbreviated by their permutation names,
$$
 h(U,V)=|X|-\dim(X\cap A)-\dim(X\cap B)+\dim(A\cap B)
       \ge |X|-\dim(X\cap D_i)=h(K_i,K_{i+1}).
$$
The inequality uses $A+B\subseteq D_i$ in the space notation.
So it suffices to take the old endpoints in this case.

## A linear change in the best parameter

Take a centre and four consecutive bins of $m$ other names each
on a circle. For any set of bins $A$, let $P_A$ read the centre
and those bins in circle order and fix all other names. Two such
permutations have distance $m|A\mathbin\triangle B|$ by the
two-prefix identity. Take the four $K_i$ to omit just bin $i$,
in order. Total length is $8m=2n-2$. To see transitivity, let
$z$ be constant on difference orbits. Then $z_{K_i^{-1}x}$ is
independent of $i$ for every $x$. For each noncentral $x$ this
equals $z_x$ by the phase fixing $x$, so the equality also holds
at the centre by bijectivity. Since the $K_i$ together are transitive,
$z$ is constant.

At $g=1$ every noncentral letter has a singleton word in some list
and then a remaining word kills the centre. All six old pairs have
$h=2m$. Between the first and second take the permutation omitting
both their omitted bins. Between the third and fourth do the same.
Both insertions are shortest by the distance formula. Their moved
bins are disjoint, and the two new endpoints have $h=0$.
This illustrates the gain for individual multipliers. The count
with $H=0$ covers all multipliers admitting such endpoints.

[Checks of both orbit trees, arc ranks, insertions and the four bins](verify_tour_arcs.py)
