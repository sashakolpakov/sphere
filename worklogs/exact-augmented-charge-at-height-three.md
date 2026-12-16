# Exact augmented charge at height three

For the [preferred-child source](preferred-child-flips-and-the-register-record-cost.md) on eight leaves with flip probability $p=1/3$, the limiting extra charge from all records and all switches created by virtual visits is
$$
           D_3=\frac{2691683863}{17445018150}.
$$
The mean weight per genuine visit, including the visit itself and its mean of one original switch, is $37581720163/17445018150$. The empty-numerical-bookend convention of the actual compiler is included. This evaluates the first nonzero term in the [rational charge sequence](counting-register-words-by-a-finite-weighted-automaton.md). It supplies no asymptotic estimate across heights.

## Which occurrences really introduce two switches?

The top split has two four-key children. Only this split can emit virtual visits. By reflection take its left child with keys $0,1,2,3$ and scan for maxima. On this child's projected stream the gaps are independently cut with probability $q=p$. Indeed after each projected visit the root flips with probability $p$, which puts visits to the opposite child before the next return. These decisions are independent at the successive child visits by the independent future flips at the root. They are independent of the lower four-key chain. Thus each root run in this child is a geometric segment of its stationary preferred stream.

A marker $d$ is inserted strictly between the two numerical endpoints of a gap, which therefore belong to different bottom pairs. It does not change the number of switches at the split between $\{0,1\}$ and $\{2,3\}$. For a forward record it is the previous maximum dropped immediately before the new high. A virtual $2$ occurs before a real $3$, and the preceding genuine high-pair value must be $2$: the maximum is $2$, some $2$ was seen in the run and no $3$ since. In reverse time the same argument applies. In the high-pair projection the new $2$ only duplicates a $2$. This remains true for multiple markers, since they can only be next to $3$ on the side facing a preceding or subsequent genuine $2$.

A virtual $1$ occurs immediately after a genuine $0$ on a forward hit $0\to e$ with $e\in\{2,3\}$, or immediately before a $0$ on its reverse. Between two successive genuine low-pair visits there can be at most one such $1$ at each end, attached only to a genuine $0$. If the ends differ, the intervening markers preserve the number of switches. If both ends are zero, one or two markers increase the switch count by exactly two. If the ends are consecutive in the full four-key stream, their gap cannot emit a marker. Hence the complete switch correction is twice the frequency $P$ of marked gaps of the form
$$
                      0\,v\,0,\qquad v\in\{2,3\}^{+}.
$$
Only marks between the first zero and the first high or between the final high and the last zero matter. This charges a gap marked at both ends only once.

## Finite rational calculation of $P$

Use the eight states $s$ of the preferred bits of this four-key chain, transition matrix $T$, and emitted leaf $k(s)$ after the step. Its stationary distribution is uniform. Condition on an initial zero in state $s$, a middle path of positive length through high states, and the next low-pair visit in state $t$ emitting zero. For the portion up to the first zero, within its cut segment, let $f,m$ be the first key and maximum. After the final zero in its cut segment let $\ell,M$ be the last key and maximum. Conditional on the middle path and the two endpoint states, these two exterior profiles are independent. Their laws are finite absorbing-chain calculations. From $s$ scan with the time-reversed transition matrix, stop after each visited key with probability $q$, and retain the last key and running maximum. Use $T$ forward from $t$ to obtain the other profile.

For the high path and its cuts put $L,R$ for the events that its first and last gaps from/to zero are uncut, and $U$ for no cut in the entire gap. Let $A$ be the presence of a $3$ among highs reachable without a cut from the first zero, and $B$ the corresponding presence from the last zero in reverse time. A marker at the first end is equivalent to
$$
           L,\quad m=1,\quad [\,f=0\ \text{or}\ A\ \text{or}\ (U\ \text{and}\ M=3)\,] .
$$
Indeed the new high is strictly above $1$, and $0$ differs from this prior record. If the run started at $0$, its bookend is already nonempty. If it started at $1$, the run must also see $3$. The test at the final end exchanges $L,m,f,A,M$ with $R,M,\ell,B,m$. Sum the probability of the union of these two events.

For an explicit summation, while reading middle high states keep $(L,U,A,b)$, where $b$ records seeing a $3$ since the last internal cut or the start of the high path. Append each next high via $T$ and an independent cut. Then $U$ persists only across an uncut gap, $A$ can turn on only for a $3$ while $U$ holds, and $b$ persists across uncut gaps or turns on at a new $3$. Exiting to a zero supplies $R$ and gives $B=b\land R$. Paths hitting a low $1$ are discarded. The substochastic high-only matrix $Q$ is transient because the child preference at its root flips with positive probability at every step. If $\alpha$ is the initial high distribution, the occupation vector $(I-Q^\mathsf T)^{-1}\alpha$ therefore counts every eligible prefix of such a path with its probability. Multiply each zero exit by the profile acceptance probability above and by the stationary start-state probability. This gives $P$ per projected visit. The two symmetric children have the same answer, so their combined correction per original visit is $2P$.

Let $r$ be the mean number of charged records on the forward scan of one geometric run, as computed by the [four-key record calculation](verify_preferred_register_record_law.py). Reversal gives the same value on the backward scan. The number of runs per original visit tends to $p$. Thus the mean charge in excess of the original switches is exactly $2pr+2P$.

| $p=q$ | $r$ | $P$ | $2pr+2P$ |
|---|---|---|---|
| $1/3$ | $2341/11020$ | $55274452/8722509075$ | $2691683863/17445018150$ |
| $1/4$ | $3555/15022$ | $4455550233/658617357440$ | $43421478633/329308678720$ |
| $1/2$ | $17/105$ | $2857/752640$ | $12757/75264$ |

The [rational verifier](verify_exact_height_three_register_charge.py) tests the marked-gap formula directly on every word of lengths five and six with every assignment of cuts, comparing all successive real pair visits to their augmented switch counts. It solves the exterior and high-only occupation systems over the rationals. At $p=1/4$ the exact mean weight improves the Jensen lower bound for the eight-leaf visit statistic to $2.4509$.

## A directional bound for switch creation at any height

There is a general restriction behind the four-key calculation. At a node let a forward maximum scan insert $d$ between two successive current visits $z,e$, with $z<d<e$. A previous occurrence of $d$ in this run witnesses the old maximum, and every visit between that witness and the new marker is at most $d$. For a reverse maximum use the future witness. At any descendant split on the path to $d$ where $d$ chooses the **left** child, every key in its right child exceeds $d$. Hence the old side at the preceding projected visit already agrees with $d$ in a forward scan. The following side agrees in a backward scan. Inserting a letter adjacent to the same colour does not increase that split's switch count. For minimum scans exchange the directions.

At any split where the child containing $d$ already contains either endpoint $z$ or $e$, that endpoint is itself a same-colour neighbour of the inserted marker. This also prevents an increase. The remaining candidate splits form a subset of the path from the root of the node to $d$. Thus if $b(d)$ counts the right turns on this path for a maximum scan (left turns for a minimum scan) such that neither endpoint is in the child containing $d$, the increase in the total descendant switch count is at most $2b(d)$. This bounds the whole effect of that insertion on ordinary projected switches, including projections which previously had few visits. In particular it vanishes if every candidate turn points the other way.

For the simultaneous insertions generated at one node, intermediate marker values lie between the endpoints of their own gaps. Thus none in the interior of the witness interval can exceed its maximum or undermine its minimum. Each addition retains its witness and the same endpoint-neighbour property when accounting for that batch one insertion at a time. Let $A$ count switches in the original, unaugmented tree projections, and let $R$ be the total charged strict records in the uncut augmented compilation. Expanding the total switch count one node at a time gives
$$
                A+R\ \le\ K_0\ \le\ A+R+2\sum_{\rm inserted\ markers} b(d).
$$
Indeed projection alone partitions the descendant switch counts without changing them; the only differences come from insertions. Subsequent generations are accounted at their own nodes. This bounds switch overhead by paths of the marker values. An estimate for $R$ is still needed independently for a sphere lower bound.

At a descendant split where a maximum-scan marker $d$ selects the left child, the *local* strict record count before further descendant insertions cannot increase either. The witness and new copy are in the same left-child run, and the intermediate projected values are at most $d$. For a past witness the forward record list is unchanged. On the reverse scan, if the new $d$ becomes a record, it replaces a record of that same value between its old witness and the new copy, and can suppress smaller intermediate records. If the run's final key changed, it increased to $d$, so a formerly empty end bookend cannot become nonempty. Its first key and its full maximum stay fixed. Reflection and time reversal give the other three cases. In a descendant interval whose minimum is exactly $d$ the intermediate projected values are *all* $d$. The insertion duplicates an adjacent projected visit, which has no effect on the entire recursive cost below it. Consecutive equal letters can be removed before or after each local transduction: the same strict hits remain at the same unequal gaps, with the same old record and predecessor test. These statements need not hold at splits where a maximum marker selects the right child.
