# Two Schreier incidence graphs and a neutral pair of relators

Use the one-tetrahedron block stabilizer in the flag mother group. Its two generator steps on a transitive fibre of size $k$ are $A,T$. With maps composed rightmost first, set $D=T^{-1}AT$, $P=AD$, $W=TP$ and $E=P^{-1}DP=W^{-1}AW$. For permutations $U,V$ let $B(U,V)$ have the $U$-cycles as black vertices, the $V$-cycles as white vertices, and a sheet edge joining its two cycles for each sheet. Allow parallel edges and include singleton cycles. We use the [overlap presentation](the-overlap-presentation-for-the-one-tetrahedron-return-pair.md)

$$G(A,D)=\langle x_j\mid x_j=x_{Aj}x_{D^{-1}j}\rangle.$$

## A constraint on the derived Schreier graph at every residual rank

Suppose the filled sheet stabilizer is trivial. Write $c$ for the number of components of $B(A,W)$. Then $G(A,D)$ is free of rank $r=c-1$. The cycle excess $e$ of $B(A,W)$ satisfies $e\le r$. Indeed the original two-generator Schreier graph has fundamental group of rank $k+1$. Normal generation by the $c(A)+c(W)$ monochromatic return cycles requires $c(A)+c(W)\ge k+1$ on abelianization. Thus $e=k-c(A)-c(W)+c\le c-1$.

Pair each white $E$-cycle of $B(A,E)$ with its image black $A$-cycle under $W$. Denote the copies of an $A$-cycle $v$ by $v^-$ and $v^+$ on the white and black sides. The actual sheet edge $i$ goes from $[i]_A^+$ to $[Wi]_A^-$. Adjoin the edges $v^-v^+$ for all pairs. If $B(A,W)$ is a forest, the augmented graph has treewidth at most two. To prove this, take each $W$-cycle independently. In its cyclic order of incident black vertices $v_1,\dots,v_d$, its contribution, including the pair edges, is the $2d$-cycle with successive edges $v_j^-v_j^+$ and $v_j^+v_{j+1}^-$. The case $d=1$ gives a parallel pair. These $v_j$ are distinct within a cycle since the incidence graph is a forest. Root each incidence tree at a black vertex. Starting with its pair edge, attach a $W$-cycle at the pair edge of its parent black vertex. Every other pair in this cycle is new. A cycle has a tree decomposition of width two, and joining two decompositions along bags containing both ends of their common edge preserves that width. This proves the assertion, including after removal of the added pair edges.

For general $e$, choose a spanning forest of $B(A,W)$. At each omitted incidence replace its $A$ endpoint by a fresh leaf, retaining the cyclic order of the $W$-node. The resulting graph is a forest. In its augmented graph delete the fresh pairs and the pairs of the original $A$ endpoints of the omitted incidences. This leaves the same graph as deleting those original pairs in the original augmented graph. Consequently removing at most $2r$ vertices from $B(A,E)$ makes it $K_4$-minor-free. In particular trivial $G(A,D)$ requires $B(A,E)$ itself to be $K_4$-minor-free for a sphere completion. This last necessary test depends on $A,D$ alone.

## Transporting the integral cycle lattice

Index the white vertices of $B(A,E)$ by their $D$-cycles using $P$. This identifies the vertex set of the derived graph with that of $B(A,D)$. Orient all edges from black to white. The derived edge $j$ then maps to the three-edge walk

$$j\,(Dj)^{-1}\,(ADj)$$

of the native graph $B(A,D)$. The first two edges share their white vertex and the last two share their black vertex. This graph map fixes vertices in the identified sets. Its edge-chain matrix has column $\mathbf e_j-\mathbf e_{Dj}+\mathbf e_{ADj}$, precisely the abelian relator indexed by $Dj$. If $G(A,D)$ is trivial, this square integer matrix is unimodular. Because the graph map commutes with the boundary and acts identically on vertices, it induces an integral isomorphism of cycle lattices, even in the disconnected case.

Thus for trivial $G$ and a sphere completion the native graph admits an integral cycle-lattice basis represented by closed walks in which each native edge is traversed at most six times in total. Embed each component of the width-two derived graph in the plane and omit one face per component. The other facial boundaries give an integral basis, with at most two total traversals of any derived edge. Each native edge occurs in exactly three of the image walks, counted with multiplicity. Their images give the claimed basis. In particular the product of native girth and cycle rank is at most $6k$ when the rank is positive. Suppressing degree-two vertices in a component also preserves the six-traversal bound on each surviving edge, by free reduction of each closed walk before suppressing. This obstruction uses neither the conjugator $T$ nor a prescribed block system for the fibre.

There is also a bound at positive rank. Write $s,s'$ for the component counts of the native and derived graphs. With $G=F_r$, the edge-matrix kernel has dimension $r$ over $\mathbb Q$. The entire kernel lies in the derived cycle space since the map fixes the vertices. Thus the image of the derived cycle space has codimension $r-(s'-s)$ in the native cycle space, by the two graph rank formulas. Unfold the $e$ incidences as in the previous section, keeping both copies of each new leaf as separate vertices. Removing the pair edges gives a planar graph on exactly the original sheet edges. Identifying at most $2e$ vertex pairs recovers $B(A,E)$, so the unfolded cycle space loses at most $2e$ dimensions. Its facial cycles therefore have images containing an independent set of native cycles of codimension at most $r-(s'-s)+2e\le 3r$, with total traversal at most six per native edge. Here $s'\ge s$ because $E$ is a word in $A,D$. In particular, if $b$ is the native cycle rank and $g$ the native girth, a sphere requires $g\max(0,b-3r)\le 6k$. The same estimate applies after suppressing degree-two vertices, using the new edge count and girth and retaining pure cycles as loops.

## A two-port tile with arbitrary rewiring and trivial overlap group

On thirteen sheets use the permutations

$$A=(0\ 1\ 2)(3\ 4)(5\ 6)(7\ 8)(9\ 10)(11\ 12),$$
$$D=(0\ 9)(1\ 6)(2\ 3\ 12)(4\ 7)(5\ 11)(8\ 10).$$

Delete the relators at ports 4 and 7. The resulting group is free on $u=x_8,v=x_{12}$. In sheet order the generators become

$$u^{-1},u^{-1},u^{-1}v,u^{-1}v,1,v^{-1}u,v^{-1},1,u,1,u,u,v.$$

The accompanying [verifier](verify_neutral_schreier_rows.py) checks this by eleven eliminations in which the eliminated generator occurs exactly once in its relator. In particular both port generators already vanish, and their $A$-successors $u^{-1}v,u$ normally generate the punctured group.

Take $h$ tiles. Replace the action of $D$ on their $2h$ ports by *any* permutation of the ports. All other relators remain the punctured-tile relators. Every restored port relator reads $1=x_{Aj}$ because the predecessor of any port is another port. Consequently the resulting group is trivial for every such wiring.

For $3\mid h$, group the ports into oriented triples, with a tile for each edge and a triple for each vertex of any connected cubic multigraph on $v=2h/3$ vertices. The sheets of a tile are connected under the unchanged incidences after deleting its port-to-port steps. Marking the two port roles therefore recovers the tiles and the cubic graph. There are at least $\exp((h/3)\log h-O(h))$ cubic graphs here. Start from an oriented cyclic order on $v$ sites and add one arbitrary perfect matching. Given the resulting graph, a starting vertex, the oriented Hamilton cycle and choices among parallel edges recover the matching in cyclic coordinates. There are at most $v3^{O(v)}$ such descriptions per graph. The $(v-1)!!$ matchings give the estimate. Forgetting any fixed finite set of tile role colours costs only $\exp(O(h))$.

Globally $A$ has $h$ triples while $D$ has $h+2h/3$. To obtain conjugate cycle types, adjoin a disjoint mirror with $(A',D')=(D^{-1},A^{-1})$. Inverting every generator swaps the factors of each relator, giving the same trivial overlap group in the mirror. The combined permutations are conjugate and admit a conjugator $T$. The two $\langle A,D\rangle$-orbits are distinguished by their different numbers of $A$-triples. This proves a superexponential count up to simultaneous relabelling for the pair satisfying the conjugacy and overlap conditions.

The triple density can tend to zero. Replace an internal $A$-transposition $s,t$ by an alternating chain of seven steps $A,D,A,D,A,D,A$ through six fresh sites. If the first two variables are $p,q$, the six internal relators uniquely force the successive variables to be

$$p,\ q,\ p^{-1}q,\ p^{-1},\ q^{-1},\ q^{-1}p,\ p,\ q.$$

This follows successively from $x_i=x_{Ai}x_{D^{-1}i}$ with the alternating step colours. The new neighbour of $s$ has value $x_t$ and the new neighbour of $t$ has value $x_s$. All old relators, including the two punctured boundary values, are preserved. Each application adds three transpositions of each colour. Choose an internal transposition disjoint from the ports, insert $l$ times per tile and form the mirror after the insertions. With $l\to\infty$ and $l=o(\log h)$, there are $k=(26+12l)h$ sheets and $\log(\#\text{pairs})/k\to\infty$. Recover the cubic graph by marking ports as above and deleting the port-to-port steps. Marking costs $O(k)$ bits. There are $O(h)$ sites on triples.

## Why arbitrary cubic wirings fail the second return test

In fact the derived graph for the original tiles contains the input cubic graph as a minor. Here is a branch-set construction. Write $b_S$ for a black $A$-cycle and $w_S$ for a white $D$-cycle, labelled by its members. In each tile the two following disjoint clusters of derived vertices are connected:

- $L$ consists of $b_{012},b_{34},w_{8,10},w_{5,11}$, joined by derived sheet edges $0,1,3$.
- $R$ consists of $b_{78},b_{9,10},b_{11,12},w_{0,9},w_{1,6}$, joined by derived sheet edges $8,9,11,12$.

By the formula for derived edge $j$, sheet 2 connects $L$ to the white triple containing port 4; sheet 10 connects $R$ to the white triple containing port 7. For each white triple, contract all its attached clusters onto it. For each tile let $j=D^{-1}(7)$. Its black endpoint belongs to the contracted triple of port 7, since $j$ itself is a port in that triple. Its white endpoint is $[A7]_D=w_{8,10}$ in $L$, now contracted to the triple of port 4. These distinct sheet edges give exactly the edges of the original cubic graph between their corresponding branch sets.

This minor persists after all six-sheet insertions. In a single insertion on $s,t$, label the interior $1,\dots,6$ in path order using fresh labels. The old black $b_{st}$ splits into $b_{s1},b_{6t}$ joined via the new white $w_{34}$. The previously direct derived edge from $j=D^{-1}s$ to $[t]_D$ now leads to $w_{12}$, joined to $[t]_D$ via $b_{45}$. The analogous edge from $D^{-1}t$ now leads to $w_{56}$, joined to $[s]_D$ via $b_{23}$. These three disjoint interiors contract to give the old derived graph, including its original parallel incidences. This check also applies when some old endpoint cycles agree.

Only $K_4$-minor-free cubic input graphs can therefore occur if some choice of $T$ gives a sphere in this family. Such graphs have exponential inventory up to isomorphism. For instance embed each connected graph in the plane, root an oriented spanning tree, and record its ordered tree with the remaining edge ends interspersed in the cyclic orders. Degrees are at most three. The non-tree ends are noncrossingly paired around the contour of the tree. All three records have exponential inventory in the edge count, including for loops and parallel edges. Fixed port orders and tile orientations cost another exponential factor. The arbitrary-wiring gain for pairs $A,D$ is lost at the second return test. The count above supplies no estimate for the number of successful conjugators of a single allowed pair.
