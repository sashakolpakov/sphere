# Compatible inverse rows at the original flag index

Use $\Gamma=A_4*_{C_3} S_3$ on $12N$ cosets with free restrictions
to both factors. Write $p=b^{-1}t$ in the
[flag generators](mother-group-permutation-coordinates.md).
There is a direct criterion at this index using only the first
returns of $p$ in the binary abelianization of the point stabilizer.
An inverse row can have arbitrarily large support.

Use the [ordered tree and its turns](a-quarter-bound-in-the-flag-mother.md#the-return-matrix).
There are $N+1$ unknown pairs of poles, with three ports at each
pole. Known turns pair all the ports. Each unknown pair aligns
the three ports of its two poles. Alternating turns and crossings
give the return circuits. Make a binary matrix with one row per
circuit and one column per unknown pair, counting visits modulo two.
The sphere condition gives full column rank. All the statements
below only use that rank. The $O(N)$ bits of the tree and local
frames suffice to recover the coset action up to renaming once the
pairs and their alignments are known.

## A criterion for simultaneous recovery

With $m$ pairs still unknown, erase known crossings from the circuits
by following turns through them. The new turns are known. The matrix
is restricted to the $m$ columns, dropping empty rows, and still
has rank $m$. Choose any square nonsingular row basis $H$. For
each column $j$ let
$$
            U_j=\{ i:(H^{-1})_{ji}=1\}.
$$
The labels $i$ here are basis circuits. Thus adding just their rows
over $U_j$ gives the unit at $j$.

A set $D$ of columns can be recovered together at cost $O(m)$
bits whenever the $U_j$ for $j\in D$ are **laminar**. This means
any two are disjoint or one contains the other. Neither $H$ nor
the sets $U_j$ have to be sent. In fact the following are equivalent.

1. These sets are laminar.
2. Group the basis circuits into classes, allowing a discarded
   class. This can be done so that after adding within each class
   and dropping the discarded row, the nonzero columns are exactly
   $D$ and are the binary incidence columns of a tree with the
   root row removed, one edge per column of $D$. The discarded
   class corresponds to the root and may be empty.

Indeed each $U_j$ is nonempty and the sets are distinct by
invertibility. In a laminar family make the parent of $j$ the
least proper superset, using a new root where none exists.
The class at $j$ is $U_j$ minus all its children. Its sum is
the unit at $j$ plus the units at the children. No such class
is empty. This gives exactly the tree, discarding the complement
of the union. Conversely summing the rows on one side of a tree
edge away from the root leaves the unit of that edge. The union
of their classes is exactly the corresponding $U_j$ by uniqueness
in the basis. These unions are laminar.

## Reading the tree without knowing its vertices

For the proof, give the ports of each retained circuit the colour
of its nonroot class. Mark all ports of the discarded class and
all nonbasis circuits as unused. These marks remove whole known
turns. At each pole join like colours in pairs locally until each
colour occurs at most once among free ports. Send these local
joins, leaving out the colours. At most three ports occur at a
pole. Both poles of column $j$ see the same parity vector, since
every crossing uses one port at each. Thus the only free ports
belong to $D$, with exactly one for each incident nonroot vertex
of the tree edge at each pole.

Replace the root by a separate blank leaf on every incident edge.
Each resulting tree has at most one blank leaf. Known turns and
local joins now pair free ports by paths of constant colour.
At a coloured leaf there are precisely two free ports of its colour,
one on each pole of its incident edge. Hence the path out of either
gives the unknown pair. More generally use **any** path between
true mates, supply the bounded alignment and contract that tree
edge. If both endpoints are coloured, join the two free ports
locally at each of the recovered poles. This shortens paths and
merges the two endpoint colours. If the edge touches a blank leaf,
its two poles each have a single free port, so the path just
disappears and we erase the blank leaf. Every remaining nonempty
tree still has a coloured leaf.

As in the [bypass lemma](bypassing-unknown-pairs-at-disjoint-cuts-in-the-modular-mother.md#a-version-using-arbitrary-groups-of-return-rows),
queue the paths in a fixed order and append each new path.
An inspection of a current path needs one bit to say whether
to take it. The encoder always takes a path between true mates.
A contraction creates at most two new paths, and a rejected
path cannot become a true mate path without changing. This
gives a linear bound including the indicators of unused ports.
In particular dense nested inverse rows can be read at the same
price as disjoint singletons.

## Counting at $12N$

Call one such operation a round. Take any sequence of nonempty
rounds, with $m_i$ unknowns just before round $i$. Let $d$ pairs
remain at the end. The number of unmarked inputs admitting
$$
                        \sum_i m_i\le L
$$
with at most $d$ pairs left is bounded by
$$
                           C^{N+L}d!.                            \tag{1}
$$
Indeed the decoder knows the remaining turns at each round and
can read the new marks at those turns. Round separators and
the stopping signal cost $O(N)$ bits. A final pairing costs
at most $2^{O(d)}d!$ including the alignments. The construction
uses the actual index $12N$ throughout.

For example, take one inverse and join two of its rows in a
graph if their supports intersect and neither contains the
other. If removing at most $d$ vertices makes this graph
$q$-colourable, there is a bound
$$
                       C^{(q+1)(N+1)}d! .
$$
Use the colour classes in separate copies of the original turn
system, so each is recovered even with every other pair unknown.
This is exponential for bounded $q$ and $d=O(N/\log(2N))$.
Alternatively one may change the row basis at each step.
A uniform positive fraction recoverable on every remaining
system down to that threshold also gives an exponential bound
by geometric summation in (1).

Conversely, for unbounded $\log S_N/N$, the minimum of
$(L+\log(1+d!))/(N+1)$ over these choices must be unbounded
on some sequence of actions. Full rank alone supplies individual
inverse rows. The simultaneous condition is the restriction.

[Checks of inverse supports, tree incidence and path recovery](verify_compatible_inverse_rows.py)
