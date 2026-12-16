# Choosing singleton completions for simultaneous cut relations

Fix a full circle $P$ on $m$ named sites and a permutation $X$ obtainable from $P$ by splits only. Write $k=m-c(X)$. Starting at $P$, make $t\le k$ of the [cut and reinsert moves](one-cheap-order-and-a-tree-exchange-for-the-other.md#counting-the-words-when-different-executions-have-the-same-endpoint). Keep their cut words $L_1,\ldots,L_t$ and call the resulting full circle $R$. A move costs its actual interval length, including every letter that cancels later.

## A completion test without prescribed pivots

Put $s=k-t$. Choose a set $S$ of $s$ sites to cut as singletons and put $U=[m]\setminus S$. Let $R_U$ and $X_U$ denote first return, dropping cycles disjoint from $U$. A singleton at site $i$ imposes $a_i=1$. For these choices a completion giving the trivial word group exists precisely when

1. every cycle of $X$ meets $U$, and $X_U$ is oriented noncrossing in $R_U$, and
2. in the group with relators $W(X)$ and the actual prefix words, the elements $a_i$, $i\in S$, normally generate.

Indeed, for a finite group the $s$ singleton letters have to be distinct and no entire $X$-cycle can be deleted. Before the singleton relations there are only $c(X)+t$ rows; even including all $s$ new rows merely gives $m$ rows on $m$ names. The full $P$ adds no relation because it follows from $W(X)$ by joins. A repeated pin or a vanishing $X$-row after setting the pinned letters to one leaves positive rational first Betti number. Also the surviving $U$-sites have the same cyclic order throughout the suffix, so restricting any completed noncrossing diagram gives the first condition.

For sufficiency start with the noncrossing diagram on $U$. Restore each run of missing sites on an $X$-cycle in its forward order, immediately after its retained predecessor or the site just restored. This preserves noncrossing and the oriented order by replacing a point with a consecutive list. In the actual $R$-circle, detach each site at that step and insert it there. Ignoring the still-unprocessed missing sites gives the same partial diagram at every step. The resulting full circle passes the join test. The final presentation is exactly the prefix group modulo the indicated normal closure. The transfer gives $10B$ tetrahedra at

$$
                    B=2m+\sum_{i=1}^t |L_i|+s.
$$

If the quotient in the second condition is finite, the switch transitivity proof still applies, since a nontransitive schedule would give an infinite cyclic image. The output is then counted via the [finite fundamental group comparison](sphere-growth-from-triangulations-with-finite-fundamental-group.md). In particular proving a finite cyclic quotient can suffice at the same asymptotic scale.

If the input data include the arrangement before the pins move, retain one more full layer at $R$, adding $m$ columns. Marking $P,X,R$ and the remaining columns takes at most $4^B$ choices at this enlarged cost. The three permutations are read on the same named set after choosing an origin on $P$. This permits counting distinct intermediate permutations even when the algebraic prefix words agree.

## Trees chosen jointly with the crossing constraint

Take $X$ to have $k$ bigons and one singleton. Its relations leave the free generators $x_e$, one per bigon, with its two sites representing inverse elements. A choice of $s$ pins giving finite group must pin exactly one dart from each of $s$ distinct bigons. Form the crossing graph $\mathcal C$ on the $k$ bigons in the circle $R$; two vertices are adjacent if the endpoints of their bigons alternate. With $S$ now denoting the set of pinned **bigons**, the exact order condition is that $S$ cover every edge of $\mathcal C$. The dart still present on each pinned bigon is an $X_U$-singleton. Either choice of its pinned mate works.

Consider a nonabelian certificate for the prefix group of the following form. It gives a connected graph $H$ on $s+1$ vertices, one oriented edge per bigon, and a free basis $p_v$ of the prefix group indexed by its nonroot vertices, with $p_0=1$. In this basis the image of each $x_e$ is conjugate, up to inversion, to $p_u^{-1}p_v$ for the ends of $e$. Such a certificate concerns group words; matching the rational ranks of presentations would not supply it.

The jointly admissible choices are exactly

$$
    \{S:\ S\text{ is a spanning tree of }H,\quad S\text{ covers }\mathcal C\}.
$$

In fact the added relations identify the potentials at the endpoints of the pinned edges, so the quotient is free of rank $c(H[S])-1$, where isolated vertices count as components. With $s$ edges connectivity means precisely that $S$ is a tree. In particular it is enough to cover all the crossings by any forest in $H$; extend that forest to a spanning tree. The number of crossings can be quadratic in the size of the forest.

For a prefix whose reduced rows are single generators or signed identifications between two generators, there is a simpler exact decision algorithm for triviality. Make a graph on the bigons and a pin vertex $0$, using an edge to $0$ for a unary row and an edge between the two bigons for a binary row. Its $t$ rows must be independent modulo two, so the graph must be a forest. Loops and empty rows fail this test. In a forest solve the signed identifications along each component. The component of $0$ is already killed, and every other component needs exactly one pin. Introduce a Boolean variable $b_e$ per bigon. For each crossing $i,j$ use $b_i\lor b_j$, and for each two distinct bigons in the same component use $\neg b_i\lor\neg b_j$. Force the variables in the component of $0$ false. A satisfying assignment may be extended by designating one bigon in each still-unpinned component. Hence 2-SAT decides and constructs a valid suffix in this case. For physically consecutive complete-pair tokens with at most two residual letters the [native decoder](smoothing-complete-bigon-references-in-the-native-word-array.md) bounds the number of accepted records exponentially in their cost. The graph certificate above permits longer coupled prefix words.

## A determinant sum over actual finite completions

In the tree case, let $A$ be the oriented vertex-edge incidence of $H$ with the root row removed. There is also a winding variant: take $H$ on $s\ge1$ vertices and append an integer weight row $w_e$ to its reduced incidence to obtain an $s$-by-$k$ matrix $A$. Require a certificate as above, now with the extra free basis letter $z$, in which the image of $x_e$ is conjugate up to inversion to $p_u^{-1}z^{w_e}p_v$. The same order condition on $\mathcal C$ applies.

For $|S|=s$, the completed group in the winding case is finite precisely when $\det A_S\ne0$, and then it is cyclic of order $|\det A_S|$. If the pinned graph is disconnected, setting $z=1$ already leaves a free quotient of positive rank and the minor vanishes. If it is connected, solve a spanning tree of its equations from the root; all its potentials become powers of $z$. Its one remaining edge imposes the signed total power around the unique graph circuit. Expansion of the determinant on the tree, or an integral change from edge weights to fundamental circuit weight, gives this same exponent up to sign. A loop counts as a circuit. In particular a unit minor gives the trivial group. In the ordinary tree case every nonzero minor is a unit.

Write $E=E(H)$ and $V(F)$ for the bigons incident to the selected crossing edges $F\subseteq E(\mathcal C)$. Then

$$
\begin{aligned}
Z
 &=\sum_{\substack{|S|=s\\S\ {\rm covers}\ \mathcal C}}\det(A_S)^2\\
 &=\sum_{F\subseteq E(\mathcal C)}(-1)^{|F|}
        \det\!\big(A_{E\setminus V(F)} A_{E\setminus V(F)}^{\mathsf T}\big).
\end{aligned}
$$

The second line is inclusion–exclusion for an uncovered crossing followed by Cauchy–Binet. In the tree case $Z$ counts the successful pin sets exactly. In the winding case it counts finite completions with their squared group orders as weights. Positivity certifies existence; a large determinant on one choice is not a count of many inputs. The exhaustive verifier compares the two expressions and tests the construction on actual three-letter cuts. [Verifier](verify_graphic_singleton_completions.py)

One direct source of graph certificates uses oriented edges of a tree as a free basis. Add shortcut edges one at a time by defining each shortcut to be an already-defined path between its ends. Eliminating the definitions leaves the tree basis. Replacing its edge letters by the differences of vertex potentials gives exactly the stated graph certificate. A second source consists of prefix cuts that read oriented intervals on an ordered list of generators. After changing to prefix potentials, the interval relations identify their end gaps, and each old generator joins two successive gap classes. To apply either source one still needs the proposed prefix words to be actual cut intervals at their respective snapshots. The determinant test addresses simultaneous closure once those moves are supplied.
