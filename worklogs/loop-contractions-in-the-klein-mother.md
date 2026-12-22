# Arbitrarily many loop contractions in the Klein mother

Use rightmost-first permutations on $4d$ names. For the mother
$$
        \langle p,j,t\mid j^2=t^2=(jt)^2=1\rangle
                        =\mathbb Z*(C_2\times C_2)
$$
write $P,J,T$ for the images. Require regular four-site orbits of
$J,T$. Fix $P,J$ with
$$
              c(P)+c(PJ)=2d+2o(P,J).
$$
Here $c$ counts cycles and $o$ counts joint orbits. Give the sites
labels in any group satisfying
$$
                  x_{Ji}=x_i,\qquad x_{Ti}=x_i^{-1}.
$$
There is one independent letter per four-site orbit. Require that the
forward products of the $x_i$ around the cycles of $PT$ force every
letter to be one. For the upper bound it suffices to use the additive
test in the binary field.

On each orbit of $P,J$ use the graph with vertices the $P$ cycles
and edges the $J$ pairs. In each square the two $J$ edges are
partners by $T$. Repeat the following rule to closure.

* If either edge has both ends in one current vertex, identify the
  two ends of its partner. Discard the square.

This gives the least equivalence closed under the implications in
both directions, so the order is immaterial. After closure take
the cycle rank $r$ of the simple graph obtained by merging parallel
edges. Also compute $r'$ by starting with $PJ$ in place of $P$
and $JT$ in place of $T$. These replacements preserve the equations.
In particular, $r$ and $r'$ are computed **after** all contractions.

**Bound.** At a binary pass $T$ preserves each $P,J$ orbit.
For thresholds $s_i$ on $\min(r,r')$ in the individual orbits
the number of $T$ at fixed $P,J$ is at most
$$
                          C^d\prod_i s_i! .                       \tag{1}
$$
In particular the cost is exponential if the sum of the thresholds
is $O(d/\log(2d))$. The same bound with the factorial of the sum
holds up to simultaneous renaming when $P,J$ can vary.

The [balanced Klein actions](three-equivalent-square-presentations-in-the-flag-mother.md)
are included. For those take $P$ to be the given rotation and
$J,T$ the two matchings. The plane equality and transitivity for
$P,T$ identify the cycle test with the usual square group by the
potential calculation below. The result extends the
[parallel-class estimate](parallel-classes-and-partial-duals-of-the-four-crossing-equations.md)
to an unbounded number of preliminary identifications, and allows
the two unknown plane pairs to be disconnected.

## The two other orbit partitions

Put $l=o(P,J)$, $k=o(P,J,T)$, $a=o(P,T)$, $b=o(PJ,JT)$
and $w=c(PT)$. Write the two cycle inequalities as
$$
 c(P)+w=2d+2a-2g,\qquad c(PJ)+w=2d+2b-2g',\qquad g,g'\ge0 .
$$
In the matrix of the $w$ cycle sums, summing over any one orbit
on either side gives zero since a letter occurs in opposite pairs
there. The bipartite graph with one edge per $PT$ cycle on the
two orbit partitions has $k$ components. Thus there are at least
$a+b-k$ independent dependencies. At a pass
$$
             d\le w-a-b+k=d+k-l-g-g'\le d .
$$
Consequently $k=l$ and both pairs are plane on each of their
orbits. Work henceforth in a single $P,J$ orbit, so $k=l=1$.

On a $P,T$ orbit the forward $PT$ words on $T$-antisymmetric
labels hold precisely when
$$
                       x_i=h_i^{-1}h_{Ti}
$$
with $h$ constant on the $P$ cycles. Set tree labels
to one by changes at the vertices. The unused edges connect the
graph on the $PT$ cycles, since a cut supported on the tree would
have even degree at each vertex. The plane equality makes these
unused edges a tree on the cycles. Their labels are one by leaf
elimination. Conversely the potential products telescope. In
particular a solution of the binary square equations
$$
              h_i+h_{Ji}=h_{Ti}+h_{JTi}
$$
is constant on every $P,T$ orbit. All such solutions respect every
identification in the rule above. Every identified vertex remains
within a single $P,T$ orbit by induction, since $T$ preserves
that partition.

## Recovering every discarded square

Store each $P,T$ orbit as an anonymous pair. A connected plane
rotation and matching have exponential inventory, by a rooted
spanning tree with the remaining slots marked in its gaps and a
noncrossing matching in the tree order. Thus these records, with
local names chosen canonically, cost $O(d)$ bits. The missing
matching is now $J$. The following decoding is internal to each
record.

At the start mark all $J$ loops and give their noncrossing pairs
at each $P$ cycle. This costs $O(d)$ bits in total. Whenever
$i,j$ form a revealed loop, the edge $Ti,Tj$ is known immediately.
Keep a queue of these partners, ignoring edges already removed.
Remove all current loops before contracting the next nonloop edge
from the queue. Each contraction joins the two cyclic lists after
deleting the joined slots. A fixed ordering of local names breaks
ties. When there are no more loops and the queue is empty, exactly
the squares removed by closure have been read.

There is one additional convention for the decoding only. On
deleting a loop split its vertex into the two lists on either
side. No remaining edge path avoiding that vertex can connect the
two sides. In permutation terms the operation multiplies
the rotation by the loop transposition and deletes its
two slots. It splits a vertex, preserves the product cycle count
with the remaining matching, and splits the component in two,
counting an empty list as an isolated vertex with one empty face.
The last assertion follows also by the plane equality since the
number of vertices increases by one and the number of edges
decreases by one. For a precise check, make an incidence graph between
split components and unsplit vertices with one edge per split
vertex, including isolated vertices. It starts as a star. A loop
split replaces a component by two incident at the same unsplit
vertex. Contracting a nonloop merges two unsplit vertices incident
to one component and coalesces their two incidence edges. These
operations preserve a tree. Hence two distinct split vertices in
one component never belong to the same unsplit vertex, proving
that no loop is missed. Retain the unsplit rotation
in parallel for the final count.

Immediately after contracting a nonloop edge the new cyclic list
is the concatenation of two linear lists. Every new loop must
have one end in each. These loops are noncrossing, hence nested
between the two lists. Use the two gaps between the lists as
origins. Peel an extreme loop by giving an origin and the two
distances to the first paired ends in the two directions. In the
remaining list the cut made by this loop supplies the new gap on
that side. Stop with a single bit when no such pair remains.
There is one stop per contraction.

Here is the bit estimate, which avoids sending any round numbers.
At every peel choose the shorter of the two outer stretches, using
the number of slots before reaching the first loop end on each
side of a gap, added together. The two distances cost
$O(1+\log(1+\min(m_1,m_2)))$ bits in a self-delimiting code, where
$m_1,m_2$ count **all** slots in the two resulting components.
Indeed the chosen stretch is on one side of the peeled loop, and
the opposite side contains at least the outer stretch at the other
gap. The complete history of component splits is a binary forest.
No later contraction rejoins the two children. Charge the logarithm
to slots in the smaller child equally, with no charge for an empty
child. Going backwards along any charged slot the smaller-child
sizes at least double, so the sum charged to it is bounded by
$\sum_{j\ge0} O((j+1)/2^j)$. The whole transcript therefore costs
$O(d)$ bits regardless of depth.

## Charging only the remaining simple cycles

Use the unsplit contracted graph. At each remaining vertex record
the partition of its slots by their opposite vertex, without
naming the opposite vertices. These partitions are noncrossing,
since two interlacing pairs to distinct neighbours would already
violate the plane equality on restriction to those four edges.
Between opposite parts the matching must reverse the cyclic
orders by restriction to those parallel edges. Give the two
parts opposite orientations and mark origins so equal ranks
correspond. These data cost $O(d)$ bits even at unbounded
degree. Vertices and parts remain inside individual stored
records.

Form a graph $L$ on the parts with one edge for every remaining
$T$ pair and the rank at each end as its port number. The
unknown $J$ is an involution of this port-labelled graph. Each
connected component is in a single record. Let $z$ be the number
of pairs of components interchanged by $J$.

Give each interchanged pair an independent binary variable. Give
its parts this value, using zero on fixed components. These are
$z$ independent assignments on the **simple** $J$ edges, since
both ends have the same value. The assignments are $T$-invariant
on slots. If the sums around $r$ fundamental cycles vanish, they
integrate on the connected graph as differences of vertex values.
Lifting to the old vertices gives a binary square solution. Thus
the vertex values are constant on the $a$ records, and there
are at most $a-1$ dimensions of such differences. This proves
$$
                         z\le r+a-1 .
$$

The interchanged pairs connect the $a$ records since the original
$P,J$ pair was transitive and all discarded edges were internal.
Use $a-1$ of the pairs as a spanning tree. A rooted ordered tree
lists the records in traversal order. In each record mark the
component used for its parent and the components for its children,
ordering children by these local names. The tree, sizes and marks
cost $O(d)$ bits. Mark the fixed components and orient the other
pairs. At most $r!$ bijections remain. In any matched or fixed
component one port-preserving image of a vertex determines the
entire isomorphism by propagation. The product of component sizes
is at most exponential. This recovers everything up to renaming.
One slot image in the transitive $P,J$ record puts it back on
the prescribed names. Applying the same proof at $PJ,JT$ gives
(1) after taking the better choice on each orbit.

## An arbitrary initial set of known squares

In one transitive $P,J$ pair allow any $k_0$ squares to start
the calculation. Identify the ends of **each** of their two $J$
edges, discard these squares, then use the same rule. These extra
identifications serve only for counting. Write $\kappa$ for the
number of components of the graph on the $a$ records of $P,T$,
with one edge per initial square joining its two $T$ pairs. Loops
are allowed. If the final simple rank is $r$, the cost becomes
$$
                        C^d (k_0-a+\kappa)!\ r!.                  \tag{2}
$$
One can minimize the sum $k_0-a+\kappa+r$ over all initial sets
and either choice of rotation and use its factorial in (1).

Indeed mark the initial $T$ pairs. Each square joins two such
pairs with one of two phases. Use a spanning forest on the records
to describe $a-\kappa$ squares by ordering and marking the records
as above. The other pairs cost at most
$2^{k_0}(k_0-a+\kappa)!$ matchings, by the odd double factorial
bound. Put the known edges into the loop algorithm, contracting
one at a time and clearing all loops before the next contraction.
The transcript is now internal to each of the $\kappa$ groups
of records. A potential on the contracted vertices still lifts
to a solution of the old square equations if it solves the
remaining ones, since identified ends give zero differences.
Thus any such potential is constant on each of the original
records, and hence on each group of records by the initial
identifications. This gives $z\le r+\kappa-1$. Use the last
tree argument on the groups of records, storing their internal
forests in traversal order. This proves (2).

## Linear ranks before a chain of contractions

For any odd $d=2m+1\ge3$ take squares
$(a_i,b_i,c_i,d_i)$ for $1\le i\le d$, with
$J=(a_i\,b_i)(c_i\,d_i)$ and $T=(a_i\,d_i)(b_i\,c_i)$ on each.
Place the slots respectively at vertices
$$
                  0,\quad i-1,\quad
             \begin{cases}0&i\text{ odd}\\i-1&i\text{ even}\end{cases},
                  \quad i .
$$
At vertex zero use increasing index, then alphabetical order.
At odd $i<d$ use $(d_i,c_{i+1},b_{i+1})$. All remaining lists
have size at most two.

The two pairs are connected, and both products have $d+1$ cycles.
Indeed $PJ$ has $(b_1)$ and, for $1\le j\le m$,
$$
             (d_{2j-1},a_{2j}),\quad (b_{2j},a_{2j+1},d_{2j}).
$$
The other slots form one cycle by direct succession.
Likewise $PT$ has $(c_1)$, each $(b_{2j})$ and
$$
          (d_{2j},a_{2j+1},c_{2j+2},d_{2j+1},c_{2j+1})
$$
omitting $c_{2j+2}$ at $j=m$, with one remaining cycle.
In both $P,J$ and $PJ,J$ the simple graph consists of $m$
triangles sharing one common vertex, plus one leaf. Thus both
initial ranks equal $m$.

In the first square $a_1,b_1$ give a loop. The partner
identification places vertex one with zero. Inductively exactly
one new square becomes available in each parallel round, and
its partner places the next vertex with zero. This forces the
full square group to be trivial, since equality of potentials
at one pair of ends forces equality at the other. After all
$d$ rounds the simple rank is zero.

## Application to the two long cycles

In [case 7 with four occurrences](four-occurrences-in-the-three-block-square.md#removing-the-occurrences-that-always-cancel),
keep the two long cycles of $F$ and the restriction of $B$ to them.
Let $A$ exchange $0_i,3_{i+1}$ and exchange $4_i,10_i$ exactly
on the specified subset of bare pairs. On the $4d$ remaining
slots $6,7,8,9$ use
$$
 \begin{aligned}
 P&=\text{first return of }BA,\\
 J&=\prod_i(6_i\,8_i)(7_i\,9_i),\\
 T&=\prod_i(6_i\,7_{\pi i})(8_i\,9_{\pi i}).
 \end{aligned}
$$
The cycle products are precisely the shortened words. The
$P,J$ pair is plane. Indeed in the two original $F$ cycles,
the edges $0_i,3_{i+1}$, the selected $4_i,10_i$ and
$9_i,7_i$ occur in mutually reversed orders. The $8_i,6_i$
pairs are consecutive. Thus the rotation with these edges
is plane. Replacing $F$ by its prefix $B$ splits the two cyclic
lists into noncrossing parts, preserving the plane equality
on each component. Multiplying by each bare transposition and
deleting its two ends is a contraction or a loop split as above.
Remaining bare fixed slots can simply be erased.

It costs at most $4^{12d}2^d$ choices to give $B$ and the subset
before giving $T$. The matching then gives $\pi$ outright. Thus
(1) applies to this family, with the total remaining simple rank
computed after all forced steps. A superexponential sequence would
need this rank to exceed every fixed multiple of $d/\log(2d)$
along a subsequence.

[Checks of the two rank equalities, the loop transcript and the
four-occurrence reduction](verify_klein_loop_contractions.py).
