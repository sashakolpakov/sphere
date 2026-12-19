# Solving small active components in the flag mother

Use the [flag disagreement notation](disagreement-cycles-of-extensions-in-the-flag-mother.md)
and [incidence graph $J$](incidence-rank-after-flag-disagreements.md).
We count conjugacy classes of transitive index-$12N$ actions of
$\Gamma=A_4*_{C_3}S_3$ with free restrictions to both factors.
The only rank assumption is binary surjectivity of the return
matrix onto $Z_1(Q)$. We use rightmost-first composition.

Fix a positive integer $D$. Start with a connected spanning set
$I_*$ of edges of $P$, of cycle rank $k_*$. Close it under the
two-slot rule to get $I$. In the active row graph $Q_0$ omit
isolated vertices. An active packet has degree four (type $A$)
or two (type $B$). Call a component large if it contains **more
than $D$ packets of type $A$**. Write $A_{\mathrm{large}}$ for the number of
type $A$ packets in large components and $q_{\mathrm{large}}$ for the number
of large components. There is no limit on the number of type
$B$ packets in a small component.

**Bound.** For any family in which each action admits such an
$I_*$ satisfying
$$
                 k_*+\beta(J)+A_{\mathrm{large}}+q_{\mathrm{large}}\le h ,
$$
the number of conjugacy classes is at most
$$
                         2^{O((D+1)N)} h! .                    \tag{1}
$$
In fact one may replace $\beta(J)$ by the minimum number of
class vertices whose removal leaves $J$ a forest. The
[incidence inequality](incidence-rank-after-flag-disagreements.md)
gives $\beta(J)\le k_*-r_I$. In particular for a spanning tree
the argument of the factorial is at most
$(1+1/(D+1))A_{\mathrm{large}}$. With fixed $D$ the bound is exponential if
$k_*+A_{\mathrm{large}}=O(N/\log(2+N))$. This includes families with linearly
many missed packets spread across small components.

## The class matrix

Fix the numbered $b,t$ action and put
$$
            u=ab,\qquad v=at,\qquad p=b^{-1}t=uv .
$$
The raw labels are edges of $P$. Each consists of two $p$-cycles
whose reverse cyclic pairing is specified by a single $u$-pair.
A row is an $S_3$ packet. Its three slots are read from either
of its two $a$-orbits as the three $u$ steps of $(ub^{-1})^3$.
Each such step goes between the two $p$-cycles of its raw label.

After closure, a binary row has one slot in $I$ and links the
two other labels by an edge of $L$. The components of $L$ are
the classes. An active row has all three slots outside $I$.
Define $W$ over $\mathbb F_2$ with active rows and one column
per class, counting its slots with multiplicity. This matrix
has independent columns. Indeed assign the class coordinates
to the raw labels outside $I$ and zero on $I$. The result
vanishes under the full return matrix on every inactive row.
If it also vanishes on the active rows, it is a cut of $P$
vanishing on a connected spanning set, hence zero.

Each column of $W$ is a circulation on $Q_0$. A component $C$
with $a_C$ packets of type $A$ has cycle rank $a_C+1$, by
summing degrees. Thus its block of rows has rank at most
$a_C+1$. Every occurrence of a class in such a block gives an
adjacency in $J$, even when an even multiplicity cancels in $W$.
Indeed the alternating circuit through that occurrence visits
the active component and has the given class.

## Assigning the unknown classes

Supply one pairing in each class of a set $S$ whose deletion
leaves $J$ a forest. One may take the class endpoints of all
edges outside a spanning forest, so $|S|\le\beta(J)$. From
the remaining columns choose a nonsingular square minor using
active rows. Match its columns bijectively to its rows using
a nonzero determinant term. A class belongs to the component
containing its matched row. Each component $C$ owns at most
$a_C+1$ classes since its chosen rows are independent.

Draw an arrow from $C$ to a different component $C'$ when a
class owned by $C$ occurs in one of the chosen rows of $C'$.
Use actual occurrences, including those of even multiplicity.
The arrows have no directed cycle. A simple directed cycle
would lift to an alternating cycle in the remaining $J$ by
inserting a class realising each arrow. The inserted classes
are distinct because they have different owners.

Consequently, in a topological order of the components the
minor is block lower triangular, with square diagonal blocks.
Each diagonal block is invertible. Supply one pairing for
each class owned by a large component, at cost at most
$A_{\mathrm{large}}+q_{\mathrm{large}}$ such specifications. In the indicated order each
small component can solve its own classes using its diagonal
block. What needs proof is that this linear algebra gives
actual pairings without transmitting the minor, the classes,
or the ordering.

## Literal paths for a small block

Suppose that $C$ owns $s>0$ classes, $s\le D+1$. To recover
one of them, take the binary sum of at most $s$ chosen rows of
$C$ giving its unit coordinate on the diagonal block. Make a
separate copy of a walk $b^{-1},u,b^{-1},u,b^{-1},u$ for each
row in the sum, closed because $a^3=1$. Keep every $u$ step
whose label is outside the owned classes. Such a step uses a
previously known pairing in the indicated order. Among the
remaining occurrences designate one of the target class.
Pair all the others within classes, as their parities permit.

For each such pair with raw labels $e,f$ take a simple path
in $L$ from $e$ to $f$, empty if they coincide. Take the
binary sum of these paths. Its boundary is the vector of
parities of the paired occurrences at the raw labels. Add
one copy of the binary row walk of each surviving edge.
Keep the $u$ step in $I$ in each additional walk. Its two
other steps use the two labels at the ends of that edge.
Now after setting aside the designated occurrence, **every
raw label has even multiplicity** among the steps still
to be dealt with.

Remove all the unknown $u$ steps, leaving the two ends of the
designated occurrence loose. On each $p$-cycle independently
pair the remaining freed ends in consecutive cyclic order and
join each pair by the intervening power of $p$. The number
of such ends is even because each removed step had one end
on each cycle of its raw label. The pairings on opposite
cycles need not use the same pairs of occurrences. The graph
of copied walk positions has two loose ends, those of the
designated step, and all other positions have degree two.
The path between the ends reads a literal word in
$b^{\pm1},p^{\pm1}$ and already known $u$ steps. Its endpoint
is the true $u$-mate of its start. It gives a pairing for one
raw label of the target class.

Let $m_C$ be the sum of the lengths of all $p$-cycles of raw
labels in classes owned by $C$. Each row is used at most
once in any one witness. The $u$ steps in these walks are
distinct as occurrences since their output names are in
distinct $a$-orbits or distinct positions of one orbit.
Each added binary row uses two such outputs in the owned
classes, so there are at most $m_C/2$ added rows. There
are at most $s\le m_C$ original rows in the sum. Consecutive
pairing uses at most the length of each $p$-cycle in total,
including when some names coincide. Thus each witness has
length $O(m_C)$ and the $s$ witnesses together cost
$O(s m_C)$. Charges are disjoint between owners since a
known external pairing is used as a single $u$ step.
In particular $\sum_C m_C\le12N$.

## Reading the record

The [initial tree record](disagreement-cycles-of-extensions-in-the-flag-mother.md)
names $b,t$ and all pairings on a spanning tree in $I_*$
in $O(N)$ bits. Use the paired-cycle bitmap and offsets of
that record for the other $k_*$ edges of $I_*$, the classes
of $S$, and the large-component specifications. With $s_0$
extra pairings the number of possibilities is at most
$2^{O(N)}s_0!$, where $s_0\le h$. Mark the path starts for
the small blocks by a bitmap on the names and give the
delimited literal words in start order. The starts are
distinct since they belong to different target classes.

The receiver repeatedly performs the following scans.

* A known value of $u$ determines the two paired $p$-cycles
  completely, by $u^2=1$ and $upu=p^{-1}$.
* Scan the cyclic shifts of the six-step word $(ub^{-1})^3$
  omitting a final $u$, from all names. If the other five
  steps are available, the last $u$ is forced by closure.
  Each cyclic shift is an identity on all names. This scan
  performs the two-slot rule, including propagation throughout
  an $L$ class once any one of its raw labels is paired.
* Try each marked path whose mate is missing. If all requested
  $u$ steps are known, install the pair given by the path.

Every successful scan uses only true steps, by induction.
The order proved above guarantees progress whenever something
remains unresolved. In particular the binary row links used
in a literal path require no guessing of an uninstalled
$u$-pair. The receiver need not know $Q_0$, $L$, $J$ or any
determinant choices. These records recover $u$, hence $a$,
proving (1).

## Mass-weighted form and smaller diagonal blocks

More generally choose $S$ of classes to supply and take a
nonsingular minor on the other class columns. Partition the
matched row-column pairs of any nonzero determinant term into
ordered blocks. Require that every actual occurrence in a chosen
row belongs to $S$, to an earlier block or to the same block.
For example, draw an arrow from the pair owning a class to
each pair whose row uses the class. The strongly connected
components in topological order always meet the requirement.
One must include edges of this graph for even occurrences too.

Each diagonal block is again invertible by triangularity.
Let $d_i$ be its order and $m_i$ the sum of the $p$-cycle
lengths of the raw labels in its assigned classes. Choose
any set $U$ of blocks for which to transmit all pairings
of representatives, one per class. For each input put
$$
       h_0=k_*+|S|+\sum_{i\in U}d_i,\qquad
       B_0=\sum_{i\notin U}m_i d_i .
$$
If the choices can be made with $h_0\le h$ and $B_0\le B$
throughout a family, its conjugacy-class count is at most
$$
                        2^{O(N+B)}h! .                          \tag{2}
$$
Indeed the witness argument used $O(m_i)$ steps per assigned
class and needed only the stated occurrence condition for
external pairings. The same scans apply to these blocks.
In (1) the remaining blocks have $d_i\le D+1$ and
$\sum_i m_i\le12N$. Formula (2) also allows unbounded block
orders with $B=O(N)$, or a subdivision of a single large
active component into smaller diagonal blocks.

The estimate can still charge a linear number of pairings
when one large active component contains most of the missed
packets. It gives no universal exponential bound in that case.
