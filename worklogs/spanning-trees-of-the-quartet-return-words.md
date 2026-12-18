# Spanning trees in the four-site return test

Use the [matching of steps on one path](a-free-group-on-a-matching-of-the-steps-of-one-path.md) for the flag mother. Write $s=4g$ for the common fixed site of $U,B$. The $2g$ ordinary $U$-edges come in $g$ unordered pairs. Each pair has one group name and its two edges carry opposite signs. Both sites of a given edge have the same signed name $c_i$. Set $c_s=1$.

## Every pairing passes the first path test

Fix **any** pairing of the ordinary $U$-edges. Start with $B=U$ and process the pairs in any prescribed order. Deleting the two untouched edges of the next pair cuts the current alternating $A,B$ path into three segments. Of the two crosswise reconnections, one closes the middle segment into a circuit and the other joins the three segments back into one path. Use the latter. This constructs one admissible $B$ per prescribed pairing, so at least

\[
                             (2g-1)!!
\]

admissible $B$'s await the last return test. In particular the path requirement costs at most a factor $2^g$ from the unsigned-pairing and orientation inventory.

## A parity condition on the choices of return edges

Put $A'=BAB$, and use coordinates where the noncrossing matching is $V$. Conjugating the last bank by $B$ changes $c_i$ to $c_i^{-1}$. A traversal of $i\to Vi$ now contributes $c_i c_{Vi}^{-1}$. Ignore the single alternating path of $A',V$.

Make a multigraph on the $g$ unsigned group names and a vertex 0 for $s$. Each $V$-edge on an alternating **circuit** gives an edge between the two names at its sites. Mark this edge by that circuit. A loop gives zero in the incidence matrix over $\mathbb F_2$. For any $g$ specified circuits, the determinant of their binary return rows equals the **parity of the number of spanning trees obtained by taking one edge from each circuit**. Consequently binary first homology vanishes exactly when some list of $g$ circuits has an odd count.

Indeed let $D$ be the vertex-by-edge incidence matrix with row 0 omitted and let $J$ be the edge-by-circuit indicator matrix. Every alternating circuit uses each of its $V$-edges exactly once, so the binary return columns are $DJ$. In its Cauchy–Binet expansion the nonzero minors of $D$ are the spanning trees. For such a minor the corresponding minor of $J$ is one exactly when the edge marks are distinct and cover the specified circuits.

In particular the graph must connect every name to 0. Its unique possible edge at 0 requires $V(s)\ne s$ and must itself lie on an alternating circuit. Even the existence of a spanning tree with distinct marks can fall short. At $g=2$ take

\[
 B=(0\ 5)(1\ 4)(2\ 7)(3\ 6),\qquad
 V=(1\ 7)(2\ 8)(3\ 5)(4\ 6).
\]

Here $A,B$ form one path and $V$ is noncrossing in $UA$. Number the two group names 1 and 2 in order of first occurrence. One circuit contributes two edges between 1 and 2. A different circuit contributes the edge from 2 to 0. Both spanning trees have the required distinct marks, and their contributions cancel. The resulting group has nonzero binary first homology.

## The first possible number of changed edges

Call a $U$-edge retained when $V$ uses the same pair of sites. Each retained edge contributes the identity at both orientations. If more than $g$ are retained there are fewer than $g$ other $V$-edges. Binary full rank is impossible. With exactly $g$ retained, binary full rank is **sufficient for the full nonabelian test**. All $g$ other edges have distinct marks and form a spanning tree to 0. Each corresponding word has just its one edge-difference, up to inversion and cyclic conjugacy. Propagating from 0 along the tree kills every generator.

There is an explicit inverse in this equality case. Each group name has at least one of its two $U$-edges unretained, since otherwise it cannot meet the spanning tree. Hence exactly one edge of each pair is retained. In the folded order of the $U$-edges, namely $0,1,\ldots,2g-1$ for edges $(2j,2j+1)$, the retained chords are nested in the $UA$ circle, with $s$ beyond all of them. No $V$-edge can cross a retained chord. The two sites of each unretained edge lie in the same region between consecutive retained chords. Since each name occurs on just one unretained edge, the spanning tree forces all unretained edges into the single region containing $s$. The retained edges are therefore exactly $0,\ldots,g-1$.

Return temporarily to $Y=BVB$. On the last $g$ edges $Y=U$. The alternating $A,U$ segment across those edges identifies, for following a circuit, the last site $2g-1$ of the first half with $s$. Thus the effective $A$ on $0,\ldots,2g-1,s$ is

\[
              A_0=(1\ 2)(3\ 4)\cdots(2g-3\ 2g-2)(2g-1\ s),
\]

with fixed site 0. On these $2g+1$ sites each of the $g$ effective $Y$-edges must lie on a distinct circuit. Each such circuit is a digon, which forces $Y=A_0$ there. The converse follows from the spanning-tree test whenever $A,B$ is a path and the resulting $V$ is noncrossing. On the first $g$ packet names the $A_0$ edges give precisely a path from the name at the first packet through the others to 0.

For a given $V$, the transporter $B$ on these sites is unique. It takes the path of the first $g$ $U$-edges and $A_0$ to the path of the last $g$ $U$-edges and the corresponding restriction of $V$, fixing $s$. Propagation along this path determines all site images and involutivity determines them on the other half. Thus the equality case has at most $(2g+1)\operatorname{Cat}_g$ passing registrations, by recording the noncrossing matching on the last $2g+1$ sites. Superexponential use of the unrestricted initial pairing inventory requires additional changed edges.

## With $d$ more changes

If $g-d$ edges are retained in a passing input, $d$ group names occur on two unretained edges and every other name on one. At most $d+1$ regions between retained chords can contain unretained edges or $s$. Indeed every $V$-edge lies within one such region. Each of the $d$ names occurring twice can connect two regions, and the graph on all names and $s$ must be connected.

The number of passing inputs at these parameters is at most

\[
                            C^g(d+1)^{2d+O(1)}.
\]

Record $V$ and the set of $U$-edges which are $B$-images of retained edges. This costs $C^g$ possibilities. On the recorded image edges $Y=BVB$ agrees with $U$. Following $A$ and these neutral steps compresses the whole $A,U$ path to one path with $h=g+d$ ordinary $U$-edges and $s$. Let $A_0$ denote its known other matching; deleting an end segment is allowed, in which case the fixed site of $A_0$ moves to the next remaining site. The unknown restriction $Y_0$ pairs the same sites, with one fixed site. Its number $v$ of alternating circuits with $A_0$ is at least $g$ by full rank, since compression erases no nontrivial return. Put $\Delta=h-v\le d$.

Add a temporary site paired to the fixed site of each matching, closing its path to a circuit. Regard the $h+1$ completed $A_0$-edges as names. Following the $A_0,Y_0$ circuits gives a permutation of these names with $v+1$ cycles and length $\Delta$. Directions at the names cost at most $2^{h+1}$ choices; they determine how to join consecutive names in every circuit. At most $2\Delta$ names occur in nontrivial cycles. Record their subset in a bitmap. On that subset, inserting the names in increasing order requires exactly $\Delta$ insertions after a previous name, all others starting a fresh singleton. Thus there are at most $C^g(2d+1)^d$ possible $Y_0$.

On the remaining sites $B$ identifies the two named matchings $U,Y_0$ with $U,V$ restricted to the unretained sites and $s$. There are at most $\Delta+1$ components on the source side. To see this, after adjoining the temporary site turn $A_0$ into $Y_0$ by $\Delta$ edge exchanges, one less than the number of $A_0$-edges on each alternating circuit. The completed $U,A_0$ form one circuit; an exchange increases the component count by at most one. Removing the temporary site opens just one component. For a transporter, permuting the components costs at most $(d+1)!$ and the image of one site per component determines the rest. After specifying the destination components, the product of all their sizes is at most $2^{2h+1}$. Every pair of original $U$-edges has an unretained member, so the restriction of $B$ and its inverse determine all of $B$. Combining these counts proves the bound. In particular superexponential growth in this model requires $d\log(d+1)/g$ unbounded.

[Checks of the path choice, the tree parity and the equality-case inverse](verify_quartet_return_trees.py)
