# Opposite combs and gaps between selected sites

Use the [installed factors and the two products](flipping-one-letter-on-the-preferred-path-in-the-free-mother.md#a-version-allowing-cancellation-between-the-two-products).
The following construction permits choosing many sites in each round.
At the root a single charge cancels across the two rows even when the
two separate products have unbounded lengths in the chosen basis.

## Data and price

Take two rows of sizes $m_L,m_R$, allowing either to be empty.
Number each row from $1$ to $m$, increasing towards the common
boundary. Each round choose a subset $S$ in each row. Write one
row's choice as
$$
                 m+1=i_0>i_1>\cdots>i_s .
$$
The sentinel $m+1$ is outside the row. For $1\le j\le s$ read the
current product $G_j$ on the open interval $(i_j,i_{j-1})$, in
increasing numerical order. No gap below the minimum is charged.
After the round replace each selected entry by a fresh one.
Take all the original and replacement entries across the two rows
as a free basis. Measure in any common free basis. Charge
$$
         B=\sum_{\text{all entries ever used}} |x|
                     +\sum_{\text{all gaps read}} |G_j|.            \tag{1}
$$
Within a round also choose **any shuffle** of the two decreasing
lists preserving each list's order. Write $s_L,s_R$ for their
sizes. With the sizes prescribed in every round, the full inventory
of records is
$$
    \prod_{\text{rounds}}
    \binom{m_L}{s_L}\binom{m_R}{s_R}\binom{s_L+s_R}{s_L}.
$$
The subset with $B\le b$ has size at most
$$
                 C^{b+1} \sum_{1\le j\le C(b+1)} S_{4j}             \tag{2}
$$
for an absolute constant $C$. Thus it suffices to beat every
exponential in (1) with the choices of subsets. An arbitrary
number of rounds can share the same initial rows.

## Construction

Place the left row in increasing order followed by its sentinel.
Next put the right sentinel and the right row in decreasing order.
Use the entry $x$ on the left and $x^{-1}$ on the right, so the
product of a gap in spatial order is $P=G_j$ or $P=G_j^{-1}$
respectively. Keep one vacant position. A move fills the vacancy
with a new factor, then deletes the factor at its destination.
Its intervening product is the spatial product strictly between
the two positions.

Equivalently the root's left child is a right spine, with each
off-spine leaf on the left, and the right child is its mirror
image. Initially both spines point to their sentinels. The root
points left. Its factor occupies the right sentinel. On changing
the active side, fill its current vacancy with a fresh root
factor and delete the previous root factor, thereby opening the
other side at its stored vacancy.

Follow the shuffle, changing sides exactly when needed. In a row,
the $j$-th move goes from $i_{j-1}$ to $i_j$. It flips the spine
vertex at $i_j$, still on the preferred path because all earlier
flips on that side were at larger indices. After the shuffle undo
the row moves in exact reverse shuffle order, changing sides as
needed. A reverse move goes from $i_j$ to $i_{j-1}$ and installs
the prescribed replacement entry at $i_j$ with the same sign
convention as above. End each round by making the left side active.
All positions in each open gap are untouched between its two
traversals, which both charge the same $|G_j|$.

## Cancellation at the root

Omit the root factor when looking at the rows. Let $X$ be the
product strictly to the right of the left vacancy within the
left side, and $Y$ the product strictly to the left of the right
vacancy within the right side, counting sentinels. Initially
$X=Y=1$. On a forward left move install $z=P^{-1} f$, where $f$
is a new letter. Then $X$ becomes $PzX=fX$. On a forward right
move install $z=gP^{-1}$ with $g$ new. Then $Y$ becomes
$YzP=Yg$. Reverse moves remove precisely these pushes. In particular
the replacement letters installed on the return do not enter the
two products. These formulas give a free basis for the installed
factors by triangular substitution, adjoining all the root factors
as independent letters.

The root always crosses $XY$. Within each round write $q_t=XY$
after the first $t$ forward moves and $q_0=1$. Take the noninitial
$q_t$ as free coordinates instead of the $f,g$ in this round.
Indeed at step $t$ one recovers
$$
 f=q_t q_{t-1}^{-1}\quad\text{on the left},\qquad
 g=q_{t-1}^{-1}q_t\quad\text{on the right}.
$$
The inverse uses the successive products $XY$. Every root move
therefore pays at most one, also on the reverse pass. For example
after $2r$ alternating moves starting on the left, $X$ has length
$2r-1$ and $Y$ has length $2r$ in this basis, yet $XY=q_{2r}$.

## Price and recovery

Use the [insertion and deletion test](inserting-and-deleting-free-factors-in-the-six-return-mother.md).
Let $s$ now count all forward moves in both rows over all rounds
and $u$ all root moves. Then $u\le 2s$, since in each nonempty
round the first and last row moves are on the same side and
the two middle moves are on the same side. The number of factors is
$$
                  n=m_L+m_R+1+2s+u.
$$
The sum of installed lengths is at most $B+2s+u+1$, by the
row formulae and the choice of $q_t$. The intervening products
cost at most $2B+u$. Insert initial factors from left to right
and end by deleting survivors from left to right. Initial and
final repositioning cost at most three times the inventory.
At a move the two prefix positions differ by the intervening
product and one endpoint factor, either the one inserted on a
move to the right or the one removed on a move to the left,
with inversion on the latter traversal. Each factor is paid for
at most twice in these terms. The total edit price is $O(B+1)$.

The matching of edit times recovers the record. Each initial
factor has a known vertex, including the root. Each subsequent
move consists of an insertion and a deletion matched to an earlier
named insertion. Assign the removed vertex to the new insertion.
The number of such moves is determined by $n$ and the initial
inventory. Omit root moves, group the rest by the prescribed
round sizes, and read the first half of each group. This gives
the subsets and their shuffle. Formula (2) follows by summing
the insertion and deletion bound over $n=O(b+1)$.

[Direct checks of the gap charges, cancellation, matching and recovery](verify_opposite_combs.py)
