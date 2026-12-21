# A fifth from preserving a high degree in the flag mother

For the unmarked counts at the original tetrahedron size we have
$$
             S_N\le H_N\le C^N N^{N/5}.                         \tag{1}
$$
Here $H_N$ includes all generalized rational homology spheres.
We use the [transpose of the flag permutations](binary-components-of-ternary-returns-in-the-flag-mother.md#transposition-on-the-original-flag-count)
in $\Gamma=A_4*_{C_3}S_3$. It suffices to bound the number of
registrations of $n$ pole pairs with $O(n)$ ports, all returns
of length at most three, and full column rank on their signed
exponent rows over a field. We prove a bound $C_0^n n^{n/5}$.
Taking $n=N+1$ gives (1).

## Forest and independent rows

Use the [turn and crossing convention](binary-components-of-ternary-returns-in-the-flag-mother.md#the-pairing-problem).
All matrix choices below belong to the encoder. None of the
index sets of rows are transmitted. Registering a pair erases
its occurrences by shortening through that pair, without free
reduction. Start with a square basis of rows. Keep a forest
on active variables, with each forest edge a row with two
remaining occurrences on its two variables. Thus each tree
has one parameter, with the variables equal to it up to sign.
Initially all trees are singletons.

Besides these forest rows maintain a square nonsingular basis
on the $r$ tree parameters. These rows are individual original
words shortened through registered pairs and projected by the
tree identifications. Their **visits** count the actual remaining
occurrences before projection. An ordinary row visits three
different trees. Any other basis row will be called exceptional.
There are at most three visits per row.

Once one variable of a tree is registered the other pairs follow
by traversing the tree. At each step the corresponding row has
one remaining occurrence and gives the new pair by a single
shortened turn. Unless specified otherwise only one tree is
registered at a step. Delete its column and any row giving
a nonsingular minor. If a specific row can be dropped to maintain
an extra property, we say so explicitly.

## Costs and elementary steps

Give a variable with $d$ ports at either pole weight
$1+\lceil\log_2(1+d)\rceil$. Total weight is $O(n)$.
A tree is large if its weight exceeds $L$, chosen below.
An explicit pair costs one mate index. Use the following
rules in priority order.

1. Register any large tree by one explicit pair. These trees
   are disjoint throughout the procedure, so the total is
   $O(n/L)$ such pairs.
2. If a basis row visits two distinct trees in just two
   occurrences, add it to the forest and remove it from the
   basis. Identifying the two parameters up to sign is ordinary
   elimination, so the remaining basis is invertible.
3. Handle any other exceptional rows as detailed below.
4. When all basis rows are ordinary and a tree occurs in
   just one, defer that tree and row.
5. Otherwise take a pivot as described in the next section.

Deferring means deleting a column and its sole incident row
for the rest of the forward process. We require **no actual
visits** to that tree in the other retained basis rows. The
minor is invertible by expansion in the column. No active
forest edge uses the deferred tree either. Restore deferred
trees in reverse order. All visits of their reserved rows
outside their own tree are then known. The deferred tree can
be registered using the nonzero projected coefficient on
that tree as explained next.

A nonzero multiple of one parameter given by a combination of
at most 24 projected rows yields a short path to a mate.
Lift the combination to the individual variables by clearing
along the forest trees concerned. The resulting combination
is supported on one variable. The divergence argument of the
turn bound supplies a simple path between its poles using
only turns in these rows and trees. This works even if the
multiple equals two in an odd characteristic. A forward path
of this kind through at most 72 trees of weight at most $L$
will be called a charged walk. Its cost is $O(L)$ bits.

To handle an exceptional row after rule 2, either its projection
is supported at one parameter or it visits a tree twice with
equal projected signs and another tree once. In the first case
take the walk for the single parameter. In the second case use
the repeated tree. Its two consecutive visits join opposite
signs of that tree by a single turn, and the two copies of
its forest paths connect the poles of each sign separately.
Thus we again have a simple path to a mate inside the indicated
trees, as in rule 3 of the turn bound. In both cases the chosen
parameter has nonzero coefficient in this row.

If there is just one exceptional row and the chosen tree has
no visits in any other basis row, defer it with this row instead
of charging a walk. In every other case register the chosen tree
by the charged walk and drop a row giving a nonsingular minor.
There will still be an exceptional row. This is immediate if
there were at least two before the deletion. If there was only
one, another row met the chosen tree and now has at most two
visits, or the old exceptional row itself survived. In particular
a charged walk here is always followed by a step under rules
1 through 3.

## A pivot on three to five rows

At rule 5 every row visits three distinct trees. The degrees
in the basis have average three and minimum two. If the maximum
is at least five, choose a column $v$ meeting at least five
rows and choose five of them. Otherwise take all $d$ rows at
a maximum-degree column $v$, where $d=3$ or 4. Put $d=5$ in
the first case. We specify the choice of $v$ more precisely
below.

If the $d$ selected rows become dependent after deleting $v$,
their independence before deletion gives the unit at $v$.
Use a charged walk to register $v$ and delete one row leaving
an invertible minor. At least one row becomes exceptional
since at least two rows met $v$. Thus this charged walk too
is followed by a step under rules 1 through 3.

Otherwise we may register the tree of $v$ by one explicit pair.
We call this a paid pivot. On deleting $v$, retain all $d$
selected rows and complete them to a basis by dropping just
one other row. The selected rows now have two visits each
and form a signed graph on the other parameters. By independence,
each connected component with edges is either a tree or has
exactly one cycle. In the latter case its rows have full rank
on its vertices. This includes two parallel edges with independent
signs over a field of characteristic different from two.

Use the tree components to enlarge the forest. In a component
with one cycle register every tree of variables in it at once.
Indeed its rows together with the old forest rows span every
unit there. Find one mate by the divergence argument **inside
that component**, then propagate along a spanning tree. Its
walk is charged only to the weight being removed. In either
case the $d$ rows are used up and the new dimension is
$r-1-d$. The retained rows project to a basis by elimination.
No further combinations of the surviving words are stored.

## Keeping a degree of at least four

For $d=3,4$ we can insist that one selected row at $v$ has
its two other degrees summing to at least six. For $d=3$ all
degrees are three. For $d=4$ the number $h$ of degree-four
columns equals the number of degree-two columns. Among the
$4h$ incidences at degree four, a failure of the sum condition
uses a degree-two column and has no second degree-four column
in that row. Hence at most $2h$ incidences fail. Choose $v$
with a successful incidence.

In the independent case let $C$ be the component containing this
edge after deleting $v$ in the selected rows. It has at most
$d+1$ vertices. We can ensure that the one extra row dropped
when paying for $v$ misses $C$ and $v$. Express the unit at
$v$ in the old basis. If all the rows used touch $C$ or $v$,
there are at most $4(5+1)=24$ of them. Use a charged walk
instead of paying, again leaving an exceptional row. Otherwise
drop any row of this expression with nonzero coefficient and
disjoint from $C$ and $v$. The remaining rows stay independent
after deleting $v$, since they did not span its unit. All the
selected rows were retained.

Write $d_j$ for the old degrees in $C$. If $C$ is a tree, the
remaining number of visits to it is
$$
             \sum_{j\in C}d_j-2(|C|-1)
                    =2+\sum_{j\in C}(d_j-2)\ \ge\ 4 .
$$
This uses the successful incidence and minimum degree two.
So either a row becomes exceptional or the new tree parameter
has degree at least four. If $C$ has one cycle, the remaining
number of visits before registering it is
$\sum_{j\in C}(d_j-2)\ge2$. At least one surviving row is
therefore shortened, so is exceptional. These conclusions also
hold if other components with one cycle are registered at the
same step, since this cannot remove any of the basis rows left
by elimination.

## Charging and decoding

Let $s$ be the number of paid pivots and $t$ the number of
charged walks. Every step other than a paid pivot reduces $r$
by one. A paid pivot reduces it by four, five or six. Between
consecutive drops of four there must be either a step with
drop one or a drop of six. Indeed after paying at maximum degree
three or four, one of rules 1 through 4 must apply, or the
maximum degree remains at least four. Each intervening paid
pivot of drop five preserves this alternative.

Give five units to each paid pivot. Each four after the first
can collect its one missing unit from the intervening steps.
If such an interval has any charged walks, it has at least two
steps of drop one because every charged walk is followed by a
step of drop one. Consequently after paying the missing unit
at least half the number of charged walks remains in surplus.
The same estimate holds trivially outside these intervals.
Starting at $r=n$ this gives
$$
                           5s+t/2\le n+1 .                       \tag{2}
$$

Use the [walk decoder](binary-components-of-ternary-returns-in-the-flag-mother.md#decoding-without-paying-for-a-schedule)
with the entire initial graph as reference. All start marks and
alignments cost $O(n)$ bits. In a walk give a control bit for
each turn versus alignment crossing and use local port indices
for the turns starting each shortened step. The continuation
immediately after an alignment crossing is forced by the incoming
port. Each shortened turn expands to at most three initial turns
with their intervening crossings. A simple path therefore costs
at most a constant times the sum of the weights of the variables
it visits, counting each variable once, since it uses each of
its two poles at most once. An instruction to cross waits for
the alignment to become known. Taking turns at a pole is always
allowed. This works for any order of successful replay and also
for deferred trees. All the instructions were specified on the
initial ports.

The one-turn propagations over forest edges cost $O(n)$ in total.
The walks inside components with one cycle and in reverse-deferred
trees likewise cost $O(n)$ in total by disjointness of the sets
removed. Each charged walk costs at most $K L$ for an absolute $K$.
There are $O(n/L)$ explicit pairs for large trees in addition to
the $s$ paid pivots. Thus the total bit count is at most
$$
    s\log_2(2n)+K L t+O\big(n+(n/L)\log(2n)\big).
$$
Take $L=\varepsilon\log_2(2n)$ for a sufficiently small fixed
$\varepsilon>0$. Inequality (2) absorbs the $K L t$ term and
leaves $(n/5)\log_2 n+O(n)$ bits. This proves (1).

[Checks over several fields and shuffled walk replay](verify_fifth_returns.py).
