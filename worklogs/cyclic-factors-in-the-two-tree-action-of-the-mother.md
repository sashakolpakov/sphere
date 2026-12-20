# Cyclic factors in the two-tree action of the mother

Use the free mother $F(t,p,q)$ with returns $t,p,q,pt,qt,qp^{-1}$ and
the [two-order matching test](charging-the-symmetric-difference-in-the-matching-mother.md).
The following test allows arbitrary interleaving on the second arm.
In particular the number of simultaneous extra edges and the
number of steps between their insertion and removal are unrestricted.

## Data and conclusion

Take two edge-disjoint trees $A,B$ on the same $g+1$ vertices,
red and blue, allowing parallel edges between the two trees.
Use a cyclic permutation at each vertex on all its incident darts.
Their product is $X$ on $4g$ darts. Each edge also denotes the
transposition of its two darts. For an edge set write the same
letter for their product. The initial and final permutations are
$$
                 P=XA,\qquad P D=XB,\qquad D=AB .
$$
Both are full by successive deletion of leaves, ignoring unused
darts by first return. Choose a cyclic origin to number the darts
in $P$ order. Up to $2^{O(g)}$ choices the resulting numerical
matching recovers both trees and the rotations, since marking the
red pairs recovers $X=PA$.

On the first arm remove all red edges and then install all blue
edges. Keep the midpoint $X$. On the other arm take **any** order
of the same $2g$ operations, one per edge. Write $T$ for the
current set of present edges. Use all the cycle words for $XT$.
Below we give the exact group for this choice. Cheap subsets can
subsequently be taken as described at the end.

* If some $T$ is disconnected, the group maps onto $\mathbb Z$.
* Otherwise put $f=c(XT)$ and
  $2h=1+|T|-g-f$ at every step. Cut the order at **every**
  occurrence of $h=0$. The group is a free product of the groups
  of the resulting intervals.
* For an interval with $a$ blue switches joining cycles, the
  corresponding factor has $a$ generators and $a$ relators.
  It is trivial for $a=0$. If $h$ never exceeds one, each
  positive interval has $a=1$ and gives the cyclic factor
  $\langle u\mid u^d=1\rangle$ computed below. Thus in this
  range the group is trivial exactly when every $|d|=1$.

The [exchange bound](counting-the-matching-exchanges-with-directed-tree-charges.md)
applies when every batch starts and ends with a tree, all its
blue additions split before its red deletions join, and one uses
its midpoint faces. The calculation here also allows joins on
blue additions and splits on red deletions.

## The graph labels

Orient each edge arbitrarily and use inverse labels at opposite
darts. In the relative chord coordinates the first arm kills
precisely the red generators. Indeed the midpoint words are
products around the vertices on a tree of red edges, giving this
by removing leaves. The other words on that arm then follow
since on any forest each of its edges is traversed once each
way in the same tour, with successive leaf excursions cancelling.

On the second arm read a circuit of $XT$ by traversing the
present edge at each dart and using no letter at an absent edge.
This gives the exact remaining relative words. A removed red
edge has unit relative letter, and a present red edge has been
assigned unit as well. This convention makes the recorded
product a closed walk on the vertices of $X$.

For the disconnected case take the vector space of rational
circulations on the graph of all the edges. Projection to the
blue coordinates is an isomorphism onto $\mathbb Q^g$ since the
red edges are a tree. Each exponent vector is the projection of a
circulation on its current $T$. The span of **all** circulation
spaces encountered starts at zero. A red deletion adds nothing
to it. A blue addition adds at most one dimension, and adds none
if it joins different graph components. Since the last graph
is connected, any loss of connectivity forces such an addition.
Thus even using every circuit leaves rank less than $g$. An
integral character now follows by clearing denominators.

## The states with zero $h$

Assume every $T$ connected. Use one vertex per cycle of $XT$,
with a link for each edge in $T$ joining the cycles of its two
darts. This graph is connected since $XT$ and the individual
transpositions in $T$ generate the same orbits as $X$ and those
transpositions. Choose a tree $J$ on the vertices of $X$ inside
$T$. The links outside $J$ still connect the circuit vertices.
Indeed a cut supported on $J$ would be the binary sum of closed
walks on one side of the cut, giving a nonempty even subgraph
of a tree. Thus $f-1\le |T|-g$. The difference is even since
each switch changes $f$ by one, proving $h\ge0$ integral.

At equality the links outside $J$ form a tree. Change coordinates
on the vertices so that all labels of $J$ are unit. The products
on the circuits force all other labels of $T$ to be unit by
successively removing leaves in the tree of links. This argument
applies in the group presented by the prefix, including all
relations through this time.

In particular at the cut there are words $p_v$ in past letters
with every present label from $v$ to $w$ equal to $p_v^{-1}p_w$.
For each future blue edge with those endpoints replace its label
by $p_v^{-1} y p_w$ with a fresh generator $y$. This is invertible
over the prefix group. Each later circuit now reads, up to
conjugation, a product solely in the fresh letters. No removed
edge can return, so no old label needs to be used again except
those already made unit in these coordinates. This proves the
free product assertion. Each interval is therefore computed with
all its starting edges labelled by one.

## The split rule and the integer

A switch exchanging successors of two sites either splits one
cycle or joins two cycles. In the join case the new product
follows from the old ones. For a split, either daughter together
with the old product implies the other. To see this for a blue
addition, cut just after the two sites. The old split parent reads
$UV$ up to cyclic shift and the daughters read $bU,b^{-1}V$
in suitable orientations, with $b$ the new blue label. In a join
the old products are $U,V$ and the new one is $bUb^{-1}V$.
For red removal put $b=1$ throughout, since a red label stays unit
in the coordinates of the interval.

Consequently every blue split eliminates its new generator,
every blue join introduces one free generator, every red split
adds one relation, and a red join changes nothing. A blue join
increases $h$ by one and a red split decreases it by one. All
other steps preserve $h$. This proves the balanced presentation
statement, without commuting any labels.

On an excursion $0,1,\ldots,1,0$ put exponent $1$ on the first
blue join in its chosen direction, and $0$ on all previously
present edges. For a blue split choose one daughter. If its new
letter occurs with sign $\epsilon$ and the sum of old exponents
in it is $s$, assign the new oriented edge exponent $-\epsilon s$.
Ignore red joins. At the closing red split take the signed sum
$d$ around either daughter. The values agree up to sign.
These are exact free group substitutions since only one free
generator remains. In particular $d=0$ gives an infinite cyclic
factor. For any number of excursions, vanishing integral
abelianization suffices for the full group when $\max h\le1$.

## Passing to the charge

At each split one daughter suffices. One may also omit any forest
of lifetime edges while keeping the endpoint words, since at a
leaf the other two circuit products imply the omitted one by the
same switch rule. Use any directed transition tree in the
[matching transfer](charging-the-symmetric-difference-in-the-matching-mother.md#independent-choices-at-the-two-ends-of-every-chord).
Charge one per retained traversal outside that tree. The midpoint
of the first arm and both endpoints together cost at most $12g$.
Thus for a stock of distinct numerical matchings passing the
integer test with second-arm charge $w$, the sufficient lower-bound
condition is unbounded log stock divided by $g+w$.

[Checks against the original signed presentations](verify_two_tree_factors.py)
