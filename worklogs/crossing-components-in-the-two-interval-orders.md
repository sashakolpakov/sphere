# Crossing components in the two interval orders

Take the [two interval orders](two-systems-of-interval-words-in-the-modular-mother.md)
$P,Q$ on $n=4g$ marks partitioned into $g$ red and $g$ blue pairs.
Write $X=P^{-1}Q$, with $c(X)=2g$. Each colour is noncrossing
separately in both orders. We use just the necessary binary rank
condition on the interval words. The difference $M$ of the two
red-by-blue crossing matrices is invertible over $\mathbb F_2$.

In each order separately join two pairs if their ends alternate.
Take the connected components, including isolated pairs. Restrict
$P$ to the marks of each of its components to get a permutation $P_0$
with one cycle per component. Form $Q_0$ in the same way.
Let $H$ be the bipartite multigraph on the $P_0,Q_0$ cycles with
one edge per **pair**, joining its two blocks. Write
$$
       V=c(P_0)+c(Q_0),\qquad h=\#\mathrm{components}(H),\qquad
       z=2g+h-V .
$$
Thus $z$ is the number of edges outside a spanning forest of $H$.

The number of simultaneous classes with given $g,z$ is at most
$$
                             C^g g^z .                           \tag{1}
$$
In particular a superexponential family must have unbounded
$z\log(g+1)/g$. If all pairs together are noncrossing in one order
then $z=0$. The same holds if the union of the two crossing graphs
is a forest, counting a repeated edge twice. Indeed its number of
edges is then $2g-h$, and the separate crossing graphs are forests,
so $V=2g+h$.

The proof gives an exact decomposition. The permutations
$$
   A=P_0^{-1}Q_0,\quad L=P_0^{-1}P,\quad R=Q_0^{-1}Q,\qquad
                      A=LXR^{-1}
$$
satisfy
$$
    c(A)=z+h,\qquad \#\mathrm{orbits}\langle L,X,R\rangle=z+1 .
$$
On each orbit the three factors of $A$ form a plane rotation system
described below. Their incidence graph with the components of $H$,
one edge per $A$ cycle, is a tree. Thus $H$ contains all the potentially
superexponential choices. The arbitrary cut bound allows splitting a
crossing component and even cutting between the ends of a pair.

## The cycle bound from the interval words

The components of one crossing graph give a noncrossing partition
of the marks in that order. To see this, fix a component. Any pair
outside it lies in a single gap between successive component marks.
Otherwise the two complementary intervals of that pair would both
contain component marks, and the component would separate into
nonempty parts on the two sides since no component pair crosses the
given pair. The other pairs connected to this outside pair lie in
the same gap by propagation along crossings. In particular the
partition is noncrossing. Consequently
$$
             |L|=c(P_0)-1,\qquad |R|=c(Q_0)-1,
             \qquad |\sigma|=n-c(\sigma).
$$
For example one can join the blocks to the original order by a
single transposition for each interval block removed recursively.
A join reduces the number of cycles by at most one, proving equality.

Over $\mathbb F_2$ take a function $f$ constant on $A$ cycles. Put
$$
             w_i=f_i+f_{P_0^{-1}i}=f_i+f_{Q_0^{-1}i}.
$$
On the edge for pair $\{i,j\}$ put $w_i+w_j$. These edge values form
a cycle vector on $H$, since at every vertex they sum to zero by
telescoping. Its cycle space has dimension $z$.

Suppose the edge values vanish. Now $w$ is constant on each pair.
For any blue pair sum $w$ on the half-open interval after its first
end through its second, in the $P_0$ and $Q_0$ orders of its blocks.
Both sums are the same by telescoping. The blue contributions agree
since the pair itself contributes once and every other blue pair
contributes zero modulo two. The red contributions detect exactly
the red pairs crossing this blue pair, all of which belong to the
respective blocks. Thus $M^T$ kills the red values of $w$. Likewise
$M$ kills the blue values. Invertibility gives $w=0$.

The kernel therefore consists exactly of functions constant on
$\langle P_0,Q_0\rangle$ orbits. These are the components of $H$
because both ends of each pair lie in the same block of each order.
We have proved $c(A)\le z+h$.

## Equality and the tree

Put $o=\#\mathrm{orbits}\langle L,X,R\rangle$. Make a bipartite
incidence graph $I$ on these orbits and the $h$ old components.
Each $A$ cycle lies in a unique part on both sides and gives an edge.
It is connected. Indeed a connected component of $I$ determines a
nonempty union of mark sets invariant under $P_0$ on the old side
and $L$ on the new side. The product $P_0L=P$ is full. Hence
$$
                         o+h\le c(A)+1 .
$$

For the three factors $L,X,R^{-1}$ put one black vertex per mark and
three types of white vertices, the cycles of the respective factors.
Join each black vertex to the three cycles containing it. Rotate at
white vertices by their factors. Rotate at black vertices in the order
$R^{-1},X,L$. Following an edge and taking the next at arrival, the
return to a black departure of type $R^{-1}$ acts by $LXR^{-1}$,
so the number of circuits is $c(A)$. There are $3n$ edges and
$n+c(L)+c(X)+c(R)$ vertices. The permutation cycle inequality on
each of the $o$ components gives
$$
  c(L)+c(X)+c(R)+c(A)\le 2n+2o,\qquad
                     z-h+2+c(A)\le 2o .
$$
Together with connectedness this forces $c(A)\ge z+h$. Equality
holds everywhere, giving the tree and the plane rotations.

## Counting the records

Use ordered incidences at each vertex of $H$, listing its pairs in
order of first appearance after an arbitrary origin in its cyclic
list of marks. With this order the mark list can be stored at linear
bit cost. Record the colours and the two noncrossing parenthesis
strings, and use the prescribed order for the first ends. Give one
bit at each edge to indicate which ends correspond. This records
$P_0,Q_0$ and the pairs on the same names up to renaming.

An ordered graph with $O(g)$ incidences and $z$ edges outside a
spanning forest costs at most $C_1^g g^z$ choices. Use rooted ordered
trees with slots for the $2z$ remaining ends in the orders, then
pair those slots in at most $(2z-1)!!$ ways. Origins and bounded
labels cost exponentially many choices. This argument applies
to disconnected graphs by ordering their rooted trees.

A rotation graph with $O(g)$ incidences and total Euler defect $2k$
from equality costs at most $C_2^g g^{2k}$ choices. In each component
take a spanning tree on its circuits, using the edges between them.
This is possible since turning around circuits and reversing edges
generates the same orbits as turning around vertices and reversing
edges. Remove these tree edges. Each removal joins two different
circuits, preserving connectedness since a bridge has both sides on
the same circuit. The remaining graph has one circuit per component,
hence $2k$ edges outside a spanning forest. The preceding code applies.
Reinsert the removed edges using ordered slots on the single circuit
of each component. The pairing is noncrossing since every insertion
splits a circuit. Two interlaced pairs inserted first would lose two
circuits from the maximum. This costs exponentially many choices.
An isolated vertex uses a single empty circuit. Here $k=0$, so all
the three-factor rotations cost exponentially many choices.

It remains to identify the $A$ cycles on the two sides. At each
component of either kind fix an enumeration of its cycles from
its own record. The incidence tree can be written as a rooted ordered
tree, placing the children in this enumeration after reserving the
parent edge. Give the index of the parent edge at each nonroot
vertex. The product of the degrees is at most exponential. Write the
component records in traversal order, with linear-size delimiters.
This avoids a permutation of repeated components. For a matched
cycle of length $a$ give one of $a$ starting phases. Their product
is again at most exponential. The resulting identification recovers
all marks and $P=P_0L,\ Q=Q_0R$. This proves (1).

## A single connected union suffices

Let $B_g$ count the passing classes for the actual group test whose
two crossing graphs have connected union, equivalently $h=1$. Then
$$
 B_g\le E_g\le C^g\sum_{g_1+\cdots+g_h=g,\ g_i\ge1}
                            \prod_{i=1}^h B_{g_i}.                \tag{2}
$$
Here the sum runs over all ordered compositions, allowing any $h$.
Thus unbounded $\log(1+E_g)/g$ is equivalent to unbounded
$\log(1+B_g)/g$.

First split the two orders as above. Inside each interval word for
a blue pair one can read just the crossing block containing it in
that order. Indeed the intervening gaps between its successive block
marks consist entirely of complete outside pairs, whose red letters
cancel by noncrossing. Hence the presentation is the free product
of the presentations on the $H$ components. Each passes separately.
The crossing-difference matrix splits into rectangular blocks on
these components, so invertibility requires the same number $g_i$
of pairs of each colour in each component. The inequality
$c(A)\le z+h$ holds separately on every component by the same
cycle-vector proof. It is saturated separately by total equality.

On one component keep its local orders $P_0,Q_0$. At every step
write $A=P_0^{-1}Q_0$ for the current relative permutation. If
$P_0$ has more than one cycle then some $A$ cycle meets distinct
$P_0$ cycles, by transitivity of $\langle P_0,A\rangle$. Choose
two such marks and multiply $P_0$ on the right by their transposition.
This concatenates two cyclic blocks and splits one $A$ cycle.
The joint action stays transitive since the partition into $P_0$
cycles only coarsens. The two joined blocks contain only complete
pairs. Concatenation adds no crossings and preserves the interval
words since a full inserted block has trivial red product. Repeat
until $P_0$ is full and do the same for $Q_0$. If the component
started with $V_i$ blocks in total then its initial relative cycle
count $2g_i+2-V_i$ has increased by $V_i-2$. Thus the final orders
give a class counted in $B_{g_i}$.

The original local data are recovered by splitting that class back
into its crossing blocks. Consequently each component record on
the old side of the incidence tree can be specified by a class
counted by $B_{g_i}$. The tree, the plane rotations on the new
side and all the phases still cost exponentially many choices.
This proves (2).

## Arbitrary cuts and their cost

More generally partition the marks into any blocks on each side,
taking $P_0,Q_0$ to be the restrictions to those blocks. Use the
incidence graph $K$ with one edge per **mark**. Put $h$ equal to its
number of components and keep $V,z$ as above, so $z$ can now be
negative. Let $\partial$ be the binary vertex-edge incidence of $K$
and $J$ the space of vectors constant on pairs. Define
$$
 d=\mathrm{rank}(\partial|_J),\qquad
 2l=|L|-c(P_0)+1+|R|-c(Q_0)+1 .
$$
Here $d$ charges separating paired marks, and $l$ charges interleaved
blocks. Both are nonnegative integers, the latter by the transposition
distance and its parity. If $I$ has excess $\delta=c(A)+1-o-h$ and
the three-factor rotations have Euler defect $2k$, then
$$
                    k+\delta\le d+2l .                         \tag{3}
$$
In particular the records admitting **whole-pair blocks** with given
$z,l$ cost at most $C^g g^{z+4l}$ choices. This permits splitting up
a crossing component in either order. For **noncrossing blocks**
even when pairs themselves are split, the bound with given $z,d$
is $C^g g^{z+4d}$. For arbitrary simultaneous cuts one can use
$C^g g^{z+8d+6l}$.

To prove (3), the vectors $w$ obtained from $f$ lie in $\ker\partial$.
The projection of this space to pair sums has dimension
$$
         (4g-V+h)-(2g-d)=z+d .
$$
In its kernel $w$ is paired. Choose prefix values $p_i$ immediately
after mark $i$ around the full order, so $w_i=p_i+p_{P^{-1}i}$.
They exist since $w$ has total sum zero. Define $q$ likewise for $Q$.
The vector $u=p+f$ modulo functions constant on $P_0$ blocks ranges
over a space of dimension at most $|L|-c(P_0)+1$. Indeed its
$P_0$ differences are
$$
                    u_i+u_{P_0^{-1}i}
                     =p_{P^{-1}i}+p_{P_0^{-1}i}.
$$
The allowed $p$ with $w$ summing to zero on each $P_0$ block form
a space of dimension $n-c(P_0)+1$ since the full difference map
has just the constants as kernel and its image is the even-sum
space. The displayed right hand side vanishes on a subspace of
dimension $c(L)$ contained in that allowed space. Apply the same
calculation to $q+f$ on the other side.

For paired $w$, the pair sums of $p+q$ are exactly the action of
the full crossing-difference matrix with off-diagonal blocks $M,M^T$
on the $2g$ pair values of $w$, by summing on the full intervals.
But $p+q=(p+f)+(q+f)$. The two block-constant contributions to
these pair sums have combined dimension $d$, since their map is
the transpose of $\partial|_J$ in the pair indicator basis.
The other contributions have dimension at most $2l$. By invertibility
the paired $w$ thus have dimension at most $d+2l$. Adding the $h$
dimensions for $w=0$ gives
$$
                  c(A)\le z+h+2d+2l .
$$
The same connectivity proof applies to $I$ using $K$. Substitution
in the Euler calculation gives
$2(k+\delta)=c(A)-z-h+2l$, proving (2).

For whole pairs the first graph is still $H$ and $d=0$. The
three-factor rotations cost an extra $g^{2k}$ up to exponentials.
The incidence graph costs a further $g^\delta$ by the ordered graph
code, reserving the surplus slots in the component enumerations.
This gives the stated $z+4l$ exponent.

For noncrossing blocks $l=0$. Merge the blocks on each side incident
with the two ends of any one pair, taking the equivalence closure.
The number of merges per side is at most $d$ since it is the rank
of the projected incidence on that side. If the number of components
falls from $h$ to $h-b$, the graph on pairs now has excess at most
$z+2d-b$. At each merged vertex read its marks in their original
cyclic order. The old blocks on them form a noncrossing partition,
recorded at exponential cost by the Catalan bound. This recovers
the original $P_0,Q_0$ and all their $A$ cycles within each merged
component. On the old side of $I$ group the vertices according to
these same merged components. The resulting graph remains connected
and its excess is $\delta+b$. Thus the total exponent is at most
$(z+2d-b)+2k+(\delta+b)\le z+4d$, as claimed.

Finally allow both kinds of cuts at once. Use the same merged graph.
On each shore there are at most $2d$ old blocks involved in nontrivial
merges. To recover them take their union and restrict the original
order and its block permutation to this union. The permutation
defect $|\sigma^{-1}T|-c(\sigma)+1$ for a full order $T$ and its
block permutation $\sigma$ cannot increase on restriction. Indeed,
when deleting a mark $i$ fixed by $\sigma$, the relative permutation
just skips $i$, so the defect is unchanged until the last mark.
Otherwise, with $a=\sigma^{-1}i,\ b=T^{-1}i$, first make $i$ fixed
in both permutations. The new relative product is
$(i\,a)\sigma^{-1}T(i\,b)$. These transpositions cannot both join
cycles because the final product fixes $i$. Hence the cycle count
has not decreased before omitting $i$, and drops by at most one
overall. The block count is unchanged, giving the defect inequality.

On that union we can therefore record the two restricted permutations
using the rotation code with one vertex of rotation $T$ and the
opposite shore of rotation $\sigma^{-1}$. Over both shores this
costs at most $C^g g^{2l}$. Name for each recovered block its merged
vertex at cost $g^{4d}$ up to exponentials. Reading $T$ restricted
to the marks assigned to each vertex, with one origin there,
aligns it to the recorded cyclic list. This suffices to recover
all original blocks. The previous count, now with
$2k+\delta\le 2d+4l$, gives the asserted mixed bound.

## A rank consequence for the two displays separately

Suppose just one of the two red-by-blue crossing matrices has binary
rank $s$. The bound is at most $C^g g^{4s}$. Call the rank-$s$
order $Q$, take $P_0=P$, and $Q_0$ the product of the $2g$ pair
transpositions. Then $z=d=0$ and $l=s$. To see the last identity,
write one bit on each pair and let $v_i$ be the bit at mark $i$.
Take prefixes $p_i+p_{Q^{-1}i}=v_i$. The full crossing matrix
kills the pair bits exactly when for every pair $i,j$ its strict
interior sum is zero, so $p_i=p_{Q^{-1}j}$ in both directions.
Thus $p$ is constant on the cycles of $Q^{-1}Q_0$. Conversely any
such $p$ yields paired differences and lies over a kernel vector.
Only constant prefixes give zero bits. Hence
$2g-2s=c(Q^{-1}Q_0)-1$, as required.

[Binary maps, orbit trees and arbitrary cuts](verify_interval_crossing_components.py)
