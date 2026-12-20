# Short active words and exact gap equations in the mother

In the [two choices at each close](all-matchings-with-two-choices-at-each-close.md)
one can remove all residual products from the cost. It suffices
to use a matching, one word of length at most three on each
pair, and unpaired letters in the gaps. The conditions are
binary rank and exact free reduction on a specified list per
pair. The counting equivalence here concerns the two-choice
test in the free mother $F(t,p,q)$.

Take any matching with $m$ pairs $l_i<r_i$, indexed by
increasing $r_i$. Place words $A_i$ at the closes and words
$U_t$ in the $2m-1$ gaps between endpoints. Use any common
free group. For the interval $(l_i,r_i)$ read the following
in chronological order.

* Read all gap words in the interval, including the first and
  last gap. When the two endpoints are consecutive this is one gap.
* At a close $r_j$ in the interval read $A_j$ **only if**
  $l_j<l_i$. Read nothing at openings.

Every such reading must be one. Require also
$$
                     \operatorname{rank}_{\mathbb F_2}([A_i])=m, \tag{1}
$$
using unsigned letter counts modulo two. Charge
$L=\sum |A_i|+\sum |U_t|$. The count is of the matchings alone.

## From arbitrary labels to the gap equations

Use the [binary version](all-matchings-with-two-choices-at-each-close.md#arbitrary-labels-with-a-binary-rank-check)
with $B_i,D_i$ and products $Q_i$ as there. Take
$$
                             A_i=B_iD_i^{-1}.
$$
In the gap immediately after $r_i$ put $D_i$, omitting it
after the last endpoint. The reading now gives exactly $Q_i$,
since a crossing contributes $A_j D_j=B_j$ and a contained
pair contributes $D_j$. At opening $l_i$ put $Q_i$ just before
and $Q_i^{-1}$ just after. Omit a prefix outside the entire
list. These new factors cancel on every other interval reading
that sees them. The reading for $i$ becomes $Q_i^{-1}Q_i=1$.
Concatenate in the indicated order within each gap. Thus
$$
                   L\le\sum_i(|B_i|+2|D_i|+2|Q_i|).
$$
The matching has not changed and (1) is just the original
binary condition.

## From gap equations to the action

Put $B_i=A_i$ and $D_i=1$ on ordinary pairs. In **each**
gap insert two consecutive endpoints of a new pair with
$D=U_t$ and $B$ a fresh private letter. The new pairs have
empty queries. A new pair can only be inside or outside an
old interval. Hence all old queries are exactly the required
readings, and are one. The fresh letters and (1) give the
binary rank condition on $a=3m-1$ pairs. Deleting the extra
endpoints at their fixed positions recovers the original
matching, even when some $U_t$ are empty.

In the notation of the two-choice test we now have $n=2a$
and the price there, including the change to a basis, is at
most $b=14a+2L+2(2m-1)$. Hence the number of matchings at
price at most $L$ satisfies
$$
 \#\{\text{matchings}\}
     \ \le\ \binom{2n}{n}\sum_{M=8n+2}^{8n+2+2b}48M S_{2M}.       \tag{2}
$$

## Reducing the active length to three

If $A_i=a_1\cdots a_s$ in letters then $s\ge1$ by (1).
Replace pair $i$ by $s$ nested pairs closing in order
$1,\ldots,s$ and opening in reverse order. Replace the single
opening and closing by their consecutive runs, with no new
gap words inside the runs. Put
$$
                    c_{j-1}^{-1}a_j c_j
$$
on pair $j$ in the run, with $c_0=c_s=1$ and the internal
$c_j$ fresh private letters. An outside reading of the run
sees either all of its factors or none. The members of the
run never see each other's factors. Every new reading is
therefore the original one for its pair. In a binary dependence
the private columns force equal coefficients within a run.
Summing the rows of a run gives its original row, proving (1).

The new number of pairs is $m'=\sum |A_i|\le L$ and the
price is at most $3L$. Mark the ends of the closing runs.
Their partners identify the corresponding opening runs,
so contraction costs at most $2^{m'}$ possibilities. Thus
unbounded log count divided by price in the two-choice
test is equivalent to the same property for the short active
words with exact gap equations.

For a version without letter names give the active and gap
words ordered slots. Choose a noncrossing perfect matching
in each reading. Join matched slots on their originals.
The graph must be bipartite, and the matrix counting components
on active blocks must have full row rank over $\mathbb F_2$.
Indeed signs give the bipartition from a solution and the
original letter columns are sums of component columns.
Conversely give each component one letter, using opposite
signs on the two parts. This proves both implications.

[Checks of the gap equations, rank, contraction and inverse](verify_exact_gap_equations.py)

## A separate order on the pairs and a shorter transfer

There is a direct proof giving more choices at the same price.
Give the pairs **any total order** $\prec$ independent of their
endpoints. Let $i(t)$ be the pair at endpoint $t$, with
$\epsilon_t=1$ at openings and $-1$ at closes. In the interval
for $i$ still read the same gap words. At any interior endpoint
$t$ read
$$
             A_{i(t)}^{-\epsilon_t}
                         \quad\text{if } i(t)\prec i,
$$
and nothing otherwise. Require all interval readings to be one
and retain (1). Ordering by increasing close gives exactly the
earlier test after deleting the contributions of contained pairs
as explained below. Equivalently, for that choice of order one
can use the earlier test directly.

Write $C(m,L)$ for the number of matchings admitting such data
with price at most $L$, counting a matching only once across
orders. For an absolute $c$,
$$
         C(m,L)\le c^{m+L}
                     \sum_{j=6m-2}^{7m-2+L} S_{4j}.              \tag{3}
$$

Choose $x_t$ with $x_t^{-1}x_{t+1}=U_t$ and $x_{2m}=1$.
Write $H_t=x_t A_{i(t)}^{\epsilon_t}x_t^{-1}$. The interval
condition says
$$
        x_{r_i}
        =\left(\prod_{\substack{l_i<t<r_i\\ i(t)\prec i}}
                        ^{\rm decreasing\ t} H_t\right)x_{l_i}.    \tag{4}
$$
Maintain the active pairs in $\prec$ order, initially none.
At an opening let $P$ be the product of the current factors
strictly before the new one. Insert $P^{-1} H_{l_i} P$.
At a closing delete the factor previously inserted there.
At each event the total product changes by **left**
multiplication by $H_t$. This holds by definition at openings.
At closing $i$, the prefix before its factor has changed by
left multiplication by exactly the parenthesized product in
(4), by induction. Thus deleting the factor multiplies by
$H_{r_i}$ on the left, as asserted. Consequently
$H_{2m}\cdots H_1=1$.

For the increasing-close order the prefix at every close is
empty. The factor inserted for $j$ is therefore $H_{r_j}^{-1}$.
At opening $i$ its prefix is the product of just these factors
over $l_j<l_i<r_j<r_i$ in increasing close order. Equation (4)
now says $x_{l_i}=P x_{r_i}$. Expanding this equation gives the
first reading test, with crossed closes only. Conversely given
those readings, use $H_{r_j}^{-1}$ as the factor at $j$. The
prefix equation shows that the left multipliers are $H_t$ at
all events. The change of prefix then gives (4) for each $i$.
This equivalence uses the whole system of equations.

Let $K$ be the subgroup generated by the $H_{l_i}$. The update
rule shows inductively that every factor and every $H_t$ is
in $K$. Its rank is $m$ since the images of its $m$ generators
in the ambient binary abelianization are independent. As a
generating tuple of size equal to the rank in a free group,
the $H_{l_i}$ form a basis. In the right coset graph of $K$,
(4) identifies $K x_{l_i}=K x_{r_i}$, with $A_i$ a loop there.
Each $U_t$ labels a path from $K x_t$ to $K x_{t+1}$.

Use the [two reversed lists](inserting-and-deleting-free-factors-in-the-six-return-mother.md)
in the matching action of $C_\infty*C_2$. The step from $t+1$
to $t$ in both lists now reads $U_t^{-1}$. The first list
also has an active dart at each $t$ reading
$A_{i(t)}^{\epsilon_t}$. These are paths in the coset graph
starting from $K$. They give second-coordinate words in a
basis of $K$ by deleting the edges of a spanning tree and
reading one letter per remaining edge. Length cannot increase.
The lists agree as group elements after rewriting, since before
rewriting the first reads $H_{2m}\cdots H_1 x_1=x_1$ and
the second reads $x_1$. Their concatenation with the second
reversed and inverted is a closed path representing one.

The step graph after pairing the darts has $m$ vertices, one
per original pair. The active darts add one loop per vertex.
Use the $m$ steps off a spanning tree as a basis of the first
free factor, with all other first labels empty. Its boundary
product cancels. Going to an opening along the steps, reading
its active loop and returning gives $(1,H_{l_i})$ in the two
bases. These generate the second factor and the step loops
project onto the first. The
[direct product test](direct-product-generation-on-the-schreier-graph-of-any-matching.md)
now applies with $3m-1$ edges and total label length at most
$m+L$. The boundary order recovers the original matching by
discarding the steps at fixed positions. This proves (3) via
the six returns $t,p,q,pt,qt,qp^{-1}$ of $F(t,p,q)$.

The length-three reduction also works for this order. Replace
each pair by its run as before, consecutive in the new order
and ordered within the run by increasing close. Outside queries
read the original word at its close and the inverse at its
opening whenever the pair precedes them. The query of a member
of a run reads its original query conjugated by the product
from the deeper members. This is still one.

Another way to implement (4) is to insert pairs in $\prec$
order. At insertion the middle product $M$ of the already
inserted $H_t$ between the two new endpoints, read backwards,
is known. Choose $x_l,A$ and put $x_r=M x_l$. With these
choices the new segment reads $H_r M H_l=M$ backwards. Later
insertions do not alter the equations for earlier pairs.
Common left translation of all $x_t$ restores $x_{2m}=1$.
The charge for this description uses only the final successive
differences of the $x_t$ and the active words.

[Checks of arbitrary orders and their length-three reductions](verify_exact_gap_equations.py)
