# Recovering an involution by queries along known paths

Use the [free involution comparison](one-free-involution-in-the-flag-mother.md)
in the flag mother $\Gamma=A_4*_{C_3} S_3$ and
[erase the redundant pairs](balancing-the-free-involution-by-erasing-a-tree.md).
On $2q$ sites fix $A,B$, write $a=c(A), b=c(B)$ and assume
$a+b=q+2$. Vary the perfect matching $C$. Each of $(A,C)$ and
$(B,C)$ is transitive with cycle sum $2q+2$. At a site $i$ write
$a_i,b_i$ for the two cycle letters. The required group test is
that in every group the equations
$$
                         a_i b_i=a_{Ci} b_{Ci}                    \tag{1}
$$
force separate constancy. The counting result below does not
need compatibility of $A,B$.

## A bound using both trees

Colour the pairs of $C$ red and blue so the red pairs give a
spanning tree $T_A$ on the $A$ cycles and the blue pairs a
spanning tree $T_B$ on the $B$ cycles. Such a colouring always
exists at full binary rank. Pin one letter of each kind and
expand the determinant of (1) additively modulo two along the
$a-1$ rows of the first kind, using one column per equation.
A nonzero term selects two invertible reduced incidence matrices,
hence two trees.

For each red pair draw dependencies to **all** edges on the
$T_B$ path between the $B$ cycles at its two sites. For blue
interchange the colours. Paths can be empty. Suppose deletion of
$k$ pairs from this directed dependency graph makes it acyclic.
Then the number of matching actions admitting such a colouring
and deletion of at most $K$ pairs is at most
$$
                             C_0^q(2q)^K.                         \tag{2}
$$
Here $C_0$ is absolute. In particular $K=O(q/\log(2q))$ gives
an exponential bound. Neither the trees nor the dependency
lists nor their order are given to the decoder.

At $K=0$ this covers precisely the following elementary proof
of (1). Whenever the two $b$ letters are already identified,
identify the two $a$ letters, and conversely. Continue until
there is one class of each kind. In fact a successful run
needs exactly $q$ mergers, so every equation is used once.
Colour by the kind of merger. Each opposite path is already
present at the time of the merger. Conversely a dependency-first
order gives this calculation by cancellation in arbitrary groups.

The essential fact used to count these actions is the next
combinatorial lemma. It allows an arbitrarily long prerequisite
path and arbitrarily many uses of the same edge.

## Local labels for a noncrossing matching

Let $T$ be a tree in cyclic orders with $m$ vertices of degree
three and all other vertices leaves. A designated subset of leaves
is paired without interlacing in the cyclic order around the tree.
There are labels on the vertices, using $O(m+1)$ bits **in total**,
with the following property.

> For two designated leaves, given just their path, the local
> port orders on the path and the labels there, one can decide
> whether they are paired. No names, sizes or labels of any
> branches off the path are needed.

The case with no trivalent vertex is immediate. Otherwise route
each pair along its unique path. The load of an edge is the
number of routes using it. At a trivalent vertex with ports
$1,2,3$, let $n_{ij}=n_{ji}$ count routes using ports $i,j$.
The load on port $i$ is the sum of its two turn counts.

With all three counts known the ordered connections are unique.
For example, list at each port the strands in the order of
their leaves in the corresponding branch around the tree.
In cyclic order $i,j,k$, the last $n_{ij}$ on $i$ connect
to the first $n_{ij}$ on $j$ in reverse order. Indeed these
three branch lists are consecutive intervals, and any other
order would give interlacing. Across an edge the two lists
correspond in reverse order by the same rule on its two sides.
This also proves consistency when branches contain pairs
entirely internal to them, since their endpoints are omitted
from the lists.

### Storing two turns at each vertex

Root the tree at a leaf. At each trivalent vertex $v$ mark
the smaller of the two child branches by number of leaves,
breaking ties arbitrarily. Call this port light and the other
two ports large. Store the two counts involving the light port,
whose sum is $t_v$. Write $x_v$ for the remaining count between
the two large ports. Their loads therefore have the form
$x_v+p_v$ and $x_v+q_v$, with $p_v+q_v=t_v$ known.

If the smaller branch has $s_v$ leaves, then $t_v\le s_v$.
The total cost of the two counts is linear, since
$$
                  \sum_v \log_2(2+s_v)=O(m+1).
$$
Charge $\log_2(2+s_v)/s_v$ to each leaf of this branch.
Along any one leaf's path toward the root the charged sizes
at least double, giving bounded total per leaf.

### Sampling the third turn

Link trivalent vertices when the joining edge is large at
both ends. This gives disjoint paths, including singletons.
Number each path consecutively from one in either direction.
At vertex $v$ of index $j$ let $r_v$ be the exponent of two
in $j$ and put
$$
          w_v=1+t_v,\qquad
          B_v=16\max\{w_v^2,4^{r_v}\}.
$$
Store $r_v$ and either the exact $x_v$ if $x_v\le B_v$ or an
overflow mark. This again costs $O(m+1)$ bits. Indeed the sum
of $r_v$ on a path of length $l$ in vertices is
$\sum_{h\ge1}\lfloor l/2^h\rfloor\le l$. The counts can all
use self-delimiting binary codes, with a bit for overflow.

### Answering a path query

Cut the queried list of trivalent vertices at every edge light
at either end. Each resulting interval $I$ is consecutive on
one of the numbered paths. At a link inside it, equality of
the two loads determines $x_{v'}-x_v$ from the stored counts.
If even one $x_v$ is known on $I$, all are known. A boundary
edge of known load incident to a large port also suffices.
This applies to a leaf edge, or an edge light on the other
side of the cut. Its load is respectively the designated-leaf
indicator or the stored light count there.

In the remaining case, both boundary ports of $I$ are light
on the inside and all its samples overflow. Put
$W=\sum_{v\in I}w_v$ and $l=|I|$. Some index on this interval
is divisible by $2^{\lfloor\log_2 l\rfloor}$. Thus
$$
     \max_I B_v\ \ge\ 16\max\{(\max_I w_v)^2,l^2/4\}
                        \ \ge\ 8W .
$$
The differences of $x$ along the interval sum in absolute
value to at most $2\sum_I t_v$, since each step costs at most
$t_v+t_{v'}$. Consequently every $x_v>6W$.

In this case substitute any values with the prescribed differences
and minimum $6W$. They give exactly the same connections between
the boundary ports. To see this, start a strand at the entering
light port. If it takes the required first large edge it is within
$t_v$ positions of the end next to the light branch. Follow its
rank from that end, reversing the choice of end when an ordered
list is reversed. At a straight passage through a vertex, at most
$t_v$ positions are removed or added at the two ends by the
light turns. Whether it turns out at the tracked end and its
new rank there depend only on these known counts. Its rank from
the tracked end stays at most $W$, so it never reaches a turn
at the far end. The same test determines the exit rank at the
last light port if it exits there. An interval of one vertex
cannot have two distinct light ports. This proves the assertion
without needing the true large loads.

At each cut the load is known from its light end. Thus the
interval tests compose, including the reversal across each cut.
The strand from the first leaf reaches the second precisely when
the pair is present. All labels required for this calculation
are on the queried path.

## Recovering the matching

Give the colour at each site, marking also the two sites of
each deleted pair. Send just the partners on the deleted sites.
The cost is at most an absolute exponential times $(2q)^K$.

Consider $A$ and temporarily use just the transpositions in
$T_A$, fixing all blue sites. Right multiplication of $A$ by
these transpositions joins cycles at every step and gives one
cycle. This is the tree contour, seen by splicing the vertex
lists at each transposition. The $b-1$ remaining pairs must
increase the cycle count to $q+2-a=b$, so all split, in any
order. Putting any two first shows the blue pairs are noncrossing
on that contour.

Attach a leaf at each blue site and keep the red slots for the
tree edges. Expand a vertex with $h$ slots into a path of $h$
trivalent vertices, one per slot, in list order with a spare
leaf at either end of the path. The local cyclic orders put the
slots on one side in their original order. The spare leaves are
unpaired. The starting point can be the least site of that cycle.
All these vertices, their orders and any leaf attachments are
known from $A$ and the colours alone. Only the links at red
slots are missing. Give the labels of the lemma on this expanded
tree in the known vertex order. Repeat on the $B$ side with the
colours exchanged. Both trees together have $O(q)$ vertices.

Install the deleted pairs, each as a tree edge on its own side.
For two blue sites whose $A$ cycles are already connected in
the installed red forest, the entire expanded path between their
leaves is known. This follows from uniqueness of paths in the
final tree. Use the lemma and install the pair on the $B$ side
if the test is positive. Do the symmetric test for red pairs.
Repeat to exhaustion in any deterministic scanning order.

Every installation is correct. If an edge is still missing at
termination, choose one with no missing prerequisites, possible
by the assumed deletion condition. Its two endpoints passed a
query, a contradiction. Thus the record determines $C$, proving
(2). In particular, a superexponential construction in this
mother would require more than $O(q/\log(2q))$ deletions for
**every** choice of the two trees on its high-count part.

[Checks of the labels and the two-tree decoder](verify_path_queries.py).

## A full-rank pass without an initial identification

In the [balanced involution test](balancing-the-free-involution-by-erasing-a-tree.md)
take
$$
\begin{aligned}
 A&=(0\,1\,2\,3)(4\,5\,6)(7\,8\,9)(10\,11),\\
 B&=(0\,6)(1\,7\,11\,5)(2\,9)(3\,4\,10\,8),\\
 C&=(0\,4)(1\,9)(2\,10)(3\,11)(5\,8)(6\,7).
\end{aligned}
$$
All three pairs act transitively by inspection, and
$c(AB^{-1}),c(AC),c(BC)$ are $6,4,4$, respectively. Number the
cycles of each of $A,B$ in displayed order from zero and pin
$x_0=y_0=1$. The six equations are
$$
 1=x_1y_3,\quad y_1=x_2y_2,\quad y_2=x_3y_3,\quad
 y_3=x_3y_1,\quad x_1y_1=x_2y_3,\quad x_1=x_2y_1.
$$
The last two give $y_3=y_1^2$. Thus
$x_1=y_1^{-2},x_2=y_1^{-3},x_3=y_1,y_2=y_1^3$, and the second
equation gives $y_1=1$ in every group. In particular the binary
rank is full. Yet no pair shares either coordinate and all twelve
ordered products are distinct as formal labels. Thus repeatedly
identifying one coordinate when the other already agrees cannot
even begin.

Take arbitrarily many disjoint copies. At each step join a new
copy by right multiplying both $A$ and $B$ by the transposition
of its site zero and the original site zero. Leave $C$ alone.
This merges the two root cycles on each side, preserving balance.
It leaves $AB^{-1}$ unchanged and joins one pair of cycles in each
of $AC,BC$, since the transposition conjugated by $C$ crosses
the two components. Each pair remains transitive since the joined
cycles keep all former orbit connections. Thus all three cycle
equalities hold. With the common roots pinned the equations still
separate by copy. Even closing equalities of the ordered products
transitively gives no initial identification of individual letters.
The only repeated product is the common root product, and all its
mates have disjoint nonroot coordinates across copies.

Each spanning tree restricts to a spanning tree on every copy,
since copies meet only at their common root. All opposite paths
stay within their copy. With no possible initial identification,
each copy contains a directed cycle. Thus every tree choice needs
at least one deletion per copy. This shows why (2) on its own
does not give the unrestricted exponential bound.
