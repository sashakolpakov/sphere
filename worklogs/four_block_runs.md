# Permuting the cycles of one coefficient in the four-block mother

Use the [arbitrary-order test](arbitrary-orders-in-the-four-block-mother.md)
with $\sigma$ full. Set $m=c(\rho)$, and call the cycles of $\rho$
**parts** to distinguish them from the four blocks in that test.
Assume $H$ sends each part bijectively to a part. Write $P$
for the resulting permutation of the parts. There is no bound on
their sizes or on the order of $P$. They need not be intervals
in $\sigma$.

**Bound.** At a fixed numerical pair $\rho,\sigma$, at most $C^d$
such $H$ pass. It suffices to test the group over $\mathbf F_2$.
Every part has odd size. There is exactly one $H$ cycle above
each $P$ cycle.

All permutations act rightmost first. The hypotheses from the
test are
$$
 \begin{gathered}
    V=\sigma H^{-1},\qquad Y=H^2\sigma H^{-2},\\
    c(\rho\sigma)=c(\rho Y)=d+1-m,\qquad c(V)=m.
 \end{gathered}
$$
The binary equations are zero sums on each part and on the whole
set, together with constancy of $h_{Hi}+h_i$ on each $V$ cycle.
Their only solution must be zero.

## Binary rank and local orders

Let $C$ be the vector space with zero sum on each part. The whole
set sum is redundant. The operator $h\mapsto(h_{Hi}+h_i)_i$
preserves $C$ since $H$ permutes the parts. It has zero kernel
there by the test and hence maps $C$ onto itself. Thus no nonzero
$V$-constant vector lies in $C$. Equivalently the binary incidence
matrix with rows parts and columns $V$ cycles, with entries their
intersection sizes modulo two, is invertible.

Above a cycle of $P$, each $H$ cycle meets all its parts equally
often. Its indicator therefore has the same sum on every such part.
The part sums must be injective on the $H$-constant vectors by the
zero kernel just proved. Hence there is one $H$ cycle above that
$P$ cycle and the common part size $L$ is odd.

The cycle equalities for the full orders $\sigma,Y$ say that
$\rho^{-1}$ is a noncrossing prefix of both orders. In particular
on each part its order is the restriction of each full order.
Indeed equality in the transposition triangle inequality lets one
start with the full cycle and split cycles at each step on the way
to $\rho^{-1}$, preserving the induced orders. Since $H^2$ sends
$\sigma$ to $Y$ and permutes the parts, it commutes with $\rho$.

If a $P$ cycle has length $k$, the map $H^{2k}$ on any of its
parts is consequently a power of the local $\rho$ rotation.
It is a full cycle there, since $H^k$ is full there and $L$ is
odd. Now $H$ conjugates these full powers of consecutive local
rotations. It therefore sends each local rotation to a power of
the next rotation with exponent a unit modulo $L$. At $L=1$
use the unique trivial action.

## A tree from all the cuts at once

Set
$$
 \lambda=\sigma\rho,\qquad U=\rho^{-1}H^{-1},\qquad V=\lambda U,
 \qquad b=c(U),\quad p=c(P),\quad
 o=\#\operatorname{Orb}(\lambda,U).
$$
Each step of $U$ on the parts is $P^{-1}$. A joint orbit is a
union of $U$ cycles, so its part sums are constant on $P$ cycles.
The $o$ joint orbits are also disjoint unions of $V$ cycles.
Their columns in the binary incidence matrix, obtained by summing
those $V$ columns, are independent. Thus $o\le p$.

Make a bipartite graph on the $P$ cycles and the joint orbits with
one edge per $U$ cycle. Each such edge has well-defined ends since
its part sequence runs repeatedly around one $P$ cycle. This graph
is connected. Indeed two sites related by $\lambda$ are in one
joint orbit and two related by $\rho$ project to one $P$ cycle.
These steps generate the full order $\sigma$.

The permutation cycle inequality on the $o$ joint orbits gives
$$
 p+o-1\ \le\ b\ \le\ d+2o-c(\lambda)-c(V)=2o-1.
$$
Together with $o\le p$ this gives $p=o$, $b=2p-1$. The graph is a
tree and each joint orbit is a plane permutation pair $\lambda,U$
in the sense of equality in the cycle inequality.

## Reading the parts and their rotations

We encode up to simultaneous renaming first. A fixed numerical
$\rho,\sigma$ can afterwards be recovered by choosing the image of
one site in the full order $\sigma$, at cost at most $d$.

Root the tree at a joint orbit. At each joint node give the
anonymous plane pair $\lambda,U$ there with a marked site, using
[the plane case of the pair code](arbitrary-orders-in-the-four-block-mother.md#a-bound-by-the-transposition-length-of-the-square).
For a nonroot node choose the mark in its parent $U$ cycle.
Order all child edges by a deterministic traversal of this marked
pair. This identifies each incident tree edge with a specific
$U$ cycle. At each $P$ node we choose the order of the child
edges below. Such ordered trees use $O(b)$ bits by
parentheses. Node sizes cost a composition, and all plane pairs
together use $O(d)$ bits.

At a $P$ node let $k$ denote its cycle length and $L$ its part
size. Choose a base part $B$ in this cycle. Give $k$, and in each
incident $U$ cycle mark one site of $B$. Starting there, read
successive sites as belonging to $B,P^{-1}B,P^{-2}B,\ldots$
modulo $k$. This recovers the parts, $P$, and $L$. We next verify
that $U^k$ on $B$ is itself a rotation. In the expansion of $(\rho^{-1}H^{-1})^k$, move the
$H^{-1}$ factors to the right. Each conjugate of a part rotation
is a part rotation raised to a power. The remaining $H^{-k}$ on $B$
commutes with the full power $H^{2k}$ there and hence is a power
of $\rho|_B$. Consequently $U^k|_B=(\rho|_B)^r$ for some $r$ modulo
$L$.

Give $r$ and put $t=\gcd(r,L)$. There are exactly $t$ incident
$U$ cycles. Number the positions of $B$ in $\rho$ order from
$0$ to $L-1$, starting at a site of the parent $U$ cycle.
The incident cycles meet $B$ in residue classes modulo $t$.
Order the child edges by residues $1,\ldots,t-1$, and use the
site at position $j$ as the mark above for residue $j$, including
the parent at $j=0$. The decoder knows position $j+ar$ modulo
$L$ by applying $U^{ka}$ to that mark. This recovers $\rho|_B$
even when $U^k$ is the identity. In particular no extra permutation
of the incident cycles has to be sent.

For each successive pair of parts in $P^{-1}$ order record the
unit exponent taking the old rotation to a power of the new one
by conjugation under $U$. Inverting that exponent recovers the
next rotation. We now have $\rho$, $\sigma=\lambda\rho^{-1}$ and
$H=U^{-1}\rho^{-1}$.

Marks on $U$ cycles cost $O(d)$ bits in total since the lengths
sum to $d$. Recording $k,r$ and the exponents at a $P$ node takes
$O(kL)$ bits, summing to $O(d)$. This proves the bound.

[Checks of the rank, tree and reconstruction](verify_four_block_runs.py).
