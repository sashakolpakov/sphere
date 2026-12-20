# Direct four-letter walks for paired coset cycles

Use the two row potentials of the
[paired cycle equations](alternating-products-on-paired-coset-cycles.md).
Write $C=PRP^{-1}$, $L=RC$ and $D=RP$. Suppose $R,C$ act
transitively on $d$ cosets and $2c(R)+c(L)=d+2$. Write $A_i,B_i$
for two different letters on the $R$-cycle of $i$, and $F_i$
for one letter on its $L$-cycle. Take two vertices. The letters
$A,F$ run from left to right and $B$ from right to left.
Pin $F_o$ at the chosen origin $o$ as the single tree edge.
Use the $d$ walks
$$
                      F_i B_i F_{Di} A_i^{-1}.                   \tag{1}
$$
They impose exactly the squares on $x_i=F_i^{-1}A_i=B_iF_{Di}$.
In particular $W_i=x_{Ri}x_i^{-1}=F_{Ri}^{-1}F_i$.

Add one more walk per cycle of $P$, making its choice separately.
The words below start at any indicated site $i$ of that cycle.

* At every length one may use $F_{Ri} F_i^{-1}$, imposing $W_i=1$.
* At length $2r$ one may instead take the alternating product of
  $B_i,A_{Pi},B_{P^2i},A_{P^3i},\ldots$ through the whole cycle.
  Either parity of the alternating choice works. This imposes the
  product with $r$ shifts, since $x_{Ri}x_{Pi}=B_i A_{Pi}$.
* At length $2r+1$ take $F_i^{-1} A_i$ followed by $r$ pairs
  $B_{Pi} A_{P^2i}, B_{P^3i} A_{P^4i},\ldots$ for $r$ shifts.
  Replacing the initial two letters by $B_i F_{Pi}$ implements
  $r+1$ shifts.

These are the entire words. In particular an orbit with $W=1$
needs only two additional occurrences regardless of its length.

**Direct bound.** At fixed $d$ all rooted choices of $R,P$ and
these cycle rules giving the trivial group count at most
$$
                        K^d \sum_{j\le6d} S_{2j} .              \tag{2}
$$
Here simultaneous renaming acts also on the root and the cycle
rules. The constant $K$ is absolute. In particular the native
size for these rules is at most $12d$.

## Occurrence orders and their inverse

Number the ports of (1) by $0,1,2,3$ in displayed order.
At each end of an $A$ or $B$ letter use forward $R$ order on
its occurrences. At the two ends of each $F$ letter take the
same alternating list in forward $L^{-1}$ order. For name $j$
append port 0 of walk $j$ and then port 2 of walk $D^{-1}j$.
These are the same orders at both ends as required in the
[bipartite walk transfer](a-single-walk-group-in-the-three-layer-action.md).

On the left the turns join $A_i$ to $F_i$ and $B_i$ to $F_{Di}$.
On the right just exchange $A$ and $B$. At the left, the turns
and rotations have exactly one four-step circuit per $j$. Its
corners, meaning gaps between consecutive ports, are
$$
  A_j\ \text{after }j,\quad
  F_{Rj}\ \text{after port 0 at }Rj,\quad
  B_{P^{-1}j}\ \text{after }P^{-1}j,\quad
  F_j\ \text{before port 0 at }j.                               \tag{3}
$$
Indeed starting after $j$ on the first list one follows the turn
at $Rj$ to $F_{Rj}$, then port 2 of walk $P^{-1}j$ to $B$.
Its next turn at $RP^{-1}j$ goes to $F_{Lj}=F_j$. The successor
is port 0 of walk $j$, as claimed. This exhausts the $4d$ ports,
including repeated corner vertices. The circuits containing
consecutive corners around $A$ communicate by $R$, and around
$B$ by $C$. Thus the turns are connected. There are $2c(R)+c(L)
=d+2$ vertices and $2d$ links. This proves the plane equality
on both sides.

Use each added occurrence of $A_i$ or $B_i$ in the gap after
the old occurrence at $i$. Each occurrence of $F_i$ in an odd
product uses the gap just before port 0 of walk $i$, with the
subscript of $F$ interpreted literally. For the $W$ rule use
the two $F$ corners of (3) at $j=i$. The orders are consistent
at both ends. Consecutive $B_i A_{Pi}$ go across the opposite
$B,A$ corners on the left for $j=Pi$. A consecutive $A_i B_{Pi}$
does the same on the right. In the first odd rule the initial
$F_i^{-1}$ replaces one such passage by two adjacent-corner
links, one on each side for $j=i$. In the second odd rule the
letter $F_{Pi}$ does this for $j=Pi$. The $W$ rule alone uses
the opposite $F$ corners on each side. No other walk uses
these circuits, since each is indexed by a site on this
$P$-cycle. Each added link therefore splits one circuit.
This proves the turn requirement including singleton cycles.

The word length is at most $4d+2d$. Mark the base words,
their starts and directions, and the types and starts of added
words. First return to old ports recovers $R$ from $A$.
In the $F$ orders the successor of port 0 of walk $j$ identifies
walk $D^{-1}j$. This recovers $D$ and then $P$. Gaps read the
additional positions, including a choice of start on each
cycle if marked. Costs of directions, starts, and one origin
are exponential in $d$ since the product of positive lengths
is bounded by two to their sum. The walk transfer gives (2).

## Eliminating all but a linear number of breaks

The base rows have a short inverse even after eliminating most
of the $F$ letters. Retain the following indices.

* Keep $o$ and every index on a nonsingleton $L$-cycle.
* Keep the indices of singleton $F$ letters occurring in the
  additional walks.
* Keep one index on any $D$-cycle still missing the set.

If the number retained is $b$, then
$$
               b\le1+4c(R)+2c(P)+c(D).                         \tag{4}
$$
Indeed $d-c(L)=2c(R)-2$ and the nonsingleton cycles use at
most twice this many positions. Each extra row uses at most
two $F$ occurrences. Every discarded $F_j$ is distinct and has
only the two displayed occurrences in (1).

For each retained start $i$ take the list $i,Di,\ldots,D^{l-1}i$
up to but excluding the next retained position, with $l>0$.
Join the $l$ equations at the $l-1$ discarded letters by solving
$F_j=A_j F_{Dj}^{-1}B_j^{-1}$. The resulting word reads

* $F_i$ followed by the length-$l$ alternating list
  $B_i,A_{Di},B_{D^2i},\ldots$,
* then $F_{D^l i}^{(-1)^{l-1}}$ followed by the inverse of the
  length-$l$ alternating list $A_i,B_{Di},A_{D^2i},\ldots$.

The signs on the $A,B$ letters use their own directed conventions.
Each join merges two different walks, reversing one of them.
At both ends the deleted letter just suppresses a vertex of
degree two in the turn rotation. Both turn graphs stay connected
with the same cycles, and no order at the surviving letters
changes. Thus the walk transfer applies to the shortened system.
The extra walks are untouched.

**Reading the two lists.** Mark the letter types and which walks
are extra, with directions and the first $F$ at each joined walk.
The two lists now determine the original $A,B$ occurrence of
each base row by matching equal distances from the start and
end of that walk. In particular this matching needs no permutation
record. Read $R$ from the remaining $A$ rotations after ignoring
extra walks. The successive letters along a list specify $D$
except at the last index. At a retained $F$ the port 0 and port 2
orders after ignoring extra walks still give exactly these missing
successors as before. This recovers $P=R^{-1}D$. A choice of origin
costs $O(\log(2d))$ bits.

## Application to two opposite clocks

Use the [opposite orders](two-independent-orders-on-opposite-clocks.md)
with $n-1$ singleton steps. Keep their reset choices. At each positive
time choose one of its two orbits to have $W=1$ and give the other
its product with half the factors shifted. These choices still
give the trivial group. In the notation of that proof, the two
update rules follow from the squares and reset alone. On either
orbit $W=1$ forces $D_s=1$ since its positive starting letter is
updated on the right by $D_s$. The other orbit now imposes equality
of the two input values at 0 and $s$. Thus all updates are identities
and the reset and these equalities kill every letter. There are no
extra tests on the two numerical orders.

Here $d=2n^2$, $c(R)=2n$, $c(P)=3n-1$ and $c(D)=O(n)$.
For the last assertion initially exchange both signs of 0 at
the reset. On positive sites of time $s$, $D^2$ then acts as
$C_{s-1}^{-1} A_s$ in the clock notation. Away from times zero
and one these two cycles have supports covering the indices and
intersecting in at most three points. Every product orbit meets
the intersection, as iterating from a site exclusive to one
side follows that cycle to the intersection or goes straight
to the other side and then reaches it. The two exceptional times
have at most $n$ orbits apiece. Restoring the two fixed points
changes $c(D)$ by one. This proves (4) is $O(n)$.

Consequently there are only $O(n)$ letters, $O(n)$ walks and
$O(n)$ occurrences of $F$ after joining, with just two long lists
per joined walk. The old orders can be recovered with $O(n)$
bits of marks. In particular at each joined walk it suffices to
specify which of its two $F$ occurrences starts it, and none of
the additional walks requires an origin. Only the two permutations
of the clock are needed in the inverse. There are $(n-1)!^2$ inputs.
The retained lists can still have quadratic total length. To
transfer an unbounded rate it would suffice to reduce that length,
including auxiliary words, to $o(n\log n)$ while preserving the
orders on this family with an exponential marking cost in the
final size.

[Direct turn and two-list inverse checks](verify_direct_paired_walks.py)
