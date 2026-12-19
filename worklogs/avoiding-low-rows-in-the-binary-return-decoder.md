# Avoiding low rows in the binary return decoder

In the flag mother $\Gamma=A_4*_{C_3}S_3$, count conjugacy classes
of index $12N$ subgroups with free restrictions to the factors.
Let $\delta(H)$ be the binary defect after killing the first returns of
$b^{-1}t$.
Then
$$
 \log\#\{[H]:\delta(H)\le h\}
 \le \frac{24696N+127841h}{146705}\log(N+1)+O(N).
$$
In particular
$$
                 \log S_N\le\frac{24696}{146705}N\log(N+1)+O(N).
$$

The new matrix estimate is **at most $12n/61$ seeds** in every
invertible binary matrix of order $n$ with at most three nonzero
entries per row. The [linear record](linear-decoder-for-cubic-parity-pruning.md)
still applies. Substituting $\theta=12/61$ into the
[first-contact estimate](first-contacts-of-short-cycles-in-the-flag-mother.md)
gives the two coefficients above, since
$\rho=347/2405$ and $A=833/2405$ there.

## A choice of inverse pivot

Use the [two-entry algorithm](growth-of-two-entry-columns-in-the-flag-mother.md)
with two changes. In the priority where all rows have degree three
and columns have degrees two through four, let $\ell$ count the
degree-two columns. They are the low edges on the row set and
form a forest. There are also $\ell$ high columns of degree four.
A low row is incident to a low edge. A contact is a degree-three
column meeting a low row.

1. Use the exclusion neighbourhood of **all** low and high columns
   when $\ell\le 200$, increasing the earlier fixed cutoff of 20.
   Keep radius 16 in the incidence graph and always exclude the
   radius-16 neighbourhood of the chosen row set $U$.
2. In the low matching case with positive contact count, when
   neither test A nor test B applies, exclude every contact as a
   candidate for the distant column $j$. Do this also for large
   $\ell$.

For clarity, the selection in the matching case first tests for a
contact with two or more low rows (A), then for contacts with a
shared isolated row (B), then for a low edge with a contact that
also meets a high column having at least three low rows (C). Here
in C it is the low edge that meets the high column. In each case
take the corresponding low edge as $U$. After these tests the
algorithm chooses a low edge with at least three contacts if
possible and otherwise a specified one with two contacts.

To justify the additional exclusion write $M$ for the current
matrix, fix $i\in U$ and put $w=M^{-1}e_i$. Each contact has
two isolated rows and neither belongs to any other contact.
At either of these rows the sum of the participating columns is
zero. So any contact in $\operatorname{supp}w$ is within distance
two of a participating high column or a participating degree-three
noncontact. At a participating low column there is likewise an
adjacent row other than $i$, and there must be a second participating
column there. It cannot be low because the low edges form a matching.
Thus in the absence of a permitted $j$ the entire support of $w$
is in a fixed-radius neighbourhood of $U$ and, only in the small
case, at most 400 exceptional columns. All incidence degrees are
bounded here. This gives the same free bounded forward step,
deleting the largest participating history, as before.

## Changes in the number of low columns

As in the previous proof a round with $m$ removed rows and
$\sigma\in\{0,1\}$ seeds has credit $m-5\sigma$. Call rounds
with one seed and four or five removals fours or fives. All
other rounds have positive credit. A four starts with $\ell=0$
and leaves at least three low columns. A five uses a low edge
$U$ and a distant column $j$ of degree three. Every contact of
$U$ becomes a low edge, since one containing both ends of $U$
would already have triggered a free step. The deletion at $U$
loses one low edge.

Fives of types A, B, C are exceptional. The earlier local
argument gives at most two exceptional fives at the end of any
run of consecutive fives. A type A forces the next round to
be positive, and B or C forces A if another five follows.
Together these exceptional fives lose at most four low columns.
When $\ell\le200$ they lose none in net, since the distant
operation avoids all low edges and at least one is created at $U$.

Every nonexceptional five now gains at least **two** low columns
if it uses at least three contacts and at least **one** if it
uses two. Indeed the three rows at the discarded $j$ are all
isolated by the new restriction. The reverse steps there cannot
remove any low column present before the round. By the
[two-contact selection](growth-of-two-entry-columns-in-the-flag-mother.md#which-low-edge-to-take),
two successive nonexceptional fives in one run cannot both use
two contacts. Thus $G$ nonexceptional fives over $r$ runs gain
at least $(3G-r)/2$ low columns. A run of fives must be followed
by a positive round since the last five leaves a low edge.

A positive round of credit $a$ loses at most $8a$ low columns,
by the [previous estimate](growth-of-two-entry-columns-in-the-flag-mother.md#two-units-of-positive-credit-after-each-four).

## Balance between cubic matrices

Split the run just before each four. Each interval starts with
at most one four and ends with $\ell=0$, including termination.
Let $F\in\{0,1\}$ denote its four count, $P$ its total positive
credit, $s$ its seed count. Write $G,r$ as above within this
interval. We have $r\le P$ and
$$
     3F+(3G-r)/2\le8P+4r,\qquad
     s\le F+G+2r+P\le (34/3)P-F .                               \tag{1}
$$
This gives $s\le12(P-F)$ when $F=0$ or $P\ge17$.

Suppose $F=1$ and $P\le16$. Every intermediate count $\ell$
is at most $12P\le192$. Indeed starting anywhere in the interval,
the remaining losses can be at most $8P$ from positive rounds and
$4P$ from exceptional fives, and the interval ends at zero. Thus
the stronger exclusion is in force throughout.

Here the **first positive round after a four or five** can be
charged at most $4a$ losses against the lower bounds above.
For two consecutive rounds this is a joint bound, ignoring any
surplus creation in the first round. The details are as follows.

* A single free deletion loses at most four low columns. A free
  inverse block of the degree-five rule touches at most six
  columns and has at least two rows, since a single row of degree
  three cannot be a unit.
* In the distant deletion rule the column $j$ must have degree
  three by exclusion. Its reverse steps avoid the old low edges.
  At most $|U|$ low edges are lost on the tree side, counting the
  possible edge leaving the subtree. Here $a=|U|-2\ge1$ and
  $|U|\le 4a$.
* In the seeded high-degree rule a column of degree at least
  five must have been created by the immediately preceding
  four or five. Before that round all columns had degree at
  most four. Its operation at $U$ only decreased degrees.
  Every new column of degree at least five came from the reverse
  steps at its distant $j$. All rows of such a column lie within
  distance three of that $j$ in the graph before those steps,
  since only columns meeting its original three neighbours were
  combined. They are disjoint from the endpoints of all surviving
  old low columns and the low columns guaranteed at $U$. This
  follows from the two radius-16 exclusions. In the high-degree
  round the seed row itself can lose at most three of those
  protected columns. The reverse steps at the high column
  cannot touch any of them. Any lost low columns newly created
  near $j$ were surplus to the lower bound for the four or five.
  This proves the joint charge in the remaining case.

In this interval $P\ge2$ by the
[two-credit argument](growth-of-two-entry-columns-in-the-flag-mother.md#two-units-of-positive-credit-after-each-four).
It also follows directly. With just one positive unit it must come
last. The low count just before it is at least three.
A reverse deletion touches at most two low columns and a forward
deletion leaves any surviving low column at degree at most two.
A seeded distant six can remove only the two low edges of a
three-row tree. A high-degree six leaves the low column created
at the preceding $U$ untouched or shortened to a singleton by
the seed, in either case precluding a cubic or empty result.

Each of the $r$ runs ends just before a different positive round.
Use the improved charge there and the zero loss of exceptional
fives. We get
$$
     3+(3G-r)/2\le8P-4r,\qquad
     s\le 1+G+2r+P\le (19P-r)/3-1\le12(P-1)
$$
for $P\ge2$. This closes the last interval case. Summing
$s\le12(P-F)$ and using $n=5s+P-F$ gives $61s\le12n$.

[Exact elimination and balance checks](verify_two_entry_growth.py)
