# What two independent orders can store on even blocks

Use [different endpoint lengths on individual cosets](monotone-endpoints-in-the-free-mother.md).
Choose two permutations $S,R$ of a set of indices and give index $i$
a block of $2d_i$ sites $(i,j)$, starting at $j=0$, with $d_i\ge1$.
Write $m=2\sum d_i$. Let $h$ advance in the blocks, continuing to
$(Si,0)$ after the last site of block $i$. Let $t$ advance by two
positions, continuing from the last even position to $(Si,0)$ and
from the last odd position to $(Ri,1)$. Thus $U=t^{-1}h$ decrements
the position except at zero, where it moves to the last position of
block $R^{-1}i$.

Even with all the length choices of (2) in the cited proof, the
number of rooted systems passing the rotation and group tests at
given $m,w$ is at most $C^{m+w}$. This holds already with full
binary rank in place of the group test. It is important here that
the orders $S,R$ need have no prescribed relation.

For example, take all $a=2,b=1$. The relations
$y_{hv}y_{h^2v}=y_{tv}$ at the sites $v$ before the last position
of each block immediately kill every letter except those at
position zero. The remaining rows kill those too, for arbitrary
$S,R$. Taking $R$ full with a root at position zero distinguishes
all $S$ on equal blocks. The difficulty with retaining this
factorial count is the rotation test. Here is a proof including
all monotone changes of the endpoint lengths.

## A graph read in two ways

Let $B(v)$ be the block of a site $v$. Given bits $p_i$, put
$$
 y_{(i,0)}=p_i-p_{S^{-1}i},\qquad y_{(i,j)}=0\quad(j>0).
$$
The sum on an $h$ word starting after $v$ and ending at $H_v$ is
$p_{B(H_v)}-p_{B(v)}$. On a $t$ word starting after an even
position it is $p_{B(T_v)}-p_{B(v)}$, and on an odd start it is
zero. Thus form a directed graph on the blocks with one edge per
site, from $B(H_v)$ to
$$
             B(T_v)\ \text{for even starts},\qquad
             B(v)\ \text{for odd starts}.                       \tag{1}
$$
Edges lie within $S$-cycles. Each component supports a constant
choice of $p$ independently. Full binary rank forces $p$ constant
on each $S$-cycle, so these cycles are precisely the components.

Give the graph ordered edge ends. At each block list first the
outgoing ends by position of $H_v$ and within ties by increasing
$a_v$. Then take the even-start incoming ends by position of
$T_v$ and within ties by decreasing $b_v$. Finally list the odd-start
incoming ends by the starting position. Distinguish all three roles.

**In the actual block names** the graph is determined by the
rooted rotation of $U$ and the endpoint links, the zero positions,
and the $b$ values just on odd starts. Indeed $U$ gives $R$ and
the entire block decomposition. Hence $t$ is known on odd positions.
The odd $T$ ports in the rotation can be assigned their starts by
sorting arrivals by decreasing length. All remaining $T$ ports
come from even starts. Along every link we now have exactly the
information in (1) including the specified orders.

**In the cyclic order of a single unknown component** the same
graph is determined by its block sizes in $S$ order, the lengths
$a$ on all its sites and $b$ on its even starts. This gives $h$
and the even part of $t$ there and therefore the complete ordered
graph. No odd $t$ step needs to be followed in this description.

## Recovering the orders

The first description costs $O(m+w)$ bits. Use a rooted tree with
ordered stubs and a noncrossing pairing after tree contraction for
the connected rotation with $m+2$ circuits. Mark the two kinds of
edges and their directions and the zero sites. On any cycle of
length $l$ with successive values $b_j$ send a position of a minimum,
the minimum in unary and the nonnegative integers $1+b_{j+1}-b_j$
in cyclic order from that position. The latter sum to $l$.
This proves the claimed cost for the odd cycles.

Visit the connected components in order of first encounter using
any fixed traversal of the decoded rotation. For each one send the
second description beginning at the discovered block. The same
difference code now works on the $h$ and even $t$ cycles in their
own orders. The total is again $O(m+w)$. A connected ordered graph
has at most one order-preserving identification with a given image
of its initial vertex. Follow the ordered ends at any known vertex
to force the other endpoints, including across parallel edges.
This recovers the actual $S$ order without any permutations of
components or unrecorded registrations. Together the descriptions
give the bound.

The parity condition is used twice. After an odd-size block a
step by two can carry an even start to an odd position. In that
case the odd part of $t$ cannot in general be read from $U$ alone,
and the sum on an even start need no longer have the two stated
terms.

[Checks of the potential and both ordered graph readings](verify_even_coset_orders.py)
