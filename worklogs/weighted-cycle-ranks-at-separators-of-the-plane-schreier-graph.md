# Weighted cycle ranks at separators of the plane Schreier graph

For every pass in the [bounded-degree clock reduction](one-perfect-matching-on-the-full-cubic-clock.md) there is a map of graphs
$$
                      \pi:X\longrightarrow G
$$
where $G$ is the graph on the $F=LM$ cycles, and $X$ is the plane graph $G'$ of the [integral incidence calculation](nonlocal-rank-and-the-cubic-clock-schreier-graph.md#a-second-bound-via-paths-in-a-plane-graph) with each edge subdivided into three. Map those three edges to the indicated walk in $G$. Every edge of $G$ occurs exactly three times. The induced map on binary cycle spaces is an isomorphism. A bound of twelve on the degrees of $G$ and $G'$ suffices for the unrestricted application.

Here is an upper bound in which only **cycles common to the images of the two children** of a separator cost more than a linear number of bits. The overlap can have many edges and components. Neither the separator choices nor the map have to be recovered.

## The parameter

Use a rooted binary tree splitting the edges of $X$ down to single edges, keeping only incident vertices in each part. At node $R$ with $m_R$ edges write $X_R$ for this subgraph and $G_R$ for its image with repeated edges identified. Write $\beta$ for binary cycle rank and $c$ for number of connected components, including isolated vertices when taking intersections. For children $A,B$ put
$$
     I_R=G_A\cap G_B,\qquad
     p_R=|V(X_A)\cap V(X_B)|,\qquad w_R=\log_2(2m_R).
$$
Require a fixed balance factor below one for child edge sizes and $p_R=O(\sqrt{m_R})$. Such a tree exists. Apply the [Lipton–Tarjan separator theorem](https://epubs.siam.org/doi/10.1137/0136016) to the simple graph underlying the subdivision of every current edge once more. It has at most $3m_R$ vertices, with one edge marker per original edge. To balance the markers, if a piece still has more than $2m_R/3$ markers, separate that piece again. At most a constant number of rounds suffices since the number of vertices in that piece decreases geometrically. Keep all separator vertices apart, then form two batches of the remaining components and individual separated markers. Each batch may be chosen to have at most $2m_R/3$ markers by using a piece of size between one and two thirds if available, or collecting pieces until one third is reached. A shared old vertex is separated or incident with a separated marker, giving the bound on $p_R$.

For $k$ target edges define
$$
                   B=\sum_{R\ {\rm internal}} w_R\,\beta(I_R).
$$
The number of numbered passing matchings with some such hierarchy satisfying $B\le B_0$ is at most
$$
                              2^{O(k+B_0)} .                         \tag{1}
$$
Constants depend only on the fixed degree, balance and separator bounds. In particular $\beta(I_R)=O(m_R^{1-\eta})$ for any fixed $\eta>0$ suffices. One need not require either child to carry the full cycle space of its own image.


## The deficit cancels in the weighted sum

For each node put $\delta_R=\beta(G_R)-\beta(X_R)$. Every $\delta_R$ is nonnegative. Indeed a cycle in the source part mapping to zero would do so in the whole source. The root deficit is zero by surjectivity. For an internal node define
$$
   d_R=c(I_R)-c(G_A)-c(G_B)+c(G_R),\qquad
   e_R=p_R-c(X_A)-c(X_B)+c(X_R).
$$
These are cycle ranks of bipartite graphs with the child components as vertices and the intersection components as edges. In the source all intersection components are single vertices. Subtracting the two edge and vertex counts gives exactly
$$
             d_R=e_R+\beta(I_R)+\delta_R-\delta_A-\delta_B .           \tag{2}
$$
After multiplying by $w_R$ and summing, the deficit terms have nonpositive total. At the root the deficit vanishes. Every internal nonroot deficit has coefficient $w_R-w_{\rm parent}<0$ and every leaf deficit has negative coefficient. This is why no bound on inherited deficits is needed. Also
$$
 \sum_R w_R e_R\le\sum_R w_R p_R=O(k).
$$
For the last estimate, charge each edge under a node $O(\log(2m_R)/\sqrt{m_R})$ there. The sizes grow geometrically up its ancestor chain. The same proof works with any positive exponent in the denominator. Thus $\sum_R w_R d_R\le B+O(k)$.

In fact $\sum_R w_R c(I_R)\le B+O(k)$. Indeed $c(G_A)\le c(X_A)$ and likewise for $B$. The sum of the two source counts is at most $p_R+c(X_R)$. To bound $\sum_R w_R c(X_R)$, pass the counts to the children by the same inequality. Each node creates at most $p_R$ new units besides the one original root unit. Each unit can persist down only one chain, whose sum of weights is $O(\log^2(2m_R))$ from its creation at $R$. The bound follows by the same geometric summation with a squared logarithm.

## Reconstruction

Encode the binary tree and the single-edge image types, including the possibility of a loop. At each merge the two image graphs have already been recovered up to naming. Fix deterministic numberings and local orders on both. For each component of their intersection mark one corresponding vertex in the two children, at cost $O(w_R)$ bits. Describe the component by simultaneous traversal. At each matched vertex list the pairs of local edge indices that coincide, and the matching ends for loops. This determines all further vertex identifications in that component. An isolated vertex requires just the initial identification. This works also when some edges of both children with the same endpoints remain distinct. The traversal cost is $O(|V(I_R)|)$ by bounded degree.

Summed over the tree these vertex charges are linear. For a target vertex present in $j$ leaves there are exactly $j-1$ binary splits with that vertex present on both sides. The sum of $j$ is at most twice the number of source edges. The anchor charges were bounded using (2). Supply the final cyclic orders of $G$ at bounded cost per vertex and one origin. The orders give $F$, the edge pairs give $M$, and $L=FM$ gives the numbering. This proves (1).

The equality in (2) and the counting argument apply with loops, repeated edges and disconnected child graphs. A universal $O(k)$ bound for $B$ does not follow from the linear sum of the unweighted overlap sizes. The weights on early splits can be of order $\log k$.

[Checks of (2) on two trees, without requiring a small separator for the identities](verify_schreier_separator_rank.py)
