# Forward queues in the flag mother

In $\Gamma=A_4*_{C_3}S_3$ take index $12N$ subgroups $H$ with
free restrictions to each factor. Let $R_H$ be the normal closure
in $H$ of the first returns of $p=b^{-1}t$, and put
$d_k(H)=\dim_k((H/R_H)_{\rm ab}\otimes k)$ over any field $k$.
Then, for $0\le h\le N+1$,
$$
 \log\#\{[H]:d_k(H)\le h\}
   \le \frac{232N+1227h}{1411}\log(N+1)+O(N).
$$
In particular
$$
           \log S_N\le\log H_N\le\frac{232}{1411}N\log(N+1)+O(N)
$$
for the unmarked sphere and rational homology sphere counts.
The constant in the linear term is uniform in the field.

We allow a protected list of logarithmic size in the
[two-root choice](growing-four-contact-edges-from-two-roots.md).
The main point is to pay for an occasional long forward witness
by counting **active occurrences**. Its length in original links
can be much larger. There is no record of the global order of
the operations.

## The seed allowance with long witnesses

Use [protected pivots](protecting-the-next-pivot-in-the-flag-mother.md)
with the [signed modifications](protected-pivots-over-arbitrary-fields.md)
and the two-root rule with $K\ge6$. Preselect a successful trial
of length at most $K$ in the current matrix. For its duration
protect only the following set.

* For each intended local deletion retain a fixed-radius ball
  in the initial incidence graph about the rows and column of
  the deletion. Include such a ball also about any local failure
  that is to end the trial. A radius of 40 suffices.
* In each distant choice exclude the current radius-16 neighbourhood
  of every surviving remembered row and column, in addition to
  the usual exclusions.

There are $O(K)$ remembered objects, as all degrees are at most
four. This suffices in place of a ball of radius proportional
to $K$. In the trial, only rows and columns are deleted. At each
intended choice the needed incidences, degrees, other ends of
low edges, their contacts, and the isolated or low status of
the rows there are all visible within a fixed neighbourhood
of the indicated rows. The same holds for a local failure.
The distant operation cannot change any such incidence. It
merges or removes only columns incident to neighbours of its
pivot, away from the protected balls. Induction on the choices
therefore reproduces the trial until a positive or exceptional
round intervenes or the trial ends. The exclusion list itself
requires no transmission.

Call a forward step made for lack of an admissible distant column
during one of these nonexceptional choices special. Count such
steps by $t$. Each uses $O(K)$ current columns. Indeed if there
is no admissible choice then every participating high and every
participating cubic noncontact is in an excluded set of size
$O(K)$. Each participating contact has two isolated rows, each
belonging to no other contact. The equation at such a row forces
a participating high or noncontact. Each participating low edge
likewise has an end other than the target forcing a participating
nonlow column. This bounds the entire support since the degrees
are bounded.

For $n$ rows of the nonsingular minor and $s$ seed rows we claim
$$
 s\le\theta_K n-t/230,\qquad
 \theta_K=\frac{16K-8}{83K-42}.
                                                               \tag{1}
$$
Keep the interval notation $F,P,r,D,G$ of the protected pivot
proof. Locally let $s,t$ denote the counts in one interval.
Set $\alpha=3-2/K$ and $c=4+4/\alpha$. In the ordinary estimate
$s\le F+G+2r+P$ one may replace $s$ by $s+t$, since every special
step is a free positive unit. The two-root lemma concerns only a
stretch during which the low edges form a matching, no cubic
column contains both ends of a low edge, and the contact tests
all fail. Thus the same trials work in every field. A trial that
would violate the condition about both ends now also ends the
stretch by the A* rule or a higher priority. The combined bound
on the exceptional suffix and the following positive round is
unchanged. Consequently
$$
       \alpha(s+t)\le(4\alpha+4)P-(3\alpha-1)D+(\alpha-3)F.
$$
The [two-root balance](growing-four-contact-edges-from-two-roots.md#seed-coefficient)
therefore proves $s+t\le c(P-F)$ in all its ordinary intervals,
including those using the last five runs. Its savings there use
only losses in the number of low columns.

In the short cases we need only $s+t/8\le c(P-F)$.
Here $F=1$ and $c\ge16/3$. With no runs, $P\ge2$ and
$s+t\le1+P$. With runs the relevant upper bounds on $s$ are
shown below. We always have $t\le P$.

| $D$ | $r$ | $P$ | upper bound on $s$ |
|---|---|---|---|
| 0 | 3 | 3 | 8 |
| 0 | 4 | 4 | 15 |
| 1 | 1 | 2 | 5 |
| 1 | 2 | 3 | 10 |

These are the binary and signed short-interval estimates, with
one detail for the last line. In $D=1,r=2$ the six saved units
give $G\le3$. Eleven seeds would require three seeded positive
units, three nonexceptional fives and four exceptional fives.
Thus A* does not occur since it forces a free positive. The
[original two-root exclusion of eleven](growing-four-contact-edges-from-two-roots.md#seed-coefficient)
applies. At $D=0$ the cases $P\le2$ with runs remain impossible,
and $P=3$ is possible only with an initial A* after the four.
The bound on the number of nonexceptional fives in the short
arguments still holds, since the gain per nonempty stretch has
only increased with $\alpha$.

Sum $s+t/8\le c(P-F)$ and use $n=5s+P-F$ on the totals.
Then $\theta_K=c/(5c+1)$ and $8(5c+1)\le228$, proving (1).

## One component per forward operation

Work on the uninstalled registrations after taking the tree
and the short returns. Keep the fixed links of the
[signed star decoder](connected-stars-for-large-return-kernels.md),
suppressing installed crossings if desired. The remaining sites
have three ports each. Tell the receiver which pairs of sites
belong to seeds by sending the seed matching. Mark every other
site as forward or reverse, give each forward source its bounded
port correspondence and record the default star partitions at
reverse sites as in the signed proof. The two sites of a missing
registration have no common numerical label in this record.

For the proof consider the forward steps in chronological order.
Use the whole histories of the current columns in the forward
witness. On their links use the following connections.

* At seeds, including those selected later, and at earlier
  forward pairs, use the actual crossings.
* At earlier reverse pairs use the fixed default stars.
* At all other rows, including the target row, join all the
  selected ports of each site into one star.

These connections stay in the selected links. A surviving
history uses all or none of any earlier output group, and
actual crossings preserve circuit membership. Give the links
their witness flow. At an earlier reverse site every default
star balances separately because the output groups kill its row
separately. At each of the last kind of sites the single star
balances by the forward equation, except at the source and
destination of the target. Their nonzero opposite imbalances
place them in the same component.

Use only this component. At each site of the last kind in it,
put one event in the site's queue, in forward order. Its event
gives the whole selected port subset and a mark if it is the
target source or destination. This costs a bounded number of
bits per event, including queue delimiters. All visits to a
site by the same component need only one such event.

Ordinary forward components have total mass $O(N)$ by discarding
a largest participating history from a bounded set at each step.
In particular their event count is $O(N)$. At a special step
every active row has three nonzeros. There are only three original
slots per row and the current columns have disjoint histories.
Consequently each nonzero uses exactly one slot, with no other
slot available to cancel or to have been discarded. Each selected
column has at most four such active occurrences. Both sites
together therefore cost $O(K)$ events over all active rows of
one special witness, no matter how many earlier rows occur on
the selected links. The total queue size in bits is $O(N+Kt)$.

## Why the front events suffice

Use the first event of each nonempty queue. It connects its
indicated ports only. Reaching any other port there fails the
attempt. At an empty queue use the default stars for a reverse
site and the installed crossing for a forward site or seed.
A forward site's queue ends with its own target event since
its subsequent visits use its crossing. Thus empty forward
queues have their pairs installed, provided the preceding reads
were correct.

Try any front source and explore its entire component. A read
succeeds if there was no failure and it sees exactly that source
and one destination as terminal events. Only on success consume
one front event at each nonempty queue visited, then install
the pair. Repeat until all forward pairs are installed.

For correctness assume that some complete recorded components
have already been consumed, possibly out of order. Consider a
successful read and take the chronologically earliest event
among the front events it visits. Let $W$ be the original component
of that event. Starting there trace $W$.

* An empty queue reached along $W$ must have used a deterministic
  transition in $W$. Otherwise $W$ would have an unconsumed
  event there. The deterministic rule is exactly the original one.
* At a nonempty queue reached along $W$, the front event cannot
  be earlier than $W$, by the choice of earliest event. Nor can
  it be later. A site active at a later event was active also
  at $W$, since rows only leave the active set and all seeds
  use crossings throughout. Therefore $W$ has an event there,
  which must precede any later event.

The two explorations thus agree at every incident port and
give exactly the same component. This proves that the read
installs a correct pair and consumes precisely its events.
Conversely the earliest unconsumed component can be explored
successfully. Its own events are at the front and every site
where it used a deterministic transition has an empty queue.
Indeed such a site could have events only earlier. This proves
progress without recording the order.

After the queues are exhausted install the reverse batches by
the [linear signed reconstruction](protected-pivots-over-arbitrary-fields.md#linear-reconstruction-cost).
This part of the record is unchanged.

## Choosing the block length

Take $K=\max(6,\lfloor\varepsilon\log(N+1)\rfloor)$ for a
sufficiently small fixed $\varepsilon>0$. The $O(Kt)$ term is
paid for by $-(t/230)\log(N+1)$ in the seed estimate (1),
up to a linear term. Further,
$$
             \theta_K-\frac{16}{83}=
                \frac{8}{83(83K-42)}.
$$
Thus replacing $\theta_K$ by $16/83$ costs $O(N)$ for this choice.
Apply the [batch estimate](used-turns-and-batches-of-short-returns-in-the-flag-mother.md)
with that seed rate. Its coefficients are
$$
        \frac{29}{34}\frac{16}{83}=\frac{232}{1411},\qquad
         1-\frac{23}{34}\frac{16}{83}=\frac{1227}{1411}.
$$
The short-return distance constant can be chosen independently
after the seed rate is fixed. This gives the claim at the
original index.

[Checks of chronological queues](verify_forward_star_queues.py)
· [Uniform constants and small intervals](verify_forward_queue_bound.py)
