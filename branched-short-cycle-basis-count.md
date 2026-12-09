# Counting subcubic graphs from the branching of short cycle disks

**Later improvement.** The [cuff-occurrence theorem](singular-cuff-graph-count.md) strengthens the fixed-cutoff estimates below to excess exponents q/7 at seven and 3q/20 at eight, with a further full-span refinement. The bounds proved in this note remain the intermediate estimates used in that argument.

Let $G$ be a connected unlabelled simple subcubic graph on $n$ vertices and fix a coefficient field $K$. Suppose there is a linearly independent family $\mathcal F$ of simple cycles whose span in $H_1(G;K)$ has codimension at most $r$. Put $q(\mathcal F)=\sum_{C\in\mathcal F}(|C|-6)_+$. The number of graphs admitting a witness with $q(\mathcal F)\le q$ is at most
$$
 \exp(O(n+q))(r+1)^r(q+1)^{q/4},
$$
with an absolute constant independent of the field. When all witness cycles have length at most eight, the [count within the singular graph](#short-cycles-inside-the-singular-graph) improves the exponent of $q+1$ to $q/6$. In particular this argument gives the intermediate full-span bounds $C^n n^{n/12}$ at cutoff seven and $C^n n^{n/6}$ at cutoff eight.

The first estimate alone gives the intermediate full-span bounds
$$
 A_7(n)\le C^n n^{n/8},\qquad A_8(n)\le C^n n^{n/4}.
$$
Indeed the cycle rank is at most $n/2+1$, so $q\le(L-6)(n/2+1)$. These estimates also bound $t_7(n)$ and $t_8(n)$, defined using normal generation, since this implies spanning first homology. The conclusion is in the graph's own vertex count. [Six-cycle theorem](six-cycle-basis-count.md) · [Earlier estimates by representative edges](short-cycle-cubic.md)

## The branch count after free-edge collapses

Attach one polygon disk on each witness cycle. As in the six-cycle theorem, remove a disk and an edge occurring just once on remaining disks whenever possible. Each edge removed has a path around the rest of its disk, so the graph stays connected. In the resulting complex, take one connected component $G_i$ of the graph formed by the edges lying on disks and attach its surviving disks to form $X_i$. Write $v_i=|V(G_i)|$, $r_i=b_1(X_i;K)$, and $q_i$ for the total positive excess over six of these surviving disks. The disk boundaries remain independent, and every used edge has multiplicity $m_e\ge2$. If $n_2$ vertices have degree two in $G_i$, Euler characteristic gives
$$
 D_i:=\sum_e(m_e-2)\le 6+q_i-6r_i-2n_2.
$$
Indeed $F_i=n_3/2+1-r_i$ for the number of disks, $2E_i=2n_2+3n_3$ and $\sum_C|C|\le6F_i+q_i$.

In $G_i$ retain the edges with $m_e\ge3$ and their endpoints to form $S$. Let $J_i$ be its number of degree-three vertices. At each vertex of $G_i$, the sum of incident edge multiplicities is even: each visit of a disk boundary uses two directions. Thus at a degree-three vertex of $S$ the three multiplicities are at least $3,3,4$ after sorting. Their three excesses sum to at least four. Summing over endpoints gives
$$ 4J_i\le2D_i. $$
This estimate permits any multiplicity on an edge.

The components of $S$ with a total of $J_i$ branch vertices have graph records costing at most $C^{v_i}(J_i+1)^{J_i/2}$. In a component with $j$ degree-three vertices and $l$ leaves, the cycle rank is $1+(j-l)/2$. Specify a rooted plane spanning tree with bounded local port numbers, mark the ends of the remaining edges, and pair those ends. The number of pairings is at most $(j+2)^{1+j/2}$. The extra factor $j+2$ and the cost of replacing $j+2$ in the base by $j+1$ are exponential in the component size. This includes a cycle component, with $j=0$. Representatives can be placed at their nodes in the ordered incidence tree below.

## Counting the identifications with surface regions over any field

Take disjoint copies of the disks in $X_i$ and glue only the two sides over each edge with $m_e=2$. Keep the sides over $S$ separate. This yields compact surfaces $P$ with cell structures and with each boundary circle mapping by a closed edge walk to a component of $S$. To check the local assertion, the corner link at a graph vertex has one vertex for each incident direction and an edge for each passage of a disk. It has no loops since the witness cycles are simple. A direction outside $S$ has degree two. Separate each direction in $S$ into single leaves, one per occurrence. The resulting links are paths or circles, with one split surface vertex per link component. At a vertex outside $S$, the used link is a single circle, since disjoint circles without loops need at least four directions. At a vertex on $S$, a circle component would have to exhaust at least two non-$S$ directions, leaving only one heavy direction. All its occurrences would then lack a partner. Hence every split surface vertex over $S$ belongs to a boundary. This proves that reattaching the cuffs by the specified walks recovers $X_i$, including all original vertex identifications. If $S$ is empty there is simply one closed surface.

Use one node for each surface and each component of $S$, and one edge per cuff from its surface to its target component. Call this connected multigraph $I$. Let $\widehat P$ be the closed surface formed by capping the cuffs of $P$. Collapsing each connected component of $S$ to a separate point surjects on $H_1$ over every field. In the quotient, each cuff has been collapsed to one point, which gives its cap centre in $\widehat P$ by the collar of that cuff. Identifying the indicated cap centres with their target points gives a graph of spaces with point edge spaces and underlying graph $I$. Thus
$$ h+\sum_P b_1(\widehat P;K)\le r_i,\qquad h=\beta(I). $$

A rooted map record for each $\widehat P$, with the cap faces marked, costs at most $C^{a_P}(r_i+1)^{b_1(\widehat P;K)}$, where $a_P$ counts its cell occurrences. This is the primal-tree/dual-tree encoding of a cellular map: the pairing of $2e$ exceptional ends costs at most $(2e-1)!!$ for Euler genus $e$, and all other choices are exponential in the size. The possible extra unit of Euler genus of a closed nonorientable surface over a field of characteristic other than two costs a further exponential factor in $a_P$. Here $\sum a_P=O(v_i+q_i)$ since the total surviving perimeter is at most $6F_i+q_i$. [Uniform map estimate](six-cycle-basis-count.md#counting-a-graph-supported-by-surfaces-and-a-few-further-homology-classes)

To encode all cuff attachments, take a plane spanning tree of $I$, with the component sizes and types in traversal order. A map's numbering supplies an order on its marked cap faces and a deterministic starting dart and direction on each boundary. At each vertex of each numbered component of $S$ record an ordered list of slots, one for each cuff whose starting dart maps there. Their lengths cost $O(v_i+q_i)$ bits by unary coding, since there are at most as many cuffs as boundary sides. Mark on both kinds of nodes the parent, child and remaining incidence ends. On a map node read the slots in cap-face order, and on an $S$ node in vertex and list order. These orders assign the child ends to the children of the plane tree; the single marked parent end fixes the other end of each tree incidence. The remaining $2h$ ends admit at most $(2h-1)!!$ pairings. Every actual incidence record has such an encoding by choosing compatible tree-child orders. Once the incidences are paired, the start vertex for every cuff is known. Read its walk in order from the chosen boundary dart, recording one of at most three outgoing edges at each step. The total length of these walks is at most $6F_i+q_i$. No ordering of sheets around an edge is required to recover the abstract graph and quotient disks. Thus all cost beyond the $S$-graph records is at most $\exp(O(v_i+q_i))(r_i+1)^{r_i}$.

These factors have combined exponent at most
$$ r_i+J_i/2\le r_i+D_i/4\le (q_i+6)/4-r_i/2-n_2/2. $$
Both $r_i+1$ and $J_i+1$ are $O(q_i+1)$; for $q_i=0$ they are bounded. Moreover $q_i=O(v_i^2)$, since every surviving disk is simple. Thus any constant extra power of $q_i+1$ is absorbed in $C^{v_i}$ and the count for this whole component is at most
$$ \exp(O(v_i+q_i))(q_i+1)^{q_i/4}. $$

Glue the components and singleton vertices by their unused graph edges. Their connector graph has cycle rank at most $r$, since its rank plus $\sum_i r_i$ equals the first Betti number of the entire peeled complex. A plane tree of components with bounded ports costs exponentially many records, and pairing the remaining marked ends costs at most $(2r-1)!!$ when the actual rank is $r$, or the corresponding smaller double factorial. With actual rank $O(n)$ this gives $C^n(r+1)^r$ uniformly for an upper budget $r$. Finally restore the removed edges along their old disk paths, with total insertion cost at most $6\dim H_1(G;K)+q$. The deterministic variable-length insertion code costs $\exp(O(n+q))$. Multiplication over components with $\sum q_i\le q$ gives the theorem. [Graph insertion encoder](dual-cycle-basis-length-count.md#encoding-unlabelled-gluings)

## A direct binary restoration

Over $\mathbf F_2$ the surface encoding has an alternative. In the adjacency graph of the surviving disks choose a spanning tree in each component, using only adjacencies across double edges. Remove the corresponding double edges from $G_i$ to obtain $Y$. Restore them leaf first along the boundary of the disk owning each parent edge, so $Y$ is connected. After collapsing each component of $S$ separately, the sum of all disk boundaries in a disk-adjacency component vanishes: every double edge occurs twice there. The root disk therefore imposes no further relation after the other disks pivot on distinct restored edges. Hence $\beta(Y/S)=b_1(X_i/S;\mathbf F_2)\le r_i$.

A spanning tree in $Y/S$ leaves at most $r_i$ seed edges there. Within each cyclic component of $S$, use one simple cycle of total length at most its number of edges, and seed its other independent cycles. In a component with $j$ branches this costs at most $j/2$ seeds. The restored double edges and the original free-edge collapses are then charged to distinct original disk perimeters. Thus $r_i+J_i/2$ seeds suffice in each core component, giving the same exponent directly. This extends the earlier triple-edge restoration argument to arbitrary multiplicities in subcubic graphs. [Graph restoration with nonzero first Betti number](tetrahedra-met-by-primal-edges.md#graph-restoration-with-nonzero-first-betti-number)

## Short cycles inside the singular graph

Suppose in addition that every cycle of the witnessing family has length at most $L\in\{7,8\}$. The preceding bound improves to
$$ C^n(r+1)^r(q+1)^{q/6}. $$
In particular, using full span and $q\le(L-6)(n/2+1)$, we obtain
$$ A_7(n)\le C^n n^{n/12},\qquad A_8(n)\le C^n n^{n/6}. $$

Consider a peeled disk component $X_i$. Let $A$ be the union of the components of its singular graph $S$ containing cycles. For each such component $A_c$ put $b_c=\beta(A_c)-1$ and let $u_c$ be the codimension of its internal cycles of length at most $L$ in $H_1(A_c;K)$. Write $B=\sum_c b_c$, $U=\sum_c u_c$. Let $T$ count corners of surviving disks where one side is in $A$ and one is a double edge. We claim that
$$ U\le r_i+T/4,\qquad 4B+T/2\le D_i. $$

For the first bound, any cycle chain of $A$ killed in $H_1(X_i;K)$ is a linear combination of the surviving disk boundaries. The sum of those boundaries has coefficient zero on each double edge. In each disk adjacency component across double edges this determines all participating disk coefficients, up to their signs, by the coefficient of a single disk. Each double edge has two distinct incident disks since the cycles are simple. Thus each such component supplies at most one independent chain on $S$ after cancellation. The chain is closed, and its restriction to $A$ is also closed because $A$ is a union of components of $S$.

A disk lying wholly in $A$ is isolated in this adjacency graph and contributes an internal short cycle. Any other disk touching an edge of $A$ must use both an edge in $A$ and a double edge, since a path cannot pass between distinct components of $S$ inside $S$. Call this a mixed disk. If just one mixed disk in an adjacency component touches $A$, the resulting closed chain on $A$ is supported on a proper subset of the simple circuit bounding that disk. Such a subset is a forest and carries no nonzero circulation over any field. Consequently each remaining adjacency component that contributes a dimension requires at least two mixed disks touching $A$. Each makes at least two transitions counted by $T$. The part of $H_1(A;K)$ surviving in $H_1(X_i;K)$ has dimension at most $r_i$, which proves the first bound.

For the second, at each vertex $v$ of $A$ the local sum of incident excesses $m_e-2$ is at least $4(\deg_A(v)-2)+T_v$, where $T_v$ counts transitions there. For degree three use parity to get excess at least four and $T_v=0$. For degree two there is at most one double direction, so $T_v\le2$, and the two heavy directions contribute excess at least two. For a leaf at most two double directions are present, so $T_v\le4$. All other vertex excesses are nonnegative. Since $\sum_{v\in A}(\deg_A(v)-2)=2B$, summation gives $2D_i\ge8B+T$. In particular $4B+2U\le D_i+2r_i$.

Now use the first counting theorem of this note *on each* $A_c$. Put $\mu=L-6$. A maximal independent internal family of cycles of length at most $L$ has size $b_c+1-u_c$ and excess at most $\mu(b_c+1-u_c)$. Together with the elementary count of graphs of rank $b_c+1$ by a tree and $b_c+1$ extra pairs, this bounds the cost for that component by
$$
 C^{|V(A_c)|}(b_c+1)^{p_c},
 \qquad
 p_c=\frac{\mu b_c}{4}+\left(1-\frac{\mu}{4}\right)\min\{u_c,b_c\}.
$$
Indeed use the internal short-cycle estimate when $u_c\le b_c$, and the tree estimate otherwise. Replacing the local bases by a constant times $b_c+1$ and absorbing a constant extra power costs only $C^{|V(A_c)|}$, also when $b_c=0$. The component's values of $b_c,u_c$ can be recorded at that same exponential cost. The tree components of $S$ have an exponential count. Since $\mu/4\le2/3$ and $\min\{u_c,b_c\}\le b_c$, we have
$$ 6p_c\le4b_c+2u_c. $$
It follows that $\sum_c p_c\le (D_i+2r_i)/6\le(q_i+6)/6$. Each $b_c\le B\le D_i/4$. Thus the combined singular-graph records in this component cost at most $C^{v_i}(q_i+1)^{q_i/6}$, with the constant extra power absorbed using $q_i=O(v_i^2)$. All surviving perimeters are now at most eight, so $q_i=O(v_i)$. The capped-region and incidence records still cost $C^{v_i}(r_i+1)^{r_i}$, and the unused-connector graph still contributes its rank $h$ with $h+\sum_i r_i\le r$. Multiplying these factors and reversing the collapses proves the sharper bound. This second use of the estimate is applied only to the original singular components and requires no assumption about further iteration.

## Scope of the stratifold classification

When all surviving multiplicities are two or three, the parity at a subcubic vertex forces the triple-edge directions there to number zero or two. In this case the singular components are circles and each acyclic core has an exponential count, since its total surviving disk perimeter is at most three per edge. The same conclusion holds for the original graph if the whole family spans and its total perimeter is linear. Gómez-Larrañaga, González-Acuña and Heil classify simply connected trivalent 2-stratifolds in terms of a labelled bipartite graph. Their Proposition 2 gives the incidence-tree and planar-region conclusions, and their Theorems 2 and 4 give criteria and constructions for this class. In the present count a multiplicity of four already permits a trivalent vertex of the singular graph, with local loads $3,3,4$. The counting argument explicitly records those graphs and the attaching walks and assumes only the stated first-homology bound. [Proposition 2 and definitions](https://arxiv.org/pdf/1611.08013#page=4) · [Classification theorem](https://arxiv.org/pdf/1611.08013#page=9)
