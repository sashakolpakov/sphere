# Growing four-contact edges from two roots

In the [four-contact lemma](forcing-four-contacts-in-the-binary-return-matrix.md),
one can get arbitrarily close to three units of growth per
nonexceptional five. For any fixed integer $K\ge6$, put
$\alpha=3-2/K$. There is a rule with gain at least
$$
                        \alpha G-(\alpha-1)r                         \tag{1}
$$
on the nonexceptional parts of $r$ runs containing $G$ such fives.
The size of the bounded inverse fallback depends on $K$.

## The local computation

Use the terms of the four-contact lemma. At an ordinary
nonexceptional step the low edges form a matching. Each contact
has one low row and two isolated rows, all these isolated rows
distinct across the contacts. No high with at least three low
rows touches an active edge. A cubic column cannot contain both
ends of a low edge. Refer to these conditions, with all rows
cubic and all column degrees between two and four, as the local
tests.

In a trial, take an active edge $U$ by simply deleting its two
rows and the low column. Call the two surviving rows of a contact
at $U$ a birth. They were isolated and now form a low edge.
The other low edges stay, and a contact at any such edge stays
a contact there. In particular their contact counts cannot drop.
A repeated incidence or an intersection with another low edge
that contradicts these statements would fail the local tests.
A new four-contact edge retains that count until taken.

Use blocks of up to $K$ steps. A plan succeeds if it reaches $K$
or fails a local test after a step, with
$$
                         \sum_U (4-q(U))\le 2                       \tag{2}
$$
on its choices. The only plans needed have at most two initial
low edges as roots. All other choices are newly born four-contact
edges. A root may be taken after a previous root and some of its
descendants. A single four-contact edge is also a complete block.

As in the earlier lemma, protect the initial incidence balls around
**both** roots for the whole plan. Radius $10K+40$ suffices.
Everything altered in the trial lies within distance $4K+4$ of a
root, and failure of a test has a witness at bounded additional
distance. Ban distant choices within current distance 16 of any
surviving remembered site. These are bounded additional exclusions.
The distant reverse operations cannot touch this part. Thus as
long as actual nonexceptional fives continue, the indicated
choices in the trial remain available locally. A failed test
ends such a stretch. A positive round or exceptional five anywhere
can truncate the plan earlier. We need no testing or transmission
of unknown future distant choices. We may first choose a successful
plan using just the current bounded-degree matrix.

A full block gains at least $\alpha$ per step on average. A prefix
of $g\ge1$ steps gains at least $3g-2\ge\alpha g-(\alpha-1)$.
Only the last block of each stretch can be incomplete. It remains
to prove that a plan or single four-contact step always exists
when there are active edges.

## Available high incidences

Suppose no plan succeeds and no edge has four contacts.
Use the first two short rules in the earlier lemma, **excluding**
the $3,4,4$ rule. All their terminal choices satisfy (2), including
the two-step choice with both $q\ge3$. Hence none applies.

As before let $n_i$ count edges with $i$ contacts and put
$a=n_1+n_2+n_3$, $B=n_1+2n_2+3n_3$. A contact at a three-contact
edge $U$ is blocked if some isolated incidence at this contact
lies on a high disjoint from $U$. If there are $b>0$ such
incidences, give each weight $1/b$. A contact with no such
incidence is free of obstructions. For a high $H$ write $w_H$
for its total weight, and set
$$
      c_H=\#\{\text{isolated rows of }H\}
                    -\#\{\text{active low rows of }H\}.
$$
Here and below *initial* refers to the beginning of the block.
We have $w_H\le c_H$, strictly when $H$ has just one low row
and that row is active. The total capacity is
$\sum c_H=2B-4a=2n_3-2n_1$.

Let $S$ consist of three-contact edges with at least two free
contacts. Every other three-contact edge contributes at least
two units of weight. Consequently
$$
                         \sum_H(c_H-w_H)\le 2|S| .                 \tag{3}
$$

We will count new low rows on **surviving** highs. A surviving
high is one which still has degree four at the time considered,
so has all its original rows. Suppose the trial has taken one
root in $S$ and thereafter only four-contact edges born from
initial cubic columns. A new low row created after the root
step lies on no initial contact. Indeed the contacts at the
root have already become low. The other old contacts persist
at their original edges and cannot touch another low row.
Thus such a row uses a position of weight zero on any surviving
high. A surviving high initially meeting two low rows including
an active one cannot receive any new low row at all, by the
local tests. Its original active edge has stayed active since
taking it would lower this high.

On each $H$ there are at most $2(c_H-w_H)$ possible positions
for these rows, summed even across trials if positions are
counted without repetition. For $H$ with no active row it
suffices to count the unweighted isolated positions. With one
low row, active, $c_H=2$ and $w_H<2$. If zero, one or two of
its isolated positions have positive weight, their total is at
most zero, one or $3/2$ respectively, as each weight is a unit
fraction. With three weighted positions none is available.
The two-low case with an active row was just excluded.

## Disjoint births

Make a separate trial for each $U\in S$. Take $U$, then take
four-contact edges born from initial cubic columns as long as
possible. By the assumption of no successful plan, these trials
last fewer than $K$ steps and pass every local test.

**Births from initial cubic columns in different trials have
disjoint rows.** Suppose a row is born at steps $i,j$ respectively
of two trials, choosing an overlap minimizing $i+j$. Run the
first through step $i$, then the second through step $j$,
stopping if the plan already succeeds. The second root is
untouched as an original low edge and still has at least three
contacts.

Here is the replay argument. All rows to be taken by the
second trial through step $j$, other than its root, were born
from initial cubic columns at steps strictly before $j$. They
were therefore never born from initial cubic columns in the
first prefix. In particular none was deleted by that prefix.
For each prescribed birth from an initial cubic column in the
second prefix through step $j$, its two rows also survive the
first prefix. If one had been deleted there, it would have been
born strictly before step $i$, contradicting minimality. Neither
can be an initial low row.

Thus each initial cubic column prescribing such a birth still
has all three rows until its intended step. If the intended birth
overlaps an already low row, the local tests fail at the latest
on taking that step. Otherwise the birth is reproduced. In the
replay each prescribed four-contact edge still has four contacts
when taken. Every one of its four other incidences is on a column
whose degree is at most its degree in the separate trial, since
the replay has deleted additional rows. A degree below three
there would already violate the local tests. These facts justify
the replay inductively. The total deficit in (2) is at most two,
one for each root.

The overlapping row is still low from step $i$ at the intended
birth at step $j$, since it is never taken before that birth.
The low column from step $i$ is still present, since taking one
of its ends would require taking the same low edge. The new
cubic column cannot be that low column. Hence a local test fails,
or we have already reached $K$, a contradiction.

## Ending the count

In a trial from $S$ let $m$ be the number of four-contact choices
after its root. At least two root contacts gave four-contact edges
and both must have been taken. Thus $m\ge2$. The $m$ steps make
$4m$ births. At most one uses a column initially high, since the
root touched just one high and no later choice touches a high.
At most $m-2$ of the births after the root step were taken.
There remain at least
$$
                              3m+1\ge7
$$
low edges from initial cubic columns, born after the root step.
Each meets a surviving high, else it would be another eligible
four-contact choice. The positions obtained are distinct by the
disjointness result and the matching condition within each trial.
This requires at least $7|S|$ positions, while (3) permits at
most $4|S|$. Hence $S$ is empty.

We are now in equality in the earlier lemma. Every active edge
has at least two contacts and at least one free contact. Each high
touching an active edge meets two active rows. Every other high
uses every isolated position for weight one. Start from any active
edge and take a new four-contact edge from its free contact.
Continue taking newly born four-contact edges. A row born after
the first step lies on no initial contact by the same argument
as above. On a surviving high this is impossible: one with two
active rows would now force C, and every other surviving high
had all isolated positions on initial contacts. Thus each of
the four births at every later step gives another four-contact
edge unless the trial has already succeeded. This contradicts
the assumption of no plan and proves (1).

## Seed coefficient

Substitute (1) in the
[protected pivot balance](protecting-the-next-pivot-in-the-flag-mother.md).
With the same $s,P,F,r,D=P-r$ there, the nonexceptional rule is
the only change. The exclusions protect the same old neighbourhoods.
Hence
$$
   3F+\alpha G-(\alpha-1)r\le 5P,\qquad
   \alpha s\le (4\alpha+4)P-(3\alpha-1)D+(\alpha-3)F .
$$
We claim $s\le(4+4/\alpha)(P-F)$. For $F=1$ one needs a saving of
$5\alpha+1$ in the second inequality. Use the same last
$t=\min(5,r)$ runs for $D\le2$, saving $3t$ and an additional
one when $D=0$ and $t>0$. Together with $(3\alpha-1)D$ this
suffices when $D\ge3$, when $D=2$ with a run, when $D=1$ with
at least three runs, and when $D=0$ with at least five runs.

The same short-interval arguments there for $r=0$, $D=0$ and
$D=r=1$ suffice, since their bounds are at most
$16(P-1)/3$. Consider $D=1,r=2$, so $P=3$. The six saved
units give $\alpha G\le 4+2\alpha$ and $G\le3$. To exceed
ten seeds requires equality $G=3$, four exceptional fives,
and three seeded positive units. If the first positive precedes
the first run it follows the four and costs at most two.
The two units following runs cost at most two each, leaving
only three after the four. This is too little for
$\alpha G-2(\alpha-1)=\alpha+2$. Otherwise the first run
has at least two fives, since each run contains two exceptional
fives. The four and the first two fives already gain nine,
using the entire available cost. At least one nonexceptional
five remains, gaining at least one, again impossible.

This proves the claim. The resulting seed bound for a matrix of
order $n$ is
$$
                   s\le\theta_K n,\qquad
                   \theta_K=\frac{16K-8}{83K-42}.
$$
Consequently with the [short return estimate](used-turns-and-batches-of-short-returns-in-the-flag-mother.md),
$$
   \log\#\{[H]:d(H)\le h\}
   \le\left(\frac{29\theta_K}{34}N+
                \left(1-\frac{23\theta_K}{34}\right)h\right)
        \log(N+1)+O_K(N).
$$
Letting $K$ grow after taking the limsup gives
$\limsup \log S_N/(N\log N)\le232/1411$. The constant
in the linear term for a fixed $K$ need not stay bounded.

[Local capacity and arithmetic checks](verify_four_contact_blocks.py)
