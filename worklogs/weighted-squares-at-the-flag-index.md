# Choose the most expensive squares to omit in the flag mother

Take the [two tables at the original index](cayley_rows.md) for a
subgroup of $\Gamma=A_4*_{C_3}S_3$ of index $12N$ with free
restrictions to both factors. We count up to simultaneous
conjugacy. Write $n=N+1$. Assume that the first returns of
$b^{-1}t$ normally generate the point stabilizer, using the
[mother generators](mother-group-permutation-coordinates.md).
Below $t$ denotes the spliced involution of the two tables.

The first table on $6n$ surviving darts knows $T,t,R=Tt$, the
second knows $R,m$. Each costs $O(n)$ bits. We seek their
alignment, preserving $R$. In aligned coordinates put
$$
                    C=T^{-1}m,\qquad mTm=T^{-1}.
$$
There are $v$ joint orbits of $R,m$. In the second table keep
the $v-1$ marked links $i\mapsto Ci$ from the tree of letters
in the two-table construction. Pin one dart across the tables.

Use the following connected bipartite multigraph $X$, the
[incidence graph of the residual actions](two-permutation-actions-on-the-residual-flags.md#a-common-integral-circulation-lattice).

* One vertex class consists of the $n$ orbits of $T,m$, the
  other of the $n+v-1$ orbits of $t,C$.
* Each of the $3n$ pairs $[i]_C$ joins its two containing orbits.
  Its square is the cyclic list
  $$
                        i,\ Ti,\ mTi,\ mi .
  $$
  Starting at $Ci=mTi$ gives the same square. The four darts
  are distinct though their $R$ cycles need not be.

Connectivity follows from transitivity of $T,t$. For the second
vertex count, $tC=R^{-1}m$ is the first return of $Q$ and every
original cycle survives. The cycles come in pairs exchanged by $C$.
The original-index count gives $n+v-1$ such pairs. In particular
$\beta(X)=n+2-v$, where $\beta$ denotes binary cycle rank.
The cost argument only needs the orbit description of $X$.

## A bound involving ordinary permutations of the rotation cycles

Let $a$ number the cycles of $R$ bijectively from $1$ to $c(R)$,
writing $a_i$ for the number at dart $i$. For a square $e$ let
$\delta_e$ be the largest minus the smallest number on its four
darts. Write $X_j$ for the spanning subgraph on the edges with
$\delta_e\ge 2^j$. Put
$$
       B(a)=\sum_{j\ge0}\beta(X_j)
            +\sum_{i\mapsto Ci\ {\rm marked}}\!
                          \log_2(1+|a_{mi}-a_{Ci}|).             \tag{1}
$$

**Theorem.** Over any family of passing subgroups the log count
is at most
$$
            O\left(n+\max_{\rm inputs}
                        \min_{\rm trees,\ marks,\ a} B(a)\right).       \tag{2}
$$
Use any of the admissible packet trees and letter trees, with
their links as above. No numbering or chronology is included
in the record. For (2), full binary first-return rank alone
suffices, as explained below.

Equivalently, the first term in (1) is the exact minimum over
spanning trees $F$ of $X$ of
$$
              \sum_{e\notin F}\lceil\log_2(1+\delta_e)\rceil .    \tag{3}
$$
Indeed a tree meets each $X_j$ in a forest. Greedy insertion
in order of decreasing $\delta_e$, skipping edges that would
close a cycle, gives a maximal forest in every $X_j$
simultaneously. Exactly $\beta(X_j)$ edges there are left out.
Sum over thresholds. Thus even many large differences cost no
extra bits if their squares form a forest. For $v=1$ the
second sum in (1) is empty.

## A deletion test valid in every group

For elements $d_i$ of any group constant on $R$ cycles put
$g_i=d_{mi}d_i^{-1}$. Impose
$$
                           g_i=g_{Ti}                             \tag{4}
$$
only on edges outside a spanning tree of $X$.
Both representatives of $[i]_C$ give the same condition
because $g_{mi}=g_i^{-1}$ and $TC=m$.

At a vertex of the first class any two incident equations
imply the third by equality around a triple. At a vertex of
the second class put $w_i=d_{Ti}^{-1}d_i$. Then
$w_{ti}=w_i^{-1}$ by $R=Tt$, and (4) says
$w_{Ci}=w_i^{-1}$. Thus on the alternating cycle of $t,C$
one missing inversion follows from all the others. Peeling
leaves of the omitted tree gives all of (4).

Now $g_i$ is a letter at each $T$ port, inverted on its opposite
port. Since $g_i=d_{R^{-1}mi}d_i^{-1}$, the products of $g_i^{-1}$
in order around $R^{-1}m$ telescope. These are the first-return
relations. Normal generation gives $g_i=1$. Hence $d$ is constant
on each orbit of $R,m$. For additive binary labels full return
rank gives the same conclusion.

## Recording only retained comparisons

Give the darts labels $x_i$ in an arbitrary group, at first
constant on $R$ cycles. Write the following on both tables.

1. Mark the retained squares by their roles at all four corners.
   Each dart is in just two squares and the roles distinguish
   the two incident $T$ steps. For each square choose a starting
   representative $i$ and supply the **same** tuple at all
   four corners, ordered using the representative. Its entries
   denote
   $$
       q_i=x_i^{-1}x_{Ti},\quad
       b_i=x_{mi}^{-1}x_{mTi},\quad
       p_i=x_{mi}^{-1}x_i,\quad p_{Ti}=x_{mTi}^{-1}x_{Ti}.       \tag{5}
   $$
   Three entries suffice since $b_i p_{Ti} q_i^{-1}=p_i$.
   A tuple consists of literal symbols. Their interpretation can
   be private to the input, provided the same entry always has
   the same value within that input. Unknown endpoints are never
   used as symbol names for free.
2. At each marked link $i\mapsto Ci$ in the second table, mark
   $mi$ in both tables with the increment $x_{mi}^{-1}x_{Ci}$,
   for the $T^{-1}$ step. The second table specifies both $mi$
   and $Ci$.


Compare two passing alignments with identical records, using
the first to identify the two tables. The second takes the
first table to the second by $h$ commuting with $R$. Thus its
triple permutation there is $T'=hTh^{-1}$. In the group of
the first input put
$$
             y_i=x_{h^{-1}i},\qquad d_i=y_i x_i^{-1}.
$$
Consider a retained square **of the second input** starting at $i$.
Its other darts are $T'i,mT'i,mi$. The labels in (5), interpreted
in the first group, give
$$
 y_{T'i}=y_i q_i,\quad y_{mT'i}=y_{mi} b_i,\quad
 x_{mi}^{-1}x_i=p_i,\quad x_{mT'i}^{-1}x_{T'i}=p_{Ti}.
$$
Here the subscripts in (5) refer to the tuple at the starting
corner of the first input. In detail, take the first two readings
from the first table at the preimages of $i,mi$ and the last two
from the second table at $i,T'i$. In the second input the four
tuples have identical literal entries. Thus even when the four
corners come from different squares of the first input, all
four readings use the same interpreted tuple. Consequently
$$
    d_{mT'i}d_{T'i}^{-1}
       = y_{mi} b_i p_{Ti} q_i^{-1} y_i^{-1}
       = y_{mi} p_i y_i^{-1}=d_{mi}d_i^{-1}.
$$
This is (4) for the second input. The omitted edges form a
tree for that input, so the deletion test applies. On a marked
link the same $T^{-1}$ increment from $mi$ to $Ci$ is used by
$x$ and $y$, since $T'^{-1}mi=Ci$ there. Thus $d_{Ci}=d_{mi}$.
The links join all components and the pin makes $d=1$ everywhere.

For (2) take the additive integers and $x_i=a_i$. A signed
self-delimiting code for each entry of (5) costs
$O(1+\log(1+\delta_e))$ bits. Repetition at four corners of
both tables costs only a constant factor. The link costs are
as in (1) plus $O(n)$. Use the tree giving (3). With full binary
rank the same integer conclusion follows since the first-return
matrix has full rank over the rationals. Alternatively divide
a nonzero integer solution by its common power of two before
reducing. Any other alignment fixes the first numbering, hence
fixes every $R$ cycle setwise. The product of the possible
rotations is at most $2^{6n}$. This proves the theorem.

For general group labels one can allow variation inside an
$R$ cycle by also giving $x_i^{-1}x_{Ri}$ at each dart of both
tables. Then $d$ is still constant on $R$ cycles. As in
[conditional layers](cayley_rows.md#conditional-layers-and-collision-costs),
the construction can be repeated using earlier labels and the
entire $R$ strings already preserved. Even the omitted tree
can change if the new corner marks are charged.

The remaining unrestricted question for this bound is whether
one can make (1) linear for every passing action. The identity
(3) optimizes the tree for a given numbering, without assuming
that such a numbering always exists.

[Checks of the incidence ranks, greedy weights and comparison equations](verify_weighted_flag_squares.py)
