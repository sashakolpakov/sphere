# Six occurrences in the index-six cubic subgroup

Use right path products and the [six-dart subgroup of the cubic mother](ternary-trees-with-full-symmetric-fibres-in-the-cubic-mother.md). Its stabilizer is free on $a,b$, and its three peripheral conjugacy classes, up to inversion, are
$$
                          a,\qquad b,\qquad w=b^{-1}aba^{-1}ba.
$$
Let $A,B$ be a transitive pair on $q$ sheets, let $U$ be the point stabilizer, and impose
$$
 c(A)+c(B)+c(w)=q+2,\qquad k=c(w)-1,\qquad s=q-c(w)=q-k-1 .
$$
A pass means that the first returns of the three words normally generate $U$. Let $N(q,k)$ count passing pairs up to simultaneous relabelling. Rooting one sheet costs a factor of at most $q$.

There are absolute constants such that
$$
 N(q,k)\ \le\ C^q\min\big\{k!,\ (2s)!,\ \lfloor q/2\rfloor!\big\}.                 \tag{1}
$$
Both $k=O(q/\log(2q))$ and $s=O(q/\log(2q))$ give exponential inventories. There is also an effectively bounded reduction in degree:
$$
 N(q,k)\ \le\ C_1^q\sum_{1\le q'\le C_0(k+1)} N(q',k).             \tag{2}
$$
The small-degree action in (2) retains the same noncommutative projected words. For $k=0$ the [incidence-tree test](ternary-trees-with-full-symmetric-fibres-in-the-cubic-mother.md#the-subgroup-and-the-exact-tree-test) already gives the result. The [universal extension theorem](universal-extensions-of-one-symmetric-action-in-the-cubic-mother.md) explains why an exponential estimate for the entire range would imply the unrestricted sphere upper bound.

## The cyclic lists determine the missing edges

Take the bipartite graph $G$ with the cycles of $A,B$ as vertices, their cyclic orders as rotations, and one edge per sheet. It has cycle rank $k$. Indeed it is connected and has $q+1-k$ vertices. After imposing all the $a,b$ first returns the group is the graph group of $G$: contract each filled generator circuit to its cycle vertex and retain one interval at every sheet joining the two vertices. This also follows by deleting one generator arrow from each circuit and contracting trees.

Choose a spanning tree of $G$. Open the $k$ omitted edges to $2k$ unmatched half-edges, called buds, retaining the rotations of the resulting tree $T$. Orient each omitted edge from its $A$ to its $B$ end. Its crossing is now a free basis letter. To form the $k+1$ remaining cyclic words, follow a $w$ circuit, recording the signed crossings of omitted edges and skipping the tree edges. Each of the six phases takes the next or previous edge in the cyclic order at its current vertex and crosses it to the other colour. Empty cyclic lists are provisionally allowed. These words give exactly the presentation of the filled stabilizer on the $k$ basis letters. Base paths conjugate the attaching words and do not change their normal closure.

Each phase crosses each edge exactly once in the combined inventory, since it acts on a full permutation of the sheets. Three phases cross toward $A$ and three toward $B$. Thus **every letter occurs three times with each sign**, and the sum of all exponent rows is zero. If $k>0$ and the exponent rows span $\mathbb Z^k$, none of the $k+1$ rows can itself have zero exponent vector. Otherwise the other $k$ rows would also have a nontrivial dependence. In particular the tree contains no complete $w$ circuit missing all buds.

The tree with its buds has an exponential inventory: root it, retain the order of the children and mark the buds and the vertex colours. It has $O(q)$ vertices even when the buds are drawn as leaves. A bijection between the two colours of buds costs $k!$. This proves the first term of (1).

A sharper inverse uses the **abstract** cyclic words, with no names identifying their letters with particular buds. On the buds of $T$ put a graph $H$. Follow the periodic six-phase walk from an arrival at a bud until its next departure through a bud, and put an edge between these two buds, remembering the phases and direction. There are three arrival phases and three departure phases per bud. The process is reversible, so an arriving path cannot enter a wholly internal periodic orbit. Its destination and exit phase are determined by $T$ alone.

**Connectedness.** On a pass with $k>0$, $H$ is connected. In fact full binary rank suffices. For a binary potential constant on the components of $H$, give each basis letter the difference between the values at its two buds. This kills each word by telescoping across the intervening excursions. Hence all such differences vanish, so the two buds of each missing edge must be in the same $H$ component. Each remaining cyclic word then stays within one component. If a component contains $k_j$ letters, the exponent rows there must span rank $k_j$, while their sum is zero since the three positive and three negative occurrences all lie there. It needs at least $k_j+1$ rows. Every component has at least one letter, and there are only $k+1$ rows altogether.

Consequently $T$ and the cyclic words recover the pairing at exponential cost, even if the words are supplied only up to renaming letters, permuting rows, and cyclic shift. Give each occurrence its phase, spending at most $6^{6k}$ choices. Orienting unnamed rows or letters, if necessary, is also exponential. Create two abstract buds per letter. From two consecutive signed occurrences its arrival bud and the next departure bud are known, as are the phases. This constructs the abstract phase-indexed $H$. Match one bud to a bud of $T$. Every outgoing phase has a unique destination, and every incoming phase has a unique origin, so the entire identification propagates by connectedness. There are at most $2k$ initial readings. The original letters now pair the actual buds. This applies to the raw projected words before free cancellation.

## A pivot in every nonempty projected system

Suppose the integral exponent rows span $\mathbb Z^k$ and $k>0$. Cyclically freely reduce each word. Some row then contains a letter **exactly once**. To prove this, assume every nonzero multiplicity of a letter within a row is at least two. Cancellation removed its occurrences in opposite-sign pairs, so its total multiplicity is still even and at most six. Every partition of such a total into parts at least two either has only even parts, consists of one part, or is $3+3$. In the first case the exponent column is even and in the second its only entry is zero. Both contradict full binary rank. In the last case the two exponents are opposite, each of magnitude one or three. Integral surjectivity onto this coordinate excludes three.

The $k$ columns would thus be signed incidence columns of a graph on the $k+1$ rows. Rank $k$ forces connectedness, hence a tree. A leaf row uses only its single incident letter with exponent $\pm1$. Its cyclic free reduction has length one, contradicting the assumption. The pivot allows a Tietze deletion of one row and one generator. Substituting that row can increase the occurrence counts of the other letters, so the argument alone does not iterate with the same bound.

## Replacing the tree by a bounded representative

For $k\ge1$ consider the minimal subtree joining the $2k$ buds, drawn with the buds as its terminal leaves. Keep its vertices of degree at least three. There are at most $2k-2$. Apart from these vertices and the buds, it is formed from at most $4k-3$ paths with interiors of degree two in the minimal subtree. A path region includes *all* trees hanging from its interior and has two exterior edge ports. At each retained branching vertex keep its skeleton ports and their rotation. Each gap between successive ports contains an ordered forest of hanging branches. The total number of such gaps is at most $6k$.

An unmarked region is summarized by its input-to-output table for the periodic walk, with the colours and sides of its ports. A path region has two edge ports, with three entrance phases at each port. For a gap forest the walk can enter from either bounding corner. The turn sign at its current phase determines from which side it enters or leaves, so there are at most six entrance states (in fact three). Apply its first turn, follow the excursion and record the exit side and phase before the walk continues outside. When the gap is empty the next exterior port is reached immediately. Record also whether a full periodic orbit is strictly internal; only tables without such orbits occur here, by the nonzero exponent-row observation. The same boundary convention on the two sides of a replacement keeps the next turn outside unchanged.

Here is an effective finite procedure to choose bounded representatives; it does not require bounding the original tree heights. Generate forest tables from the empty forest by two operations. A single branch is obtained by placing a new vertex in front of a forest of children of the opposite colour, with the parent edge at the join of the two ends of the child list. Two forests at the same parent concatenate in their list order. In both operations, compute the new table by following the old input-to-output arrows through their joined boundary states. Any cycle on states internal to the join discards the table. This detects every new internal orbit, since an orbit missing the join was already present in a constituent. For two-port paths, form one vertex with a gap forest in each of the two corners between its path edges. Concatenate these one-vertex pieces across opposite-colour edges. Keep also a direct edge when there was no interior vertex. These procedures generate every possible unmarked region by the rooted ordered-tree recursion. For each colour and port type the function has finite domain and range. Close the finite sets of tables under the stated operations until they stop growing, retaining the first witness for each table. The maximum size of these witnesses is an absolute, computable constant.

Replace all unmarked regions by their witnesses. The resulting tree has $O(k+1)$ edges. Glue the original paired buds. This gives another connected bipartite rotation system of rank $k$, hence a pair of transitive permutations on $q'=O(k+1)$ sheets. The boundary walks have the same phases, the same cyclic words on the paired buds, and no additional wholly internal orbit. Thus $c(w)=k+1$ and both the group and the required cycle equality are preserved.

For inversion, mark the retained cotree and the region boundaries in the small action. The boundaries consist of marked ports and corners with finitely many roles, and deletions take place in the stated skeleton. They cost $C^{q'}$ readings. Each replacement expands to a rooted ordered bipartite tree or forest with at most two distinguished ends, and all expansions together have $O(q)$ edges. Their sizes form an ordered weak composition, and rooted plane trees of a given size have exponential inventory. The product of the possible choices of the two ends is also exponential in total size. This proves (2).

## Sparse failure of the braid relation

For the other term of (1), set $c=b^{-1}$, $Y=ac$, $X=aca$, using the same notation for the induced permutations. These are a free basis since $a=Y^{-1}X$ and $c=X^{-1}Y^2$. The original $w$ is conjugate to $aca(cac)^{-1}$, and $cac=X^{-1}Y^3$. Therefore $w$ is conjugate to
$$
                E=X^2Y^{-3},\qquad Z=X^2,\qquad Z'=Y^3 .
$$
The transposition length of $E$ is $s$ and its support has size at most $2s$.

Construct a graph with one set of vertices for the $X$-cycles, one for the $Y$-cycles and a third for the joint orbits of $Z,Z'$. Each $Z$-cycle is an edge from its $X$-vertex to its joint vertex; each $Z'$-cycle is an edge from its $Y$-vertex to its joint vertex. Multiple edges are retained.

The stabilizer after filling just the $E$ returns surjects onto the fundamental group of this graph. Map sheet $i$ to its joint vertex. An $X$-move goes from there through the $X$-vertex using the edge of the $Z$-cycle of $i$, then goes back to the joint vertex of $iX$ using the edge of its $Z$-cycle. Use the corresponding rule for $Y$. Intermediate edges cancel on successive powers, and every $X^2$ and $Y^3$ segment has trivial reduced image. In particular the $E$-returns vanish. Any two sheets at a joint vertex can be connected with words in $X^2,Y^3$, which have trivial image. Any two edges incident at an $X$-vertex or a $Y$-vertex can be joined through that vertex by a suitable power of the respective permutation. These facts lift every graph loop, including the adjustment back to the original sheet. Transitivity gives graph connectedness. The remaining $a,b$ returns number $s+2$ and normally generate the graph group on a pass, whence its cycle rank is at most $s+2$.

This graph has $O(q)$ elements. Root and order it, open edges outside a spanning tree and mark the vertex types. The tree costs $C^q$ choices and the missing bipartite pairing costs at most $(s+2)!$. Give its $Z$-edges their cycle lengths, positive integers summing to $q$. These lengths cost $C^q$ and furnish standard cyclic coordinates for all sheets. Choose the support of $E$ in at most $2^q$ ways and its permutation there in at most $(2s)!$ ways. Now recover $Z'=E^{-1}Z$.

If $E$ is trivial throughout a joint orbit, the orbit is a single common cycle of $Z,Z'$ and its $Z'$-edge is determined. In every other joint orbit each $Z'$-cycle meets the support of $E$: a cycle avoiding it would already be a closed $Z$-cycle with the identical action, hence an entire unaffected joint orbit. There are at most $2s$ such exceptional cycles to register on their graph edges. Finally an $X$-vertex interleaves one or two $Z$-cycles of the same length, and a $Y$-vertex interleaves one or three $Z'$-cycles of the same length. The choice on one cycle is forced by the required power. For $d=2,3$ equal cycles of length $l$, choose a cyclic order and phase offsets in at most $d!l^{d-1}$ ways, since the full circuit advances one place. All these costs multiply to at most $C^q$. This recovers $X,Y$ and the original pair, proving (1).

## Using the cyclic orders at the joint vertices

A simultaneous count improves the last bound. Write
$$
 a_0=c(X),\quad b_0=c(Y),\quad u=c(Z),\quad v=c(Z'),\quad
 h=\#\operatorname{Orb}(Z,Z'),\qquad
 l=u+v-a_0-b_0-h+1
$$
so $l$ is the rank of the graph just constructed. In fact $l\le s$. The sum of the projected $a$ returns is zero in the graph abelianization, since every $X$ or $Y$ move summed over all starting sheets uses each incoming edge equally often in the two directions. This applies also to their inverses and hence to any word. The $b$ returns give a second dependence with disjoint support. There are $s+2$ returns altogether.

We use an elementary counting observation. For connected permutations $L,R$ on $m$ sites, write
$$
                      d=m+2-c(L)-c(R)-c(LR).
$$
Up to simultaneous conjugacy such pairs with a distinguished site number at most $C^m d!$. View the cycles as ordered vertices of a bipartite graph and the $LR$ cycles as the alternating circuits of successive turns. Keep a spanning tree. The dual adjacencies of the remaining edges connect the circuits, since a separating cut supported on the tree would be an even subgraph of it. Delete a dual spanning tree of these edges. Each deletion joins two circuits by bypassing the two ends of the deleted edge. This leaves one circuit, the retained spanning tree and $d$ other edges. The ordered tree and the positions of all the incident ends cost $C^m$ choices. The $d$ extra edges require at most $d!$ bijections between the two colours. The deleted edges are restored by a noncrossing pairing in the single circuit, since each reverse step splits its current circuit in two. This costs at most $4^m$ choices. This argument also shows $d\ge0$.

Apply the observation inside each joint orbit to $Z,(Z')^{-1}$. The sum of the parameters is
$$
                        d_* = s+2h-u-v \ \le\ s .
$$
Choose a rooted description in each joint orbit. This orders all its incident slots by a deterministic traversal of the two local permutations. Use precisely this order at that vertex in the graph of rank $l$. The graph with these orders again costs at most $C^q l!$ by opening the edges outside a spanning tree. Once it is recovered, give each joint vertex its local description in graph order. Sizes and parameters cost only exponentially many choices by weak compositions. There is no permutation of slots to specify. At an unrooted cyclic order one start per vertex costs at most the product of the degrees, exponential in $q$. The power interleavings still have exponential cost. Thus this reading costs at most
$$
        C^q (l+d_*)!,\qquad l+d_*=s+1+h-a_0-b_0\le 2s .
$$

For a second reading apply the same observation directly to $A,B^{-1}$. Its parameter is $d_0=k+1-b_0$ because their product is $Y$. Since $2a_0\ge u\ge h$ and $3b_0\ge v\ge h$,
$$
          d_0+l+d_*= q+1+h-a_0-2b_0 \le q+1-h/6 .
$$
Their sum is an integer strictly below $q+1$, so the smaller is at most $\lfloor q/2\rfloor$. Together with the $k!$ reading this proves (1). Polynomially many parameter choices are absorbed in $C^q$.

## Consequence for extending the fixed epimorphism

In the notation of the [symmetric extension theorem](universal-extensions-of-one-symmetric-action-in-the-cubic-mother.md), denote the prescribed pair by $Y_0,Z_0$ to avoid confusing it with the braid basis above. Thus $A=Y_0$, $B$ is conjugate to $Z_0^{-1}$, and $b^{-1}a$ acts by $K$. The permutation of $ab^{-1}$ is conjugate to $K$. For fixed $Y_0,Z_0$, two different $K$ cannot give simultaneously conjugate $A,B$, since a conjugator would centralize $Y_0,Z_0$.

With $f$ the number of fixed points of $Y_0$ and $m_j$ the number of $j$-cycles of $Z_0$, the direct parameter is exactly
$$
 d_0=\frac q6+2+\frac{4+m_4}{3}-\frac f2-\frac{m_2}{3}-c(K).
$$
Indeed $c(Y_0)=(q+f)/2$ and $3c(Z_0)=q+m_2-m_4-4$. Thus $E_q\le C^q\lfloor q/6\rfloor!$. If the $K$ cycles have length at most 26 as allowed for universality, the coefficient $1/6$ here may be replaced by $1/6-1/26=5/39$. These are bounds in the relative degree $q$. The change of size in the universal extension theorem matters when comparing them with bounds in the original tetrahedron count.

[Checks of recovery, pivots, dependencies and rank inequalities](verify_six_occurrences.py)
