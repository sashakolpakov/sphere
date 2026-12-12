# A common linear-size sphere chart for two-sided finite-group actions

Let $G$ be any finite group of order $n$. There is one ordering of its elements in which **left multiplication, right multiplication, inversion and every automorphism** have two-ended permutation tangles with at most $Cn$ tetrahedra, with one absolute constant. In particular all maps $x\mapsto a\alpha(x^{\pm1})b$ have this price in the same coordinates. Moreover, for **any** subgroup $H$, the same ordered $n$ terminal sites can be grouped into the right cosets of $H$ in an additional ball of $O(n)$ tetrahedra, with a connected material branch for each coset. This statement does not require normality, a bound on the number of generators of $H$, or a short list of coset words.

Consequently the Schreier graph on $H\backslash G$ for $r$ specified right generators is an actual marked minor in a triangulated $S^3$ of size $O((1+r)|G|)$. For the regular action this is linear in the number of vertices and directed generator edges. A graph-covering action on $w$ sheets with point stabilizer of order $s$ therefore has a closed sphere construction costing $O((1+r)ws)$. The point-stabilizer size is a real charge in this estimate. A separate version below uses the number of deck transformations instead.

## Two orders on one double coset

Take a Sylow subgroup $P$ of maximal order $q=p^k$, and fix a full central flag with cyclic order-$p$ factors and its digit order. We need three properties of the [linear ports for $p$-group coordinates](linear-permutation-ports-for-solvable-schreier-actions.md#coordinates-on-arbitrary-subgroups-of-a-finite-p-group). Left and right coset coordinates for any subgroup $K$ of $P$ can be converted to and from the flag coordinates in $O(q)$ tetrahedra. An isomorphism between any two such subgroup flags has a port linear in the subgroup size, and inversion has the same linear price. These properties allow nonnormal subgroup intersections and noncommuting factors. Also $q\ge c\log(2+n)$ for $n>1$, by the elementary prime-power and least-common-multiple argument in the same note.

In a left-coset order, enumerate $G$ by the blocks $g_iP$, with internal coordinate $x$ giving $g_i x$, $x\in P$. Each change of block order or representatives costs $O(n)$. The arbitrary permutation of $n/q$ blocks costs $O((n/q)\log(2+n/q))$ before cabling, and its ordered cables add $O(n)$. Changing representatives is a translation of $P$ in each block, at $O(q)$ per block. The same assertions hold in right-coset order, using elements $xg_j$. In left-coset order every left multiplication itself has precisely this form. Right multiplication has that form in right-coset order. The [whole-strand cabling and rectangular transposes](prepared-strands-for-composition-and-cabling.md) here and below are actual maps between the two ordered disk ports.

To change left-coset order to right-coset order, arrange both by double cosets $PtP$ and work within one of them. Put

$$
 K=P\cap tPt^{-1},\qquad K'=P\cap t^{-1}Pt,\qquad
 c=|K|=|K'|,\quad m=q/c .
$$

Choose left representatives $x_i$ for $P/K$ and right representatives $y_j$ for $K'\backslash P$ from the flag-adapted parametrizations. There are $m$ choices of each. In left-coset order the element is $x_i t b$. Express $b=k' y_j$ by a relative port on $P$ in that block. Then

$$
             x_i t k' y_j=(x_i k)t y_j,\qquad k=t k't^{-1}\in K.
$$

Use the subgroup port for $k'\mapsto k$. Transpose $(i,j)$, carrying the $c$ subgroup sites as an ordered cable. In each resulting right-coset block convert $(i,k)$ to the flag coordinate of $x_i k$. Thus the double-coset conversion costs $O(mq+m^2c)=O(|PtP|)$, even if $m=1$. An order change for the coset and subgroup digits if needed is just a rectangular transpose. Sum over disjoint double cosets. This yields a port of $O(n)$ for the identity between the two orders, independent of the original chosen block representatives.

Inversion sends $g_iP$ to $P g_i^{-1}$. As a map from left order to right order it requires one block permutation, inversion on each copy of $P$, and translations for the representatives. Returning to left order keeps its cost linear. Right multiplication in master left order now costs linearly by the same conversion. For an arbitrary automorphism $\alpha$, choose $u$ with $u\alpha(P)u^{-1}=P$ by Sylow conjugacy. The automorphism $\beta=\mathrm{Inn}(u)\alpha$ maps each left $P$-coset to another one. On internal coordinates it uses $\beta|_P$ followed by a translation. The subgroup-flag isomorphism estimate prices this at $O(q)$ per block. Undoing the inner automorphism uses the two multiplications just constructed. A bounded number of relative compositions and their linear mating collars gives the asserted uniform constant. The case $n=1$ is a fixed chart.

## Group a nonnormal subgroup without routing its generators

Keep the same master order and now arrange its left $P$-cosets by **mixed double cosets** $HtP$. For one such piece put $K=H\cap tPt^{-1}$, $K'=P\cap t^{-1}Ht$, and $c=|K|$. Choose any representatives $h_i$ for $H/K$, and the flag-adapted representatives $y_j$ for $K'\backslash P$. The initial left-coset blocks of this piece may use representatives $h_i t$. As above, the change to these block conventions costs $O(n)$ in total.

Within each such block write the internal coordinate as $k' y_j$. Then $h_i t k' y_j$ belongs to the right coset $Ht y_j$. As $i$ and $k'$ vary, the elements $h_i(t k' t^{-1})$ cover $H$ exactly once. Transpose the $|H|/c$ choices of $i$ and $q/c$ choices of $j$, carrying all $c$ values of $k'$ together. This costs $O(|HtP|)$, including the flag conversions. The resulting block for each $j$ is exactly its whole $H$-coset. No coordinate change *inside $H$* is needed: the cells of a block can be connected by their interval on the far diameter. An inverse port gives the reverse order change if needed.

For the sphere host, put the $r$ right-generator ports side by side. Use two fixed rectangular transposes to group the input and output flags by the element of $G$ and then the generator. One explicit closure uses a bipartite copy of the $n$ element vertices on each end, with one extra identity wire per element in addition to the $r$ generator wires. On the source side, collect the $r+1$ tips for each element to one contact by disjoint consecutive fans. Pass these $n$ contacts through the coset-grouping ball, and cap its output by the disjoint coset intervals. On the target side keep the $r+1$ tips for each element joined by a fixed interval. The union of the central and two end balls along their respective disk patches is a ball; cone its remaining boundary to form $S^3$. Use the identity wires to absorb the target element vertices into their corresponding source coset branch sets. For each coset and each generator keep one representative generator edge. Its other end is in the correct target coset, independently of the representative. This gives the stated minor, including loops or multiple generator roles when appropriate. Marks on tree edges, connector edges and the used vertices suffice to read the underlying graph up to isomorphism; with a fixed number of generators their colours may also be kept at exponential-in-size ambiguity. The construction of these spheres does not assume an embedding of the Schreier graph.

## A second estimate from the deck action

Suppose a degree-$w$ transitive action commutes with a group $D$ of $a$ permutations. Assume $D$ acts freely, as the full centralizer of a transitive permutation action always does. Its $b=w/a$ orbits are blocks. Pick one point in each orbit and use the common regular order of $D$ in every block. Each generator permutes the $b$ blocks and acts by a regular translation in the block coordinates by equivariance. Consequently its port costs

$$
                 O\big(w+b\log(2+b)\big).
$$

The relative graph gluing just used (identity wires and fixed owner intervals suffice here) puts the actual degree-$w$ graph in a sphere with $O((1+r)(w+b\log(2+b)))$ tetrahedra. The same estimate applies if a generator instead intertwines the deck action with an automorphism of $D$, even one depending on the source block, by the two-sided theorem above. For a subgroup action on $H\backslash G$ the centralizer is the usual $N_G(H)/H$, acting on the left. When $a\ge\log(2+w)$ the closed size is $O((1+r)w)$. At $a$ of order $\log w/\log^*w$ the generic macro permutation accounts for the extra iterated logarithm in this particular estimate.

These are sufficient geometric conditions for the graph marking, including nonabelian groups and nonnormal subgroups. To transfer them to a superexponential sphere count still requires sufficiently many distinct underlying Schreier graphs relative to the actual closed cost. The independently counted [cube-cover family and its compressed fixed-knot realization](graph-cover-voltages-for-the-compressed-knot-markings.md) supplies the multiplicity; no stabilizer or deck-size hypothesis above has been established on a sufficiently large part of that family.

The [finite verifier](verify_two_sided_group_charts.py) checks the two rectangular parametrizations element by element, their entire coset branch sets and independence of right generator incidences from the representative. Its 108 double cosets cover 23 choices of subgroup in $S_4,A_5,S_5,S_6$. These checks test the coordinate identities; the relative tangle constructions establish the geometric size estimates.
