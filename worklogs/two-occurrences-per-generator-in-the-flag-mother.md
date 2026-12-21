# Two occurrences per generator in the flag mother

Consider the transitive coset action of
$$
 \Gamma=A_4*_{C_3}S_3
   =\langle a,b,t\mid a^3=b^3=(ab)^2=t^2=(at)^2=1\rangle
$$
at index $12N$, free on both factors. Let $H$ be a point
stabilizer and $R_H$ the normal closure in $H$ of the first
returns of $p=b^{-1}t$. Assume
$$
                 (H/R_H)_{\rm ab}\otimes\mathbb Q=0.
$$
In particular $H=R_H$ suffices. We give a test for counting
conjugacy classes using several successive partitions of the
same fixed Schreier data. The reduction to two occurrences works
at the original index for every such action, including when the
number of returns up to inversion equals the free rank of $H$.

## A signed graph on the returns

Use the [free basis of the flag stabilizer](a-quarter-bound-in-the-flag-mother.md#the-return-matrix).
Recall the construction. Put $u=ab$, $v=at$, so $uv=p$.
Choose a spanning tree on the $A_4$ orbits using the $S_3$ orbits
as edges. The tree and local frames have $\exp(O(N))$ choices.
Splicing the $u$ steps through the tree $v$ steps leaves a fixed
matching $X$ on the slots at $2g$ sites, where $g=N+1$.
The sites are remaining $a$-cycles and have three slots each.
Choose one source and one target in each unknown pair and number
their slots compatibly with $v$. This costs $O(g)$ bits on the
named sites. The only unknown is a bijection between the shores.

A row is one generator of $H$, hence one matched source and
target. A column is an alternating circuit of $X$ and the three
crossings per row. These are the first returns up to inversion.
Orient each circuit. The slot occurrence $(i,j)$ contributes
$\epsilon_{ij}e_{q(i,j)}$ to row $i$, where $q(i,j)$ is its
circuit and the sign is positive for a source-to-target step.
The sum of the three contributions gives row $i$ of the return
matrix $M$, of row rank $g$.

**Selection.** One can retain exactly two occurrences in every
row so that their signed sums alone have row rank $g$.
Indeed choose a nonsingular $g$-column minor. Sum the determinants
of the same minor over all $3^g$ patterns of omission.
By multilinearity this gives $2^g$ times the original determinant.
The argument even works when two occurrences in the same row
cancel before selection.

Write $0$ for the omitted slot, $1,2$ for the retained slots.
On the circuits draw an edge $i$ between $q(i,1)$ and $q(i,2)$,
keeping both incidence signs. Call the resulting graph $T$.
Every component is a tree or has a unique cycle. Indeed the
retained rows on each component are independent. After removing
leaves in a component with a cycle, its signed cycle matrix is
nonsingular. This includes a loop with two equal signs and cycles
of length two. Mark on each site whether its row lies **on** a
cycle. All these marks and slot numbers cost $O(g)$ bits.
Orient each tree towards a root and each unique cycle cyclically
with its other edges pointing towards it. Order slots 1 and 2 as
tail and head. Thus each vertex is the tail of at most one row.
There is no need to give the graph $T$ or any circuit names.

## Comparing two bijections

Fix a reference bijection and a competitor with the same records.
In particular the selection for the **competitor** must have
full rank. Take any partition of the sites respected by both
bijections, meaning each site and its mate lie in the same part.
Assign arbitrary symbols to the reference circuits and read
them at the three slots of each site as $(z_0,z_1,z_2)$.
These data are constant along $X$. Require in each part that

1. $z_0$ is constant.
2. $z_1$ determines $z_2$. No injectivity is required off cycles.
3. On parts marked cyclic this function is injective and preserves a
   common comparison of distinct symbols. That is, choose
   $\sigma(x,y)=-\sigma(y,x)\in\{1,-1\}$ for distinct symbols,
   and require $\sigma(z_1,z'_1)=\sigma(z_2,z'_2)$ whenever
   $z_1\ne z'_1$ in the part.

The comparison is private to the reference. A linear order
works, but transitivity is unnecessary.

**Claim.** The competitor preserves all three symbols at every
site. Hence the joint tuple gives a free refinement of the partition.

Call a competitor crossing bad if the two symbols differ. A bad
head implies a bad tail on that row, by condition 2. Each competitor
circuit has either zero bad crossings or at least two, since exactly
one change cannot close a word. Let $k$ be the number of bad tails.
They lie on $k$ distinct competitor circuits by the orientation.
Each must have at least one bad head, since omitted slots always
agree. There are at most $k$ bad heads in total. Thus each such
circuit has exactly one bad head and every bad tail has its head
bad too. These rows form directed cycles of the competitor's $T$.

For a bad row $i$ take $s_i$ to be the comparison of source and
target symbols in slot 1. Slot 2 gives the same value by condition 3.
On traversing a participating circuit, its two changes have
opposite comparisons since they are $x$ to $y$ and $y$ to $x$.
In the direction of traversal each contributes $\epsilon_{ij}s_i$,
using the **competitor's** signs. Put $s_i=0$ elsewhere.
We have a left kernel vector of the selected matrix. Its row
independence proves the claim.

## Counting with repeated refinements

Give each generator a colour, recorded at both its sites, and take
these colours together with the cycle marks as the initial partition.
Let $h$ be the empirical entropy in bits of the colours on the $g$
rows. There are at most $2^{2gh+O(g)}$ records for this step,
renumbering colours in order of decreasing frequency. Indeed a
composition of $g$ specifies the multiplicities, and each shore
has at most $2^{gh}$ arrangements.

The claim can be repeated with new symbols and comparisons for the
reference, as often as desired. The parts at each step are common
to all competitors in the record, since the preceding claim applies
to each one. One may use several selections, each with its own
slot numbering and cycle marks, at cost $O(g)$ per selection.
For a bounded number of selections, let $B$ run over the final
parts and let $n_B$ count their sources. The resulting bound on
the number of conjugacy classes in any family is
$$
 \log_2 \#\{[H]\}
   \le O(N)+\max_H\min\left(2gh+\sum_B\log_2(n_B!)\right).       \tag{1}
$$
Minimize over certificates on that action. To see the maximum
and minimum in this order, choose a minimizing certificate per
action. Group the records by the colour composition and the
bounded-cost marks. For each exact record choose one reference
in its fibre. The whole fibre has at most $\prod_B n_B!$ possible
bijections by the claim for this reference. Multiplying by the
number of records for that composition and summing proves (1).
The alphabets, comparisons, intermediate partitions and even
the number of rounds are never transmitted.

One way to find the symbols is to start with distinct letters on
the returns. Identify the slot-0 letters within each part, then
fold the directed edges from slot 1 to slot 2 within each part.
Whenever two tails agree, identify the heads. Make the reverse
inference only for parts marked cyclic.
Iterate to stability. The resulting equivalence is the least one
satisfying conditions 1 and 2 and injectivity on cyclic parts.
The additional test on those parts is consistency of sign
equations on ordered pairs of
distinct classes, including reversal. If it passes, refine the
site partition and repeat. If it fails one can try a coarser
equivalence, or use another selection. A failed test gives no
lower bound.

## A bound from overlap alone

Here is a one-round consequence with no search over alphabets.
Give all isolated vertices of $T$ one common symbol and all
other vertices distinct symbols. Write $h_0$ for the empirical
entropy of the slot-0 symbols. Only returns used **both** at slot
0 and in the retained graph need individual symbols. Then
$$
 \log_2\#\{[H]\}\le O(N)+2g\max_H\min h_0.                       \tag{2}
$$

Colour each row by its slot-0 symbol. The tail identifies the
row, so condition 2 holds regardless of indegree. Order the vertices
of each cycle consecutively in cyclic order, concatenating the
cycles in any order. Mark the last edge of each cycle at both
sites and separate these edges from the others. On cyclic parts
the map now preserves order, including on the part of last edges.
Each remaining symbol may be inserted at the end of the order.
The claim recovers the tail of every row, hence the whole
bijection.

For example, (2) is exponential if only $O(N/\log(N+1))$
**occurrences** in slot 0 belong to nonisolated returns. There is
no bound on indegrees or on the lengths or number of cycles.
Bounded $h_0$ does not follow from rank. When the number of
circuits is exactly $g$, independence forces every circuit to be
nonisolated. If each has bounded length, then $h_0\ge\log_2 g-O(1)$
in every selection. In that case (1) would need a more economical
sequence of identifications.

## When can all cycles be avoided?

In the original triples let $D(I)$ be the set of distinct returns
touched by a row set $I$, before any cancellation. Call a nonempty
set tight if $|D(I)|=|I|$. The minimum number of rows one must
omit to obtain a forest by choosing two occurrences per remaining
row is exactly the number of inclusion-minimal tight sets.

Indeed $|D(I)|\ge |I|$ by rank. By submodularity intersecting
tight sets have tight intersection and union. The minimal ones
are therefore disjoint. A forest must omit a row of every tight
set. Delete one per minimal set. On the remaining rows every
nonempty $I$ touches at least $|I|+1$ returns. Represent each
of its three possible choices at a row by the binary vector
$e_x+e_y$ of its two ends. In the graph of **all** choices on
$I$, each component on touched vertices contains the triples of
some nonempty set of rows. Its vectors span dimension one less
than its number of vertices, by following paths from one vertex.
Adding over components gives dimension at least $|I|$.

For completeness, whenever the union of any $k$ lists of vectors
has rank at least $k$, one can select independent representatives.
Induct on the number of lists. If a nonempty proper collection
has rank equal to its size, solve it first and take the quotient
by its span for the remaining lists. Their inequalities follow
by adding that collection back. Otherwise choose any nonzero
vector for the first list and quotient by it. Every remaining
nonempty collection had a spare dimension. The assertion for
one list is immediate. Here independent representatives are
precisely a forest. In this case the comparison test on cyclic
parts disappears entirely.

The [checker](verify_two_occurrence_folding.py) builds the two
factor actions from ordered pairs of distinct letters in four-letter
packets, with the tree a path. It tests the determinant identity
and the minimum forest deficit on the original triples. It then
checks the folding and one-round bounds against alternative
bijections, keeping the assigned slot numbers at both shores
fixed. It tests the comparison on the enlarged class in which
only the selected signed rank and the orientation and cycle marks
are required of a competitor.
