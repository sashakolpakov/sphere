# Cycle rank for exchanges in all three columns

Use the [matched cycle and the two trees](positive-rows-on-a-matched-cycle-with-independent-letter-exchanges.md).
There are $d$ pairs of cells, $n=24d+1$ sites and $d$ exchanges in
disjoint rows. Both the row tree and the letter tree are required.
Write $\tau_j$ for the product of the $d_j$ exchanges in column $j$.
Products act rightmost first.

**Theorem.** In the two cycle counts $c(C')$ and $c(A'C')$ at least
$2d$ of the individual transpositions below merge cycles. Consequently
the coefficient equality requires **every** transposition in the
$c(A')$ count to split a cycle. Equality holds exactly when all these
splits occur and the other two counts use exactly $2d$ merges.

## The four transpositions per exchange

Set $Q=\alpha P^{-1}$, $A=P^3\alpha$, $C=Q^2P^{-1}$ and
$D=P\alpha P^{-1}$. The three counts in order are
$$
\begin{aligned}
 c(A')   &= c\big(\tau_1\tau_2 (P\tau_0\tau_1 P^{-1}) A\big),\\
 c(C')   &= c\big(\tau_1\tau_2 (Q\tau_0\tau_2 Q^{-1}) C\big),\\
 c(A'C') &= c\big(\tau_0\tau_1 (P\tau_0\tau_2 P^{-1}) D\big).
\end{aligned}                                                     \tag{1}
$$
Indeed $R_j=L_{j+1}^{-1}L_j$ (subscripts modulo three) becomes
$\tau_{j+1}R_j\tau_j$. The three counts are the cycle counts of
$R_0R_1^{-1},R_1R_2^{-1},R_0R_2^{-1}$ after this change, as seen
by naming rows by the first column. Initially $R_0=P$,
$R_1=QP^{-1}$ and $R_2=Q^{-1}$. Cyclically rotate the products and
conjugate the middle one by $Q$ to get (1).

Build a multigraph on the original cycles of $C$ and $D$ separately,
with one edge for each transposition in their two lines of (1).
Its endpoints are the cycles of the two sites exchanged. The number
of merges is at least the graph rank (vertices minus components).
Indeed an edge joining two components of the previously processed
edges necessarily merges cycles. Identifying vertices can only
decrease this lower bound.

## Local classes

Keep the following three $C$ cycles in each pair,
$$
 c_0=\{I_5,I_8,I_{11},J_8\},\quad
 c_1=\{I_6,J_9\},\quad c_2=\{I_{10},J_7\}.
$$
On their union $\mathcal R$, keep the $D$ cycles $d_x$ of the
individual sites $x$, with just $d_{I_8}=d_{J_8}$ coinciding.
These lists follow by applying $C^{-1}=P^2\alpha P\alpha$ and
$D=P\alpha P^{-1}$. Collapse all other cycles in both graphs
to one vertex $*$.

For a row $x$ put $X=[x\in\mathcal R]$, $Y=[Qx\in\mathcal R]$,
$Z=[Px\in\mathcal R]$, using the union over pairs. By the letter
table the row indicator is $X$ and the three indicators for a
letter involving $t$ are $Z,X,Y$ in that order. All positive
indicators refer to the same pair. The three bits are either all
zero or exactly two are one.

Here are the contacts of $x$ with the two graphs in (1), indexed by
the corresponding transposition positions. Write $C_x,D_x$ for
the retained classes, or $*$ outside.
$$
\begin{array}{c|ccc}
 j & \multicolumn{3}{c}{\text{contacts}}\\\hline
 0 & C_{Qx}&D_x&D_{Px}\\
 1 & C_x&D_x&\\
 2 & C_x&C_{Qx}&D_{Px}
\end{array}                                                      \tag{2}
$$
Call an endpoint active if its row or exchanged letter has positive
indicator. It then has **two distinct** retained contacts and all
other contacts are $*$. Otherwise every contact is $*$. If an
active endpoint has $X=0$, its unordered pair of retained contacts
determines its row even among all active endpoints in the same pair
of cells. For clarity the full table follows, abbreviating $d_{I_k}$
by $d_k$ and $d_{J_k}$ by $e_k$ ($e_8=d_8$). Each entry lists
the two contacts with $*$ omitted. The remaining rows are inactive.

| Row | $XYZ$ | Column 0 | Column 1 | Column 2 |
|---|---|---|---|---|
| $I_4$ | 011 | $c_1,d_5$ | — | $c_1,d_5$ |
| $I_5$ | 101 | $d_5,d_6$ | $c_0,d_5$ | $c_0,d_6$ |
| $I_6$ | 110 | $c_0,d_6$ | $c_1,d_6$ | $c_1,c_0$ |
| $I_7$ | 011 | $c_1,d_8$ | — | $c_1,d_8$ |
| $I_8$ | 110 | $c_2,d_8$ | $c_0,d_8$ | $c_0,c_2$ |
| $I_9$ | 011 | $c_0,d_{10}$ | — | $c_0,d_{10}$ |
| $I_{10}$ | 101 | $d_{10},d_{11}$ | $c_2,d_{10}$ | $c_2,d_{11}$ |
| $I_{11}$ | 110 | $c_2,d_{11}$ | $c_0,d_{11}$ | $c_0,c_2$ |
| $J_6$ | 011 | $c_0,e_7$ | — | $c_0,e_7$ |
| $J_7$ | 101 | $e_7,d_8$ | $c_2,e_7$ | $c_2,d_8$ |
| $J_8$ | 101 | $d_8,e_9$ | $c_0,d_8$ | $c_0,e_9$ |
| $J_9$ | 110 | $c_0,e_9$ | $c_1,e_9$ | $c_1,c_0$ |

## The rank proof

Make a second multigraph $J$ on the $d$ pairs and $*$, with one
edge per exchange. Use the actual pair at each active endpoint
and $*$ otherwise. Redirecting the endpoints with $X=0$ to $*$
gives the row tree. Each component away from $*$ must therefore
have at least as many edges as vertices, since every vertex needs
its own parent edge in that tree. The component at $*$ needs at
least its number of vertices minus one. The totals force equality.
Thus we have a tree at $*$ and unicyclic components elsewhere,
allowing loops and double edges.

On every tree branch, starting at $*$ or at the cycle, adjoining
a new pair gives at least two rank increments in the graph of
(2). Its two retained contacts are distinct new vertices joined to
old vertices or to $*$. It remains to start each unicyclic
component with rank at least twice the length of its cycle. Use
only the edges of this cycle, of length $k$.

At each exchange join corresponding positions in (2), ignoring
$*$ to $*$ loops. Both endpoints are active. If their sets of
retained positions agree, this gives two edges across the exchange.
Otherwise it gives one edge across and two edges to $*$, one
on each side. Let $b$ count the latter exchanges. We have $b\ge1$,
since otherwise $X$ agrees at both ends of every exchange and the
row tree would contain this cycle (an edge with $X=0$ at both ends
is itself impossible). In total there are $2k+b$ edges.

Detach the $2b$ ends at $*$ into separate leaves. All other degrees
are at most two. Any cycle in this detached graph follows the entire
cycle of $J$, because each contact class is used at most once at
each of its two incident ends. This includes a loop, where the two
ends are separate incidences. So there is at most one cycle, as
each of the $b$ exchanges has only one edge across. Reidentifying
the leaves adds at most $b$ dependencies, one per path with two
such leaves. Thus rank can fall below $2k$ only if there is a cycle
and all leaves pair off in paths.

In that event the cycle uses one contact at each end. The other
contacts run in segments between successive exchanges with a
detached leaf, including segments of length zero. Each segment
must connect its two leaves, since there is no other way out.
Thus at every pair on the cycle of $J$ both incident ends have the
same unordered pair of retained contacts. Some end has $X=0$,
since the row tree is acyclic. The uniqueness in the table would
then reuse its row, a contradiction. This proves the rank claim.

There are $4d$ transpositions across (1). The three original
counts already sum to $n+2$, so exactly $2d$ merges are necessary
and sufficient. The rank claim accounts for all of them in the
last two counts, proving the theorem.

## Recovering the records

For $k=d_0+d_2$ the number of passing records on the original
numbered sites is at most
$$
                         K^d (2d)^k                              \tag{3}
$$
with an absolute $K$. In particular this is exponential for
$k=O(d/\log d)$.

Name the cells along the full order $R=rM$ from cell zero. Store
the $I,J$ type of each cell. In the initial cycle $A$ there are
three lists of visits in this order, one per residue. In a visit to
$v$ use the sites of $v$ in that residue up through its unique
selected site, then those of $Mv$ strictly after the corresponding
selected site. This is just the jump at the transposition in
$P^3\alpha$. The next cell is $rMv$. The three lists start at cell
zero, in residue order $0,2,1$, with the extra site after the first
list. Indeed $P^3$ crosses the end of the numbered sites in just
these three ways. Thus all slots in the $A$ cycle, including their
local roles, are known without $M$.

Store the transpositions in the first line of (1) as chords on this
order. All split, so they are noncrossing. Each split partitions
the current cyclic subsequence into two intervals of that
subsequence, and induction inside the two parts proves the claim.
Each site has at most one raw and one $P$-shifted incidence.
Hence the graph costs only an exponential factor. For example cut
the order at its origin, store the opening and closing incidences
and read using a stack, closing before opening at a shared endpoint
and nesting incidences with the same opening or closing site.
Store the column, raw or shifted status, original row role, and
child or parent side of each incidence, rooting the row tree at
$*$. These marks have bounded alphabets.

At a raw slot for row $x$ read the name of its visit. At a shifted
slot $Px$ read its visit too, with this convention for an end of
cell. If $x$ has offset 11, take the preceding visit in the $R$
order from the cell containing $Px$ at offset zero, or the last
visit of the first list if $Px$ is the extra site. For $x$ in cell
$v$ this adjusted name is $Mv$ since $rv=R(Mv)$. Conversely $Px$ at such a cell end is the extra site exactly
when the adjusted name has successor zero under $R$. The extra
row itself and its successor are known separately.

The two names for $x,Px$ are **opposite members of one pair**
when $x\in\mathcal R$, and equal for all other ordinary rows.
Indeed a slot through the selected position uses the cell's own
visit, and a later slot uses its mate's visit. The changes between
successive offsets occur exactly at $I_5,I_6,I_8,I_{10},I_{11}$
and $J_7,J_8,J_9$, with the end convention above. The row role
specifies which name is which.

Each column 0 or 2 exchange supplies one chord. Its child row lies
in $\mathcal R$, so the incidence gives one name of that pair.
In chord order supply the missing mate at cost $2d$ each. For
column 1 there are two chords, raw and shifted. At a parent row
outside $\mathcal R$ the two parent slots can already be located
from either one by their equal names and the row role. At a parent
in a known pair the two slots can also be located. Following both
chords identifies the two names at the child. Repeating this
procedure reaches every pair by the row tree. Once $M$ is known,
$r=RM$ restores the original numbering and each marked chord
identifies its exchange. This proves (3). For linearly many
single-chord exchanges the missing mates still carry a factorial
scale cost in this estimate.

[Checks of (1), local classes, ranks and visit names](verify_mixed_column_exchange_rank.py)
