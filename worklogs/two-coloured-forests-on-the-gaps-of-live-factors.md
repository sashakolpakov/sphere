# Two colours on the gaps of a list of live factors

Use the [insertion and deletion test](inserting-and-deleting-free-factors-in-the-six-return-mother.md)
for the six returns in the free mother. Here is a sufficient
condition using only an ordered set, its subsets at successive
times, and a forest. The order can differ from both the insertion
order and the deletion order.

Take $n\ge1$ matched pairs of instants. At its first instant
insert a factor, and at its second delete it. Choose **any** total
order $K$ of the factors, using its restriction for the current
list. Number positions in $K$ by $1,\ldots,n$, and gaps by
$0,\ldots,n$. For two successive edits of positions $i,j$, take
the positions from $\min(i,j)$ inclusive to $\max(i,j)$ exclusive.
Mark each as live or absent in the list just after the first edit.
Partition this interval into maximal constant runs, discarding
any absent runs at the ends. The interval may become empty.

Record one comparison on the two bounding gaps of each remaining
run. A run containing positions $l+1,\ldots,r$ compares $l,r$.
Use colour $A$ for live runs and $B$ for absent runs. Keep
multiplicities across all $2n-1$ transitions.

Choose any forest on the gaps, each edge assigned either colour.
A comparison succeeds if its two gaps are connected by edges
of its colour alone. Let $D$ be the total multiplicity of the
failed comparisons. The price in the insertion and deletion
test is at most
$$
                         8n-2+2D .                              \tag{1}
$$
In particular if $F(n,d)$ is the number of **distinct matchings
of instants** admitting some $K$ and some forest with $D\le d$,
then for an absolute constant $C$,
$$
         F(n,d)\le C^{n+d}\sum_{j=7n-2}^{15n-4+2d} j S_{4j}.   \tag{2}
$$
There is no charge for specifying $K$ or the forest. They are
witnesses and do not increase the matching count.

Using a fixed $K$ throughout permits every allowed choice of
insertion gaps in the original test. Indeed, retain deleted
factors on a separate ordered list of all factors inserted so
far. When inserting a new factor, put it anywhere on that list
in the prescribed gap of the live subsequence. This preserves
all earlier relative orders, so the final list works for every
instant.

## Free basis and the price

Use one vertex for each component of the $A$ forest and one
for each component of the $B$ forest, including isolated gaps
in both cases. Draw a bipartite edge for each gap $l$ between
its two components. This graph is a forest. If the original
forest has $m$ edges it has $n+1-m$ components, which are also
the components of the bipartite graph. There are $2(n+1)-m$
vertices and $n+1$ edges, proving the assertion by subtraction.

Give the two endpoints of the edge for gap zero value one.
In every other component give one vertex value one. Give the
remaining $n$ vertices distinct free generators. Let $a_l,b_l$
denote the values at the two ends of gap $l$ in colour order,
and put
$$
            p_l=a_l^{-1}b_l,\qquad
            z_i=p_{i-1}^{-1}p_i\quad (1\le i\le n).
$$
Thus $p_0=1$ and $|z_i|\le4$. The $p_i$ for $i>0$ form a free
basis. One recovers the vertex values successively from the pins
by following the trees, multiplying by $p_i$ or its inverse.
These formulas are inverse substitutions, also for the component
rooted at the pinned edge. The $z_i$ form another free basis,
since their successive products recover the $p_i$.

The difference between the two successive prefixes of the edit
test is the product on the indicated interval of its live $z_i$,
or its inverse when moving to the left. The prefix of the first
edit excludes the edited factor, so it can be evaluated after
the edit in either direction. A live run between gaps $l,r$
contributes
$$
                  b_l^{-1}\,(a_l a_r^{-1})\,b_r .
$$
The middle pair cancels on an $A$ success. At an intervening
absent run from $r$ to $l'$ the two adjacent factors
$b_r b_{l'}^{-1}$ cancel on a $B$ success. Thus each nonempty
transition costs at most two plus twice its local failures.
Adding $4n$ for the factors gives (1). Equation (2) follows by
summing the cited test over prices up to (1).

## Choosing the forest

Give each comparison edge its multiplicity as weight. Include
parallel edges when the colours differ. A maximum weight
spanning forest obtained by taking those edges in decreasing
weight order whenever they join separate components gives a
quick upper bound on $D$ by the discarded weight. The actual
$D$ may be smaller since same-colour paths also give equalities.
The greedy assertion for retained edge weight follows by
exchanging each accepted edge into a maximum weight forest.
On the path it closes, some edge joins different components
of the earlier accepted forest and hence has no larger weight.

More precisely, a subset of comparisons can all succeed if
and only if its two single-colour graphic ranks sum to its
joint graphic rank. Here rank counts the number of vertices
minus the number of components, on the common gap set. For
sufficiency choose a spanning forest of each colour. Their
union has the specified joint rank in edges and spans every
joint component, so is a forest. For necessity, use binary
edge vectors with ones at the two ends. Single-colour successes
lie in the span of the corresponding forest edges by adding
along paths. The two spans intersect only in zero by independence
of the whole forest. Since binary incidence rank is graphic
rank, the equality follows. Thus minimizing $D$ is equivalent
to maximizing the total weight of such a subset.

[Checks of the basis, weighted comparisons, edit products and six returns](verify_live_gap_forests.py)
