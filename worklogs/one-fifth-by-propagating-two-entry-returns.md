# One fifth by propagating two-entry returns

Take the flag mother $\Gamma=A_4*_{C_3}S_3$, with $a,b,t$ as in the
[coset coordinates](mother-group-permutation-coordinates.md). Set
$p=b^{-1}t=(ab)(at)$. Count conjugacy classes of index-$12N$ subgroups
$H$ on whose cosets both factors act freely. Write $R_H$ for the
normal closure in $H$ of the based first returns of $p$, and
$b(H)=\dim_F((H/R_H)_{\rm ab}\otimes F)$ over a fixed field.

**Theorem.** Uniformly for $0\le d\le N+1$,
$$
 \log\#\{[H]: b(H)\le d\}
 \le \frac{N+4d}{5}\log(N+1)+O(N\log\log(N+3)).
$$
In particular, taking $F=\mathbb Q$ and $d=0$ at the original
tetrahedron count gives
$$
          \log S_N\le\log H_N\le\tfrac15 N\log N+O(N\log\log N).
$$
The same estimate holds for rooted actions since rooting costs at
most $12N$. This improves the [growing-distance estimate](a-fifth-from-distant-inverse-entries-in-the-flag-mother.md)
at the same leading coefficient. Even before accounting for the
length of the recovery instructions, the new elimination uses at
most $\lfloor n/5\rfloor$ seeds on **every** nonsingular matrix of
order $n$ with at most three nonzeros per row.

## Two orders of recovery

The rows are generators and the columns record signed return words.
Use the [three-occurrence description](a-quarter-bound-in-the-flag-mother.md#the-return-matrix).
After the spanning tree is chosen there are $g=N+1$ generators.
Choose an invertible minor of order $n=g-b(H)$ and supply the
remaining rows. Keep all the original coordinates in the full
columns used below. The active matrix $A$ is their restriction
to the remaining rows.

* In a **reverse** step supply witnesses isolating the rows in the
  current batch from one another. Clear those rows on every
  surviving column. The witnesses may use later rows.
* In a **forward** step isolate row $i$ from **all** other active
  rows by a combination of the current columns. Delete $i$ and
  any participating column, without clearing $i$ elsewhere. The
  coefficients are column $i$ of $A^{-1}$, so the deletion leaves
  a nonsingular matrix by the cofactor formula.
* At a **seed** step supply a mate explicitly and delete its row
  with a column permitted by the same cofactor formula.

Install seeds first. Read forward witnesses in chronological order.
Each vanishes on all earlier reverse rows and all later active rows.
Then read reverse witnesses in reverse chronological order. Each
vanishes on all earlier reverse rows and on its own batch mates.
In both directions the needed witness therefore isolates its target
from all still missing mates. The [strand decoder](a-quarter-bound-in-the-flag-mother.md#reading-the-mates)
needs only this property.

At row degree one or two use the previous reverse step. At degree
one remove the unique column. At degree two combine the two columns
to clear the row, choosing either as witness. At **column** degree
one remove this column and its row by a forward step. None of these
costs a seed. No operation below increases the support size of
a surviving row. At each stage do any available such free step
unless completing a specified sequence of deletions.

## The high-degree rounds

Suppose all rows have degree three and columns have degree at least
two. If a column $j$ has degree at least six, use any nonzero
$(A^{-1})_{ji}$ to seed $i$ and delete $j$. Then use free reverse
steps on every surviving row formerly incident to $j$. They now
have degree at most two and remain eligible. Counting the seed,
this removes at least six rows. At degree five use the same rule
with a nonincident row $i$ if possible, again paying for six rows.

If every nonzero in inverse row $j$ at degree five is incident, use
a free [inverse block](a-quarter-bound-in-the-flag-mother.md#recovering-a-block-of-rows-when-the-inverse-is-local).
Here are the details for this larger cutoff. The $s\le5$ rows of
its support $S$ combine to give the unit row at $j$. Restrict them
to their other columns $X$. They now each have two entries, and
rank $s-1$, with a dependence using every row. Interpreted as
edges on $X$ these rows form a connected graph without leaves.
Indeed every component would give a dependence and a leaf entry
could not cancel. Hence $s-1\le|X|\le s$. If $|X|=s-1$ remove the
entire block. If $|X|=s$ replace $X$ by its combination vanishing
on $S$ and discard $j$. The one-dimensional kernel on $X$ uses
every column since a zero propagates across every edge. Thus
one can omit any one member of $X$ in taking a basis on $S$.
In either case invert the basis on $S$ to get the reverse witnesses.
The remaining columns vanish on $S$ and the smaller matrix is
invertible by block elimination.

## Choosing a distant deletion at bounded degree

We are left with all rows of degree three and columns of degrees
two, three and four. Make a multigraph on the active rows, using
each degree-two column as an edge between its two rows. The
numbers of degree-two and degree-four columns agree by summing
degrees. Use the following choices of a connected set $U$ of rows.

1. If some component has at least four rows, take four connected
   rows in it.
2. Otherwise take an entire three-row component if present.
3. If two columns are parallel edges on a two-row component,
   their restrictions to these rows are independent by
   nonsingularity. Use them for a free forward step on either row
   and restart. Otherwise choose a two-row component incident to
   a degree-three column if possible. Failing that take any
   two-row component, if one exists.
4. If there are no edges, take any one row. The matrix is then
   cubic on both sides.

Fix $i\in U$. Call a column $j$ distant if no row at $j$ shares
a column with any row of $U$. This excludes the columns at $U$
itself. At most $4\cdot3\cdot4\cdot3=144$ columns are not distant.
We seek a distant $j$ with $(A^{-1})_{ji}\ne0$, of degree at
least three when $|U|\le3$ and of any degree otherwise.

**If none exists, a free forward step has bounded support.**
For $|U|=4$ column $i$ of the inverse uses at most 144 columns.
For the other choices, at most 144 columns of degree at least
three participate. Every component of the multigraph carrying
a participating degree-two column must contain $i$ or meet a
participating higher-degree column. Otherwise the combination
of its participating columns is zero there and everywhere else,
contrary to independence. There are at most $1+4\cdot144$ such
components, each with at most three vertices, hence at most three
degree-two columns by independence. This bounds the forward
witness support by $144+3(1+4\cdot144)$ independently of the
order of the matrix. Use the witness and restart.

Otherwise seed $i$ and delete $j$. Root a spanning tree of $U$
at $i$. Each tree edge after its parent disappears is a singleton
column at its child. Hence the remaining $|U|-1$ rows are recovered
by forward steps in tree order. The distant column's original
$D$ neighbours are all different from these rows and unaffected
by these tree columns. They have degree two after deletion of $j$.
Prioritize all of them for free reverse recovery, including
degree-one steps if necessary. The round removes $|U|+D$ rows.

* This is at least six for $|U|=4$ or $3$.
* For $|U|=2$ it is at least five. When no two-row component is
  incident to any degree-three column, it is at least six.
  Indeed if there are $l$ degree-two columns, their $2l$ rows
  have $4l$ other incidences. All are at the $l$ degree-four
  columns, using all their entries. Thus these rows and the
  degree-two and degree-four columns form an isolated square
  block. The eligible distant column in the inverse must itself
  have degree four.
* For $|U|=1$ the round removes four rows.

In **every** four- or five-row round a degree-three column touched
$U$ before the round. That column loses at least one entry and is
untouched by the reverse recoveries, since none of the rows at
$j$ used it. It cannot vanish by nonsingularity. Thus a column
of degree at most two survives. The matrix is nonempty and
cannot be cubic on both sides immediately after such a round.

## Accounting

Keep a balance of removed rows minus five times the number of
seeds inside the minor. A four-row round costs one unit, a
five-row round preserves the balance and any other operation
or round adds at least one. Between any two four-row rounds
there must be an increase, since the second requires a cubic
matrix. After the last one there must also be an increase, since
the matrix cannot end with a four- or five-row round. The final
balance is nonnegative.

## Charging the instructions

As in the [package construction](a-quarter-bound-in-the-flag-mother.md#packing-all-witnesses-into-disjoint-sets-of-circuits),
the mass of an input circuit is its original number of crossings.
The total is at most $3g$. Column histories are disjoint. A forward
step terminates the history of the deleted column. For a bounded
forward witness, delete a participating column of largest history
mass. All its coefficients in the inverse are known to the encoder,
so this choice is always permitted. Each forward witness uses at most
$1875$ times the mass of its deleted column, including the singleton
steps. The deleted histories are disjoint across forward steps.
Thus all forward witnesses together cost $O(g)$ literal strand moves.
Record each path as in the [literal decoder](recovering-seven-ninths-of-the-cubic-flag-rows.md#reading-the-rows-from-named-coset-turns),
with bounded cost per step at three-ended ports.

For reverse steps use disjoint packages at threshold
$K=\lceil\log(3+g)\rceil$. Each operation now involves at most six
columns and at most five target rows. When a forward step terminates
a small history, package that history by itself for the earlier
reverse steps. A forward witness introduces no history merges. The
same proof bounds the package masses by $6K$, the additional seed
count by $O(g/K)$ and the colour and lookup costs by $O(g\log(2+K))$
bits. The forward witnesses allowed for in the analysis need not be
sent if their row is installed by a seed. The desired order exists,
and every successful instruction remains successful when extra
true pairs have been installed.

There are now at most $b(H)+(g-b(H))/5+O(g/K)$ supplied pairs.
Matching the marked ports takes at most this number times $\log g$
plus $O(g)$ nats. All other costs are $O(g\log\log(3+g))$.
This proves the theorem. The same argument in the
[three-ended cubic amalgam](../cubic-spot-pairing-count.md) gives
$(a/5)\log(a+1)+O(a\log\log(a+3))$ at zero Betti number.

The [verifier](verify_low_column_propagation.py) checks both orders
of recovery against the full original coordinates, the charging of
forward witnesses to their largest participating history, and the
integer seed inequality over three finite fields. Deterministic
tests include all four sizes of the degree-five inverse block,
parallel low columns, pairs incident only to degree-four columns,
and connected selections of four rows. The asymptotic estimates
follow from the uniform argument above.
