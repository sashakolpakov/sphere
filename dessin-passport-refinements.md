# Counting refinements by the genus of pairs of sheet permutations

Fix a rooted five-passport parent with $N$ tetrahedra, maximum native edge degree $W$, and a spanning tree of its dual graph. A degree-$k$ refinement is a connected cover of the dual graph, allowing branching at every lifted edge return. Write $Y$ for its compact vertex-truncated source after all first-return disks have been attached. Count coverings up to isomorphism over the fixed parent. Rooting a sheet costs at most $k$. Assume $k\ge2$.

Write $x_1,\ldots,x_{N+1}$ for the cotree transports. Form a simple graph $J$ on their indices by joining distinct generators occurring together in a native meridian word. Use the words before free reduction. Its degrees $d_i$ are at most $3(W-1)$, since every cotree face has three side occurrences. For $ij\in E(J)$ restrict $x_i,x_j$ to their support union. Make the bipartite map with one black vertex for each cycle of $x_i$, one white vertex for each cycle of $x_j$, and an edge for each sheet in the union. Cyclic orders come from the permutations. On a connected component of size $u$, using $x_j$ or $x_j^{-1}$ gives the two possible genera
\[
        1+\tfrac12\big(u-c(x_i)-c(x_j)-c(x_i x_j^{\pm1})\big),
\]
where cycle counts are on that component. Let $G$ sum the smaller genera over every pair and its components. Let $m_{i,l}$ count the $l$-cycles of $x_i$ and put
\[
       D=\prod_i\prod_{l\ge2}(m_{i,l}!)^{(d_i-1)_+}.
\]

**Theorem.** With $C_W$ depending only on $W$,
\[
 \sum_Y \frac{q^{-b_1(Y;F)}}{(k+1)^{2G} D}
       \ \le\ \exp(C_W Nk),\qquad q\ge k2^{N+1}
\]
for every field $F$. The same estimate holds with the numerator replaced by $|\operatorname{Hom}(\pi_1Y,A)|^{-1}$ for every finite group $A$ of order at least $k2^{N+1}$. In particular the number of zero-Betti or sphere refinements with $2G\log(k+1)+\log D\le L$ is at most $\exp(C_W Nk+L)$. The weighted sums include every connected refinement, regardless of orders and support sizes. Allowing any dual tree costs at most $2^{2N}$.

For example, if each transport has distinct nontrivial cycle lengths and $G=O(Nk/\log(k+1))$, the bound is exponential in the number $Nk$ of source tetrahedra. A transport may move all $k$ sheets. Bare permutation enumeration gives $(k!)^{N+1}$ labelled tuples. The genus used here is that of the pair maps. The native vertex links can be tested separately. Whether the high-cost sphere sector also has exponential size remains open. [Five-passport correspondence](stallings-graphs-five-passports.md)

## Unlabelled local charts

Oriented bipartite maps with $u$ edges and total genus $p$ have at most $e^{Cu}(k+1)^{2p}$ possibilities when $u\le k$. For a connected map choose a primal spanning tree and a spanning tree in its dual complement. Delete the dual-tree edges. The remaining one-face map consists of a plane spanning tree and $2p$ further edges. Place their $4p$ ends in order at tree corners and pair them in at most $(4p-1)!!\le e^{Cu}(k+1)^{2p}$ ways. Restore the deleted edges by placing ends around the one face and pairing them noncrossingly. The rooted plane tree, end distributions, noncrossing pairings and colours cost exponentially in $u$. A one-vertex tree has one corner. For disconnected maps take an ordered list of rooted components, distributing sizes and genera at exponential cost. Thus the sum of map counts weighted by $(k+1)^{-2p}$ costs only $e^{Cu}$.

For each generator use a cyclically ordered slot list on each nontrivial cycle. The edge joining black and white incidences identifies their slots if both are moved. A singleton cycle needs no slot at that colour. Choose a numbered representative of every unlabelled map. For a generator occurring in $d_i>0$ pair charts, take names and phases for its cycle lists from its first chart. In each subsequent chart assign every nontrivial cycle to an unused equal-length cycle and choose a cyclic phase. Undo the recorded reversal of the second permutation where needed. The factorial cost is bounded by $D$. Phases cost at most $\prod_l l^{m_{i,l}}\le 2^{|\operatorname{supp}x_i|}$ per chart involving $i$. An isolated generator needs only its cycle type.

In every native meridian word these data determine all slot equalities, since each pair of distinct generators occurring there is represented in $J$. Take the transitive closure of the local equalities and reject contradictions to recorded inequalities or injectivity on a support. On the resulting names use the stored permutations, extended by the identity. Call their connected orbits formal components.

## A tree of formal components and actual sheets

Let $s$ be the number of formal names and $h$ the number of formal components. Every formal name occurs on a support. For every actual connected realization the $s$ names surject onto the $k$ actual sheets. This map is injective on the entire union of the supports in any one native meridian chart. Include one vertex for each formal component and one for each actual sheet. Each formal name supplies an edge to the actual sheet it represents. This bipartite multigraph is connected by transitivity and its cycle rank is
\[
                      \beta=s-h-k+1 .
\]
The actual source group surjects onto a free group of this rank. Indeed kill each cotree-generator loop at every sheet fixed by that generator, in both the actual and the formal complexes. On a meridian-chart support union all first-return paths agree before and after the identifications. Outside that union they are constant with these additional relations. Thus the actual quotient comes from the formal component complexes by identifying their named vertices, up to constant relators. Of the $s-k$ vertex identifications exactly $h-1$ join different components and the others introduce free generators. Hence $b_1(Y;F)\ge\beta$ and $|\operatorname{Hom}(\pi_1Y,A)|\ge |A|^\beta$. Also every formal component has at least two names, so $h\le k+\beta-1$. [First-return group comparison](sparse-transport-passport-refinements.md)

Encode the incidence graph by a rooted plane spanning tree. Visit the $h$ component vertices in tree order, and at each specify its local chart record as above. Its formal names are then numbered by a fixed convention. Mark its parent name if needed and its child names, ordering the children by those names. The sheet vertices have no internal labels and their incident children may be placed in the recorded plane order. There are $\beta$ component names left over, and each needs only the index of its actual sheet vertex in the tree traversal. These choices cost at most $k^\beta$. Conversely, the records recover all generator actions up to simultaneous conjugacy. There is no further permutation of component records. Discard assemblies that violate any native chart inequality.

Write $r_{i,a}$ for the support size of generator $i$ on formal component $a$. Injectivity on each generator gives $\sum_a r_{i,a}\le k$ and $s\le S:=\sum_{i,a}r_{i,a}\le (N+1)k$. For fixed $h,\beta$, all $r_{i,a}$ can be chosen in at most
\[
  {k+h\choose k}^{N+1}
         \le 2^{(N+1)(k+h)}
         \le 2^{2(N+1)k}2^{(N+1)\beta}
\]
ways. Their cycle partitions cost at most $2^S$. Across all nonempty pair charts on all components, the sum of their sheet sizes is at most $3(W-1)S$. Storing their sizes, reversal choices and genus allocations costs $e^{O_W(S)}$ since the support table specifies which pairs are active. Each pair chart in the realization is injective on its sheets and is a union of actual pair orbits. In particular the support unions of a fixed generator pair in distinct formal components remain disjoint after assembly. Two such names mapping to the same sheet would already have been identified in a native chart containing the pair. Thus all local genera sum to $G$, and the product of their factorial charges is at most $D$, by supermultiplicativity of factorials. The map bounds cancel against the displayed weights. Component-port marks, the plane tree and the choice of $h,\beta$ cost at most $e^{O_W(Nk)}$, since $h\le s\le(N+1)k$. The remaining factor $(k2^{N+1})^\beta$ is removed by either group weight. This proves the theorem.
