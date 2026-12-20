# A grid of copies in the walk mother

Take two finite sets $I,J$ of sizes $m,n\ge 2$. Choose one cyclic
order $\rho_i$ of $J$ for each row $i$ and one cyclic order $\tau_j$
of $I$ for each column $j$. Choose positive duplication factors $a,b$.

The construction below exposes $2a$ charts per row and $2b$ per
column. Each chart has a common face incident to every opposite
signed copy, in the prescribed expanded order or its reverse.
Before further walks the pinned group is exactly that of the complete
bipartite graph on $I,J$, free of rank $(m-1)(n-1)$. Every further
walk reads on that graph simply by forgetting copies and signs.
This gives a test using arbitrary nonabelian groups. The cost of
exposing the charts is at most $24abmn$ occurrences.

## Orders and primary squares

Use the [arbitrary walk transfer](a-single-walk-group-in-the-three-layer-action.md#arbitrary-words-and-triangles),
with opposite cyclic orders at the two ends of an edge. Use the
complete bipartite graph on signed copies $A_r^\pm,B_c^\pm$, where
$$
       r=(i,k),\quad 1\le k\le a,\qquad
       c=(j,l),\quad 1\le l\le b .
$$
Write $\widehat\rho_i,\widehat\tau_j$ for the expanded cycles, replacing
each entry by its copies in increasing order. Put $T_r$ equal to
the cycle on signed columns that lists $c^+,c^-$ successively for
$c$ in $\widehat\rho_i$ order. In subscripts a signed column $x$
denotes its vertex $B_x$.

The prescribed primary cycles at the graph vertices are as follows.

| Vertex | Cycle on the opposite ends |
|---|---|
| $A_r^+$ | $T_r$ |
| $A_r^-$ | $T_r^{-1}$ |
| $B_c^+$ | $r^+,r^-$ successively for $r$ in $\widehat\tau_j^{-1}$ order |
| $B_c^-$ | $r^-,r^+$ successively for $r$ in $\widehat\tau_j$ order |

Take the walks which follow these successors on arrival. With
$s=\widehat\tau_j r$ and $d=\widehat\rho_i c$, they are exactly
the following two squares per $(r,c)$.
$$
 \begin{aligned}
     &A_r^+\ B_c^-\ A_s^-\ B_c^+,\\
     &A_r^+\ B_d^+\ A_r^-\ B_c^- .
 \end{aligned}                                                   \tag{1}
$$
Indeed all turns in the displayed directions are successors, and
the two types exhaust the two possible arriving signs at $A_r^+$.
Each directed edge is used once. At each chart the primary turns
form a polygon with two faces.

## The two lists of further turns

For every signed column $x$ put $y=T_r x$. On the first side
use every square
$$
                  A_r^+\ B_x\ A_r^-\ B_y .                       \tag{2}
$$
On the second side use the union of the following lists.

* For $r=(i,k)$ with $k<a$ put $s=(i,k+1)$. For every $x$ use
  $A_r^+\ B_x\ A_s^-\ B_{T_r x}$.
* For $c=(j,l)$ with $l<b$ put $d=(j,l+1)$. For every $r$ use
  $A_r^+\ B_c^-\ A_{\widehat\tau_j r}^-\ B_d^+$.

Call these the row and column bridges. When both rules give the
same square use it once, with both marks. Keep all coincidences
with (1) or (2) as separate occurrences. In particular some row
bridges have the same edge set as primary squares.

Here are explicit cyclic orders of occurrences. At a local vertex
of a primary polygon write $p_-,p_+$ for the two primary turns to
its predecessor and successor. At the $A$ ends use
$$
                  p_-,\ D_-,D_+,\ p_+,\ H_+,H_-                 \tag{3}
$$
where $D$ is a turn from (2), $H$ a bridge turn, and subscripts
again refer to the local predecessor and successor. Skip absent
$H$ turns. There is at most one bridge turn towards each neighbour
at such an end. In fact row bridges provide both directions at
every participating signed row and a simultaneous column bridge
already occurs among them. At a signed row without row bridges,
the column bridges are disjoint pairs of neighbours. At every
$B$ end use the opposite order of the very same occurrences.

To check (3), the two primary turns exchange roles at the opposite
end of each graph edge. Thus each side stays in its own interval.
At $A$ all added turns join neighbours of the polygon, with the
two intervals ordered towards the corresponding neighbours.
At $B$ the first side consists of two parallel turns for each
adjacent pair $r^+,r^-$. Their orders are opposite at the two
ends since the two $A$ polygons have opposite directions.

On the second side at $B_c^\pm$ the only possible pairs are
$$
                     r^+,\quad (\widehat\tau_j r)^- .
$$
These are disjoint pairs of neighbours, in opposite directions
at the two signs. For $k<a$ the two row bridges from the preceding
and following slots give parallel turns with opposite orders, again
by the reversed $A$ cycles. The column rule adds no third turn,
since it selects one of those very bridges whenever it applies.
For $k=a$ at most one column bridge occurs at a given signed
column, since a minus slot starts a column bridge and a plus
slot ends one. This checks also the corners at which the two rules
meet. The inserts on either side can therefore be made by successive
face splittings and preserve the connected plane test.

On the second side at every chart, between the turns to the successor
and those to the predecessor, a gap remains at each primary vertex.
If one set of turns is absent, take the gap up to the bounding
primary turn. These gaps all lie on one face in primary order up
to reversal. Indeed every insertion used only a pair of neighbours,
possibly with parallel turns. This leaves all the indicated gaps
on the central face. In particular one can prescribe additional
walks using these gaps alone. Assign actual signed copies at their
vertices, keep opposite orders of the new slots at opposite ends
of each actual edge, and check noncrossing of the additional turns
in the indicated face at each chart. This suffices even if several
walks project to the same edge or word.

## Exact quotient

Orient every edge from $A$ to $B$. Give it a group label and multiply
in traversal order. Use vertex coordinate changes, or equivalently
pin a spanning tree. For (2) the ratios
$$
                x_{r^+,u} x_{r^-,u}^{-1}
$$
are independent of the signed column $u$. Use the row changes to
make the two signs equal. The second line of (1) now holds. Its
first line makes $x_{r,c^-}^{-1}x_{r,c^+}$ independent of $r$,
since $\widehat\tau_j$ is a full cycle. Use column changes to make
the signs equal.

For consecutive column copies $c,d$ the column bridges now make
$x_{r,c}^{-1}x_{r,d}$ independent of $r$, by the same cycle.
Coordinate changes along each list of copies equate these labels.
For consecutive row copies $r,s$ the row bridges make
$x_{r,u}x_{s,u}^{-1}$ independent of $u$ by the full cycle $T_r$.
Equate the row copies in turn. The coincident bridges may be used
in both deductions since their equations hold throughout.

Only the labels $p_{ij}$ remain. Any assignment to them lifts by
copying, and every row or column coordinate change preserving the
equalities is common on the corresponding copies. The reductions
work with a single fixed base vertex. This proves the asserted
group and the rule for reading further words. In particular a
square on rows $i,h$ and columns $j,l$ imposes exactly
$$
                  p_{ij}p_{hj}^{-1}=p_{il}p_{hl}^{-1}.
$$

## Cost and recovery

There are $2abmn$ primary squares and $2abmn$ first-side squares.
The bridges number
$$
         2(a-1)bmn+a(b-1)mn-(a-1)(b-1)mn
                =(2ab-b-1)mn .
$$
Thus the exact initial cost is $4(6ab-b-1)mn$ occurrences.
With $t$ further occurrences the transfer uses
$4\bigl(4(6ab-b-1)mn+t\bigr)$ tetrahedra when the final group is
trivial.

To recover the data, mark the two classes, signs, primary walk
types, first-side walks and both kinds of bridges, with both marks
on a common bridge. Distinguish the extra walks. These marks cost
only a constant number of bits per occurrence. The first-side
walks recover row sign pairs and the first line of (1) recovers
column sign pairs. The row and column bridges give consecutive
unsigned copies in their respective lists. Signs on the row bridges
point from the earlier row copy to the later one, and the column
bridges go from the minus column to the next plus column. Reading
the primary polygons with one direction mark per chart gives the
two expanded orders. Thus the original orders and further walks
are recovered up to renaming $I,J$. Any further data to be counted
must of course also be readable. The [checker](verify_walk_grid_copies.py)
tests the rotation and gap assertions, the bridge intersections,
the pinned binary rank, and a nonabelian assignment.
