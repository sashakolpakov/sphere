# A tree on the gaps of static intervals

The [static interval construction](static-intervals-in-the-paired-coset-mother.md)
has one auxiliary fixed contact on every path row and one private
contact on every query. Both types of contacts can be omitted.
The only sites in this version are visits to the path.

## Permutations and the tree condition

Take $k\ge 2$ path positions and $k$ ordered intervals
$I_t=[a_t,b_t]$ in $1,\ldots,k$. Require that every adjacent
pair of positions occurs in at least one interval. Put a graph
on the gaps $0,\ldots,k$, with one edge
$$
                      \{a_t-1,b_t\}
$$
per query. Require this graph to be a tree.

The $d=\sum_t |I_t|$ sites are $(j,t)$ for $j\in I_t$. Give
each query one $P$-cycle in increasing order of $j$, including the
closing step from $b_t$ to $a_t$. Give each position one $R$-cycle
in increasing order of $t$ at odd positions and decreasing order
at even positions. Write $C=PRP^{-1}$, $L=RC$ and $D=RP$.

**Claim.** The permutations $R,C$ act transitively together,
$2k+c(L)=d+2$, and the [paired equations](letter-choices-in-the-square-relations.md)
present the trivial group for arbitrary integer shifts.

In the coefficient graph let $T_j,H_j$ be the tail and head copies
of position $j$. For $j<k$ the forward steps across gap $j$ join
$T_j$ to $H_{j+1}$, with parallel copies in opposite cyclic orders
at the two ends. Call these links the bundle at $j$. Ends of
closing links can occur between them. Collapse each bundle to a
single vertex for the purpose of checking connectivity. The
vertices are now exactly the gaps, with $H_1$ representing zero
and $T_k$ representing $k$. The closing links are precisely the
edges of the given tree. In particular every closing link is a
bridge in the original graph.

Deleting the closing links leaves two isolated vertices and
$k-1$ separate parallel bundles. Each bundle is plane in the
inherited orders, since the two orders are opposite after deleting
the bridge ends. Restoring a bridge joins two components in the
specified corners and merges one circuit from each. This proves
the plane equality, including bundles with just one link. In fact,
under the coverage assumption the tree condition is also necessary
for connectivity, since the graph after collapse has $k+1$
vertices and $k$ edges.

## Elimination over arbitrary groups

Write $W_i=x_{Ri}x_i^{-1}$. The squares give
$$
 W_{Pi}=x_i^{-1}x_{Ri}=x_i^{-1}W_i x_i.
$$
Consequently, killing one $W$ on a query kills all its $W$'s.
To see how to start the elimination without any fixed contact,
consider a gap $j$. There are two identities.

* On row $j$ the product of $W_{Pi}$ in forward $R$ order is one.
  The factors $x_i^{-1}x_{Ri}$ telescope.
* On row $j+1$ the product of $W_i$ in reverse $R$ order is one.
  The factors $x_{Ri}x_i^{-1}$ telescope.

At the two outer gaps the absent product is empty. Each continuing
query through a gap contributes the **same group element** to both
products, namely $W_{(j+1,t)}$. The continuing terms are in the same
cyclic order because the two rows have opposite time conventions.
The other terms come from queries ending at $j$ in the first
product and starting at $j+1$ in the second. They correspond
exactly to the edges at gap $j$.

Process a leaf of the remaining gap tree. All incident queries
except its one remaining edge already have trivial $W$. After
deleting those terms, rotate the two identities to align the
common continuing list, putting the single exceptional term
first on its side. The other identity says the common list
multiplies to one. Thus the exceptional term is one as well.
Remove this edge and repeat. These are comparisons of cyclic
products equal to one, so no factors have to commute.

All values are now constant along their rows, say $x_{(j,t)}=y_j$.
Define $h_0=1$ and $h_j=y_1\cdots y_j$. The remaining product on
query $t$ is $h_{a_t-1}^{-1}h_{b_t}$ for every choice of its
shift. The same tree identifies all $h_j$ with $h_0$, killing
the group.

## Exact direct cost

Use the [two lists in the direct walk construction](direct-four-letter-walks-for-paired-coset-cycles.md#eliminating-all-but-a-linear-number-of-breaks).
Pin the $F$ letter at the first site of the first query. Keep
the base walks $F_i B_i F_{Di} A_i^{-1}$. For an even query
use the alternating $B,A$ product beginning at its first site.
For an odd query use $F_i^{-1}A_i$ at that site followed by the
alternating $B,A$ list on the remaining sites.

Both ends of every closing step give breaks in the following
precise sense. For a closing contact $u=(b_t,t)$, both $Pu$ and
$Du$ lie on nonsingleton $L$-cycles. Indeed $Li=i$ means that
the link with head site $i$ and the link with head site $Ci$
are parallel, since $Ci=R^{-1}i$. If they coincide the link is
isolated at both ends, impossible in this connected graph with
$2k$ vertices. For $i=Pu$ the first link is a bridge. For
$i=Du=RPu$ the second would be that bridge. Neither can be a
member of a parallel pair.

Every $D$-cycle uses a closing step of $P$, since otherwise the
path position strictly increases at every step. Hence $c(D)\le k$.
All required breaks, including the product uses of $F$ and the
pinned letter, are covered by the nonsingleton $L$-cycles alone.
Take all their sites and write $b$ for their total size. Then
$$
                    b\le 2(d-c(L))=4k-4.
$$
For an exact count let $T_j$ be the cyclically increasing list
of query times at position $j$. Let $N_j$ count the ordered
pairs of distinct times consecutive in both $T_j,T_{j+1}$,
including wraparound. The parallel-pair test above says that
$$
                   b=d-\sum_{j=1}^{k-1}N_j .
$$
Indeed the common pair $(t,s)$ identifies a fixed site of $L$
at $(j+1,t)$ for odd $j$ and $(j+1,s)$ for even $j$. Conversely
only forward links in the same bundle can be parallel.

Eliminating all singleton $F$ letters gives $b-2k+2$ surviving
$F$ letters, $b+2$ edge letters altogether and $b+k$ walks.
The total length is
$$
                 M=3d+2b+\#\{t:|I_t|\text{ is odd}\}.
$$
There are $2d+2b$ occurrences in the joined base words. The
remaining occurrences are the query products. Both lists of
each joined word run along a consecutive interval of path
positions, since the step after a closing contact is a break.
The bipartite walk transfer costs $2M$ tetrahedra.

## Independent choices of tree and order

Choose a common position $c$. Take any spanning tree in the
complete bipartite graph on the two sets of gaps
$$
       \{0,\ldots,c-1\},\qquad \{c,\ldots,k\}.
$$
Use its edges as intervals in any chronological order. Every
interval visits $c$. The edges incident to zero and to $k$ give
the required path coverage.

For $a=c$ and $h=k+1-c$, the number of trees is
$a^{h-1}h^{a-1}$. Indeed delete one vertex of the second set
in the matrix-tree cofactor. The first diagonal block is $h I_a$
and the second, after eliminating the first, is
$a I_{h-1}-(a/h)\mathbf1\mathbf1^t$, giving the formula.
By symmetry the proportion using edge $\{c-1,c\}$ is $k/(ah)$.
Excluding this edge avoids **all** $P$-fixed sites. With $c$ near
the middle, the remaining trees in all $k!$ orders have logarithmic
count $2k\log k-O(k)$.

One can also avoid every $R$-fixed site at the same logarithmic
order. Force the three edges $\{0,k\},\{0,k-1\},\{1,k\}$
for $a,h\ge3$. Start with any tree avoiding $\{c-1,c\}$,
and insert each missing forced edge, deleting one unforced edge
of the resulting cycle. Such an edge exists since the three
forced edges form a forest. There are at most $(1+ah)^3$ ways
to reverse the changes. The two intervals at each extreme now
ensure at least two visits at every path position.

To read the inputs, use the direct inverse to recover $R,P$.
Only the $b$ joined base walks and the $A,B,F$ edge types are
needed for that inverse. The two $F$ occurrences of a joined
word specify the two possible cuts, so marking its direction
and starting cut costs only a constant per word.

Specify the first path row among the $k$ cycles of $R$.
From the current row the arrows of $P$ lead only to rows at
most as far as that one, or to the immediate next row.
Thus the next row is the unique still unvisited row among the
images. It occurs by the coverage assumption. This recovers
the path order and hence every interval from the corresponding
$P$-cycle. No product start needs to be transmitted. The
rotation at $c$ gives chronological order up to a cyclic origin
after reversing if $c$ is even. One marked first query supplies
the origin. Altogether the extra information costs $O(k)$ bits.

## A factorial family requiring linearly many initial letters

The [single-occurrence decoder](which-pairings-survive-substitutions-in-the-static-coset-lists.md)
can start the construction with private contacts from one known
$F$ letter. Here is a different behaviour for the joined lists
above, before any further substitutions.

Let $k=4s$, $c=2s$. Use every interval $[1,j]$ with $c\le j\le k$
and every $[i,k]$ with $2\le i\le c$. In the gap tree these are
two stars joined by the edge $\{0,k\}$. Neither permutation has
fixed sites, and all $k!$ chronological orders are available. Even
when all $F$ letters are supplied, determining the other letters
by rows with one unknown occurrence needs at least $s$ additional
initial letters.

Indeed partition the positions into $s$ sets, each containing two
from $1,\ldots,c$ and two from $c+1,\ldots,k$. For one part take
all $A,B$ letters of its four positions. Each product contains at
least two of the selected letters, since its interval contains at
least one whole half. Each joined base word using a selected letter
contains at least two, since both lists use the same path positions.
Thus without an initial letter from this part there can be no first
determination in it. The $s$ parts are disjoint. The argument
concerns the literal joined lists and this decoding rule. Additional
substitutions can change which rows provide determinations.

This gives a family with no auxiliary contacts and arbitrary query
order. The length $M$ still charges the intervals
in full. A shortening must account for its additional marks and
retain the inverse.

[Permutation, exact cut, group elimination and inverse checks](verify_gap_tree_coset_intervals.py)
