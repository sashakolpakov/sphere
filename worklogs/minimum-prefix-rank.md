# Switching at the minimum crossing rank in the cubic action

Use the [cubic comparison](two-prefixes-one-cubic-pin.md) and
the [signed crossing matrix](signed-crossings-of-the-two-prefixes.md).
Write $p=k-c(P)=b=k+1-c(u)-c(w)>0$ and take
$\operatorname{rank} X=p/2$. Thus $p=2h$.
We require full rank of the flow differences at least over
the binary field. The crossing rank itself is independent of
the field. We give a smaller permutation problem on just the
two copies of the moved sites of $P$ and its exact reversal
when $u,w$ have one fixed point each.

## Three plane pairs after the switch

Put
$$
   v=P^{-1}wP,\qquad S=v^{-1}u=P^{-1}TQ,\qquad Q=u^{-1}Pu .
$$
The following identities are immediate from the crossing formula
and the two prefixes.
$$
             c(S)=c(SP)=c(SQ^{-1})=p+1,\qquad
             T=P S Q^{-1}.                                      \tag{1}
$$

The switched pair $u,v$ is transitive. Indeed, a function on its
orbits is simultaneously constant around the $u,v$ cycles.
Equivalently the two original vertex functions can be chosen
to give equal values on the ends of the switched edges. To see
the rank argument explicitly, use variables at all $u,v$ cycles
and take the difference at every edge. Sum these differences
on each $P$ cycle. This linear system is unchanged if $v$ is
changed back to $w$, since the permutation of the second ends
is within $P$ cycles. Its transpose has kernel the flows of the
original graph constant on the $P$ cycles, hence zero. There
are $k+1-p$ variables and $k-p$ sums, leaving just the common
constant in the kernel. Thus there is one switched orbit.
The switched flow differences also have full rank, by the
same invariance of the transpose kernel.

Now $c(u)+c(v)+c(S)=k+2$, so $u,v$ give a connected plane
pair. Make two graphs on the same $p+1$ vertices, the cycles of
$S$. For the first join the vertices visited by each $P$ cycle,
and for the second do so for each $Q$ cycle. Let $g_-,g_+$ be the
component counts, including isolated vertices. The Euler inequality
applied to $(S,P)$ and $(S,Q^{-1})$, using products for the face
rotations, gives
$$
      2g_\pm\ \ge\ c(S)+(k-p)+(p+1)-k=p+2 .
$$
Both inequalities are equalities. In fact for any function $a$
on the $S$ vertices
$$
                    y_i=a_{[i]}-a_{[u^{-1}i]}
$$
is a switched flow, since $[u^{-1}i]=[v^{-1}i]$. Brackets mean
$S$ cycles. If $a$ is constant on both component partitions,
$y$ is constant on every $P$ cycle and therefore zero. This
forces $a$ constant by transitivity of $u,v$. Consequently the
bipartite graph with one edge for each $S$ vertex, joining its
two components, is connected. Its $p+1$ edges force
$g_-+g_+\le p+2$, as required.

We obtain two more plane pairs, now possibly disconnected,
and a tree on their components with $h+1$ vertices on each side.

## Removing all singleton blocks

Use two copies $-i,+i$ of each site. Define
$$
 \begin{aligned}
    F_0(-i)&=+u i,& F_0(+i)&=-v^{-1}i,\\
    J_0(-i)&=+i,& J_0(+i)&=-i,\\
    A_-(-i)&=-P i,& A_+(+i)&=+P^{-1}i .
 \end{aligned}
$$
Each $A$ fixes the other shore. Put $A=A_-A_+$.
The cycles of $F_0$ correspond to the vertices $[i]$ above,
with $-i$ on $[i]$ and $+i$ on $[u^{-1} i]$.
Let $m$ count the moved names of $P$ and retain both copies
of these names. Call the first return of $F_0$ there $F$ and
the restriction of $J_0$ there $J$. Keep the symbols
$A_-,A_+,A$ for their restrictions.

The reduced data obey all of the following.
* There are $m$ slots of each sign and the two nontrivial
  permutations on their respective shores have no fixed points.
  Each has $m-p$ cycles on that shore and $p<m\le2p$.
* $J$ matches opposite signs and $JAJ=A^{-1}$.
* $c(F)=c(FA_-)=c(FA_+)=p+1$ and $FA$ is full.
* The pair $F,J$ is connected plane, in particular
  $c(FJ)=m+1-p$.

Indeed $F_0J_0$ acts as $v^{-1}$ on negative slots and $u$
on positive ones, giving the original plane equality after
the switch. The graph on $F_0$ cycles using just the retained
$J$ edges is connected. A function constant across those edges
gives a flow by the displayed formula for $y$, vanishing on
the moved sites and thus constant on every $P$ cycle. Hence
it is constant. This proves that every $F_0$ cycle meets retained
slots. Removing the other edges keeps planarity. Algebraically
each removal changes the face count by at most one and the
Euler upper bound drops by one at every step. Taking first
returns then changes no count, since none of the cycles of
$F_0$ consists entirely of erased slots. The three counts for
the $A$ products follow also by first return from (1), using
the squares on negative slots. A cycle entirely on erased slots
would have been an $F_0$ cycle there.

## What the plane data determine

Up to simultaneous renaming there are only $C^p$ possibilities
for $(F,A_-,A_+)$ at a pass, without supplying $J$. Indeed on
each shore use one vertex per $F$ cycle, allowing an empty vertex
if no slot of this sign remains. The rotation is the first return
of $F$ to this shore. With the blocks given by $A_-$ or $A_+$
these are precisely the two systems of plane components above
after deleting singleton block vertices. The component tree is
unchanged. Root the tree at a component. Supply the rooted plane
incidence map of that component, then recursively the components
attached to its vertices in a deterministic order. In a nonroot
component the attachment vertex is distinguished by its root.
Empty vertices are isolated components. Each component uses
linear space by a rooted plane tree and noncrossing remaining
edges, as in the [two-orbit code](two-orbit-tests-for-one-bijection-in-the-free-mother.md).
There is one child at each vertex except the attachment vertex.
The total number of vertices, slots and components is linear.
Finally interleave the two lists at each vertex to give $F$,
including a starting corner of each nonempty list. The product
of the list lengths is at most exponential. This proves the
claim.

Thus the remaining registration is a matching $J$ constrained by
planarity and $JAJ=A^{-1}$. Once $J$ is supplied the following
local choices cost only another exponential factor.

## Exact inverse with the two cubic fixed sites

Start from any reduced data satisfying the four bullet conditions.
At each cycle of $FJ$ replace its vertex by a tree with the same
cyclic list of incident slots. At each new vertex all slots must
have the same sign, including slots of new edges. Join opposite
signs in each new edge. Require all degrees to be three except
one degree-one vertex of each sign in the whole system. Vertex
degrees count all incident slots, including the old ones.
The one-vertex tree is allowed. The prescribed list means that
after following each internal matching and the vertex rotations
the first return at old slots is exactly the original cycle.
This is a purely local operation. It is reversible because the
erased edges above form a forest on the $F_0J_0$ vertices.
Indeed replacing all those transpositions by fixed points
decreases $c(F_0J_0)$ by exactly their number, by planarity
and connectedness after deletion on the $F_0$ vertices.
Thus all multiplications merge cycles, in any order.

Write $J_0$ for the extended matching, $V$ for the new vertex
rotation and $F_0=VJ_0$. Each tree has old slots, so its contour
has no additional cycle. Therefore the first return of $F_0$ is
$F$ and all the $A$ product counts persist, extending $A$
by the identity. Label each $J_0$ edge by one name. Then $V$
defines $u$ on positive slots and $v^{-1}$ on negative slots.
The two copies of $A$ give $P$ and its inverse by the intertwining
condition. Set $w=P v P^{-1}$, $Q=u^{-1}Pu$. The squares on
negative slots give (1) and a full cycle $T=P S Q^{-1}$, whence
the two prefixes. The pair $F_0,J_0$ is still connected plane.
For $k$ edges we have $c(V)=k+1-p=(2k+4)/3$, so $k=3p+1$.
This also bounds the total tree description by $O(p)$ bits
using rooted ordered trees and sign marks.

Finally impose the original [group rows](two-prefixes-one-cubic-pin.md)
at the unique fixed point $o$ of $u$. If $L_p$ counts simultaneous
classes of reduced data admitting at least one such passing
expansion, the forward and reverse constructions give
$$
                 L_p\le288(3p+1) S_{12(3p+1)} .
$$
Indeed naming the full $T$ and forgetting the local choices
recovers the reduced input from each named action. No multiplicity
from guessing a forest is needed.

## A necessary group on the reduced data

Use one letter $a_D$ per $F$ vertex and fix one of them to one.
Require the word $a_{[+i]}^{-1}a_{[-i]}$ to be constant around
each negative block of $A_-$. Here $-i,+i$ name the two slots
of a matched edge, and brackets denote $F$ vertices. A passing
expansion forces this group to be trivial. Extend the vertex
letters along the corresponding $F_0$ cycles. Put
$$
               y_i=a_{[u^{-1}i]}^{-1}a_{[i]} .
$$
These values are constant on $P$ cycles and the product in
order around every $u$ or $v$ cycle telescopes, including at
the singletons. The original $w$ product at $Pi$ is the $v$
product at $i$ because $w=P v P^{-1}$ and $y_{Pi}=y_i$.
This proves the pinned equations. If they force all $y_i=1$,
connectedness forces all $a_D=1$.

More precisely the reduced group is obtained from the pinned
one by also killing all the products
$$
    r_i=y_i y_{u i} y_{u^2 i},\qquad
    s_i=y_{P i}y_{P v i}y_{P v^2 i}
$$
when products on singleton cycles are interpreted as their
single letter for this statement. Indeed the original equations
then force $y_i=y_{Pi}$ except possibly at $o$, hence there too
by its $P$ cycle. At a singleton the letter is one. The
remaining $u,v$ cyclic products are one and yield the displayed
potentials. For an elementary proof choose a spanning tree of
the graph on $u,v$ cycles. The complementary edges form a
tree on $F_0$ vertices. This follows by contracting the first
tree in the plane pair, leaving one vertex, then using Euler
and transitivity on the other side. Use those complementary
edges to integrate the potentials, starting at the pinned
vertex. In every cyclic word the factors
$a_{[u^{-1}i]} y_i a_{[i]}^{-1}$ telescope to one. They already
vanish on the complementary edges, so eliminating at leaves of
the first tree makes them one everywhere.

[Checks of the switch, tree and local reversals](verify_minimum_prefix_rank.py)
