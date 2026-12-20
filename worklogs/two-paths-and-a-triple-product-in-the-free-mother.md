# Two paths and a triple product in the free mother

Let $S=(0,1,\ldots,N)$, $N\ge1$, and let $f$ be any full cycle on
the same names. Use the following $2N+1$ symbols and group values
$$
   z_{n_i}=u_i,\qquad u_0=1,\qquad
   z_{a_i}=u_{S^{-1}i}u_i^{-1}u_{f^{-1}i}\quad(i\ne0).
                                                               \tag{1}
$$
There is no $a_0$. Take two full orders $X,Y$ on the symbols.
In the following lists omit $a_0$ wherever encountered.
$$
\begin{array}{c|c|c}
 &\text{successive entries}&\text{order of }i\\\hline
 X & a_{S i}, n_i & f\\
 Y & n_i,a_{f i} & S^{-1}
\end{array}                                                     \tag{2}
$$

## A common prefix

Choose $G$ with $|G|=N$ and $G\preceq X,Y$. Here $|G|$ is minimum
transposition length and $\preceq$ means distance adds through $G$.
Thus its blocks are noncrossing in each order, with the same forward
order within each block. Impose only
$$
                         z_i=z_{G i}.                           \tag{3}
$$
Let $b_N$ be the number of **pairs** $(f,G)$ giving the trivial
group. Then
$$
                    b_N\le96(2N+1) S_{12N}.                     \tag{4}
$$
In particular one can also count just the $f$ admitting such a $G$.
The input stock of cycles before imposing the test has size $N!$.
For $f=S$ one can pair each $a_i$ with $n_{i-1}$. Both orders put
the mates side by side. Equation (3) then gives $u_i=u_{i-1}$,
so this passes in every degree.

## Independent matching choices

One may instead put a list of extra slots at each of the symbols,
using the same order within each list in both (2). Use $2l$ slots
in total. On each expanded order independently choose a noncrossing
perfect matching of its extra slots. Follow the alternating cycles,
reading $z_i$ at a slot of symbol $i$ crossed from the first list
to the second, and $z_i^{-1}$ in reverse. Impose these words in (1).
For the number $b_{N,l}'$ of passing data, including the matching
choices and list lengths, the bound is
$$
                 b_{N,l}'\le48(4N+2l) S_{8N+4l}.                \tag{5}
$$
Here the slots of each list are numbered in their local linear order.
If $l<N$ there cannot be a pass since there are at most $l$ words on
$N$ generators. At $l=N$, a pass forces every alternating component
to contain two slots, so the two matchings agree on the slots.

To implement (3), cut each $G$ cycle at its numerically first symbol
in a fixed numbering, and join consecutive entries of the resulting
path. At each internal entry order the slot for its predecessor
before the slot for its successor. These turns are noncrossing on
both orders, and give exactly $N$ digons. The paths recover the
partition, and the cyclic order is then read in $X$.

## Schreier action and inverse

Use the [bipartite transfer](a-single-walk-group-in-the-three-layer-action.md#the-two-matchings)
in the free mother $F(t,p,q)$, with returns
$t,p,q,pt,qt,qp^{-1}$. There are two vertices with parallel edges
$n_i,a_j$ directed from left to right. The pinned edge is $n_0$.
For $1\le i\le N$ insert the walk
$$
                  a_i^{-1} n_{S^{-1}i} n_i^{-1} n_{f^{-1}i}.     \tag{6}
$$
These are the definitions in (1). Each $n_i$ has up to three
occurrences in the walks (6). Denote the central negative occurrence
by $C$, the second position of (6) by $P$ and the fourth by $B$.
Use at both ends the order
$$
                     C,\ P,\ \text{extra slots},\ B
$$
skipping absent roles. At $a_i$ put the extra slots after its sole
occurrence in (6).

At the left vertex the turns of (6) give the path of $n_i$ in
$f$ order cut just before zero, with the leaf $a_i$ attached at
$n_{S^{-1}i}$. At the right vertex they give the path in $S$ order
cut just before zero, with $a_i$ attached at $n_{f^{-1}i}$.
Thus each turn graph starts as a tree. Following the contour on
the left along the forward path enters at $C$, visits the leaf
through $P$ if present, reads the extra slots and leaves through
$B$. On the right follow the path backwards, entering through $P$,
reading the extra slots, visiting the leaf through $B$ if present,
and leaving through $C$. At path endpoints the missing turns are
skipped, and the return side of each path has no extra slots.
The two contour orders are precisely (2), including the internal
slot orders. Every noncrossing matching turn therefore splits a
circuit. Both local permutation pairs are connected and plane.

Take $t$ to rotate the slots of each edge and $p,q$ to pair turns
at the left and right. This uses $4N+2l$ slots. The stabilizer of
one slot modulo the normal closure of the based first returns at
all slots has presentation (1) with the alternating words, by the
transfer. This gives the size in (5).

The action up to simultaneous conjugacy is recovered after at most
48 choices in an unmarked output. When counting arbitrary matching
data, a new alternating word might itself have length four. A
single known slot suffices to identify the walks (6). Choose the edge
$n_0$ and its role $P$.
This is one slot out of $4N+2l$. In the common-prefix case every
extra word is a digon, so the walks (6) are exactly the alternating
components of length four. There are then at most $2N+1$ choices of
edge and two choices of $P$ on $n_0$ among the slots in (6).

Starting with $P$ at $n_{i-1}$, the right turn reads the central
slot $C$ of $n_i$. If $i<N$ its very next slot under $t$ is the
$P$ for the next step, regardless of the number of extra slots.
This numbers all $n_i$. The left turn at each starting $P$ gives
$a_i$, and the left turn at each reached $C$ gives the $B$ on
$n_{f^{-1}i}$. These identify all of (6), and the sole unassigned
image of $f^{-1}$ is forced. The remaining slots and turns now give
the two extra matchings including the local orders. This proves
(4) and (5).

## More general trees

The same group calculation works with an arbitrary set of $N$
triples $(s_i,c_i,f_i)$ of indices in $0,\ldots,N$, indexed by
$i=1,\ldots,N$. Require the edges $\{c_i,s_i\}$ to form a tree,
and the edges $\{c_i,f_i\}$ to do so independently. Replace (6)
by $a_i^{-1}n_{s_i}n_{c_i}^{-1}n_{f_i}$ and use any cyclic order
of the occurrences at each edge, the same at both ends. Place
extra slots in any corners, again with the same order at both
ends. Use the two actual tree contours for the two noncrossing
matchings. The equation of $a_i$ is now $u_{s_i}u_{c_i}^{-1}u_{f_i}$.
The same proof applies since attaching the $a_i$ leaves preserves
both trees. Count up to simultaneous renaming of the $n$ and $a$
symbols within their classes, keeping $n_0$ distinguished. The
multiplicity is at most exponential in $4N+2l$ since one can mark
the four roles, extra slots, and the root by a fixed palette.

[Checks of the two contours, both local Euler tests and the inverse](verify_two_path_triple_product.py)
