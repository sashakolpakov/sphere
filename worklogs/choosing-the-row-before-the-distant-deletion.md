# Choosing the row before the distant deletion

In the flag mother $\Gamma=A_4*_{C_3}S_3$ count conjugacy classes
of index $12N$ subgroups with free restrictions to the two factors.
Let $\delta(H)$ be the binary defect after killing the first returns
of $b^{-1}t$. Then
$$
 \log\#\{[H]:\delta(H)\le h\}
    \le \frac{45276N+237181h}{271765}\log(N+1)+O(N).
$$
In particular the leading coefficient for $S_N$ is at most
$$
                  \frac{45276}{271765}
                   =\frac16-\frac{109}{1630590}.
$$

The new estimate is **at most $22n/113$ seeds** for every invertible
binary matrix of order $n$ with at most three nonzero entries per row.
Apply the [linear record](linear-decoder-for-cubic-parity-pruning.md)
and substitute $\theta=22/113$ in the
[first-contact estimate](first-contacts-of-short-cycles-in-the-flag-mother.md).
Indeed $\theta(1-347/2405)=45276/271765$ and
$1-\theta+\theta(833/2405)=237181/271765$.

## Which columns remain low

Use the [two-entry algorithm](growth-of-two-entry-columns-in-the-flag-mother.md)
with the [distance exclusions](avoiding-low-rows-in-the-binary-return-decoder.md)
and the refinements below. In the accounting let $\ell$ count every
column of degree **one or two**, including at intermediate stages
between rounds. In the bounded-degree priority all rows have degree
three and columns have degrees two through four. There $\ell$ again
counts just degree-two columns. They form the low forest on the rows,
as a cycle would be a column dependence. The number of degree-four
columns, called high in this priority, is also $\ell$ by the degree
sum. Low rows lie on edges of the forest. All other rows are isolated.

Retain the following priorities, restarting after every round.

1. Use a free reverse step at a row of degree one or two, or a free
   forward step at a singleton column. Also pre-empt with a free
   forward step whenever a degree-three column meets two rows joined
   by **one or two** forest edges. Adding the columns along that path
   isolates the third row, since the path sum is supported on its
   two ends. Delete a participating column of largest history mass.
2. At maximum column degree at least five use the
   [high-degree rule](one-fifth-by-propagating-two-entry-returns.md#the-high-degree-rounds).
   A seed deletes the chosen column and its row, then the surviving
   neighbours of the column are deleted by reverse steps. At degree
   five seed a nonincident inverse-supported row if possible, and
   otherwise use the free inverse block. At degree at least six
   any inverse-supported row works.
3. In the bounded-degree priority take $U$ as before. For a tree of
   size at least five use the rooted subtree of size five through
   nine. Otherwise take an entire largest component, with the
   matching choices below. In the three-row case allow the tie
   choice specified in the next section. Pick $i\in U$. Seek a
   column $j$ in the support of $w=M^{-1}e_i$ for the current
   matrix $M$, requiring degree at least three if $|U|\le4$.
   Exclude the radius-16 incidence neighbourhood of $U$ and, for
   $\ell\le200$, those of every low and high column. Impose also
   the exclusions below. If successful, seed $i$, discard $j$,
   clear $U$ by the forward tree steps and reverse on all the
   original neighbours of $j$. This removes $|U|+\deg j$ rows.
   Otherwise use the bounded forward step with $w$ and discard
   a participating column of largest history mass.

A round's credit is $a=m-5\sigma$ for $m$ rows removed and
$\sigma\in\{0,1\}$ seeds. A four or five means a seeded round
removing four or five rows. Every other round is positive.

Here are the basic loss bounds with the new $\ell$. Restricting
surviving columns at a seed or forward deletion cannot lose a
low column, since invertibility excludes zero columns. A discarded
column may cost one. A reverse step costs at most one, since when
two columns of degree at most two merge they share the removed row
and their nonzero sum still has degree at most two. A free inverse
block of $m$ rows touches at most $m$ columns besides the discarded
degree-five column, so costs at most $m$. Thus free rounds cost at
most $a$. In priority 2 a seeded round costs at most $m-1$. In
priority 3 it costs at most $|U|-1+\deg j$ plus one if $j$ itself
is low. A positive seeded six cannot use a low $j$, since that
would require $|U|=4$. Hence **every positive round costs at most
$5a$**, using $m\le5(m-5)$ for $m\ge7$.

## Matching choices and their exceptions

Suppose the low edges form a nonempty matching. A contact is a
degree-three column meeting a low row. Write $q(U)$ for the
number of contacts at a low edge. None meets both ends of that
edge by priority 1. A contact is multiple if it meets at least two
low rows. If no contact exists, the low and high columns exhaust
the incidences of the low rows and form a separate square block,
so an eligible $j$ has degree four. Otherwise use these choices
in order.

* **A.** If there is a multiple contact whose incident low edges
  **all** have $q\ge2$, take one such contact and choose $U$ at
  it. Remember the contact. Otherwise, if there are multiple
  contacts, take $U$ at one and exclude all multiple contacts
  as choices of $j$.
* **B.** If two contacts share an isolated row, take $U$ at a
  contact in such a pair, preferring $q(U)\ge2$. If there is
  no such choice with $q(U)\ge2$, exclude every contact as $j$.
* **C.** If a low edge with a contact also meets a high column
  incident to at least three low rows, take this edge.
* Otherwise take an edge with $q\ge3$ if possible. Failing that
  use the [two-contact choice](growth-of-two-entry-columns-in-the-flag-mother.md#which-low-edge-to-take).

In C and the last case exclude all contacts as $j$. The extra
exclusions in A and B still admit a bounded inverse fallback.
Call a column participating if it is in the support of $w$. A
participating contact at a low edge with $q=1$ is near $i$ or
within distance four of a participating high column. Indeed sum
the two row equations on that edge. The low edge cancels and
there is just one contact, so away from $i$ some high column
must participate. This handles every excluded multiple contact
in A, and every contact sharing an isolated row in the exclusion
case of B. At an isolated row of a contact with no such sharing,
a second participating column must be high or a degree-three
noncontact. This also covers C and the last case. Finally any
participating low column has an endpoint other than $i$ with a
second participating column, necessarily nonlow. Thus if no $j$
is available, every participating column is within bounded distance
of $U$ or, in the small case, the at most 400 exceptional columns.
All degrees here are bounded. In other forest cases the
[previous support argument](growth-of-two-entry-columns-in-the-flag-mother.md#conventions-for-a-round)
is unchanged. All new forward steps therefore have bounded support
and the largest-history rule still gives linear total record cost.

A four starts at a cubic matrix and creates at least three low
columns. A five uses a low edge $U$ and a distant degree-three
$j$. The contacts at $U$ all become low edges. On the distant
side at most one old low edge is lost per low row at $j$, since
only columns incident to original neighbours of $j$ can take
part in the reverse steps and the old low edges are a matching.
The [local consequences of A, B and C](growth-of-two-entry-columns-in-the-flag-mother.md#which-low-edge-to-take)
are unchanged. In a run of consecutive fives they occur only at
the end, at most twice. A forces a positive round and B or C
forces A if another five follows.

Thus B loses nothing, since either $q(U)\ge2$ and $j$ has at
most one low row, or $j$ has none. C also loses nothing. A loses
at most two, since in the unrestricted choice $q(U)\ge2$ and
in the restricted choice $j$ meets at most one low row. Each
other five gains at least two if $q(U)\ge3$ and at least one
if $q(U)=2$. By the two-contact choice two successive fives of
this last nonexceptional kind cannot both use $q=2$. In particular
$G$ nonexceptional fives over $r$ runs gain at least $(3G-r)/2$.

### Charging a loss of two in A

Such a loss requires the remembered multiple contact, $q(U)=2$
and three low rows at $j$. The round creates no column of degree
at least five. At the distant end each of the three original
neighbours of $j$ has its own low edge, distinct by priority 1.
Until that row is deleted its low edge is untouched by the other
reverse steps. A merge with a degree-two column cannot raise
the degree of the other column. The $U$ end only lowers degrees.

Let $W$ be another low edge at the remembered contact. After the
five, this contact has become a low edge incident to $W$. The
following positive round of credit $a$ loses at most $5a-1$.
This is immediate if free or if $a\ge2$, since for the latter
a seeded round loses at most $a+5$. A seeded unit could only
be a distant six. The low component containing $W$ has at least
three rows, so for a six the largest size is exactly three and
the distant column has degree three. **Choose the component of
$W$** among any ties.

The edge $W$ originally had a second contact. If that contact
met $U$, it too became a low edge meeting $W$, producing a tree
of size at least four by independence. Otherwise it remains a
degree-three column at this three-row tree. These statements are
local to the remembered contact, protected by the preceding
radius-16 exclusion. If the second contact met two rows of the
tree, priority 1 would apply by the two-edge path rule. So the
tree deletion creates a new low column from this contact, away
from the new distant operations. The loss is at most $2+3-1=4$.
This proves the joint claim.

Consequently the exceptional fives at the end of a run and its
following positive round together lose at most $5a+1$.

## Using the last three runs

Split the sequence immediately before every four. Each interval
has $F\in\{0,1\}$ fours, $r$ maximal runs of fives, $G$ nonexceptional
fives and total positive credit $P$. Its end has $\ell=0$. A five
leaves a low edge, hence each run ends just before a distinct
positive round. Put $D=P-r\ge0$ and let $s$ count the seeds
in the interval. From the preceding accounting,
$$
 3F+(3G-r)/2\le5P+r,\qquad
 s\le F+G+2r+P\le(22P-7D)/3-F .                                  \tag{1}
$$
We claim $3s\le22(P-F)$. This holds already when $F=0$ or $D\ge3$.

Let $F=1$ and $D\le2$. There are at least two positive units
after the four by the
[two-credit argument](growth-of-two-entry-columns-in-the-flag-mother.md#two-units-of-positive-credit-after-each-four).
Indeed a four gives at least three low columns, and fives begun
at $\ell\le200$ never lose any. If $P=1$ then the final round
must be that single positive unit and $\ell$ throughout is at
most seven by counting potential losses backwards. A free deletion
loses at most one, and a seeded six immediately following a four
or five at this cutoff loses at most two against the guaranteed
count, as detailed next.

For a four or five with $\ell\le200$ the distant deletion is
disjoint from every old low edge. The surviving old edges and
all guaranteed new low columns on the $U$ side are protected.
A subsequent seeded high-degree round can be charged zero against
this count. Indeed every column of degree at least five must have
been made by the preceding reverse steps, supported within distance
three of the preceding $j$ in the old incidence graph. Such a
column misses all endpoints of the protected columns by the two
radius-16 exclusions. The seed may shorten a protected column,
but a singleton still counts. The reverse steps cannot touch
any protected column.

For a subsequent seeded distant round also starting at $\ell\le200$,
the new distant column necessarily has degree three and its reverse
steps miss every low column. The loss is at most $|U|-1=a+1$.
Hence a run of fives and its following positive round in this
small range cost at most $2a$ against the guaranteed counts,
including the zero net loss of the exceptional fives. This saves
at least four units from $5a+1$, and so saves at least eight in
the bound for $3s$ in (1).

From the beginning of the last $t=\min(3,r)$ runs, at most
$t+D\le5$ positive units remain. At any such stage $\ell$ is at
most $5(t+D)+2t\le31$ by the individual loss bounds and the
terminal zero. The small-range charges therefore apply to these
runs. For $P\ge3$ we have $7D+8t\ge19$, giving
$$
                 3s\le22P-3-7D-8t\le22(P-1).
$$

### The two-unit endpoint

For $P=2$ the whole interval is in the small range, since the
remaining losses never exceed $5P+2r\le14$. We need $s\le7$.
The case $r=0$ is immediate.

A final seeded distant six is impossible. The three rows at $j$
each have two other incident columns and all those columns had
degree three before the round. Their incidences are disjoint
from the tree deletion. After discarding $j$, each of its three
rows is cleared by a merge. Indeed any earlier merge leaves an
unprocessed two-entry row with two or zero entries, and zero
is excluded by invertibility. Each merge preserves the parity
of the sum of the two column degrees. After three merges on
this set of odd columns at least one surviving column is even.
Otherwise each surviving sum would have an odd number of original
contributors and hence an even number of merges in its history.
Thus the matrix cannot be empty or cubic.

If $r=2$, each run is followed by a positive unit. The first
costs at most two and the last at most one, since a seeded high
round costs zero jointly and a distant six cannot finish. Thus
$3+(3G-2)/2\le3$ and $G=0$, giving $s\le1+4+2=7$.

If $r=1$, the total positive cost against the guarantees is at
most six. A single credit-two round after the run costs at most
four. With two positive units the first follows a four or five
and costs at most two. If either is free their costs together
are at most $1+5$. If both are seeded and the second follows a
five the small-range bound applies twice. For consecutive seeded
units, a first high-degree step is charged zero against the preceding
guarantees and the second costs at most five. Otherwise the first
is distant and the second must be high. Here again all columns of
degree at least five arose from reverse steps at that first distant
column. They miss every pre-existing low column surviving the tree
deletion, by the same exclusion argument. Thus together these two
steps cost at most the two tree edges. We conclude
$3+(3G-1)/2\le6$, giving $G\le2$ and $s\le1+2+2+2=7$.

This completes $3s\le22(P-F)$ in each interval. Summing and using
$n=5s+P-F$ for the totals gives $113s\le22n$. In particular this
also implies the intermediate estimates $41s\le8n$ and
$61s\le12n$.

[Binary elimination, local priorities and balance checks](verify_two_entry_growth.py)
