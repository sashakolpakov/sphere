# Paying nine visits per explicit pair in a binary return basis

Use the original block of $h$ visits in
[arbitrary length returns](arbitrary-length-returns-in-the-free-mother.md).
The visit option there can be sharpened from $\lfloor h/8\rfloor!$
to $C^h\lfloor h/9\rfloor!$. This gives $C^n\lfloor n/9\rfloor!$
for the positive and cycle-length-power families. Retain the other
two options in the block minimum.

Use the same forest, shortenings and square nonsingular binary basis
on the remaining tree parameters. Let $r$ be their current number.
Write $m_{jv}$ for the number of actual visits to tree $v$ in row $j$,
$d_v=\sum_j m_{jv}$ and $b_v(j)=\sum_{w\ne v}m_{jw}$.
All matrix operations use the parity of the visits.
Write $S_v$ for the unique subset of basis rows adding to the unit
at $v$. Its indicator is a row of the inverse. Deleting $v$ and
any row of $S_v$ gives a nonsingular minor, whether or not that
row contains $v$. More generally to delete $v,w$, it suffices to
drop two rows whose two columns in the array of indicators of
$S_v,S_w$ are independent. Indeed a dependence after deletion
would lift to a nonzero combination of these two units avoiding
both dropped rows.

Always consume rows of length one and two first, using the
one-visit disclosure and two-visit forest rules. Each consumes
at least its remaining visits. If several rows are now short,
all their visits will disappear before the next paid pivot.
Identification cannot increase their lengths and a zero row
would contradict independence.

The ordinary paid pivots below use at least nine visits each,
including subsequent free steps. One special step with a charged
walk pays one pair but uses at least ten visits. The final section
accounts for those walks and for removing large trees by a
separate allowance.

## Preliminary pivots

Work when every row has at least three actual visits. Use a
column $v$ of degree at least five. A row supported on that tree
alone has odd length, and gives its disclosure for free as before.
We may therefore assume that $b_v(j)\ge1$ for all $j$.
Put $q=\max_{j\in S_v} b_v(j)$.

* If $d_v+q\ge9$, pay for $v$ and drop a row attaining $q$.
* If $q=1$, each row of $S_v$ contains at least two visits to $v$
  and a single visit elsewhere. For $d_v=5$, there are at most
  two such rows, and there must be two since the outside visit
  cancels. They use the same other tree $w$, and the two rows
  span both units on $v,w$. Disclose both for free by paths using
  just those rows and the two forest trees. For $d_v\ge6$, drop
  one such row $j$ with $v$, paying for $v$. It then discloses
  its single other tree $w$ for free. If $d_w\ge3$ the two
  degrees suffice. Otherwise $d_w=2$ since the surviving minor
  still contains $w$. Its remaining occurrence is in a row $k$
  which we drop with $w$. Any visit in $k$ outside $v,w$ gives
  the required ninth visit. If there is none, $j,k$ themselves
  span the two units, so disclose both for free instead.
* If $q=2$ and $|S_v|\ge2$, pay for $v$ dropping one row
  attaining two. At least two visits remain in the other rows
  of $S_v$, since their sum outside $v$ has even length and
  they are nonempty. They are now short and are consumed.
  If $S_v$ is just the one row attaining two, both outside
  visits are to a single $w$ by parity. Pay for $w$, then the
  row discloses $v$ for free by its odd visits. Indeed this row
  represents the unit at $v$, so one may delete $v$ and this
  row algebraically first. The remaining minor contains $w$.
  If $d_w\ge4$ the two degrees suffice. Otherwise $d_w=3$, and
  the only other occurrence of $w$ is in a row $k$ which we
  drop. Any visit of $k$ outside $v,w$ suffices. With none, the
  two rows again span both units and we disclose both for free.
* This leaves $d_v=5,q=3$. If **any** row touching $v$ has
  $b_v(j)\le2$, pay for $v$, dropping a different row attaining
  three. The retained row is now short and gives the ninth visit.

For the free two-unit step the rows are supported on $v,w$ and
independent, so the complementary minor is invertible. The path
argument is recalled below.

## Two high columns

If no preliminary pivot applies, the maximum degree is at most
five. Call the degree-five columns high. For every high $v$ all
rows touching $v$ have $b_v(j)\ge3$ and all rows in $S_v$ have
$b_v(j)=3$. A row missing $v$ and in $S_v$ is a triple.

Suppose some $j_0\in S_v$ touching $v$ also touches another high
column $w$. Put
$$
 t_j=\sum_{u\ne v,w}m_{ju},\qquad
 J=\{j:t_j\le2\}.
$$
Then $j_0\in J$. Every row in $J$ touches both columns by the
preliminary conditions, so $|J|\le5$.

Form the two-row indicator array of $S_v,S_w$. First suppose
its columns outside $J$ span both dimensions. Select two
independent ones there. Paying for $v,w$ and dropping the two
selected rows costs at least $5+5+3+3=16$ visits. The rows of
$J$ survive and are short, hence will contribute another
$\sum_J t_j$. They are all nonempty since the minor is nonsingular.
If the sum is at least two the two payments are covered.

If the sum is one, $J=\{j_0\}$ and this row contains a single visit
to another column $u$. Since $j_0\in S_v$, that occurrence cancels
against some occurrence in another row $k\in S_v$. If two independent
columns can be chosen outside $J\cup\{k\}$, choose these to drop
instead. The surviving $j_0$ discloses $u$ and the visit at $k$
disappears too. This gives the missing two visits.

In all remaining cases put $D=J$ if independence failed outside
$J$, and $D=J\cup\{k\}$ if it failed only on excluding $k$ as well.
Some nonzero combination of the two units is represented using
only rows in $D$. Choose two independent columns to drop, insisting
on $k$ in the second case, which is possible since the columns
outside $J$ have rank two there. Pay for one of $v,w$ so that
the combination on the other becomes a unit. Disclose the latter
by a charged walk through the indicated rows and their forest trees.
Delete both columns and the two selected rows. The loss is at
least ten visits. All rows of $D$ were either dropped or are now
short and will be consumed before any further such step.

## When no two high columns are available

Write $a$ for the number of high columns and $b$ for the others.
For each high $v$ choose one row $j_v\in S_v$ with odd entry at
$v$. If the preceding step is unavailable, this row meets no
other high column. In particular the chosen rows are distinct
and each has exactly three visits to the low columns.

No low column can have four visits among these rows. Otherwise
they are all its visits, since its degree is at most four.
Among the chosen rows only $j_v$ may occur in $S_v$, because
every other chosen row misses $v$ and has length at least four.
Thus each chosen row must have even coefficient at this low
column by the sum for the unit at $v$. This would make the
entire column zero.

It follows that $3a\le3b$. Thus the remaining visit count $h'$
satisfies $3r\le h'\le5a+4b\le9r/2$. Aggregate and split the
remaining rows by the arbitrary length construction. The ternary
bound costs at most
$$
                   (h'-2r)/5\le h'/9
$$
in the factorial exponent.

## Walk costs

Give each original variable weight
$1+\lceil\log_2(1+\deg)\rceil$ in the original block, and each
forest edge the length of its original row in this block. A
tree weighs the sum over its variables and edges. Before
choosing a pivot, after consuming short rows, remove any tree
weighing more than $L=\varepsilon\log_2(2h)$ by one explicit
pair and drop any row leaving an invertible minor. This is an
extra allowance. These trees are disjoint over the process and
forest rows are used only once when entering the forest, so
there are $O(h/L)$ such payments.

For a unit at a tree, use the selected linear combination after
any just-paid tree has been removed. Add forest rows within
the affected trees to clear the individual coordinates, leaving
the unit at one original variable. This is possible by leaf
elimination since the total parity on each tree was prescribed.
In the selected turns the only odd physical poles are now
the two poles of this variable. A simple path joins them. This
is the binary [divergence argument](binary-components-of-ternary-returns-in-the-flag-mother.md#revealing-the-mate-of-a-pole).
Expand its shortened turns as in the arbitrary length decoder.

For the free two-unit steps only trees being disclosed are used
and each is traversed at most twice in these walks. For the
charged step at most six rows occur and each has bounded current
length. Indeed the counts on $v,w$ are at most five apiece and
the outside count is at most three. Thus a bounded number of
trees occur. The explicit port choices along a simple path and
all expanded forest edges in those trees cost $O(L)$ bits by
the tree weights. Expansions of the active basis rows used on
these walks cost $O(h)$ bits in total, since each such row is
dropped or becomes short in that very step. A short row that
becomes a forest edge may occur again, but then is covered by
the forest weight. Subsequent propagation and final forest
markers use the same linear allowance as before.

For $s$ ordinary payments including the one per charged step
and $c$ charged walks we have $9s+c+h'\le h$. The total in bits
is at most
$$
 s\log_2(2h)+K L c+O(h)+(h'/9)\log_2(2h).
$$
For a sufficiently small absolute $\varepsilon$ this is at most
$(h/9)\log_2 h+O(h)$, giving the claimed factorial.

[Checks of the pivots, complementary minors and visit losses](verify_nine_visit_returns.py)
