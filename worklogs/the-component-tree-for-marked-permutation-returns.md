# The component tree for marked permutation returns

Here is an exact lifting test for the two additional charts in the [split return problem](splitting-one-return-cycle-in-the-three-bank-action.md) in $\Lambda=S_3*_{C_2}S_3$. It applies to any number of marked cycles. As usual $c$ counts cycles and permutations act rightmost first. Call $(X,Y)$ plane on components when
$$
                   c(X)+c(Y)+c(XY)=n+2\#\operatorname{Orb}(X,Y).
$$
This is the equality case of the permutation Euler inequality on each orbit.

## Reassembling a fixed table

On $n$ sites fix a permutation $X_0$ and an involution $Y$. Let $D$ be $t>0$ marked sites, in distinct $X_0$ cycles. Assume each $\langle X_0,Y\rangle$ component meets $D$. Let $\sigma$ be the first return of $X_0Y$ to $D$. For an arbitrary permutation $\lambda$ of $D$, extended by the identity elsewhere, set $X=\lambda X_0$. The first returns of $X,XY$ are $\lambda,\lambda\sigma$.

Let $\mathcal K$ be the $a$ components of $(X_0,Y)$ restricted to $D$, and $\mathcal B$ the $b$ orbits of $(\lambda,\sigma)$ on $D$. Make a bipartite graph with these two sets of vertices and **one edge per $\sigma$-cycle**, incident to its two containing parts. This rule retains parallel edges.

**Theorem.** The pair $(X,Y)$ is connected and plane precisely under the following three conditions.

1. The fixed cut pair $(X_0,Y)$ is plane on components.
2. The projected pair $(\lambda,\sigma)$ is plane on components.
3. The bipartite graph is a tree.

Indeed each marked $X_0$ cycle is an intact interval in an $X$ cycle. The $X_0$ cycles without marks are unchanged. Hence $(X,Y)$ has the components obtained by joining the original components along $\lambda$. As $\sigma$ already preserves those components, the result is exactly connectivity in the bipartite graph. Put $l=c(\sigma)$. The changes of the two cycle counts are $c(\lambda)-t$ and $c(\lambda\sigma)-l$. Denoting the Euler deficits of the cut and projected pairs by $d_0,d_1$, the full Euler sum minus $n$ is therefore
$$
               2a-d_0 + 2b-d_1 -2l.
$$
When connected, the full deficit is $d_0+d_1+2(l-a-b+1)$. All three terms are nonnegative, proving the equivalence.

For a fixed cut table there are at most $C^t(a-1)!$ such $\lambda$. To see this, work with the known blocks $X_0$ containing marks, each with its single distinguished receiving site. Draw the operation $\lambda$ as a set of auxiliary ordered vertices (the cycles of $\lambda$) with edges to the receiving sites in the fixed components. This is a combinatorial vertex expansion of $X$. To specify rotations precisely, insert a new dart just before each mark in its $X_0$ cycle. Pair that new dart with a dart of the auxiliary vertex and rotate those auxiliary darts by $\lambda$. Contracting all the new edges merges the incident marked intervals in the prescribed order. These edges are a forest since each $X_0$ cycle occurs at most once. Contraction preserves Euler deficit, so the expanded chart is connected and plane.

Retain a spanning tree of the incidence graph on the $a$ fixed components and the auxiliary vertices. Mark the retained receiving sites and root at a fixed component. The $a-1$ children which are fixed components can be assigned to their positions in at most $(a-1)!$ ways. More explicitly use an ordered rooted tree, starting at a chosen corner of the root. At each fixed vertex read its tree edges in a deterministic traversal of its fixed table starting at its parent dart, using the marked sites to select the tree edges. At each auxiliary vertex use its rotation starting at its parent edge. The chosen parent dart at each fixed vertex costs in total at most the product of the component sizes on $D$, at most $2^t$. This specifies the tree subchart, including its attachment sites. Store the positions of all leftover ends at auxiliary vertices by weak compositions into their corners, at exponential cost. The other ends occupy the remaining receiving sites. As the tree subchart is connected, restoring the remaining pairs can only split product cycles. Their noncrossing choices cost $C_0^t$, proving the bound.

## The two extra pairs in the cubic mother

For the split table $(\widehat F,P,L,D)$ recall
$$
 T=LP,\quad R=PLP,\quad C=RLR,\quad
 p=(\widehat F P)|_D,\quad q=(\widehat F L)|_D,\quad
 r=(\widehat F T^4)|_D.
$$
The bar denotes first return. For the two charts incident with $F'=S\widehat F T^4$ use the following data, extending $p,q$ by the identity off $D$.

| Chart | $X_0$ | $Y$ | $\lambda$ | $\sigma$ |
|---|---|---|---|---|
| $(A,C)$ | $q^{-1}\widehat F L$ | $C$ | $Sq$ | $q^{-1}r$ |
| $(B,PT^4)$ | $p^{-1}\widehat F P$ | $PT^4$ | $Sp$ | $p^{-1}r$ |

For each chart the cut table has one mark per marked cycle and $XY=F'$. A component of the cut pair missing $D$ rules out connectivity immediately. Otherwise the theorem applies. Condition 2 alone is exactly the corresponding projected chart test, since $(\lambda^{-1},Sr)$ has the same cycle sum and components as $(\lambda,\sigma)$. The theorem adds the precise compatibility with the pre-existing cut components. If their counts are $a_q,a_p$, the number of passing orders for this fixed split table is at most
$$
                         C^t \min\{(a_q-1)!,(a_p-1)!\}.
$$
This also gives a numerical restriction on $Sr$. In either chart $b=l-a+1$, so
$$
             c(Sr)=t+2+l-2a-c(\lambda).
$$
In particular no choice of cyclic ordering at the marks can vary the available number of relators when the two initial tests fix $c(Sp)$ and $c(Sq)$.

## What simultaneous tree compatibility can cost

Suppose one has only an abstract projected family on a fixed $D$ with fixed $\sigma$. One can retain at least a $2^{-l}$ fraction with **one common partition $\mathcal K$** satisfying the tree condition. For each projected pair choose a representative $\sigma$-cycle per $\mathcal B$ part. Group by the subset of representatives, and keep a largest class. In $\mathcal K$ join all selected cycles in one part and leave each remaining cycle in its own part. The resulting graph is a star with additional leaves and is a tree for the entire class. For two charts the simultaneous loss is at most $4^t$.

Each such partition and return $\sigma$ really does have a cut table if considered separately. For one part, use one vertex cycle for each $\sigma$-cycle, initially containing just its marked sites in $\sigma$ order. Take the dual description, with involution initially fixing all sites and vertex permutation $Z$. Join these vertices by a tree of new edges, inserting ends in their orders. This gives one product cycle. To split it into one cycle per mark, successively insert loops at the same vertex on the two sides of an individual marked site, cutting off that site. In detail, for a marked site $i$ still fixed by the involution insert paired ends $e,f$ in the order $e,i,f$. The new product sends $f$ to $i$ and $i$ to $f$. The previous walk bypasses $i$ via $e$. Continue until every product cycle contains one mark. With $Y$ the final pairing, put $X_0=ZY$. Then $X_0Y=Z$, the induced order is $\sigma$, and the connected chart in this part is plane by the tree and loop operations. Total size is at most $5t$ over all parts.

Thus for any [auxiliary matching family](auxiliary-matchings-in-a-split-return-cycle.md) satisfying the projected tests, both additional plane charts have separate linear-size completions on a common subfamily of size at least $4^{-t}$ times the original size. The two completions constructed here use independent involutions. [Aligning the completions](aligning-the-two-completed-returns-in-the-cubic-mother.md) supplies the **same** $P,L$ in both lines of the table, allowing the return of $F$ to vary. The native group test must then be made with the resulting cycles.

[Direct permutation checks](verify_component_tree_returns.py)
