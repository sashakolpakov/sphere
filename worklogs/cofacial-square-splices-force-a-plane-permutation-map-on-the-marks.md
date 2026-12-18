# Cofacial square splices force a plane permutation map on the marks

Consider permutations $X,R_0,Y,S_0$ of a finite site set satisfying
$X S_0^{-1}R_0Y^{-1}=1$. The two permutation maps $(X,R_0)$ and $(Y,S_0)$ have planar components. Select a nonempty common set $M$ of $m$ marked sites. In each component of the first map the marks are nonempty and belong to a single $R_0$-cycle and a single $R_0X$-cycle. Impose the corresponding condition on $S_0,S_0Y$ in each component on the second side. Different components can have different numbers of marks. Disjoint copies of one or more initial tables are allowed.

For any permutation $h$ of $M$, extended by the identity elsewhere, replace $R_0,S_0$ by $R=hR_0,S=hS_0$. The rectangle equation still holds. Require the resulting action to be transitive. For the square group take the incidence graph of the final bank components, with one edge $e_i$ per site, oriented from the first bank to the second. Its square at $i$ traverses $e_i,e_{Y^{-1}i}^{-1},e_{RY^{-1}i},e_{X^{-1}i}^{-1}$. We estimate the first Betti number $b$ after attaching all squares.

Let $\alpha,\beta$ be the first returns of $R_0,S_0$ on $M$, and write
$$
R^\circ=\alpha^{-1}R_0,\quad S^\circ=\beta^{-1}S_0,\quad
\xi=h\alpha,\quad\eta=h\beta,\quad\delta=\xi^{-1}\eta=\alpha^{-1}\beta .
$$
The permutations on $M$ are extended by identity off $M$ whenever a site operation requires this. Form a bipartite graph $D$ with the joint orbits of $X,R^\circ,Y,S^\circ$ on the left and the joint orbits of $\xi,\eta$ on $M$ on the right. Each $\delta$-cycle gives one edge between its two containing orbits. Let $g$ be the sum of the genera of the permutation maps $(\xi^{-1},\eta)$ on their joint orbits. Then
$$
                        b\ \ge\ b_1(D)+2g .
$$
In particular every passing registration has $D$ a tree and all these maps planar. This includes final banks with many components. For a fixed finite library of bounded-size initial tables, all such passing outputs together have exponential inventory in the total number of sites.

## Cutting the two banks

In a connected plane permutation map, cutting a pair of marks on a common rotation cycle and common face cycle by the transposition of their incoming sites splits both cycles. The Euler sum rises by two. A transposition can increase the number of components by at most one, so there are exactly two planar pieces. Every other common mark lies on the same side of both cuts. Indeed otherwise one rotation cycle and one face cycle on different sides of the cut would meet, joining the pieces. Applying this to each pair shows that the induced cyclic order of all the marks on their rotation and face is the same. Cutting at the inverse of that induced cycle raises the Euler sum by twice the number of marks minus two, and splits the component into one planar piece per mark. This applies separately to all components on both banks.

Consequently there are $m$ pieces on each side. Denote by $a(i),b(i)$ the marks naming the pieces of site $i$ on the two sides. A mark names its own two pieces. The cut site-incidence graph on the $2m$ pieces has $c$ components, precisely the left vertices of $D$. After closing, the first bank has exactly $c(\xi)$ components and the second $c(\eta)$, with $c(\cdot)$ the cycle count. In fact only one incoming rotation arrow is removed per cut piece. Removing one arrow from its rotation cycle leaves it connected as an undirected graph, and the new arrows join pieces exactly along the cycles of $\xi$ or $\eta$. Each resulting component is planar by gluing single marked pieces along such a cycle, or directly by its Euler sum.

In the cut table one has the literal identity of site permutations
$$
                 R^\circ Y^{-1}X (S^\circ)^{-1}=\delta .
$$
Thus each $\delta$-cycle stays in one joint cut component. It also stays in one joint seam orbit because $\delta=\xi^{-1}\eta$. The graph $D$ is connected: operations inside cut components and those inside seam orbits together contain every closed-table generator. Every cut component has at least one mark.

## A lower bound from edge potentials

Give the two sets of cut pieces independent rational potentials $H_j,K_j$ for $j\in M$. Give each site edge the value
$$
                         e_i=K_{b(i)}-H_{a(i)}.
$$
These edge vectors span dimension $2m-c$, since their kernel consists of constants on the cut incidence components. For an old square with unmarked third corner $R_0Y^{-1}i$, the four terms telescope on the cut pieces. For an old square with that corner equal to a mark $j$, the closing permutation makes its new third site $h j$. Its adjacent cut pieces on the unmodified three sides have labels $\alpha^{-1}j,\beta^{-1}j$. On writing $u=hj$ its final square condition is exactly
$$
                K_u-H_u-K_{\eta^{-1}u}+H_{\xi^{-1}u}=0.
$$
There is one such condition per mark. Their sum vanishes separately on each of the $k$ joint $\langle\xi,\eta\rangle$-orbits, leaving at most $m-k$ independent conditions. Passing to first cohomology costs at most the dimension $c(\xi)+c(\eta)-1$ of the coboundaries of the connected closed incidence graph. This gives
$$
 b\ge m+k-c-c(\xi)-c(\eta)+1 .
$$
Permutation Euler reads $c(\xi)+c(\eta)+c(\delta)=m+2k-2g$. Substitution gives the claimed inequality, since $D$ has $c+k$ vertices and $c(\delta)$ edges.

## Counting the output when the lower bound vanishes

Keep the connected cut components as local records. Their inventory is finite for a fixed finite library. Each record includes its marked sites, its two cut maps, and its $\delta$-cycles with their cyclic directions. The other vertices of the tree $D$ carry connected plane permutation maps on the marks, with $\delta$-cycles as faces. The total number of rooted such maps is exponential in their total number of marks: encode a plane spanning tree and the noncrossing pairing of remaining sides in its contour. Root the bipartite tree as well. At each vertex indicate the port for the parent, then list its children in the canonical port order of the rooted local record. Root and parent-port choices over all vertices cost an exponential factor, as the sums of their sizes are linear. This records the matching of all incident $\delta$-cycles without a factorial ordering of children. Across a paired cycle of length $\ell$ choose the cyclic registration in at most $\ell$ ways, with product at most $2^m$. The assembled records give both permutations on the marks and every cut-table entry. They recover $R=\xi R^\circ$ and $S=\eta S^\circ$. Groupings of the cut components that belonged to one original brick need not be transmitted.

For the proposed repeated three-mark registration with opposite orders $(123),(132)$, each brick's three marks form one $\delta$-cycle. If the cut brick is connected and the joint seam action is transitive, the induced map must have $c(\xi)+c(\eta)=2r+2$ on $3r$ marks. Requiring both final rotations to be full would instead give $c(\xi)+c(\eta)=2$. Already at a single brick the two counts disagree. More generally the tree and plane-map inventory applies without a restriction on the final rotation lengths.

The [verifier](verify_cofacial_square_splice.py) constructs the complete square matrix over the rationals, checks the separate cuts and their return permutations, and compares the two terms with the actual Betti number. The examples attain the incidence-graph contribution and, separately, the positive-genus contribution.
