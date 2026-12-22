# Every triple match can cross a two-edge cut

Use [free cubic actions](free-cubic-actions-and-two-transversal-trees.md)
and the [cut notation](cubic-matching-cuts.md). Products act
rightmost first. On $3n$ names let $X$ consist of triples, put
$$
           V=XKX^{-1},\qquad Y=KXK^{-1},\qquad
           F=KV^{-1}=YX^{-1}.
$$
Assume $K,V$ transitive together, $c(K)=n+1$ and $c(F)=n$.
The group has one letter per $K$ cycle with a positive word in
$X$ order per triple. Require that it be infinite cyclic with all
letters a generator $g$ or $g^{-2}$, and some site $j$ carrying
$g$ such that $j,Xj$ lie on the same $F$ cycle.

In the bipartite graph $G$ on $X$ and $Y$ cycles, the edge at
a site joins the cycles containing it. The matching $D$ sends
each $X$ cycle to its image under $K$. We give a doubling in
which a single cut of $G$ has size **two** and separates **all**
pairs of $D$. This works for arbitrary inputs above, including
the unrestricted upper comparison.

More precisely, let $Z_{2n}$ be the maximum count of $X$ for fixed
$K,V$ in this test with $2n$ triples, subject to that cut condition.
For an absolute constant $C$,
$$
     Z_{2n}\le (6n)^2\,192(6n+1)S_{8(6n+1)},\qquad
     S_N\le C^N\max_{1\le n\le 12N}Z_{2n}.
$$
The first inequality is the free cubic bound. For the second we
give the construction and inverse. We also explain the version
at fixed $X,Y$ with varying $K$.

## A tree and a first return

In each triple choose two of the three sites so that the resulting
edges on $K$ cycles form a spanning tree, one edge per triple.
This is the [transversal tree](free-cubic-actions-and-two-transversal-trees.md#two-trees-with-a-free-exclusion-in-every-triple).
Equivalently the bipartite incidence graph on $K$ cycles and $X$
triples using the $2n$ chosen sites is a tree, obtained by
subdividing each edge of that spanning tree once.

Write $S$ for the $n$ omitted sites. Let $P$ be the first return
of $K$ off $S$, extended by the identity on $S$. Each $K$ cycle
has at least one retained site. The permutation $KP^{-1}$ has
$2n$ cycles. Indeed on each $K$ cycle take the strings consisting
of a run of omitted sites followed by its next retained site,
allowing an empty run. Each string gives one cycle of $KP^{-1}$,
in the same order. Its equality relations are exactly
$x_i=x_{Ki}$ for $i\in S$.

## The two copies

Use $+i,-i$ for the two copies, and $\widehat X$ for the two
copies of $X$ acting separately. Start with
$$
           K_0(+i)=-Ki,\qquad K_0(-i)=+P^{-1}i .
$$
Each $K_0$ cycle alternates and its return on minus is $KP^{-1}$.
Choose any $s\in S$ and put
$$
             \tau=(+s\;\; -Ks),\qquad \widehat K=\tau K_0.
$$
We have exchanged the outputs at $+s,-s$. Now $+s$ is fixed and
$-s$ goes directly to $-Ks$. Thus $c(\widehat K)=2n+1$.

For the cut, take the positive $X$ triples and the images under
$\widehat K$ of the negative $X$ triples. Then every matched pair
crosses. An arrow $i\mapsto\widehat K i$ of the doubled permutation
gives the incidence from the image of the row of $i$ to the row
of $\widehat K i$. It crosses exactly when the arrow preserves
sign. There are exactly two such arrows, at $+s,-s$.

## The group at the two defects

Use the letters $x_i$ at minus sites. The first returns there still
impose exactly $x_i=x_{Ki}$ on $S$. A plus site $+i$ has letter
$x_{Ki}$ except at $+s$. The singleton $+s$ carries a fresh letter,
so its row eliminates it. We now have all original triple words
on $x_i$ and, except for the row containing $s$, also their copies
on $x_{Ki}$.

These relations force $x_i=x_{Ki}$ at **every** site. Root the
incidence tree above at the triple containing $s$. Working upwards,
the edge to the parent is the only possible unresolved equality.

* At a $K$ vertex it follows from equality around the rest of its
  cycle.
* At a triple vertex other than the root it follows by cancelling
  the two already equal positions in the two words in the same
  order.

No comparison at the root is needed. Its plus word now forces the
fresh letter at $+s$ to be $x_{Ks}$. Conversely the old assignment
gives all these values and satisfies every relation. These
substitutions preserve the full group.

In particular the doubled pair $\widehat K,\widehat V$, where
$\widehat V=\widehat X\widehat K\widehat X^{-1}$, is transitive
by the [ternary rank argument](free-cubic-actions-and-two-transversal-trees.md#retaining-exactly-one-fewer-triple-than-there-are-cycles).
Indeed the occurrence matrix has $2n+1$ columns and rank $2n$
over $\mathbf F_3$ by the group test.

## The cycle count and the marked letter

Before the exchange let $Y_0=K_0\widehat X K_0^{-1}$ and
$F_0=Y_0\widehat X^{-1}$. The minus part of $Y_0$ is the original
$Y$. The plus part is $P^{-1}XP$. Its incidence graph with $X$
is connected plane with $n+2$ product cycles.

Here is a direct rotation check of this last fact. Name its left
and right vertices by the original triples. Each $i$ gives an
edge from the left row of $i$ to the right row of $Pi$. There
is a matching of edges at $S$ joining the two copies of each row.
Use rotations $X^{-1}$ on the left and $P^{-1}XP$ on the right.
Contract this matching. The remaining edges give one cycle per
$K$ vertex, in $P$ order on its retained sites,
allowing loops and double edges. At each row the two half-edges
from either one of its two retained sites are consecutive. Indeed
if the triple reads $(s',a,b)$ with $s'\in S$, splicing the rotations
at $s'$ gives cyclic order $b_L,a_L,a_R,b_R$.

The incidence tree shows these cycles meet by successive joins
at single vertices. Each is itself plane and the consecutive
orders at a join preserve the cycle equality. Equivalently joining
two disjoint cycles of vertices by concatenating the two indicated
vertex rotations decreases the face count by one. Contracting the
matching did not change the face count, by first return. Thus the
original graph has $3n-2n+2=n+2$ product cycles as asserted.

The edge at $s$ is not a bridge. Choose one retained site of its
row and follow its $P$ cycle, using the matching edges in the
other rows of that cycle to pass from right to left. This connects
the two copies of the row of $s$ without using its edge. The other
rows on the cycle are distinct by the tree property. Hence the
two sides of this edge are on distinct faces. In the product this
says $+s$ and $\widehat X(+s)$ belong to distinct cycles of $F_0$.
Indeed the two sides are read at $+s$ and $Y_0(+s)$, and
$F_0\widehat X=Y_0$.

The final product is
$$
       \widehat F=\tau F_0(\widehat X\tau\widehat X^{-1}).
$$
The transposition on the right first joins a plus cycle to a
minus cycle. The one on the left also joins, since the plus cycle
at $+s$ was untouched. Consequently
$$
                c(\widehat F)=n+(n+2)-2=2n .
$$
No old minus cycle was split, so $-j,\widehat X(-j)$ are still
on one cycle. The letter at $-j$ still generates the infinite
cyclic group.

## Counting in either set of coordinates

At fixed numerical $K,V$ send $S,XS$ as subsets, and $s,Xs$
as two names. Then $P$ is fixed and $XPX^{-1}$ is the first
return of $V$ off $XS$, fixing $XS$. Thus
$\widehat X K_0\widehat X^{-1}$ is fixed. The conjugate of
$\tau$ uses $+Xs,-VX s$, so $\widehat V$ is fixed as well.
Restriction recovers $X$. The additional records cost at most
$2^{6n}(3n)^2$, giving the second bound by (4) of the free cubic
comparison.

Alternatively fix numerical $X,Y$ and vary $K$. Keep the minus
names unchanged. On the plus side choose canonical names for
$X,P$ together. These pairs have exponential inventory since
their incidence graph is the tree above with one extra leaf per
triple. Mark the exchange and its two $\widehat X$ images.
Then $\widehat X,\widehat Y$ are fixed in these coordinates.
Undoing the exchange, the identification between the two
copies is recovered by following $K_0$ from minus to plus and
then applying the named plus permutation $P$. Following this
identification by $K_0$ back to minus recovers $K$ exactly.

[Checks of the group elimination, marked cycles and both inverses](verify_two_cut_doubling.py).
