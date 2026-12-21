# Forcing four contacts in the binary return matrix

Use the nonexceptional fives and the potential $\ell$ of
[the distant deletion algorithm](choosing-the-row-before-the-distant-deletion.md).
On nonexceptional steps add the bounded distance exclusions below
and change the choice among low edges. A nonexceptional five still forbids
every contact at the distant column. Use the same bounded inverse
fallback. The radius change is absolute, so the linear record and
its support estimate still apply.

**Lemma.** In a consecutive stretch of $g>0$ nonexceptional fives
the gain in $\ell$ can be made at least
$$
                            (8g-5)/3 .
$$
Here stretches begin after a different round or at the start.
In particular $G$ such fives over $r$ runs gain at least
$(8G-5r)/3$. The choices below can be made before the distant deletion.

Call a low edge active if its contact count $q$ is positive.
Every contact has one low row and two isolated rows, and all these
isolated rows are distinct by the failures of A and B. Every high
column meeting an active edge has at most two low rows by failure
of C. In a nonexceptional five at an edge $U$, each contact there
becomes a new low edge on its two isolated rows. Thus the gain is at
least $q(U)-1$, since the distant part misses all old low edges.
If a high column meets both rows of $U$, it becomes low too.

## Local conventions

Group the choices into blocks of at most sixteen fives. Stop the
block immediately if the next round is not a nonexceptional five.
All statements about subsequent choices below are conditional on
continuation. In particular low edges must still form a matching.
A contact of a surviving active edge stays cubic when another
low edge is taken, since a contact hitting both would give A.
If its isolated row becomes low, A holds next. All these assertions
refer to the local part of the round.

A contact at $U$ is **free of obstructions** if neither isolated
row meets a high column disjoint from $U$. Taking $U$ then gives
a new edge with four contacts. Indeed every other incidence of
its two rows stays cubic or drops from four to three. Dropping
to two would contradict the matching condition. A repeated
cubic column across the two rows gives the free forward step.
More generally a contact with just one incidence to a disjoint
high gives at least three contacts. A new four-contact edge
retains all four until taken, and taking it touches no high column.

Protect a fixed neighbourhood for the **whole** block. At its start
remember all rows and columns within distance 40 of the first
chosen low edge. In every step of this block exclude distant columns
within distance 16 of any surviving remembered row or column,
using the current matrix. Both degrees are bounded at these steps.
Thus only boundedly many additional columns are excluded, and the
inverse fallback still works by adding this bounded list to its
exceptional set. No order or addresses for the list enter the record.

All local tests below are inside the remembered neighbourhood.
In the longest block one moves through at most four consecutive
old edges along joining high columns, and uses new edges from
their contacts or the joining highs. Each such move costs at
most four incidences in the initial graph, leaving more than
the required two further radius-four neighbourhoods for checks.
The local operations only delete rows and columns. A distant
operation cannot touch the remembered part, since each participating
column there would meet a neighbour of the distant column, or
be that column. This convention also protects an edge that becomes
disconnected from the next chosen edge during the block.

## Short blocks

Take any four-contact edge as a one-step block if available.
Otherwise let $n_j$ count the active edges of contact count $j$,
$1\le j\le3$. If a high column meets two low rows, at least one
on an active edge, and an isolated row of a contact, take one
of its active edges. Use this choice only when the chosen edge
can have $q\ge2$. This ends the stretch. Indeed the high column
becomes a contact or a low edge, and its indicated isolated
row either stays on the old contact or belongs to a new low
edge. This forces A, B or a positive round.

There is a second way to end the stretch. For each contact on
a three-contact edge $U$, let $b$ be the number of incidences of
its isolated rows with high columns disjoint from $U$. If $b>0$,
assign weight $1/b$ to each such incidence. Call the contact
blocked. If a high meeting two low rows, at least one active,
gets any weight, take the owner $U$ of a contributing contact.
That high now meets at least three low rows and still meets an
active edge, ending the stretch by C or a higher priority.

If a high meeting exactly one low row, on an active edge, gets
weight at least two, one of its at most three weighted positions
has weight one. Take the corresponding $U$. This new edge has
at least three contacts. The indicated high now meets at least
two low rows. If at least three, C precludes continuation.
Otherwise it touches the new edge and a remaining weighted
isolated position. Its old contact there survives, since otherwise
the high would have at least three low rows. Take the new edge
by the preceding short rule, ending the stretch. Both gains
are at least two.

If a three-contact edge has two contacts free of obstructions,
take it followed by the two new four-contact edges. This gives
the block $3,4,4$, where entries indicate contact counts.
The two initial gains of a truncated block are at least $2,3$.

## Equality in the count of isolated incidences

Suppose none of these choices applies. Write
$$
 a=n_1+n_2+n_3,\qquad B=n_1+2n_2+3n_3.
$$
There are $B$ incidences of high columns with isolated rows,
by subtracting the high incidences on low rows from the total
of four times the number of low edges. There are $4a-B$ high
incidences on active edges. The weight on each high is at most
its number of isolated incidences minus its number of active
incidences. For a high meeting no active edge this follows
from unit capacity. With one low row on an active edge the
bound is strict by the second short rule. With two low rows
and an active incidence, the weight vanishes.

Each three-contact edge has at least two blocked contacts. Thus
$$
                 2n_3\le\text{total weight}
                 \le 2B-4a=2n_3-2n_1 .
$$
Consequently $n_1=0$. Every high touching an active edge meets
exactly two active rows. Each three-contact edge has one free
contact. Every high meeting no active edge uses every isolated
incidence for weight one. Moreover no high touching an active
edge meets an isolated row of any contact, by the first short
rule now that $n_1=0$. In particular both contacts of every
two-contact edge are free.

Make a multigraph on the active edges, joining the two active
incidences of each high touching them. Loops count twice.
The degrees are one at three-contact edges and two at
two-contact edges.

## Using both ends of a high column

When we take both distinct ends of a joining high $H$, it first
becomes a contact at the second end and then a new low edge.
If the stretch continues, this new edge has four contacts.
Indeed the two originally isolated rows of $H$ met no contacts.
Any other high there originally joined two active rows, since
a high with no active row would use this incidence for weight.
If still high when the new edge appears it now has three low
rows, including an active one, forcing C. Here its two original
active rows are still present since taking either would have
lowered its degree. Any column already lowered to degree three
is harmless, and any additional low incidence contradicts the
matching. The original free contacts still give four-contact
edges when their owners are taken, as the local degrees have
only decreased.

If a three-contact edge exists, take it and its new four-contact
edge. Its neighbour in the multigraph now has at least three
contacts. If four, use it to finish $3,4,4$. Otherwise it
originally had two free contacts, and the joining high gives
one more new four-contact edge. Use the block
$$
                         3,4,3,4,4,4 .
$$

Otherwise all active edges have two contacts. Start on any
cycle. At a loop the gain is at least two because the loop
column becomes low. Take the two new four-contact edges to
finish. On a longer cycle take an edge and the two new
four-contact edges. Continue along the cycle for up to three
more old edges, taking each followed by **all** the new
four-contact edges from its two original contacts and its
joins to already taken neighbours. Each such group is
$3,4,4,4$ until the last old edge on the cycle, which gives
$4,4,4,4,4$ and ends the block. This includes a two-edge cycle
with two distinct joins. If the cycle has more than four edges,
stop after the third group $3,4,4,4$.

Each completed block gains at least $8/3$ per step on average.
Indeed the initial $2,4,4$ has deficit one against this rate,
and $3,4,4,4$ repays $1/3$ while five fours repay $5/3$.
Every prefix has deficit at most $5/3$, including those of
the shorter blocks and the terminal rules above. Only the
last block can end early. This proves the lemma.

[Checks of the incidence weights and block arithmetic](verify_four_contact_blocks.py)
