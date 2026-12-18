# A common rooted forest certificate for sphere subgroups

In the [two-grade action of the flag mother](two-planar-schreier-pairs-with-one-square-relation.md) require the four planar tests and the equal-rank condition of the [two cyclic splittings](two-cyclic-splittings-of-the-square-return-group.md) for a transitive quadruple. No orders are imposed on its permutations. Put
$$
 P=XR,\quad Q=SY,\quad B=S^{-1}QS=P R^{-1}S^{-1}RS.
$$
Take a spanning tree of each splitting graph. The first specifies some $P$-cycles as roots, namely its tree edges. The second specifies some $B$-cycles as roots, transporting $Q$-cycles by $S^{-1}$. There are $t$ nonroot cycles on each side.

Form two directed graphs on these cycle sets, with an arc of each kind per original site $i$:
$$
 G_R:\ [i]_P\longrightarrow[R^{-1}i]_P,\qquad
 G_S:\ [S^{-1}i]_B\longrightarrow[i]_B.
$$
Use incidence matrices $D_R,D_S$ with rows indexed by the common site set and columns by nonroot vertices (entry $+1$ at the head). A rooted forest uses all vertices and has exactly one designated root in each tree, with no orientation constraint on its arcs.

1. The integer abelianization matrix of the filled stabilizer is $D_S^{\mathsf T}D_R$. Its determinant is the signed count of the subsets of sites that are rooted spanning forests in both graphs. Every nonzero summand is $+1$ or $-1$.
2. If there is exactly one such subset, the **full** filled stabilizer is trivial. It suffices that one choice of the two splitting trees gives uniqueness.
3. Consequently, if $L_d$ simultaneous-conjugacy classes on $d$ sites satisfy this test, $S_{4d}\ge L_d/96$ by the [direct four-matching realization](four-tetrahedra-per-square-schreier-site.md). The forest choices are certificates and are not counted as distinct actions. When both named charts are connected, the direct realization also puts this unique-forest subfamily under the earlier exponential common-tree bound.

## Return words before abelianization

Let $E_{[i]}$ denote the $P$-cycle edge in the first splitting graph, equal to one on its spanning tree. Define $g_i=E_{[i]}^{-1}E_{[R^{-1}i]}$. The initial quotient before imposing $Q$ is free on the $t$ remaining $E$ letters.

Follow $Q=X^{-1}(XSX^{-1})XY$ from sheet $Sa$. Set $j=Ba$. The four changes of chart are at $j,Xj,(XSX^{-1})Xj,Sj$. Their $P$-cycle edges are those at $j,R^{-1}j,R^{-1}Sj,Sj$ because $X=PR^{-1}$. Their signs are $-,+,-,+$. Thus the native return corresponding to a nonroot $B$-cycle has the literal word
$$
                 \prod_{j\text{ in the cycle, in }B\text{ order}} g_j g_{Sj}^{-1}.
$$
A cyclic shift of the starting sheet has no effect on normal generation. In homology the coefficient vector of $g_i$ is row $i$ of $D_R$. The multiplicity with sign of $g_i$ in the return for a $B$-cycle $C$ is $\mathbf1[i\in C]-\mathbf1[S^{-1}i\in C]$. This proves the matrix identity. For a subset $F$ of $t$ sites the incidence minor is zero unless $F$ is a rooted spanning forest, in which case it is $\pm1$, by leaf elimination (equivalently, identify the roots and use a spanning tree). Cauchy–Binet gives the signed count.

## Why one common forest kills the actual group

Fix the unique common forest $F$. In either graph identify its roots to a single vertex when computing fundamental circuits. Each original component has a root by the choice of the splitting trees. For $j\notin F$, make a directed arrow $f\to j$ if the fundamental $G_R$-circuit of $j$ contains $f\in F$. Make an arrow $j\to f$ if its fundamental $G_S$-circuit contains $f$.

This dependency graph is acyclic. In a shortest directed cycle no extra arrow can join its vertices: any such arrow shortcuts part of the cycle. Write the incidence vectors in the $F$-basis of each rooted graph. A coordinate is nonzero precisely on the indicated fundamental circuit. On the vertices of a shortest directed cycle the two exchange submatrices thus each have exactly one nonzero entry in each row and column, including the cycle with just two vertices. Exchanging the involved forest sites for the involved nonforest sites would give a second basis in both graphs, contrary to uniqueness.

In the $G_R$ forest, $g_j$ is a product of the $g_f^{\pm1}$ along its tree path. This telescopes in the $E$ letters, with all root $E$ letters one. Thus $g_j=1$ follows once all its incoming $G_R$ dependencies vanish.

For the reverse implication one needs the order in the $G_S$ vertex words. Label their consecutive darts $I_a,O_a$ reading $g_a,g_{Sa}^{-1}$. The vertex permutation is $I_a\mapsto O_a\mapsto I_{Ba}$ and the edge involution exchanges $O_a,I_{Sa}$. Its facial cycles are the $S$-cycles on the $O$ darts and the $BS^{-1}$-cycles on the $I$ darts. This rotation is planar: $(B,S^{-1})$ has the same cycle counts and orbits as the named white chart, since $BS^{-1}=Y$ and $B=S^{-1}QS$. Its vertex words at all nonroots are precisely the imposed $Q$-returns.

For $f\in F$, remove $f$ from its $G_S$ tree and take the side with no root. Its other crossing edges are exactly the nonforest sites with incoming arrows to $f$. Multiply the vertex relations over this side, contracting its internal tree one edge at a time in ribbon order. Each contraction eliminates the two inverse occurrences of the shared tree edge by conjugating and multiplying the vertex words. The resulting cyclic boundary word is a consequence of the original relations and has one occurrence of $f$. If all other crossing edges are trivial, deleting $f$ from this word leaves only the two inverse darts of each internal nonforest edge. Their cyclic pairing is noncrossing, since contracting the internal tree and removing the exterior from a planar rotation gives a planar one-vertex ribbon graph. These darts freely cancel. The boundary word is therefore conjugate to $g_f^{\pm1}$ after the other crossing edges are killed. This proves $g_f=1$.

Proceed in a topological ordering of the dependency graph. All $g_f$ vanish, so all the $E$ letters vanish by integration along the $G_R$ forest from its roots. This proves the full group assertion.

The [native checker](verify_common_rooted_forests.py) compares signed forest counts with the abelianization independently computed from square rows. The one-forest controls also use the full group presentation. Unimodularity alone allows cancellations between common forests.

## Allowing several common forests

Suppose the chosen roots on the $S$ side consist of one vertex per connected component of $G_S$. This holds in particular when both original charts are connected in a passing action. Take any common rooted forest $F$. The exchange dependency graph may now have directed cycles. If every strongly connected component contains **at most one site of $F$**, trivial abelianization suffices for triviality of the full group.

To prove this, orient each dual edge of the planar $G_S$ rotation so its letter reads with the sign prescribed by the primal vertex words. A relation at a primal vertex is the boundary of the corresponding dual face. Imposing all such relations except one in each connected component gives exactly the potential equations on the dual graph: every edge reads as the inverse of its tail potential times its head potential. Indeed the omitted face is redundant by the planar boundary identity, and integrating along a dual spanning tree recovers all potentials, up to one initial value per component. This is an identity of presentations with the edge letters as generators, before they are replaced by the $G_R$ differences. Equivalently, contract a dual tree, eliminate its remaining loops by the planar facial relations, and undo the tree contraction to retain the edge readings.

Because there is only one root per component, $F$ is a spanning tree there and the edges outside $F$ form a spanning tree in its planar dual. Thus each $g_f$ for $f\in F$ reads as a word on precisely the nonforest sites on its dual tree path. Those are exactly the $j$ for which the primal fundamental circuit of $j$ contains $f$. On the $R$ side each such $g_j$ reads as the ordered product on its $R$ tree path as before. Substitution leaves one generator and one equation per $f$, and a letter $g_{f'}$ occurs on the right only if $f'\to j\to f$ is a dependency. These are free changes of generators and eliminations, so their square abelianization matrix has the same absolute determinant as the native matrix.

Order the strongly connected components so all incoming components come first. The integer matrix is block triangular on the forest sites. Under the stated condition each diagonal block is a single integer. If the absolute determinant is one, every such entry is $+1$ or $-1$. Once the earlier generators vanish the current equation is a power of its only remaining letter with exponent $+1$ or $-1$. It kills that letter in the full group. This criterion permits cancellations between forest summands in the determinant.

## A partition test in the universal two-generator specialization

Take $R=X^{-1}$ and $S=X^{-1}Y^{-1}X$, so $P=1$. The returns reduce to $X,Y,[X,Y]$ up to inversion and conjugacy. The [pure-triple encoding](pure-triple-origamis-encode-sphere-triangulations.md) supplies arbitrary sphere inputs at $36N$ sites. Now the first splitting graph is the incidence graph of $X$-cycles and $Y$-cycles, with one edge per site. Mark the edges of a spanning tree. Every $X$-cycle contains a mark. The $G_R$ graph consists of the directed $X$-cycles themselves.

Partition their arcs into the intervals from one marked vertex to the next, including the closing interval at a cycle with one mark. A rooted spanning forest of $G_R$ omits exactly one arc per interval. Thus the common-forest count equals the number of ways of cutting one site in each interval so that the uncut sites give a rooted spanning forest of $G_S$. For arbitrary sphere inputs one may use $X$ with cycles of length two or three. The intervals then have at most three arcs, including singleton intervals which prescribe the cut completely.

For any subcollection $\mathcal A$ of intervals, let $E_{\mathcal A}$ be its sites and collapse the roots of $G_S$ to one vertex. A necessary condition, independent of determinant signs, is
$$
 c\big(G_S\setminus E_{\mathcal A}\big)-1
       \ \le\ \sum_{I\in\mathcal A}(|I|-1),
$$
where isolated vertices count and $c$ here denotes graph components. Indeed after removing these arcs at most the indicated number of uncut arcs can be restored to the spanning tree. Conversely all these inequalities together guarantee a common forest, without specifying its sign. To see this, use the matroid dual to the graphic matroid of the root-identified graph. The cuts must be a basis of that dual. For $E_{\mathcal A}$ its dual rank is $|E_{\mathcal A}|+1-c(G_S\setminus E_{\mathcal A})$, by the dual rank identity and connectedness before deletion. The independent-transversal criterion for the disjoint interval sets is precisely that this rank be at least $|\mathcal A|$ for every subcollection. The number of intervals is the number of marked sites, namely $d-t$, the required dual basis size. These inequalities test existence; it is uniqueness that certifies the full stabilizer without a sign computation.
