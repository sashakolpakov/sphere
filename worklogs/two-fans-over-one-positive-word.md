# Two fans over one positive word

A word on $m$ letters, using each twice positively, can register a
permutation before further equations are imposed. The construction
below has an exact two-sheet test for the [walk transfer](a-single-walk-group-in-the-three-layer-action.md).
We obtain exponential counts for two families of extra turns and
a genus bound for a third family. The general problem allows more
than the two fans considered here.

## The primary word and the two lists of turns

Use $m\ge2$ oriented loops $y_i$ at one vertex, $i$ modulo $m$.
Use letters from an arbitrary group, with products in traversal order.
Write $T i=i+1$. Take a permutation $\pi$ such that $T\pi^2$ is
a full cycle, composing rightmost first. For example every involution
works. Read the primary word
$$
                \prod_{i\text{ in } T\pi^2\text{ order}} y_i y_{\pi i}.
                                                               \tag{1}
$$
Its local graph is the cycle
$$
                    R=(a_0,b_0,a_1,b_1,\ldots,a_{m-1},b_{m-1}),
$$
where $a_i$ is the outgoing end of $y_i$ and $b_{\pi i}$ its incoming
end. Let $\tau$ exchange the two ends of each letter. Put
$g_{a_i}=y_i,\ g_{b_{\pi i}}=y_i^{-1}$.

At each end the primary occurrence in the first position of a
pair in (1) connects to the predecessor in $R$, and the second
to the successor. Indeed the turns after the two occurrences
of $y_i$ at $b_{\pi i}$ lead to $a_{\pi i}$ and $a_{T\pi i}$.
At $a_i$ they come from $b_{i-1}$ and $b_i$.

Insert two lists of slots at each end $u$, called plus and minus.
At $u$ use the cyclic order
$$
          \text{first},\quad +,\quad \text{second},\quad
                         \text{reversed }- .                  \tag{2}
$$
Identify the plus list of $u$ with the minus list of $\tau u$ in
the same order. Their corresponding slots are the two ends of a
new occurrence. This gives opposite cyclic orders at opposite ends
of the loop. In each of the two orders obtained by reading the
appropriate lists around $R$, pair the slots noncrossingly. These
pairs are the added turns, giving closed walks by alternating
occurrences and turns. The local graph stays connected and plane
since the two primary face cycles are split by noncrossing pairs.
Conversely, after fixing the primary cycle, planarity of a rotation
of this form requires exactly these conditions. Traversing a new
occurrence from a plus slot at $u$ reads $g_u$. Every added walk
has even length, since an occurrence changes the sign and a turn
preserves it.

### Why a cyclic group of order two suffices

Let $M$ be the total length of all the words including (1).
Sending every $y_i$ to the nonidentity element of $C_2$ is onto.
Take vertices $0,1$ and two arrows over each loop, one in each
direction. Lift every word once from each starting vertex, following
the arrows with their signs. Both lifts close. Each local graph is
the old graph. At each arrow the orders at its ends are opposite
by (2). Reverse all local orders at vertex 1 to get the same-order
convention for the bipartite walk transfer.

The lifted group is the kernel of the map to $C_2$. Indeed based
words of even parity lift uniquely to based closed walks, with free
cancellation respected. A conjugate of any relator lifts to a
conjugate along the lifted path of one of the two lifted relators,
and projection gives the converse. Pinning one edge is the based
graph presentation. Thus an exact $C_2$ downstairs gives a trivial
group upstairs and costs $4M$ tetrahedra.

The recovery loss in addition to the factor 48 in the transfer is
polynomial in $M$. Undo the reversal and choose the sheet exchange.
It is determined by the image of one occurrence with one end
specified. The exchange respects turns, transport to the opposite
end and cyclic successor in the restored orders. These operations
connect all occurrence ends because the two local graphs and the
underlying graph are connected. Thus there are at most $4M$
choices. In the quotient choose the directed primary word with
a starting occurrence, at most $2M$ choices. Its even and odd
positions recover the letter orientations, the two kinds of
primary occurrences and the pairing of ends. Choose $a_0$, at most
$m$ choices. The turn cycle now numbers the ends and recovers
$\pi$ and the two lists. In particular superexponentially many
passing data of this type would suffice.

## Fans and the induced permutation on individual slots

Choose a hub $h$ and a nonempty set of leaves $X$ among the other
ends. Each leaf $u$ has positive multiplicity $d_u$ in the plus list.
Use $D=\sum d_u$ slots at $h$ and none elsewhere. At plus pair every
leaf slot to a hub slot. At minus do the same with hub $\tau h$.
Noncrossing forces each pairing uniquely, in reverse order at the
hub.

Read the leaves in $R$ order immediately after $h$, and replace each
leaf by its consecutive slots. Do the same after $\tau h$ on the
minus side, naming the block at $\tau u$ by $u$. Number the $D$
positions in each list. Let $\lambda$ send each position to the
position of the same named slot in the other list. This is a
permutation by translations on intervals. All the extra words are
$$
                   \prod_{t\text{ in a }\lambda\text{-cycle}}
                            x_{u(t)},\qquad x_u=g_u g_h^{-1}, \tag{3}
$$
where $u(t)$ names the leaf at plus position $t$. Indeed the
occurrence starting there leads to minus position $\lambda t$.
The two reverse orders at the hubs then return to plus position
$\lambda t$, reading $g_h^{-1}$ on the way. Here $M=2m+2D$.

A pass requires rank $m-1$ on the letters over $\mathbb F_2$.
The primary word has zero binary row, and (3) always vanishes on
constant letter assignments. In particular every letter other
than the hub letter must occur among the leaves.

For example take $m=5$, $\pi=1$, $h=a_0$ and the leaves
$a_1,a_2,b_3,b_4$ with any positive multiplicities. The two lists
have identical block orders, so (3) gives
$y_1=y_2=y_0$ and $y_3=y_4=y_0^{-1}$. The primary word gives
$y_0^2=1$. This is an exact $C_2$ example.

## Uniform multiplicity on an arbitrary subset

**Theorem.** If the leaf multiplicities are all equal, the number
of data of total length $M$ passing even the binary test is
$\exp(O(M))$. Binary rank $m-1$ in this class implies that the group
is cyclic. Its exact order can be checked by integer sums.

For the proof put $E=X\cup\{h\}$. The order-preserving bijection
$F:E\to\tau E$ beginning with $h\mapsto\tau h$ is determined by
these two subsets and hubs alone. Uniform multiplicity gives
identical copies of the leaf permutation $F^{-1}\tau$. Write
$\lambda_0=F^{-1}\tau$ on $E$, adding the fixed point $h$.
Its extra one-term word $x_h=1$ is harmless. Put $\tau_0=\tau$ on
$E\cap\tau E$ and let it fix the remaining positions of $E$.

Use the cycles of $\lambda_0$ as vertices. Each two-cycle of
$\tau_0$ gives an edge between the two containing vertices and
each fixed point gives a single incident end. These objects
correspond bijectively to the letters since all are present.
After subtracting the hub value from each binary letter, the
matrix in (3) is the binary incidence matrix with the hub column
omitted. The omitted column is the only one incident to the row
$\{h\}$, so rank $m-1$ is equivalent to independence of **all**
the incidence columns.

Equivalently, each connected component is a tree with at most
one single end. Indeed a circuit, or a path between two single
ends with both ends included, gives a dependence. Conversely
eliminate at tree leaves, rooting at the single end when present.

The same tree elimination works in arbitrary groups. Put $t=g_h$.
Root each component as above and eliminate paired letters from
the leaves inwards, solving for a letter that occurs just once
in the current row. The vertex $\{h\}$ uses $x_h=1$ and gives
no equation for the hub. If the hub has two ends in $E$, regard
$\{h\}$ as an already removed leaf, keeping its letter $t$
in the adjacent row. If it is single, ignore its isolated vertex.
Every other letter becomes an integral power of $t$, including
the single end at a root if present. The remaining root equations
and (1) give powers of $t$. Their exponents have gcd equal to the
order, taking gcd zero to mean infinite order. In particular the
exact test is gcd two.

For counting, consider
$$
                           f=\lambda_0\tau_0 .
$$
On every nonsingle position $f=F^{-1}$, a known arrow. On each
tree component $f$ has one cycle. This follows also from the
permutation Euler inequality
$$
 c(\lambda_0)+c(\tau_0)+c(f)\le |E|+2o,
$$
where $o$ counts joint orbits. The first two counts sum to
$|E|+o$ for the stated trees. Thus every cycle of $f$ contains at
most one single position. The partial permutation on nonsingle
sources determines $f$ uniquely, by closing each open path on
itself, including isolated positions.

On each known $f$-cycle the matching with possible fixed points
$\tau_0$ is noncrossing. Indeed the Euler equality just obtained
on that orbit says precisely that $\tau_0$ lies on a transposition
geodesic from the identity to the full cycle $f$. Equivalently,
successively cutting the cycle by those disjoint transpositions
increases the cycle count at every step. Thus there are only
exponentially many choices for $\tau_0$. Finally
$\lambda_0=f\tau_0$ and $\tau=F\lambda_0$ on $E$ recover all
letters and hence $\pi$. The subsets, hub positions and common
multiplicity cost $O(M)$ bits, as claimed.

## Variable multiplicities

Write $p=|X|$, and let $E_*$ be the $p$ last slots of the blocks
in plus order. Let $\beta$ be first return of $\lambda$ to $E_*$,
using the block names. We first prove the general necessary condition
$$
                             c(\beta)\ge m-1.                  \tag{4}
$$

For a binary assignment of independent $x_u$, the equations (3)
hold exactly when there are slot potentials $z_t$ with
$x_{u(t)}=z_{\lambda t}-z_t$. Use the full horizontal successor
$H$ of the $D$ slots and put $b_t=z_{Ht}-z_t$. The required
constancy on each block is $b_{\lambda t}=b_t$ off $E_*$, since
$\lambda Ht=H\lambda t$ there. Conversely these equalities on
the differences ensure constancy.

If $q$ cycles of $\lambda$ miss $E_*$, erasing the arrows from
$E_*$ leaves $q$ cycles and $p$ paths. This gives $p+q$ free
difference values before imposing $\sum b_t=0$. Restoring the
additive constant gives at least $p+q$ admissible potentials.
The kernel of the map to $x$ has dimension $c(\lambda)$. Thus
the solution dimension for independent $x$ is at least
$p+q-c(\lambda)=p-c(\beta)$. The rows of (3) therefore have
rank at most $c(\beta)$ even before identifying the two orientations
of each letter. This proves (4).

### One end per letter

Suppose $E=X\cup\{h\}$ uses just one end per letter. Then $p=m-1$,
and (4) forces every $\lambda$-cycle to have at most one block end.
Along each such cycle all but at most one step commute with $H$.
The images under $H$ of that entire cycle must consequently
lie in a single $\lambda$-cycle. Since $H$ is transitive, its
induced action on these cycles is one cycle. Their sizes are
nondecreasing along it and therefore equal. The images under $H$
run around the target cycle in order, so the final step commutes
as well.

It follows that $\lambda$ is a rotation of the slot order. Thus
the two block orders agree up to cyclic shift. Recording the
occupied positions on the two sides, the hubs, this shift and
the multiplicities recovers all data in $O(M)$ bits, even with
unbounded multiplicities.

### All ends present

Suppose $E$ is all $2m$ ends. Let $U,V$ be the two cyclic orders
on the $p=2m-1$ leaf names before expansion, and put $\kappa=V^{-1}U$.
Then
$$
         c(\kappa)\le3,\qquad c(\beta)=c(\beta\kappa).           \tag{5}
$$
In particular for $o$ joint orbits of $\beta,\kappa$ the permutation
genus is at most two, in the precise sense
$$
         0\le p+2o-c(\beta)-c(\kappa)-c(\beta\kappa)\le4.       \tag{6}
$$

Indeed before deleting $h$ the two orders are $R,\tau R\tau$.
The product $\tau R^{-1}\tau R$ acts by
$\pi^{-1}T^{-1}\pi^{-1}$ on $a$ indices and $\pi^2 T$ on $b$
indices. Both are full by (1). Skipping the hub while keeping it
as a fixed point changes each order by one transposition. Thus
the product has at most four cycles, one of which is the hub.

Extend $\kappa$ to the slots by acting only on $E_*$ and fixing
all others, denoting the result by $\widehat\kappa$. Then
$$
                    H^{-1}\lambda H=\lambda\widehat\kappa.
$$
Off $E_*$ this is block translation. At the last slot of $u$,
the first slot of $Uu$ is sent to the first slot of that same
block in minus order. Its predecessor is the last slot of
$V^{-1}Uu$ there. First return on the right is $\beta\kappa$,
and cycles disjoint from $E_*$ are unchanged. This proves (5).
Apply the permutation Euler inequality and use (4) and
$o\le c(\kappa)$ to obtain (6).

The last assertion bounds the genus of a pair of permutations.
It does not count how the cycles on the slots are identified by
$H$, which is still needed to bound all weighted fans. The
[checker](verify_two_fans.py) checks the rotations, lift, group,
recovery and return identities in examples.
