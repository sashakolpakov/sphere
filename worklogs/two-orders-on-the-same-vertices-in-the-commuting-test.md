# Two orders on the same vertices in the commuting test

Use a set of vertices $V$ and a set $E$ of squares, each square
specified by four different slots
$$
                       (i,si,Xi,sXi)
$$
at vertices of $V$ that may coincide. Thus $s$ and $X$ give
commuting matchings of the slots. Require $|E|=|V|-1$ and every
vertex incident to at least one slot. Give the slots at every
vertex **two independent cyclic orders**.

* For order A take the two $s$ edges in each square.
* For order B take the two $X$ edges instead.

Require the corresponding graphs with their orders to be connected
plane maps. The following construction realizes this data inside
the [commuting four-permutation test](four-permutations-and-a-commutator-equation-in-the-flag-mother.md)
on at most
$$
               \sum_{v\in V}(6d_v+40)(5d_v+40)
$$
names, where $d_v$ counts slots at $v$. In particular the cost is
linear for bounded degrees. Define $C$ with a row per square
on the vertex variables by
$$
                         z_i-z_{si}-z_{Xi}+z_{sXi},              \tag{1}
$$
where the subscript means the vertex of that slot. Remove one
vertex column. The absolute value of the resulting action's
principal cofactor is $\det(C)^2$.

Here is a sufficient test for the full group. Keep the live squares.
At any vertex in order A erase consecutive pairs $i,si$ from that
cyclic list, or in order B erase consecutive pairs $i,Xi$. If a single
slot remains there after the erasures, delete its square everywhere
and retire that vertex. Ignore retired vertices when choosing the
next one. Recompute erasures as needed. If all squares can be
deleted this way, the full group is trivial. Marking the external
slots in the resulting action recovers the input up to simultaneous
renaming at exponential marking cost.

## A rectangle exposing both orders

Use one component of $\pi,Y$ per vertex. We call the given slots
external, to distinguish them from sites internal to its rectangle.
For a vertex of degree $l$ put
$$
                 d=4l+40,\qquad r=d+2l,\qquad t=d+l.
$$
The names in this component are $(u,v)$ for $u\bmod r,v\bmod t$,
where $\pi$ advances $u$ and $Y$ advances $v$. At the old sites
$0\le u,v<d$ use all the $Q_j,D_j$ squares from the
[passing rectangle](a-commuting-rectangle-with-paired-directed-edges.md).
Residues in that old formula are still taken modulo $d$.

For each new row $u=d,\ldots,r-1$ add the square
$$
       ((u,c),(b,c),(a,c+1),(b,c+1)),\qquad
       a=d-1,\quad b=d-2,\quad c=10+2(u-d).
$$
It joins $u$ to row $a$ by one $X$ edge. For each new column
$n=d,\ldots,t-1$ choose a different pair of successive new rows
$j,k=j+1$ with $j=d+2h$ and $0\le h<l$. Add the square
$$
                 ((j,n),(k,4),(j,5),(k,5)).
$$
It joins $n$ to column 4 by one $s$ edge. The external sites are
$(0,n)$, one per new column. All other unused sites are fixed by
both $s,X$. There are no slot coincidences. In particular the new
row squares touch the old rows $a,b$ at columns from 10 to
$4l+9$, away from the old occupied offsets $[-2,7]$.

First leave external sites fixed. The $X$ graph on rows is the
old tree and loops with one new leaf per new row, plus loops at
$b$ and at the new rows. The loops at $b$ are adjacent pairs.
There is only one loop at each new row. In the $s$ graph on columns
the new columns are leaves attached to column 4. The loops at
column 5 occupy disjoint adjacent pairs of new rows. Those at a
column $c+1$ use the adjacent $a,b$ and those at $c$ have one end
at $b$ and the other in the new rows. The old loop endpoints at
$c$ are all before $b$ since $10\le c\le 4l+8$. Thus no loops
interlace at any vertex. The tree argument of the rectangle
calculation proves both plane conditions.

In the $X$ graph all external sites are consecutive on row zero,
so lie on the same circuit of $YX$ in increasing new-column order.
In the $s$ graph they all lie on the same circuit of $\pi s$.
Indeed at column 4 in the interval of new rows every edge to
a new column visits a leaf with no other nontrivial edge there,
then returns to column 4. Thus the external order is increasing
$k$. Assign column indices by order B and the row pairs by order A.
This realizes both orders independently.

Now put in the external matchings. On the first side follow
$\pi s$ between successive external slots. First return there
is precisely order A multiplied by the external $s$. All other
circuits remain unchanged. The analogous statement holds for
$YX$ in order B. Since there was one exposed circuit per component
before the insertion, both connected plane equalities follow
from the two prescribed plane maps. Equivalently these insertions
first join the components along a spanning tree and then split
on every other edge. This gives the required plane pairs
$s,\pi$ and $X,Y^{-1}$ because $s,X$ are involutions. The same
calculation recovers both orders by temporarily removing the marked
external matchings. The $\pi,Y$ components give the vertices,
and the marked slots with $s,X$ give the squares.

## Integral compression

The rectangle cofactor argument applies simultaneously. In each
component take functions
$$
                 z_{uv}=w+a_u+d_v,\qquad a_0=d_0=0,
$$
where $w$ is a variable per component, fixed to zero on the
component of the deleted origin. These basis vectors and the point
masses with both coordinates nonzero still form a unimodular
basis on the reduced list, since $w$ is read at each surviving
origin. Only the point masses contribute to the congruence of
$(I-\pi)(I-Y)$ and give one reduced tensor product per rectangle.
There are $r+t-2$ internal squares in each rectangle and $|V|-1$
further squares, exactly the required count. The internal forms
are differences of $a$'s on a tree of rows and of $d$'s on a tree
of columns, with no $w$ terms. Their block is unimodular.
The remaining block on $w$ is exactly (1), proving the
determinant formula.

## Ordered word reductions

Use the functions $g_i,h_i$ of the rectangle calculation. On each
square $g_{Xi}=g_i^{-1}$ and $h_{si}=h_i^{-1}$, with $h_i$ conjugate
to $g_i$. The product of the $g$'s is one along every forward row,
and that of the $h$'s is one along every reversed column.

All internal squares joining two different rows have trivial
$g,h$. Process the tree of rows from its leaves toward row zero.
At every nonroot leaf the loops are noninterlacing and cancel
cyclically around the single remaining edge. That edge forces its
whole square. Thus only $X$ loops besides the external slots
remain at row zero. They cancel as well because all external
sites are consecutive there. This gives the ordered product
of the external $g$'s in order B.

For the columns there is a tree on the old columns, joined at
column 4 to the new leaves. Eliminate the old tree toward
column 4 in the same way, using the $h$'s. At a new column
there is exactly one external slot and one attachment to
column 4. Thus the value of $h$ at the column-4 end of this
attachment equals the value at the external slot, by two
inversions. The remaining loops at column 4 cancel because
the attachments occupy one interval of new rows. This gives
the product of external $h$'s in reversed order A.

The stated deletion test therefore forces triviality on every
external square. The attachment squares follow from the new
column equations. With $g=1$ everywhere, in each rectangle
the names have the form
$$
                      u_{uv}=p_v q_u .
$$
Here one constant per rectangle can be arbitrary. The internal
square equations give equality of the $q$'s along the row tree
and of the $p$'s along the column tree. Thus there is just one
group value $w$ per vertex. Every remaining equation reads
$$
                        w_i^{-1}w_{si}=w_{Xi}^{-1}w_{sXi}.
$$
The same erasures in order A cancel an adjacent inverse and
direct letter. Those in B cancel a common initial or final
factor. Thus each pivot solves for one more vertex value,
and its letter disappears from all later equations. Pin the
last vertex to one. All values are trivial.

[Checks](verify_two_orders.py) test the independent exposures
and the cycle counts after reinsertion.


## Counting the cases certified by deletion

The deletion test alone permits at most
$$
                  \exp\!\left(O\left(\sum_v d_v\log(2d_v)\right)\right)
                                                                    \tag{3}
$$
inputs up to renaming. Thus the two-order construction needs a
stronger full group test to get an unbounded rate at the stated
quadratic cost. The same proof allows any certificate by a
triangular elimination of (1) in which each pivot vertex occurs
just once after removing incident pairs with opposite signs.

Here are the details. Mark one pivot slot per square, and write
its four vertices as $(x,a,b,c)$ with the pivot at $x$ first,
so its edges are
$$
           \text{A}\quad xa,bc,\qquad
           \text{B}\quad xb,ac.
$$
The vertex used to pivot is called $x$ even if it occurs more than
once in this square. In reverse deletion order, register vertices
starting from the one never retired. At the turn of $x$, either
all of $a,b,c$ are already registered or one of the following
two cases holds.

* $b=c$ and $a$ is already registered.
* $a=c$ and $b$ is already registered.

Indeed any vertex retired before $x$ had all of its slots on
this square erased in pairs at its retirement. Each such pair
has opposite signs in (1). Any extra occurrences of $x$ were
also erased in pairs. Only one such pair fits among the three
nonpivot slots and it must include $c$.

Supply the two anonymous connected plane maps with their slot
types, distinguishing the four positions in each square but giving
no square names. Supply the slot registration at each vertex
as a permutation of its local positions, indexed in map A, with
the maps rooted and locally indexed by a fixed traversal. This
costs at most $\sum_v\log(d_v!)$ beyond linear cost. Mark the
unretired vertex in both maps. When a vertex is registered the
two maps now have every slot of that vertex identified. Give also
the above case of each square at its slots.

For the case with $a,b,c$ already registered, start at the slot
of type $a$. In A follow its edge directly to the slot at $x$.
In B follow its edge to $c$, switch to A there and follow the edge
to $b$, then switch to B and follow the edge to $x$. This identifies
the two copies of $x$. In the second case of the three, follow
the direct edge in A and a two-edge path from $a$ through $b=c$
to $x$ in B. Specify the exit slot at $b=c$ by a local position
in B, charged to its incoming slot. In the last case use the
direct edge in B and the two-edge path in A from $b$ through
$a=c$. Each incoming slot is charged at most once, so the extra
indices fit (3).

The deletion order itself need not be transmitted. Whenever the
specified route from a registered slot can be followed, use it.
Each step gives the true registration, and the reverse deletion
order guarantees that this closure reaches every vertex. The
registered maps contain all slots and the two pairings, hence
recover every square. Finally the positive degree list of prescribed
total size can also be supplied at exponential cost.
