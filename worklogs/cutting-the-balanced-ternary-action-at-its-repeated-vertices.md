# Cutting the balanced ternary action at its repeated vertices

Use [the balanced ternary square test](a-balanced-ternary-tree-and-one-paired-square-system.md)
on a fixed tree with $r=2s+1\ge3$. Permutations act rightmost first.
Put $T(i)=i+1\bmod r$, $L=VT^{-1}$. In the closed walk of $H$ the
slots in order are
$$
      2i:v_i\to u_i,\qquad 2i+1:u_i\to v_{Ti}.
$$
The $u$ vertices are the cycles of $U$ and the $v$ vertices those
of $L$. These permutations have $s+1$ cycles each. A vertex occurring
$k$ times has degree $2k$. Call it a hub if $k\ge2$. Let $h$ be the
number of hubs. Both types have a hub, since $|U|=|L|=s>0$ in
transposition length.

Pair $2i$ with $2\pi i+1$. Recall that a pass requires the four
cycle counts of $\pi,T\pi,U\pi,V\pi$ to sum to at least $r+3$, and
the group given by
$$
                   a_{u_i} a_{v_i}^{-1}
                = a_{u_{\pi i}}a_{v_{T\pi i}}^{-1}                \tag{1}
$$
to be trivial, with one variable of each type set to one. We may
choose the two pinned variables at hubs. Indeed, multiplying all
$u$ values on the left by a common factor and all $v$ values on the
left by another preserves the equations. The unique normalization at
a new pair of pins is reversible over every group.

We give an equivalent test using just two permutations of hub
occurrences, a forest, and $h-1$ words in $h-2$ letters. On any
fixed tree the number of passes is at most
$$
                         C^r h!.                                \tag{2}
$$
In particular paths with many degree-two vertices need no
registration factor in this bound. The last section gives a
version omitting additional repeated vertices.

## Cuts and permutations

Name a gap by the slot immediately **before** it. Thus $u_i$ has
a gap at $2i$, and $v_j$ has one at $2j-1$ modulo $2r$. Cut at
all occurrences of hubs, giving the set $C_0$. Write $S$ for its
cyclic successor in the slot order. For each $c\in C_0$ let $P_c$
be the path of slots from just after $S^{-1}c$ through $c$, inclusive.
The number of paths is
$$
                  |C_0|=2r-(r+1-h)=r+h-1.
$$
Write $a_c$ for the variable of the hub at a cut. Distinct
occurrences of that hub use the same variable.

Let $I,J$ be the unions of nonsingleton cycles of $U,L$,
respectively. On $I$ take the first return $R$ of $\pi$, and
on $J$ take the first return $D$ of $T\pi$. Here first return
means following the permutation to the next retained index,
including a return to the same index. Define
$$
 \rho(2i)=2R i,\qquad
 \rho(2j-1)=2D^{-1}j-1,\qquad
 \Lambda=S\rho .                                                 \tag{3}
$$
The inverse on the second type is important.

Make a graph $G$ with a vertex for each path $P_c$ and an edge
for each matched pair, at the two paths containing its slots.
Allow loops and multiple edges. Its cyclic order at $P_c$ is the
forward order of its slots with a marked gap between last and first.

## Exact test and converse construction

The following are necessary and sufficient.

1. $G$ is a forest.
2. The two pairs $(U|_I,R)$ and $(L|_J,D)$ are transitive and
   plane in product convention. For $(W,Q)$ on $k$ sites this
   means $c(W)+c(Q)+c(WQ)=k+2$ and joint transitivity.
3. Pin the two chosen hubs. In their remaining variables the
   following words on the cycles $B$ of $\Lambda$ present the
   trivial group.
   $$
             \prod_{c\in B}^{\Lambda} a_c^{-1} a_{\rho c}=1.      \tag{4}
   $$

One can instead start with any two permutations $R,D$ satisfying
2 and 3. For each cycle of $\Lambda$ provide a tree with the
corresponding paths as vertices. Require the degree at each
vertex to equal its path length and mark a gap in its cyclic
order. Read slots in path order from just after that gap.
Require each tree edge to join an even slot and an odd slot.
Finally require the **backward** contour to visit the marked gaps
in the prescribed cycle order, as defined below. These local trees
are precisely the additional data needed. They give all the
pairings realizing $R,D$ and meeting the test. In particular a
cycle for which no such tree exists contributes no pairings.

### The forest is forced by binary rank

If $G$ has a cycle, mark its matching edges with one over
$\mathbb F_2$ and the rest with zero. This includes a loop by
itself or a pair of parallel edges. Give each slot the value
of its matching edge. Every path now has sum zero, so with all
hubs zero one can integrate these differences separately along
each path. The internal vertices occur only once in the whole
walk. The resulting vertex values therefore satisfy (1), including
the pins. Some difference is nonzero, contradicting a pass.
For a forest the number of components is $r+h-1-r=h-1$.

### The backward contour

Starting from a marked gap of $P_c$, take its preceding slot,
cross its matching edge, and go to the gap just **before** the
partner slot. If that gap is unmarked, continue by taking its
preceding slot, crossing the matching, and so on. When the gap is
marked we are at the **start** of a path. Record the marked
vertex of that path, using its **ending** cut as its name, then
continue from its last slot. Equivalently, on the slots of the
graph apply the matching followed by the cyclic predecessor at
the arrival vertex and record a vertex whenever its last slot
is reached.

On the original full list, crossing the matching and reading
the gap before the partner sends
$$
      2i\longmapsto 2\pi i,\qquad
      2j-1\longmapsto 2\pi^{-1}(j-1)-1.
$$
Thus the first marked gap encountered has original gap name
$\rho c$, and its path ends at $S\rho c$. This proves (3) for
the contour. Each tree has a single contour, as is seen by
deleting a leaf and shortcutting the out-and-back visit.
Consequently its gaps form one cycle of $\Lambda$.
The same calculation proves that the proposed trees in the
converse have precisely the stated first returns, since
$\rho=S^{-1}\Lambda$.

### The two plane tests

Every cycle of $\pi$ meets $I$, and every cycle of $T\pi$
meets $J$. Otherwise the corresponding backward walk closes
without encountering a marked gap, an impossibility in a tree.
The deleted indices are fixed points of $U$ or $L$, respectively.
For example $U\pi$ follows $\pi$ until reaching a retained index
and applies $U$ there. Thus its first return is $(U|_I)R$, every
cycle meets $I$, and
$$
             c(\pi)=c(R),\qquad c(U\pi)=c((U|_I)R).
$$
The analogue holds for $T\pi,LT\pi=V\pi$. The joint orbits
restrict bijectively, since the suppressed chains just run along
the first-return steps. The fixed points lost in the native
permutation and the drop in degree cancel in the plane equality.

For clarity, triviality of (1) forces both original pairs to
be transitive. Set all $v$ variables to one and give the $u$
variables constants on the orbits of $U,\pi$. The resulting
solutions force a single orbit. Interchanging types gives the
other assertion. The two plane inequalities now bound each
sum of two counts by $s+2$. The required sum is $r+3=2s+4$.
Hence both equalities are necessary, and conversely the two
reduced plane tests suffice for the required sum.

### Eliminating the matching letters

Give pair $i$ the common value $x_i$ in (1). A slot traversed
forward has label $x_i^{-1}$ when even and $x_i$ when odd, the
variable at its start times the inverse variable at its end.
Write $X(P_c)$ for the resulting ordered path product. Eliminating
the degree-two variables gives precisely the rows
$$
          X(P_c) M_c=1,\qquad M_c=a_c a_{S^{-1}c}^{-1}.           \tag{5}
$$
Conversely these rows restore all internal variables uniquely by
integration from the starting hub. Each $x_i$ appears once with
each sign. In a forest those occurrences are at distinct vertices.
Contracting a tree edge eliminates $x_i$ by joining the cyclic
words at the removed pair of inverse occurrences. Indeed rows
$x_i A=1,\ x_i^{-1}B=1$ become $AB=1$.

After all contractions only the markers $M_c$ remain. Their
cyclic order follows a matching edge and then continues **forward**
at its partner. This is the reverse of the marked order proved
above. One can see this directly at a gap by reversing every
step, or by splicing the two vertex lists at each contraction.
Thus the resulting word on a component reads the $M_c$ in
$\Lambda^{-1}$ order. Invert it and rotate one factor to get
$$
 \prod_{c\in B}^{\Lambda} a_{S^{-1}c}a_c^{-1}
       \ \sim_{\rm cyclic}\
 \prod_{c\in B}^{\Lambda} a_c^{-1}a_{S^{-1}\Lambda c}
       =\prod_{c\in B}^{\Lambda} a_c^{-1}a_{\rho c}.
$$
All eliminations were reversible. This proves the nonabelian
assertion in both directions.

## Counting the data

For fixed $R,D$, each component tree can be given anonymously,
rooted at the marked gap of the least cut in its cycle.
Read the ordered trees in order of these least cuts. Shape,
order, and one marked gap per vertex can be given at exponential
cost using a parenthesis code and mark gaps locally with a bit per
incident slot. The backward contour assigns the known names
in the cycle of $\Lambda$, starting at the root. The marks
then assign all the actual slots, recovering the matching and
$\pi$. This costs $C^r$ in total. This decoding argument uses
only the forest and the first returns. It works for any nonempty
cut set for which the path graph is a forest.

A plane permutation pair on $k$ sites up to simultaneous
renaming has at most $C^k$ possibilities, even allowing several
orbits. For instance specify each connected bipartite rotation
by a rooted spanning tree, the extra end positions in its
contour, and a noncrossing pairing of the extra ends. Indeed
adding the remaining edges must always split a current circuit
to attain the plane equality. Order the components and specify
their sizes in unary. To fix a known native permutation with
$m_d$ cycles of length $d$, it remains to assign native cycle
names and phases at cost at most $\prod_d m_d!d^{m_d}$.
Apply this to the two restricted pairs. The phases cost
only exponentially and the two native cycle counts sum to $h$.
This proves (2).

## Omitting repeated vertices

The following refinements are for counting. A repeated vertex
omitted from the cuts still has one common variable. The proof
of (5) cannot integrate its occurrences independently.

For a pass, form a directed multigraph $J_0$ on the components
of the original forest $G$. Each original cut $c$ gives an arrow
$$
                      [P_c]\longrightarrow [P_{Sc}]               \tag{6}
$$
labelled by its hub. For a set $M$ of cuts let $\beta(M)$ be the
ordinary cycle rank of these arrows, ignoring orientation and
counting loops and multiplicities.

**Exact defect.** Suppress the cuts in $M$, leaving at least
one cut. The new path graph has cycle rank $\beta(M)$. In fact
each suppressed cut concatenates its two neighbouring paths,
identifying their vertices without deleting any matching edge.
Its identification drops the number of graph vertices by one.
It drops the number of components by one precisely when its
arrow in (6) joins two previously disjoint components. Starting
from a forest proves the formula.

Let $\mathcal H$ be any set of $k$ omitted hubs, leaving at least
one hub of each type. Take $M$ to be all their occurrences. Then
$$
                    \beta(M)\le |M|-k.                           \tag{7}
$$
Indeed the binary matrix of (4) has column at hub $v$ equal to
the sum of the incidence columns of (6) labelled by $v$. The
negative occurrence of $a_c$ lies in the row of $P_c$ and its
positive occurrence lies in the row of $P_{\rho^{-1}c}$, the row
of $P_{Sc}$ by (3). Pin two retained hubs, one of each type.
The $k$ columns of omitted hubs are independent. Hence the arrows
of $M$ have incidence rank at least $k$. In fact one may select
one arrow per omitted hub giving a forest, by expanding a nonzero
minor multilinearly.

**Counting with omissions.** If $\beta(M)\le b$, the number
for this omission pattern is at most
$$
             C^r (h-k)!\,(2r)^b
                     \le C_1^r (h-k)!\, b!.                       \tag{8}
$$
The same bound allows choosing the omitted vertices separately
on each input, by marking them with a bitmap. To see this, give
only the first returns with these entire hubs omitted. The two
new pairs are plane on their orbits, since restriction to a union
of native cycles just deletes edges and whole native vertices
from the plane rotations, skipping the deleted positions at the
other vertices. This also follows one edge at a time by the
spanning-tree encoding or the rotation Euler equality.
This records the two permutations at $C^r(h-k)!$ cost.

Choose a spanning forest of the arrows in $M$. Mark by bitmap
the remaining $\beta(M)$ cuts to **restore**. The new path graph
is a forest by the exact defect formula. To give its first returns,
insert each restored slot into its type's current permutation in
fixed order, providing its successor among the present slots
including itself. The latter choice means a new singleton.
This specifies all the intermediate first returns, even when
some cycles were initially absent. It costs at most $(2r)^b$.
The anonymous forest decoder now applies. The second bound in
(8) uses $(2r)^b/b!\le e^{2r}$.

Here are two ways to remove some of this last cost.

* Restore for free, up to $C^r$, all cycles of $\rho$ lying
  entirely at one omitted hub. Mark their positions. At each hub
  the first return of the full permutation to its own native
  cycle is a noncrossing permutation in one of the two orientations,
  because restriction to that vertex leaves a plane pair with
  one native cycle. The marked cycles can therefore be supplied
  at exponential cost in the number of positions there. They are
  inserted as disjoint cycles. In (8) one may now use the cycle
  rank of (6) on the remaining omissions. This includes every
  singleton of $\rho$ among the free restorations.
* More generally, in each omitted hub take any disjoint blocks
  of consecutive occurrences **in $\rho$ order** to restore, all
  occurrences of a block belonging to that hub. Record the local
  first returns to each hub as above, and mark the positions and
  starts of the blocks. This gives their internal orders, since
  consecutive steps remaining at one hub are also consecutive
  in its local first return. If the still omitted arrows form a
  forest, at most one successor address per such block is needed
  in (8). Insert each block as a unit, pointing to its own start
  when creating a cycle. A complete cycle at one hub needs no
  address. Thus the number of blocks that must be inserted into
  other cycles may replace $b$ there.

### Distinct internal vertices on every path do not suffice

There is a passing seven-name example in which the longer paths
are individually simple and their path graph has a triangle.
Write a leaf as a dot and $t=(.,.,.)$. Take
$$
 \text{shape}=(.,(.,.,(.,t,.)),(.,t,.)),\qquad
 \text{preorder bits}=010110,\qquad
 \pi=(1,6,5,4,2,3,0)
$$
where $\pi$ is an image list starting at zero. The vertex names
at the gaps $0,\ldots,13$ are
$$
               0,1,2,1,4,5,4,5,2,9,10,11,2,9.
$$
The four counts in order are $2,2,3,3$. Pin names 2 and 9.
The equations at $i=1,0,4,3,5,6$ in that order give value one
at names $1,0,4,5,10,11$, respectively. Thus the group is trivial.

Omit hub 1, leaving cuts $2,4,5,6,7,8,9,12,13$. No path repeats
even an endpoint vertex. But the paths ending at $2,4,12$ have
slot lists $(0,1,2),(3,4),(10,11,12)$ and the matched pairs
$(0,3),(4,11),(12,1)$ give the triangle. Thus one needs a
condition on the identifications between paths, such as (6),
even under the no-repeat hypothesis.

[Checks of both contour directions, formal elimination, plane
restrictions, restorations and the seven-name example](verify_ternary_hubs.py)
