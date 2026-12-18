# Which marked fourth-colour edges survive in the same component?

Let the four involutions of the mother act transitively on a finite bipartite set of flags. On the black shore their matchings are \(I,J,K,D:B\to W\). Fill each alternating two-colour circuit once, for all six colour pairs. Denote the resulting group by \(G\). In stabilizer language this fills the conjugates of all based first returns of the six pair words. Assume \(H_1(G;\mathbb Q)=0\). Sphere actions satisfy this condition.

Mark any \(q>0\) edges of \(D\), with names in \(E\). Write \(f,g,h\) for the first returns to \(E\) of \(I^{-1}D,J^{-1}D,K^{-1}D\) on black sites. After deleting the marked edges, let \(P\) be the partition of \(E\) according to the connected component of the **black** endpoint. This record also locates the white endpoint of every mark. The white endpoint of \(i\) belongs to the component of the black endpoint of \(fi\).

**Theorem.** Form the two orbit partitions
\[
 K_0=\operatorname{Orb}(g f^{-1},h f^{-1}),\qquad
 \mathcal O=\operatorname{Orb}(f,g,h).
\]
The actual partition \(P\) comes from \(K_0\) by precisely \(|\mathcal O|-1\) vertex identifications connecting distinct orbits in a tree. In particular, if the three returns act transitively, \(P=K_0\). Every pair \(a,b\) of the three returns satisfies
\[
 c(a)+c(b)+c(ba^{-1})=q+2|\operatorname{Orb}(a,b)|,                 \tag{1}
\]
where \(c\) counts all cycles, including singletons.

If \(f\) is a full clock, both \(g\) and \(h\) are noncrossing in the cyclic order of \(f\). The exterior components are exactly the ordinary partition join
\[
              P=\operatorname{cyc}(g f^{-1})\vee
                \operatorname{cyc}(h f^{-1}).                       \tag{2}
\]
Thus, at a fixed named \(f\), exactly \(\mathrm{Cat}_q^2\) different records \((g,h,P)\) occur across sphere actions, including arbitrarily unequal returns. At transposition distance \(d=|h f^{-1}|\), the exact number is
\[
             \mathrm{Cat}_q\,\frac1q {q\choose d}{q\choose d+1}.
                                                                        \tag{3}
\]
For two full returns \(h,f\), (1) forces \(h=f\).

## The quotient of the stabilizer

Orient the marked edges from black to white. Contract every component of the unmarked graph to a vertex, giving a connected directed graph with \(q\) edges. Every component contains a marked endpoint, and every marked white endpoint can reach a marked black endpoint along the remainder of its \(I,D\) return. Thus all vertices are represented in \(P\). For every \(i\) one has
\[
 \operatorname{head}(i)=\operatorname{tail}(fi)
                       =\operatorname{tail}(gi)=\operatorname{tail}(hi).
\]
A path to the next marked black endpoint uses only unmarked edges. The relations force each class of \(K_0\) into a single vertex of \(P\).

Build a directed graph on the classes of \(K_0\), using one edge \(i\) from \([i]\) to \([fi]\). Attach one positive polygon for each cycle of each of \(f,g,h\), obtaining a complex \(X_0\). Its connected components are indexed by \(\mathcal O\). Indeed the endpoint equivalences and traversals generate \(f,g,h\), and conversely these three permutations preserve each orbit. Identifying its vertices according to \(P\) gives \(X_P\). The native filled group surjects onto \(\pi_1 X_P\). One can lift every graph loop by inserting unmarked paths within each visited component. The projections of the native relators are exactly the positive polygons and empty words.

Write \(u=|K_0|\), \(v=|P|\), \(o=|\mathcal O|\). Join the vertices in each \(P\)-class by a tree of new edges before contracting them. These trees are disjoint, so contraction preserves the group. The graph of the original \(o\) pieces linked by the \(u-v\) new intervals is connected. Van Kampen gives the free product
\[
     \pi_1 X_P \cong
       \left(*_{O\in\mathcal O}\pi_1(X_0|_O)\right)* F_{u-v-o+1}.    \tag{4}
\]
Rational abelianization forces the last rank to vanish. The connecting intervals therefore form a tree on the \(o\) components. In particular no two distinct \(K_0\) vertices of the same orbit can have been identified. This proves the first assertion even for disconnected return data.

## Pairwise planarity by counting the mother's relators

Let \(n=|B|\), let \(s\) count all six types of two-colour circuits, and let \(t\) count all components of the four three-colour subactions. The connected unfilled Schreier graph has cycle rank \(4n-2n+1=2n+1\). In a three-colour component, orient the three types of two-colour faces cyclically by colour order. Their boundary sum vanishes, since each edge occurs once in each direction. The \(t\) resulting linear dependencies among native face boundaries span a space of dimension at least \(t-1\). Indeed each face appears with coefficient of magnitude one in precisely two component sums. The graph joining these pairs of components is connected. At a single flag its four three-colour components are pairwise joined via their common two-colour face. These local systems intersect along every flag adjacency. Hence specifying the coefficient of one component in a dependency among component sums determines the coefficients at all the others. It follows that
\[
                 b_1(G)\ \ge\ 2n-s+t.
\]

For three colours, the cycles of two of the black-shore returns, one read backwards, define the black and white rotations of a bipartite map. Its edges are the individual sites. Its faces count the third pair of colours. A connected three-colour component on \(m\) sites therefore has orientable genus \(1+(m-s_{\rm comp})/2\), with \(s_{\rm comp}\) its total number of two-colour circuits. Summing over the four triples counts each site four times and each circuit twice. The total genus is \(t+2n-s\). Vanishing rational homology forces every one of these maps to be planar.

For the triple supplying \(a,b\), discard the map edges for unmarked sites and remove isolated vertices. At the remaining vertices the rotations are the first returns \(a,b^{-1}\). Each connected component stays planar and its face count contributes to \(c(ba^{-1})\). Euler's formula summed over these components gives (1). The argument uses the full six systems of relators even though only three systems remain visible at the marked sites.

## Unequal returns and the defect

For a full \(f\), (1) says \(|g|+|gf^{-1}|=q-1\), and likewise for \(h\), where \(|w|=q-c(w)\). This is the permutation characterization of the noncrossing partitions ordered by the fixed cycle \(f\). Formula (2) is the orbit statement applied to a transitive system. Its join is in the lattice of ordinary set partitions. At distance \(d\), a noncrossing \(h\) has \(d+1\) cycles by (1). The Narayana count gives (3).

The [two independent planar permutations construction](two-planar-permutation-maps-and-the-remaining-sphere-relators.md) attains both counts without any hidden sheets. On \(q\) sites take \(D=1\), \(I=f^{-1}\), \(J=g^{-1}\), \(K=h^{-1}\) and mark the entire fourth row. Choose \(g,h\) independently below \(f\). The \(I,J,D\) and \(I,K,D\) subactions are connected by the full \(I,D\) return. Equation (1) for each of these triples makes its filled complex a genus-zero orientable surface. The two complexes share the connected \(I,D\) circuit and its polygon. Their union is therefore simply connected and already contains every edge of the four-colour action. Attaching the remaining \(J,K\) polygons preserves triviality. The resulting coloured action passes the native sphere test. Distinct named pairs \((g,h)\) have distinct exterior records, giving equality in (3) and in its sum over \(d\).

Relative to \(\operatorname{cyc}(gf^{-1})\), formula (2) makes at most \(d\) joins. Only classes meeting the support of \(hf^{-1}\), of size at most \(2d\), participate. This remains true for arbitrary \(f\) up to the additional \(o-1\) joins of (4). If \(h=f\) and \(f\) is full, \(P\) is the complementary noncrossing partition \(\operatorname{cyc}(gf^{-1})\). In this case the directed graph on \(P\) has cycle rank \(c(g)\), and its \(c(g)\) closed \(g\)-walks partition its edges. Each walk is a simple circuit, since splitting a nonsimple one at a repeated vertex would yield more edge-disjoint circuits than the cycle rank.

One can also compare the projections to a prescribed numerical full clock \(z\) when \(f\) itself is split. Set \(a=|zf^{-1}|\). By (1) and the transposition triangle inequality,
\[
 0\le q+1-c(g)-c(gz^{-1})
     \le a+c(f)+1-2|\operatorname{Orb}(f,g)|\le 2a.                 \tag{5}
\]
The same holds for \(h\). Half the left-hand side is the genus relative to the numerical clock. To count records, at most \(q^{2a}\) transposition lists specify \(f\) from \(z\). Given \(f\) with \(s_f\le a+1\) cycles, the planar pair \((f,g)\) can be specified in \(C^q s_f!\) ways. For this bound, order and root the map components, then encode them by rooted planar maps of total edge count \(q\), exponential in \(q\) including component lengths and the choice of vertex colours. Assign the named cycles of \(f\) to the vertices of its colour in at most \(s_f!\) ways. Their phase choices contribute at most the product of their lengths, at most \(2^q\). This gives the named \(g\), and another such code gives \(h\). At most \(q^{2(o-1)}\) endpoint pairs specify the tree identifications, with \(o\le s_f\). Consequently the full exterior record has at most \(\exp(O(q))\,q^{O(a)}\) possibilities, exponential for \(a=O(q/\log q)\).

## What the exterior count controls

After choosing one fixed full reading of the marked edges, all unmarked components and all ports attached to each are specified by (2). If each such component has at most a fixed number \(L\) of flags, its internal coloured graph and the assignment of its already specified ports have at most \(C_L\) possibilities. There are at most \(q\) components. Thus this whole class has at most \((16 C_L)^q\) marked actions in that reading. For unbounded components the exterior estimate still holds, while their internal registrations enter separately. This distinguishes losing a matching in the projected [Schreier repair](schreier-return-relocation.md) from retaining it in the stabilizer action inside a large component.

The [native check](verify_marked_colour_return_components.py) compares the orbit formula against direct cuts in coloured Schreier graphs and tests (1) and (5).
