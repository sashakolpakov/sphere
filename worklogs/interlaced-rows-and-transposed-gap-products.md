# Interlaced rows and transposed gap products

Take an $R$ by $J$ array $x$ of the ranks $1,\ldots,n$,
$n=RJ$, each used once. The rows increase and successive rows
interlace in the order
$$
        x_{r,j}<x_{r+1,j}<x_{r,j+1}.
$$
Use $x_{r,0}=-\infty$ and $x_{r,J+1}=+\infty$. The condition
includes $x_{r,J}<x_{r+1,J}$.

Give each site an independent free letter $w_{r,j}$. Products in
this note are in **increasing rank order** and all gaps are open.
Let $Q_{r,j}$ be the product of letters from rows $s<r$ between
$x_{r,j}$ and $x_{r,j+1}$, including the exterior gaps. Thus
$Q_{1,j}=Q_{r,J}=1$. In any common free basis charge
$$
         A=\sum_{r,j}|w_{r,j}|+\sum_{r,j}|Q_{r,j}|.                \tag{1}
$$
With $R,J$ fixed, the number of distinct arrays with $A\le b$
satisfies
$$
             \#\{x\}\le C^b\sum_{1\le l\le Cb} S_{4l}           \tag{2}
$$
for an absolute $C$. In particular a family with unbounded log
count per unit of (1) suffices for the superexponential bound.

Indeed use the [six-return insertion and deletion test](inserting-and-deleting-free-factors-in-the-six-return-mother.md).
Insert all factors in rank order. Delete whole rows in decreasing
$r$, each from left to right. The route from the start of the list
through a row and back to the start crosses each preceding-row gap
once on the way out. The product on the entire return is the
concatenation of these gap products, of length at most their total.
Walking out and back during insertion costs at most twice the letter
inventory. This gives edit price at most $3A$. The matching of times
reads the ranks in each row from the partners of the deletions.

## Which gaps switch roles

For $r<R$ split each $Q_{r,j}$ at $x_{r+1,j}$, using the same
older rows. Denote the two parts by
$$
      Q_{r,j}=D_{r,j} E_{r,j},\qquad D_{r,0}=D_{r,J}=1 .
$$
At $j=0$ put the whole product into $E_{r,0}$. The letters
of $D_{r,j}$ are exactly those in columns $k>j$ strictly between
$x_{r,j}$ and $x_{r+1,j}$. Indeed an older row in that interval
must use a column to the right. A column to the right in that
interval cannot be in row $r$ because $x_{r,j+1}>x_{r+1,j}$,
and cannot be in a later row either. These are precisely the
internal gaps when deleting columns in increasing order.

For $1\le j\le J$ the next-row gap from $x_{r+1,j-1}$ to
$x_{r+1,j}$ includes just one letter of row $r$, giving
$$
 \begin{aligned}
 Q_{r+1,j-1}&=E_{r,j-1} w_{r,j} D_{r,j}\\
            &=D_{r,j-1}^{-1} Q_{r,j-1} w_{r,j} D_{r,j}.          \tag{3}
 \end{aligned}
$$
This is an identity of words after free reduction. In particular
it holds in any group without commutativity.

The price of the column deletion test is
$$
 A'=\sum|w|+\sum_{r<R,\,j\ge1}|D_{r,j}|+\sum_{j=1}^J|T_j|,
$$
where $T_j$ is the product of ranks strictly after $x_{R,j}$.
All these ranks are in columns $>j$, and no such column precedes
$x_{1,j}$. Thus (2) also holds with $A'$ by the same deletion
argument, using the known increasing order in each column.
This records the boundary cost of transposition.

## Independent choices of coordinates

For every $r<R$ and $1\le j\le J$ one may choose either
$w_{r,j}$ or $Q_{r+1,j-1}$ as a free coordinate. More generally
write the freely reduced words in earlier coordinates as
$$
                 E_{r,j-1}=E_0 E_1,\qquad D_{r,j}=D_0 D_1
$$
with arbitrary cuts, and choose
$$
                         u_{r,j}=E_1 w_{r,j} D_0 .              \tag{4}
$$
One can therefore move the two sides independently. Keep
$u_{R,j}=w_{R,j}$. These substitutions are triangular in the row
index and give a basis. In it the two relevant words are
$$
          w_{r,j}=E_1^{-1}u_{r,j}D_0^{-1},\qquad
          Q_{r+1,j-1}=E_0 u_{r,j} D_1.
$$
Both are reduced since the new coordinate is absent on both
sides. Hence the **exact** price is
$$
           A=2n-J+
               \sum_{r<R,\,1\le j\le J}
                   (|E_{r,j-1}|+|D_{r,j}|).                    \tag{5}
$$
The cuts at a row can change only later summands. No coordinates
are spent on the row gaps at $j=J$, which are empty.

For instance taking every possible $Q$ as a coordinate gives
$$
              A\le 3n-2J+2\sum_{r<R,\,j\ge1}|D_{r,j}|          \tag{6}
$$
by $|E_{r,j-1}|\le |D_{r,j-1}|+|Q_{r,j-1}|$.
One additional basis change keeps the column boundary and the
extra inventory within $3J$.
Indeed
$T_j=Q_{R,j} w_{R,j+1}T_{j+1}$ for $j<J$ and $T_J=1$,
so the literal estimate by suffix lengths would be quadratic
in $J$. Instead, for the column test only, replace the final-row
coordinates by $T_0,\ldots,T_{J-1}$, with $T_0$ the entire word
and the same recursion at zero. This leaves every $Q,D,E$ above
unchanged in length, gives boundary cost $J-1$, and increases
the final inventory by at most $2J$. This is a second basis,
with no effect on (5) in the original one.

For a mixture, let $S$ be the sites $r<R$ at which the entire
next-row gap is chosen, with $w$ elsewhere. Measuring in that
basis, one also has
$$
 A\le 3n+
  2\sum_{\substack{r<R\\(r,j)\notin S}}|Q_{r+1,j-1}|+
  \sum_{(r,j)\in S}(|D_{r,j-1}|+|D_{r,j}|).                    \tag{7}
$$
Indeed all coordinate terms cost one. For each replaced letter
use (3) to pay the two indicated column gaps and one earlier
$Q$. Each earlier $Q$ is used at most once this way and either
costs one or is already in the sum over unselected sites.
Thus (7) only asks for the transposed charges touching a chosen
replacement. Formula (5) also permits cuts strictly inside the
two reduced words, at the same immediate charge.

[Noncommutative checks of the gaps, coordinate inverses and both deletion orders](verify_interlaced_gap_products.py)

## Attachment away from the endpoint path

There is an exact tree calculation for a larger class of changes of
basis. Give each site its own coordinate $u_{r,j}$ and allow
$$
             w_{r,j}=\lambda_{r,j}\,u_{r,j}\,\rho_{r,j},            \tag{8}
$$
where the flanking words are arbitrary words in the coordinates of
strictly earlier rows. Inverting an individual $u$ is immaterial.
The minimum of (1) in this class is the minimum of the tree price
below. This statement does not require that an optimal unrestricted
basis be triangular.

For each packet $Q_{r,j}$ store a finite tree with an ordered list
of terminals, one for every gap among its older letters, including
the two ends. The tree is the smallest subtree containing those
terminals. An empty packet has just one terminal. Start with all
packets empty at $r=1$.

* Split each list at the gap containing $x_{r+1,j}$, retaining
  the split terminal in both lists. At the left exterior gap use
  the first terminal, and at the right exterior gap use the last.
  Take the smallest subtrees on the two lists separately, with
  inherited distances. These pieces represent $D_{r,j}, E_{r,j}$
  in that order.
* For each $j=1,\ldots,J$ take separate copies of the pieces
  $E_{r,j-1},D_{r,j}$. Join **any vertex** $a$ in the first to
  **any vertex** $b$ in the second by a new edge. Concatenate
  their terminal lists in this order. This gives the next packet
  $Q_{r+1,j-1}$. The right exterior packet remains empty.

Sum over the $n-J$ joins. In each piece write $d$ for the distance
between its first and last terminals and $h$ for the distance from
its chosen attachment vertex to the path between those terminals.
The price is
$$
        2n-J+\sum_{\text{joins}}
                   (d_{\rm left}+d_{\rm right}
                      +2h_{\rm left}+2h_{\rm right}).            \tag{9}
$$
In particular an attachment at distance one from that path costs
two extra letters at this join. Its effect on later prices is
through the new terminal distances. The terminal order need not
follow a contour of the tree.

To prove this, work in the Cayley tree of the coordinates. The
terminals of a packet are its prefix values at the successive
letter boundaries, starting at the identity. The reduced length
of every consecutive part is the distance between its terminals.
Rebasing a piece at its first terminal is left translation, so
inherited distances are correct.

Given two pieces, take $\lambda$ to read the path from the last
terminal of the first piece to $a$, and $\rho$ the path from $b$
to the first terminal of the second piece. The fresh coordinate
in (8) joins the two copies by a single edge. All internal paths
use only earlier letters. In particular the fresh letter separates
the two pieces without folding any of their edges together. The
length of $w$ is one plus the two distances to the adjacent ends,
and the length of the next $Q$ is one plus the distances to the
other ends. The two distances within a piece sum to $d+2h$.
Final-row letters can each be a single coordinate since no later
query uses them. This gives (9) and realizes every construction.
Taking both attachments on the endpoint paths gives (4).

Conversely a choice (8) could attach outside a piece's terminal
subtree. We show by induction that these extra options cannot lower
the minimum. Keep all pairwise terminal distances at most their
values in that choice, initially equal. Splitting preserves this
inequality. For one piece let $r_i$ be the original distance from
terminal $i$ to the proposed attachment, wherever it lies. In
the new terminal subtree take the closed vertex balls of radii
$r_i$ about the corresponding terminals. Any two intersect since
the new distance is at most $r_i+r_j$. Pairwise intersecting
subtrees of a finite tree have a common vertex. Indeed root the
tree anywhere, choose the deepest among their nearest vertices
to the root, and use a point of intersection with each other
subtree to see that this chosen vertex belongs to it.

Attach at such a common vertex on each side. Every cross distance
is a sum of two attachment distances and one, hence cannot
increase. The same holds for the installed length and the next
packet length, proving the induction and the equality of minima.

[Checks of arbitrary attachments, the price and the projection into the terminal subtrees](verify_interlaced_tree_attachments.py)
