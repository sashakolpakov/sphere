# Fifteen roles for the matching returns of the free-product mother

Let $F=\langle u,j\mid j^2=1\rangle$ act transitively on $n$ names by $U,J$. Let $R$ be the point stabilizer modulo all based first returns of $u,j,q$, where $q=[juj,u]$ and $[a,b]=aba^{-1}b^{-1}$. All cycle counts include singletons.

**Theorem.** There is a transitive pure pair on $15n$ names whose stabilizer modulo its two generators' returns and their commutator returns is exactly $R$. At most fifteen simultaneous conjugacy classes of input actions produce the same unrooted pure pair. The construction works for every involution $J$, including actions with fixed sites or with no system of two blocks. It needs none of the auxiliary permutations or tree assignments of the [long-return decomposition](free-product-decomposition-of-the-matching-returns.md).

Let $A_n$ count unrooted passing actions ($R=1$). The native face permutations give the unconditional bound

$$
                         A_n\ \le\ 360\, S_{15n}.
$$

The same bound holds on any subfamily. In particular any unbounded exponential rate among the fixed-site actions transfers to unmarked spheres. Conversely the fixed-site sector alone sees every sphere count, even with a single numerical clock. Let $B_d$ count these unrooted passing actions with $UJ$ full and exactly $d/9$ sites fixed by $J$. Then

$$
                 S_N\ \le\ 9\!\sum_{12N\le m\le19N-1} B_{27m}.
$$

Consequently both extremal growth questions are equivalent to those for this fixed-point fraction on one full clock. The reverse construction below gives the finite inequality.

## A positive word table

Write $y=uj$. Then $u=yj$ and $q=[j,y^2]$. Use five letters $j,y,a,b,c$ and six positive rows, with occurrence roles numbered consecutively by row.

| Roles | Word |
| --- | --- |
| 0 | $j$ |
| 1, 2 | $yj$ |
| 3, 4, 5, 6, 7, 8 | $yyjabc$ |
| 9, 10 | $ya$ |
| 11, 12 | $yb$ |
| 13, 14 | $jc$ |

Let $Q_0$ be the successor within these six rows and let $P_0$ be the product of the following disjoint cycles, in letter order $j,y,a,b,c$:

$$
 (0\ 5\ 2\ 13),\quad(1\ 11\ 3\ 9\ 4),\quad
 (6\ 10),\quad(7\ 12),\quad(8\ 14).
$$

For left input permutations use the right action $i\cdot w=w^{-1}(i)$. Define $i\cdot y=(i\cdot u)\cdot j$ and let $a,b$ act by the inverse right step of $y$, and $c$ by the inverse step of $j$. On pairs $i,r$ of an input site and a role, with $g(r)$ the letter at that role, put

$$
    P(i,r)=(i,P_0r),\qquad Q(i,r)=(i\cdot g(r),Q_0r).
$$

In permutations composed rightmost first put $H=QPQ^{-1}$. Since $P_0$ permutes only occurrences of the same letter, $H(i,r)=(i,H_0r)$ with $H_0=Q_0P_0Q_0^{-1}$. The pair $P_0,H_0$ is transitive. The cycles of $H_0^{-1}P_0$ are

$$
 (0\ 10),\ (1\ 8),\ (2\ 3\ 7),\ (4\ 6),\ (5),\
 (9\ 12),\ (11\ 13\ 14).
$$

In particular $c(P_0)+c(H_0)+c(H_0^{-1}P_0)=5+5+7=15+2$. The $\langle P,H\rangle$-orbits are exactly the fifteen-role fibres over the input names. Moves along $Q$ between them include $j$ and $y$, which generate the given transitive action. Hence $P,Q$ are transitive.

## Eliminating the native Schreier words

Start with the Schreier groupoid for $P,Q$ and the three families of pure returns. Introduce $H$ by the arrow identities $HQ=QP$. Its first returns hold by conjugacy to $P$. The commutator $[Q,P]=HP^{-1}$ can be replaced by $H^{-1}P$, a conjugate of its inverse. All these operations preserve the based quotient.

Within each fifteen-role fibre the $P,H,H^{-1}P$ returns identify every pair of paths with the same endpoints. Here is the permutation argument. Replace the capped $P$ and $H$ cycles by stars; the two lists of stars have ten centres and fifteen common role edges. Use rotations $P_0,H_0^{-1}$ for the two lists. An $H_0^{-1}P_0$ cycle now traces an alternating boundary walk. Choose a spanning tree on the ten centres. The six remaining role edges connect the seven boundary walks as a tree. Indeed their walk adjacencies must connect: a cut of the walks separated only by first-tree edges would yield a nonempty even subgraph of that first tree by summing the closed walks modulo two. The full walk adjacency graph is connected by transitivity. The count of six edges then gives the tree claim, including at repeated visits. After making first-tree transports identities, eliminate its complement by the boundary words, starting at leaves of the tree of walks. This kills the full based group in the fibre; in the groupoid a unique transport remains between any two roles there.

Contract those transports. The defining identities $HQ=QP$ equate all $Q$ arrows leaving the same input site in roles of the same letter. They give exactly one arrow from $i$ to $i\cdot x$ for each $x=j,y,a,b,c$. The only remaining relations are the first returns of the six rows in the table.

Each of $ya,yb,jc$ acts identically as a permutation on the input names. Its return at every site therefore eliminates the indicated private letter arrow by the inverse edge formula. For example the $a$ arrow out of $i\cdot y$ is the inverse of the $y$ arrow out of $i$. The long row becomes $y^2 j y^{-2}j^{-1}=[y^2,j]=q^{-1}$. The other rows are $j$ and $yj$. Changing the free generator $y$ to $u=yj$ now gives the intended first-return families. Formally the returns of $j$ already set the two directions of each $J$ pair inverse to each other and its fixed loops to one. Thus on every site one may freely replace $j^{-1}$ by $j$ in these words and recover the identities in $F$. Taking a vertex group gives the claimed isomorphism.

## Recovering the action

A role map from the connected output to the fixed pair $P_0,Q_0$ is determined by the role of a single output site, with at most fifteen choices. For a given role map, compute the $\langle P,QPQ^{-1}\rangle$-orbits. The $Q$ step from role 0 recovers the $j$ step on these orbits; the two $Q$ steps starting from role 1 recover $u=yj$. Inverting these right steps gives the original left permutations. This recovers the input up to simultaneous conjugacy.

## The native table has one tetrahedron per pure site

Use the explicit [native positive-pair face permutations](positive-presentations-and-binary-planar-rotations.md#a-single-permutation-coset-with-one-group-condition) directly on the lifted roles. For any transitive pair $P,Q$ attach to its sites the following facet table. From site $i$, facet 0 goes to facet 2 at $Pi$ with corner permutation $(0\ 2)$, and facet 1 goes to facet 3 at $Qi$ by $(1\ 3)$. At facets 2 and 3 take the indicated inverses.

There are three edge readings. Edge $(1,3)$ crosses successive facet 0 steps and reads $P$. Edge $(0,2)$ crosses successive facet 1 steps and reads $Q$. Starting at ordered edge $(0,1)$ through facet 2, the next visited facets are $3,0,1$, returning to the original local ordered edge and exit role. Thus the chronological reading is $P^{-1},Q^{-1},P,Q$, a commutator up to the choice of start and orientation. The four successive mixed local edges exhaust the four mixed types. These computations also show that the returns preserve the order of each edge's endpoints. Both facet permutations are odd, giving the orientable table. Its edge-path presentation is therefore exactly the three-return Schreier presentation. The [native trivial-group criterion](recoverable-mergers-and-the-pure-triple-sphere-fraction.md#the-exact-fraction-in-two-independent-permutations) applies since the table is connected, orientable and has no inverted edges.

A map from this unmarked table to the fixed fifteen-tetrahedron role table is determined by the target and the corner map of one source tetrahedron: across any facet the other tetrahedron and its four corner images are prescribed. Thus there are at most $15\cdot24=360$ such maps. Each gives the input reading above, proving $A_n\le360S_{15n}$. This bound already counts possible role maps; there is no additional factor of fifteen.

## From any pure pair to a fixed-site action on nine roles

Let $A,B$ be any transitive pure pair on $d$ names, as left permutations. Use role permutations

$$
 U_0=(3\ 4)(5\ 6\ 7\ 8),\qquad J_0=(0\ 3)(1\ 5)(2\ 7)(4\ 6)
$$

on $0,\ldots,8$. The lift $J$ changes only the role. In $U$, transport the name by $A$ on departure from 0, by $B$ on departure from 3, and by the identity at every other departure. Thus $J$ fixes exactly the $d$ names in role 8.

The four $J$ pairs and the four $U$ steps $4\to3$, $5\to6$, $6\to7$, $7\to8$ form a tree on the roles, with identity transport. Contract one such tree per name using the $J$ pair and fixed-site returns to allow undirected $J$ edges. Old $U$ cycles at roles $1,2$ and the cycle starting at 5 now have identity name transport and one closing arrow each; their returns kill exactly those arrows. This leaves the ordinary $A$ and $B$ edges with their monochrome returns at every name. In particular the original $U,J$ table is connected.

To obtain the remaining relators, first record a formal $A$ or $B$ on the two displayed $U$ departures and record the empty word on all other steps. A reverse step records an inverse at its actual source. Direct multiplication gives the table below. Read each entry in the chronological order in which its arrows are traversed; thus the resulting left permutation is the product in reverse written order.

| Base circuit of $[J_0U_0J_0,U_0]$ | Recorded word |
| --- | --- |
| $(0\ 7\ 6)$ | $A^{-1} B^{-1} A B$ |
| $(1\ 5\ 8)$ | empty |
| $(2\ 3\ 4)$ | $A B^{-1} A^{-1} B$ |

The first and third words are conjugates of the pure commutator or its inverse. Each lifted circuit therefore supplies the pure commutator returns, twice in total. Transporting a start or inverting the walk has no effect on their normal closure. This proves equality of the full filled stabilizers for arbitrary $A,B$.

In $U_0J_0$ the role circuit starting at zero is $(0\ 4\ 7\ 2\ 8\ 5\ 1\ 6\ 3)$. In chronological order it reads $B,A$, so its first return to role zero has left permutation $AB$. Every $AB$ cycle of length $l$ therefore gives one $UJ$ cycle of length $9l$ and these exhaust the names. In particular the full clock condition transfers exactly.

Again there are at most nine role maps. For a chosen map, the connected components of the indicated eight-edge role tree recover the name fibres. The $U$ departures at 0 and 3 then recover $A,B$, giving at most nine unrooted readings. The [single-circuit pure-pair transfer](recoverable-mergers-and-the-pure-triple-sphere-fraction.md) bounds $S_N$ by the sum of unrooted passing pure-pair counts on $3m$ names, $12N\le m\le19N-1$, with $AB$ full and $B$ consisting of triples. The nine-role construction gives exactly the asserted sum over $B_{27m}$.

Equivalently, at $d=9k$ fix the numerical clockwise cycle $L$. Choose any involution $J$ with $k$ fixed sites and $4k$ transpositions, and set $U=LJ$. If $H_d$ is the number of such matchings passing the three returns, then $H_d/d\le B_d\le H_d$: once the clock is fixed the only remaining relabellings are rotations. The sampling denominator is $(9k)!/(k!\,2^{4k}(4k)!)$.

[The verifier](verify_fifteen_role_matching_returns.py) checks the fifteen-role rotations, recovery, and equality of the lifted return words in independent formal directed edges. It covers 1,860 transitive inputs through degree five, including 1,798 with a $J$-fixed site, and four larger inputs through degree 223. It independently traces the nine-role tree, all three commutator readings, the full clock, and the lifted words for 456 transitive pure pairs through degree four.
