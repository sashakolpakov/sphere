# A strict saving when four visits suffice in the pairing problem

Use the [pairing problem](binary-components-of-ternary-returns-in-the-flag-mother.md#the-pairing-problem)
with turns known and crossings unknown. Assume full binary
column rank and at most four visits in total to each column,
with multiplicity. For $d$ paired ends the number of registrations
is at most
$$
              C^d\lfloor(2/5-\epsilon)d\rfloor!,
                        \qquad \epsilon=1/120000.                 \tag{1}
$$
Here $d$ counts pairs, so there are $2d$ ends. The small explicit
constant comes from coarse neighbourhood bounds. The point of
the proof is to save a positive fraction uniformly, even when
almost all the initial rows and columns have four visits.

In particular in the
[modular mother](bypassing-unknown-pairs-at-disjoint-cuts-in-the-modular-mother.md)
one may replace $7/10$ by $7/10-\epsilon/2$. Indeed, after the
untouched blocks have been read, mark the slots of all width-one
blocks. These are a forest by independence of their incidence
columns. Contract the forest by
[first return without the pairing](contracting-unpaired-slots-in-the-modular-mother.md#contracting-the-complement-of-the-surviving-columns).
This preserves independence of all remaining block sums since the
forest columns are exactly the width-one sums. Apply (1) to the
remaining width-two blocks using the
[doubled ports](contracting-unpaired-slots-in-the-modular-mother.md#counting-after-contraction).
Return to the slots before contraction and delete the newly
known width-two blocks. The remaining edges are all bridges,
so the forest is read by
[noncrossing pairs](deleting-whole-cycles-of-the-cubic-conjugator.md#two-sets-of-noncrossing-pairs).
In the notation $u\le\min(s,2k-3s)$ of the modular bound the
total factorial argument is at most
$s+(2/5-\epsilon)u$. Its maximum occurs at $s=k/2$.

## Preparations and cost convention

Take a nonsingular square row basis, match by a nonzero term of
the determinant, and use the
[local decoder](localizing-the-ternary-bound-in-the-flag-mother.md#locating-a-block-using-marks-only)
on the strong components of the matched dependencies. Singletons
are free up to constant marks. Work on a nonsingleton component,
now writing $d$ for its size. Every internal row has at least
two visits. Let $h$ be the total internal visits, $\delta=4d-h$,
and $L$ the number of two-visit rows.

Use the [turn splitting](arbitrary-length-returns-in-the-free-mother.md#splitting-hidden-return-words)
on rows of length at least four. Each added variable has two
visits on triple rows. Aggregate the forest of the $L$ original
two-visit rows as in the
[ternary reduction](localizing-the-ternary-bound-in-the-flag-mother.md#the-charge-within-one-block).
We have a square nonsingular system of
$$
                              T=h-2d=2d-\delta
$$
triples on $T$ variables. A variable is either an added helper
of degree two or a tree of $b\ge1$ original variables, of degree
$$
                       D=2b+2-\delta_b,                          \tag{2}
$$
where $\delta_b$ is the total deficit from four internal visits
for the variables of this tree. The sum of these deficits is
$\delta$. The degree counts actual visits, even when repeated.
All turns and the ordered ports of these aggregated variables are
available with a linear number of bits by the cited reductions.

Call an explicitly supplied pair a payment. If $p$ payments and
free deductions leave a nonsingular square basis on the remaining
variables with at most $r$ triple rows and all other rows shorter,
the factorial cost is at most
$$
                    p!\lfloor r/5\rfloor!
                    \le \lfloor(5p+r)/5\rfloor! .                \tag{3}
$$
This follows from the [ternary fifth bound](a-fifth-from-preserving-a-high-degree-in-the-flag-mother.md)
with the short rows aggregated again. We count only linear
overhead in bits outside these factorials. A known variable is
removed by shortening the rows through its now known crossings.
Deleting its column leaves independent columns, so suitable
rows may be discarded to maintain a square basis. One can
also remove several known columns at once.

We use the following free deduction. If a collection of rows
sums to the unit at $y$ over the binary field, then a path
of turns in these rows joins the two poles of $y$. Indeed in
the graph on poles every visit contributes one incidence at
each of its two poles, so precisely these two vertices have
odd degree. A bounded number of short rows at bounded-degree
variables permits this path to be given with bounded marks,
without identifying the rows or any unknown mates.

## Paying only when enough triples disappear

Maintain a square nonsingular basis as above. A triple is an
actual row still having three visits. Its visits have not
changed since splitting. Every step with $p'$ payments removes
at least $5p'+1$ triples by discarding or shortening them.
No step uses more than two payments. If $\tau$ triples in
total disappear and there are $p$ payments, then
$$
                          \tau-5p\ge\tau/11.                       \tag{4}
$$

First pay for a variable meeting at least six distinct current
triples whenever possible. Then each variable meets at most
five triples. For every surviving triple $x,x,y$ the turn path
gives $y$ freely. Recover the distinct targets simultaneously
and delete their columns, retaining a basis. All remaining
triples have three distinct variables. These two preliminary
rules satisfy (4), and neither needs to be used again.

At each later step call a variable *clean* if it is one of
the following.

* It is a singleton tree of original variables with four
  visits still on triples. Call this a high variable.
* It is a helper with its two visits still on triples.

For a high variable $v$ let $S_v$ be its four triples.
A row is local to $v$ if it shares any variable with a
row of $S_v$, including the rows of $S_v$ themselves.
The expansion of a unit $e_v$ always means its unique
expression as a sum of rows of the current binary basis.

Apply any available step of the following three kinds until
none applies.

1. If $e_v$ expands entirely on local triples, recover $v$
   by a turn path. There are at most $4\cdot3\cdot5$ such
   triples, by the preliminary rules.
2. If the expansion of $e_v$ contains a triple $r$ with a
   clean helper whose two rows both lie outside $S_v$, pay
   for $v$ and discard $r$ along with the column of $v$.
   This minor is nonsingular since $r$ occurs in the expansion.
   Four triples at $v$ are shortened and $r$ disappears. The
   helper now occurs only once, in another triple. Defer it by
   removing its column and that triple. This preserves rank
   by expansion in the column, and six triples have been lost.
3. Suppose some triple $r$ consists of three high variables.
   Choose $w$ in $r$ such that every variable in $S_w$ is clean
   and the expansion of $e_w$ contains a nonlocal triple $r'$.
   Pay for $w$ and discard $r'$ along with its column. Finish
   this step as follows.

After $w$ is known the four rows of $S_w$ have two visits each
and give an ordinary forest on their other variables by binary
independence. Let $C$ be its component containing the edge
from $r$. The endpoints of that edge both had degree four,
and all other vertices of $C$ had degree at least two.
The discarded row missed all these vertices. The number of
remaining visits to $C$ outside the four rows is thus
$$
                   \sum_{a\in C}\deg(a)-2(|C|-1)\ge6.
$$
These are all on unchanged triples.

If some such triple visits $C$ at least twice, it gives a free
deduction. For visits at $a,b\in C$ add the two-visit rows on
the forest path between $a$ and $b$. This leaves a unit at the
third variable, even if it too belongs to $C$. Read this variable
by a turn path and remove its column and a suitable row. At
least one further triple is lost beyond the five at the first
payment. Otherwise the six or more visits are on distinct
triples. Pay for one variable of $C$. All others follow by
propagation along the forest, since a two-visit row needs just
one known pair to determine the other. Delete all their columns
and enough rows to retain a basis. In this case at least eleven
triples have been lost for two payments. This proves (4).

## Counting the remaining high variables

We use one elementary rank observation twice. Suppose a list of
nonzero vectors spans a space of dimension at most $q$, and
each coordinate is nonzero in at most $a$ of the vectors.
Then the list has size at most $aq$. Indeed, select at most $q$
coordinates on which restriction of this span is injective.
Each listed vector is detected at least once there.

At the end let $D_0$ count all visits on triples at variables
that are not clean. Write $E=\delta+3\tau$. We have
$$
              D_0\le5E,\qquad
              d\le \#\{\text{high variables}\}+2E.                \tag{5}
$$
In fact assign each original tree its deficit $\delta_b$ from
(2) plus its number of visits in the $\tau$ lost triples.
Assign each helper only the latter count. These charges sum to
$E$, counting even the variables already removed, with zero
current visits for those variables. A tree of $b$ original
variables has $2b+2$ minus its charge in current triple visits.
This number is at most five. Thus every tree other than a high
variable has positive charge, and for $b\ge2$ that charge
is at least $2b-3\ge b/2$. Every helper that is not clean
also has positive charge. This proves both estimates.

Call a high variable $w$ eligible if it occurs in a triple
of three high variables and every variable in $S_w$ is clean.
By termination of steps 1 and 3 its unit expansion contains
a short row and uses only local triples besides short rows.
Let $b_w$ be the sum of the short rows in this expansion.
It is nonzero by independence. It also equals the sum of
$e_w$ and some local triples. A fixed coordinate $x$ occurs in
at most 80 of these vectors. Indeed $x$ occurs in at most five
triples. For each such triple there are at most two possible
other variables $w$ in that triple. For an eligible $w$ not
there, the triple is local via a clean variable $y$ occurring
in a triple with $w$. If $y=x$, then $w$ was already counted
among the co-occurrences of $x$. Otherwise there are two
choices of $y$, at most three other triples at $y$, and two
other positions for $w$. This gives at most
$1+5(2+2\cdot3\cdot2)=71$ possibilities including $x$ itself.
Since there are at most $\tau$ short rows, the rank observation
bounds the number of eligible variables by $80\tau$.

Let $\mathcal Y$ contain all remaining basis rows except clean
triples having at least one helper, where a clean triple has
all three variables clean. We claim
$$
                        |\mathcal Y|\le3D_0+108\tau.                 \tag{6}
$$
There are at most $\tau$ short rows and at most $D_0$ triples
touching a variable that is not clean. The latter triples touch
at most $2D_0$ high variables. Each of these has at most three
incidences left on clean triples. Every high variable occurring
on a clean triple without helpers either belongs to these
$2D_0$ variables or is eligible. Thus the number of such
triples is at most $(6D_0+4\cdot80\tau)/3$. This gives (6).

For each high variable $v$, take the sum $b'_v$ of the rows
of $\mathcal Y$ occurring in the expansion of $e_v$. Every
other row in the expansion is a clean triple containing a
helper. Each of its helpers occurs in some row of $S_v$ by
termination of step 2, so the triple is local. If $b'_v=0$,
independence means the expansion uses only these local triples,
contrary to termination of step 1.

A coordinate $x$ is nonzero in at most 13 of the $b'_v$. Use
their alternative expression by $e_v$ and the local clean
triples with helpers. A helper coordinate is possible only
when $v$ shares a row with it, giving at most four choices.
For a high coordinate $x$, allow $v=x$. In each of the four
rows at $x$ with a helper, choose one such helper. There is
at most one other high variable in that row and at most two
in the helper's other row. These exhaust the possible $v$
since the helper must occur in a row of $S_v$. All other
coordinates vanish. Applying the rank observation to the span
of $\mathcal Y$ proves
$$
                   \#\{\text{high variables}\}\le13|\mathcal Y|.
$$
Combining with (5) and (6),
$$
                   d\le197\delta+1995\tau .
$$

## Marks, replay and the factorial

All choices above are made by the encoder. Supply the paid pairs
in one list by subsets and a bijection, at cost $p!$ times a
factor exponential in $d$. For the preliminary repeated rows
supply one simple turn path per target. In a witness $x,x,y$
each possible $x$ occurs in at most five such witnesses and
each $y$ is used once as a target. Thus even with port indices
costing $O(1+\log(1+\deg))$ at a pole, the total is $O(T)$ bits.

Mark the ports of the triples surviving the preliminary rules.
There are now at most five marked ports per pole because the
surviving triples have no repetitions. All subsequent turn
walks and propagations use only these marked triples.
In step 3 a shortened two-visit row expands through a single
already paid crossing. The steps therefore require just bounded
instructions starting at marked poles. Any instruction can
wait for a required earlier disclosure. Induction gives correct
pairs and the first unfinished instruction in proof order can
always finish.

Mark the visits of the final basis to obtain its turns through
the known crossings. No deferred variable occurs there. Apply
(3). For each deferred helper mark one of its ports on its last
row, which was an unchanged triple at deferral. Restore these
helpers by following the other two crossings of that row once
they are known. The reverse proof order ensures completion,
so this too needs no schedule.

In (3) use $r=2d-\delta-\tau$. By (4) the saving from $2d$
in $5p+r$ is at least $\delta+\tau/11\ge d/22000$.
Consequently (1) holds on each component with room to spare.
Multiplying the factorials and using the local decoder proves
the full bound.

[Checks of the local steps, degree counts and two rank estimates](verify_four_visit_rank.py)
