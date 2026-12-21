# Protecting the next pivot in the flag mother

Let $\Gamma=A_4*_{C_3}S_3$ with $p=b^{-1}t$ in the
[flag coordinates](a-quarter-bound-in-the-flag-mother.md#the-return-matrix).
Count conjugacy classes of index $12N$ subgroups $H$ with both
finite factors free on the cosets. Let $R_H$ be the normal closure
in $H$ of all first returns of $p$, and set
$$
                d(H)=\dim_{\mathbb F_2}((H/R_H)_{\rm ab}\otimes\mathbb F_2).
$$
Then
$$
 \log\#\{[H]:d(H)\le h\}
   \le \frac{319N+1685h}{1938}\log(N+1)+O(N).
$$
In particular
$$
                    \log S_N\le\frac{319}{1938}N\log(N+1)+O(N).
$$

The new binary estimate uses at most **$11n/57$ seeds** on any
nonsingular binary matrix of order $n$ with at most three nonzeros
per row. Apply the [linear decoder](linear-decoder-for-cubic-parity-pruning.md)
to the remaining independent rows in the
[short return estimate](used-turns-and-batches-of-short-returns-in-the-flag-mother.md).
There $\rho=5/34$, $A=11/34$. Substituting $\theta=11/57$ gives
$\theta(1-\rho)=319/1938$ and $1-\theta+\theta A=1685/1938$.
The reduction to $S_N$ uses normal generation, hence $d(H)=0$.

## The binary algorithm

We refine the [choice before the distant deletion](choosing-the-row-before-the-distant-deletion.md).
The row labels stand for unknown registrations. Count by $\ell$
all columns of degree one or two, even at intermediate stages.
At an ordinary bounded-degree choice every row has degree three,
the low columns have degree two and form a forest on the rows,
and the other columns have degree three or four. Degree-four
columns are high. A low row is an endpoint of a low edge.
Write $m$ for the number of rows removed in a round,
$\sigma\in\{0,1\}$ for the number of seeds, and $a=m-5\sigma$.

Use the earlier priorities, with the modifications proved below.

1. Take the free operations on rows of degree one or two and on
   singleton columns. Also pre-empt when two entries of a cubic
   column are joined by a path of one or two low edges. The sum
   with that path isolates the remaining row.
2. At maximum column degree at least five use the
   [high-degree step](one-fifth-by-propagating-two-entry-returns.md#the-high-degree-rounds),
   except for the one postponement below.
3. Otherwise choose a row set $U$ as before. In a tree with at
   least five rows take a connected subtree of size five through
   nine. Otherwise use a whole largest component, including an
   isolated row if there are no low edges. At size two use the
   priorities below. Take $i\in U$ and look for an admissible
   distant column $j$ in the support of $M^{-1}e_i$ for the
   current matrix $M$. Require degree at least three when
   $|U|\le4$. Exclude a fixed sufficiently large incidence
   neighbourhood of $U$, also of every low and high column when
   $\ell\le200$. We may increase all fixed radii, for example to
   at least 100, without changing the asymptotic cost.

If found, seed $i$, discard $j$, clear $U$ along its tree, and
reverse on the rows at $j$. This removes $|U|+\deg j$ rows. The
two regions are disjoint. At $U$ the tree edges and the rows are
simply removed. A missing distant choice gives a bounded forward
witness, with the largest participating history discarded. The
earlier proof covers this unless we impose extra exclusions, which
we justify separately. The small inverse blocks, bounded sums and
merges are exactly those of the linear decoder.

Call a seeded round of size four or five a four or five. All other
rounds are positive. A four starts at $\ell=0$ and creates at
least three low columns. Each positive round loses at most $5a$
low columns. Indeed a free step loses at most its size, and a
seeded high step loses at most $m-1$ by the usual rule of at
most one loss per reverse step. A distant choice loses at most
$|U|-1+\deg j+[j\text{ low}]$. A seeded six cannot discard a low
column, and for $m\ge7$ we have $m\le5(m-5)$.

## Excluding a loss before the next pivot

Suppose the low forest is a nonempty matching. A contact is a
cubic column meeting a low row. Its owners are the low edges it
meets, one per low row by priority 1. Denote their contact counts
by $q(U)$. Call an owner rich when $q(U)\ge2$. A multiple contact
has two or three owners. Two single-owner contacts are paired here
if they share an isolated row, even when their owner is the same.
Use the following tests in order.

* **A3, A2.** Prefer a three-owner contact with every owner rich.
  Next prefer a two-owner contact with both rich. Remember that
  contact and take $U$ at it. Exclude a distant contact whenever
  one of its owners has $q=1$. Thus in A2 the distant column has
  at most two low rows.
* **A1.** If any multiple contact has a rich owner take that owner.
  Exclude all multiple contacts.
* **B2.** If a pair of single-owner contacts has both owners rich,
  choose one of those owners. Exclude all multiple contacts.
* **A0.** If a multiple contact remains, take any owner. Exclude
  all contacts.
* **B1.** If a pair remains take an owner in the pair. Exclude all
  contacts.
* **C.** Choose an edge $U$ with $q(U)>0$ such that $U$ also meets
  a high column with at least three low rows. Exclude all contacts.

There is one tie rule. After a B1 or C five, if a five is still
possible, do A0 before B2. Only boundedly many B2 pairs can now
exist. Before the previous round there were none and the round
changed only boundedly many incidences in a bounded-degree graph.
The occurrence of a B2 pair is decided within bounded distance.

When all tests fail use the [four-contact lemma](forcing-four-contacts-in-the-binary-return-matrix.md),
excluding all distant contacts. If no edge has a contact, the
previous separate square block argument precludes a five.
Indeed all high incidences are exhausted by the low rows.

To verify the exclusions, call a column participating if it occurs
in $M^{-1}e_i$. If an owner has only one contact and it participates,
summing the two row equations on the owner forces a participating
high column nearby, unless the owner contains $i$. Thus the exclusions
through B2 are legal. In A0, B1, C and the nonexceptional case,
a participating contact still unaccounted for has a single rich
owner. At an isolated row of this contact another participating
column is required. It is either high, a noncontact, already covered
by the one-contact rule, or gives a B2 pair. Only boundedly many
of the last kind are possible by the choice order. If there is no
legal distant column, all participating nonlow columns therefore
lie within bounded distance of a bounded set. The same holds for
participating low edges by the equation at an endpoint other
than $i$. This proves the bounded fallback in all cases.

A five gains at least $q(U)-1$ low columns at $U$ and loses at most
one per low row at $j$. Each A five makes a component of size at
least three, so forces a positive round next. In B2 and B1 the other
contact either becomes another new edge at the same row or becomes
a multiple contact. In B2 with distinct owners that other owner
remains rich, so A3, A2 or A1 applies if a five follows. For C the
high column becomes a multiple contact or an edge touching an old
low edge. Thus each run of fives ends in at most two exceptional
fives, and the earlier prefix is nonexceptional. Only A3 and A2
can lose anything, at most two and one respectively.

## One postponement

**After a five that lost low columns**, retain the free priority 1,
but skip priority 2 for just the next round. This is permissible
because the previous matrix had maximum column degree four and
at most three merges intervened, so the new degree is bounded by
16. If necessary exclude all columns of degree at least four in
the small-range neighbourhood rule. There are at most $\ell$ of
them by the degree sum when rows are cubic. We have a low component
of size at least three, so use the tree case, breaking ties of size
three in favour of the component created at the remembered contact.
The inverse fallback still holds. For a largest size of three or
four each low component supporting participating low edges meets
$i$ or a participating nonlow column, by the forest boundary.
At larger sizes only a bounded neighbourhood is excluded.

We claim that the cost in low columns of the exceptional suffix
**together with** its following positive round is at most $5a$.
If that round is free the combined loss is at most $2+a$.
If $a\ge2$ the combined loss is at most $2+(a+5)\le5a$.
Otherwise after a loss we face a distant six, hence a tree of size
three and a cubic distant column. A3 is impossible, since the
remembered contact would have joined two other distinct low edges
and given a component of size at least four.

In A2 the other owner at the remembered contact had a second contact.
If it also met $U$, two new edges would meet this other owner,
forcing size at least four since the low graph is a forest.
Otherwise it survives as a cubic column meeting the chosen
three-row tree. Meeting that tree twice would trigger the free
priority. Consequently at least one low edge is created by deleting
this tree, and the distant part of the six cannot touch it.
The loss is at most $2+3-1=4$, enough to pay for the preceding
A2 loss as well.

## Balancing the gains

Split the algorithm just before each four. Each interval ends at
$\ell=0$. In one interval write $F\in\{0,1\}$ for the number of
fours, $P$ for the total positive credit, $r$ for the number of
maximal runs of fives, $G$ for their total nonexceptional count
and $s$ for the number of seeds. Each run ends just before a
distinct positive round. Put $D=P-r$. By the four-contact lemma
and the joint loss bound,
$$
 3F+(8G-5r)/3\le5P,\qquad
 s\le F+G+2r+P\le (44P-21D-F)/8.                              \tag{1}
$$
We want $8s\le44(P-F)$. Thus only $F=1$, $D\le2$ require attention.

Consider the last $t=\min(5,r)$ runs. From their start at most
$t+D$ positive units remain. At any stage there the low count
is at most $5(t+D)+2t\le45$ by counting possible losses backwards.
The following small-range improvements therefore hold.

* A five loses nothing. Every distant choice at these bounded
  steps is cubic, surrounded by cubic columns on its neighbouring
  rows. Every previously low column away from the deleted tree
  survives, as do the low columns newly created at the tree.
  Hence a distant positive of credit $a$ costs at most $a+1$.
* For a seeded high step immediately following a five, count zero
  loss against the low columns just guaranteed. Every column
  of degree at least five arose from the distant merges, so
  its reverse steps miss all these protected columns. Restriction
  by the seed can shorten one to a singleton, still counted.
  The same protection applies after a four or a distant positive.
* Thus each of the last $t$ runs together with its following
  positive round saves at least three in (1), since $a+1\le2a$.
  Free steps cost at most $a$. If the last round is a positive
  unit following a five, it saves at least four.

For the last assertion, a seeded distant six cannot finish in the
small range. At its distant end the three neighbouring rows are
each cleared by a merge. Until cleared, an affected row with two
entries cannot lose both, by invertibility. Each merge preserves
the parity of the sum of the degrees of the merged columns.
The inputs here all had odd degree, independently of the tree
deletion. If every output had odd degree, every merged group would
have an odd number of inputs and would use an even number of merges.
This contradicts the three merges. An even nonzero column precludes
both the next cubic restart and the empty matrix.

The improved right side in (1) gives the desired inequality whenever
$21D+9t\ge43$. This covers $D=2$ with a run, $D=1$ with at least
three runs and $D=0$ with at least five runs. For $r=0$ we have
$s\le1+P$ and $P\ge2$. Indeed the three initial low columns cannot
disappear in a single positive unit in the small range. The
small-range bounds apply throughout any interval below since
$5P+2r\le28$.

Two initial observations settle the short intervals. A five
immediately following the four gains at least three, and so does
a second five immediately following that one. Before the first
positive, all new low edges near the initial deletion have only
cubic contacts. Initially the entire matrix was cubic. The distant
merges involve only cubic columns, and cannot produce a new low
edge without a cancellation at another surviving row, which
would force a free positive next. Indeed without such a cancellation
a merged group of $b\ge2$ columns has degree $3b-2(b-1)=b+2$.
All high columns are therefore far from the first choice of a low
edge. That deletion creates only low edges from its cubic contacts,
and the two distant regions stay far from every possible next low
edge by the exclusion rule. This proves the two gains, including
when the second five ends the run.

* If $D=0$, each positive round is a unit following a run,
  so together they cost at most $2P-1$. The first four and
  the first five already give six. Thus $P\le3$ is impossible.
  At $P=4$ the first run has just one five, and at most one
  further nonexceptional five is possible since each gains at
  least one. Hence $s\le1+2+8+4=15$.
* If $D=1$, $r=2$, then $P=3$ and (1) with the six saved units
  gives $3+(8G-10)/3\le9$. Thus $G\le3$ and $s\le11$.
* If $D=1$, $r=1$, then $P=2$. A single positive of credit two
  after a run costs at most three against its guarantees, which
  cannot pay for the initial six. If two positive units are
  separated by the run, the first follows the four and the last
  follows the run. Their cost is at most $2+1$, so $G=0$ and
  $s\le5$. With consecutive positive units at the end, their
  cost is at most $2+5$. Consequently at most one five can
  precede them, and $s\le4$.

This proves $2s\le11(P-F)$ on each interval. Summing and using
$n=5s+P-F$ on the totals gives $57s\le11n$.

[Checks of the exclusions, losses and integer balance](verify_protected_flag_pivots.py)
