# Used turns and batches of short returns in the flag mother

Use the [flag mother](a-quarter-bound-in-the-flag-mother.md#the-return-matrix)
$\Gamma=A_4*_{C_3}S_3$, index $12N$, free on each factor. Let $b$
be the dimension over the chosen field of the abelianized stabilizer
after killing the first returns, tensored with that field. Write
$$
                   \rho=\frac{5}{34},\qquad
                   A=\frac{11}{34}.
$$
Suppose the remaining independent rows need at most $\theta$ seeds
per row, for a fixed $0<\theta\le1$, with linear record overhead as
in the [first-contact estimate](first-contacts-of-short-cycles-in-the-flag-mother.md).
Then
$$
 \log\#\{[H]: b\le h\}
 \le \big(\theta(1-\rho)N+(1-\theta+\theta A)h\big)
                                           \log(N+1)+O(N).       \tag{1}
$$
In particular with the [binary bound of $22/113$](choosing-the-row-before-the-distant-deletion.md)
this gives
$$
 \log\#\{[H]: b\le h\}
 \le \frac{319N+1668h}{1921}\log(N+1)+O(N),\qquad
 \log S_N\le\frac{319}{1921}N\log(N+1)+O(N).
$$
Any additional remainder in the row method simply adds to (1).
For example the [field-independent fifth](one-fifth-by-propagating-two-entry-returns.md)
gives coefficients $29/170$ and $147/170$ on $N,h$ with
$O(N\log\log(N+3))$ remainder.

The local turn rules give the gain. A packet whose degree jumps from
two to four uses up its last free turn. Also, a bounded-depth batch
can accept every first contact on a new edge until its last
generation. The depth can grow to order $\log N$ at the cost of
only a linear remainder.

## Selection and batches

Take the graph $Q$ on the $N$ regular $A_4$ orbits with an edge per
$S_3$ orbit. It is connected and four-regular, allowing loops and
multiple edges. The six turns at a vertex are the six edges of the
complete graph on its four ports. Each occurs once in the alternating
return circuits, and each edge of $Q$ is traversed three times in
total. The return circulations have rank $F=N+1-b$.

Use [one simple cycle per independent return](first-contacts-of-short-cycles-in-the-flag-mother.md#choose-one-simple-cycle-per-independent-circuit).
For clarity, orient $F$ independent circuits and split each directed
walk into directed simple cycles. A two-step reversal along the same
edge contributes zero. Expand a nonzero minor multilinearly to select
one simple cycle per circuit with the same independence. This works
over any field. Keep one representative original occurrence of
each selected edge in its circuit. Let $q$ denote the selected
lengths and put $T=6N-\sum q$. The edge-use limit of three persists.
The sum of all turn multiplicities in excess of one is at most $T$.
Indeed each selected turn which changed from the original pairing
uses two ends formerly paired with omitted ends. The selected cycle
has just two ends there, and the two omitted ends are distinct and
unavailable to other changes. Unchanged turns are all distinct.

Use the [rechecking procedure](rechecking-short-cycles-in-the-flag-mother.md)
with an integer $L\ge1$. A component of the accepted graph $G$
is large if it has more than $L$ vertices. In phases $j=1,\ldots,11$
accept selected cycles of length at most $j$ whenever in each large
component all their contact vertices lie pairwise at distance at
most $10(L+1)$ along known edges. Repeat until none is eligible.
A cycle already contained in $G$ is always eligible. Each ordinary
choice in phases five and six starts the following batch, completed
before the next ordinary choice.

* The chosen cycle has depth zero. When accepting a cycle $C$ of
  depth less than $L$, queue as children all still unaccepted
  selected cycles of length at most six sharing an edge with $C$
  and vertex-disjoint from $G$ as it stood just before $C$.
* Accept all queued cycles in breadth-first order. Each child has
  depth one more than its parent. A queued cycle already has an edge
  in $G$ so cannot acquire a second parent.

Every child is eligible under the distance rule, including length
six adopted early in phase five. Its contacts at acceptance lie
within this batch, since it was disjoint from the graph before its
parent. The already accepted members of the batch form a connected
union in which any two vertices are at distance at most $6(L+1)$
via the parent paths. Each cycle has length at most six.

Write $k_j$ for the number accepted in phase $j$, transferring
the $P$ early sixes to $k_6$. Put $k=\sum_{j=1}^{11}k_j$, $k'=\sum_{j=1}^{6}k_j$,
and let $k_0$ separately count automatic acceptances with no new
edge. Let $s$ be the number accepted during phases five and six
with an old edge, including the early sixes. Among these let $t$
count acceptances with at least two old edges. Let $c_s$ count small
components at the end of phase six, and $M_l$ the total number of
selected cycles of length at most $l$.

## First contacts and the last free turn

We prove
$$
 M_6\le 5k'+3k_3+6k_4+\tfrac92s+\tfrac32t+2c_s+T+O(N/L).                         \tag{2}
$$
For each cycle counted in $M_6$ still unaccepted after phase six
look just before its first edge enters $G$, or at the end of phase
six if none enters by then.

If the cycle then meets a vertex of $G$, charge one such vertex.
It uses two free ports there, and the known degree is exactly two.
Those two ports form the same turn for all charges to that vertex.
Let $V,E,c,R$ be vertex, edge, component and cycle-rank counts of
$G$ at the end of phase six. Count by $J$ the vertices where degree
jumped from two directly to four. At any such vertex the accepted
cycle causing the jump uses precisely the turn in question. Thus
**all** charges there count as repetitions. Vertex charges number
at most $V-J+T$.

Every vertex enters at degree two. The subsequent degree increments
are either jumps of two or steps of one. A step of one occurs at an end of a run
of old edges on the added cycle. The number of these steps is at
most twice the total number of old edge occurrences. Consequently
$$
  2R-2c=2E-2V\le 2J+2\left(\sum_{j\le6} j k_j-E\right),
  \qquad
  V-J\le\sum_{j\le6} j k_j-2R+2c.                               \tag{3}
$$
Here $R\ge k'$ by independence and $c\le c_s+N/L$.

For a cycle having no such vertex contact, charge the acceptance
adding its first edge. This event
exists since an unaccepted short cycle has a contact at the phase
end. An acceptance in phase $j\le4$ receives at most $2j$ such
charges by the edge-use bound. In phases five and six only depth
$L$ can receive any. At smaller depth the charged cycle would have
been queued. Every positive-depth member has an old edge. That edge
and both its neighbours are unavailable to children or charges,
which must share an edge with both endpoints outside the preceding
graph. Thus at most three edges can be used, giving at most six
children or six charges by the edge-use bound. For loops or digons the number available
is zero.

In fact a positive-depth parent has **at most four children that
bring only one old edge at their acceptance**. Each such child
uses an edge of the parent, with both endpoints new at the parent.
Those endpoints had two of their four ports occupied by the parent.
At each endpoint the child uses one further port on a new edge,
since its unique old edge is the shared one. These extra ports are
distinct across children. The parent has at most four new vertices
by its length and its old edge. This gives at most eight free ports
and hence the claim, even if some intervening acceptances have
used additional ports.

Let $n_d$ count members of depth $d$ over the batches and $t_d$
those with at least two old edges. Then $n_{d+1}\le4n_d+t_{d+1}$
for $1\le d<L$. Choose $r$ with $n_r$ least among positive
depths through $L$, so $n_r\le s/L$. Summing from $r$ to $L-1$,
$$
     4 n_L \le 3\sum_{d=r}^L n_d+n_r+t,
     \qquad
     6n_L\le \tfrac92s+\tfrac32t+O(N/L).
$$
Adding the $k'$ accepted cycles and using (3) gives (2), dropping
the nonpositive corrections at lengths one, two and five.

## Combining the phase bounds

Set $w_j=\max(2,3j/2-2)$. Let $c_+$ count those small components
at the end of phase six containing an acceptance counted at
$j\ge4$. For $l=1,\ldots,11$ the exposed-port argument gives
$$
 M_l\le\sum_{j\le l}w_j k_j+3N/L
      +\tfrac92 P\,[l=5]-(\tfrac32s+t)\,[l\ge6]
      -2c_+\,[l=6]-k_0\,[l=11].                                \tag{4}
$$
Indeed every rejected cycle at the phase end has at least two
runs on a large component, using at least four exposed ports.
Each port can be used at most three times. On the large part of
the graph with counts $V',E',R',c'$ this adds at most
$3(4V'-2E')/4=3E'/2-3R'+3c'$ to the acceptance count.
Each acceptance there increases the bound by at most $3e/2-2$
for $e$ new edges, using independence in the final component.
A promoted cycle at phase five is outside $M_5$ and brings at
most five edges, giving at most $9/2$. Each acceptance in $s$
saves at least $3/2$ from phase six on, and each one in $t$
saves at least one additional unit. In a small component the
ordinary cost is only one. At phase six any one acceptance there
with $j\ge4$ saves at least two more units even after the savings
for $s,t$. Indeed $w_4=4$ and $w_5-3/2-1=3$. At phase eleven an
automatic acceptance saves at least one extra unit whether or not
it had an old-edge credit.

Put $\delta=1/63$, $\beta=2/63$ and take the weights
$$
 a_j=\begin{cases}
 (1-2\delta)/w_j &j=1,2,\\
 (1-5\delta)/w_j &j=3,\\
 (1-6\delta)/w_j &j=4,\\
 1/7+\beta & j=5,\\
 1/7 &j=6,\\
 (1+5\delta)/w_j &7\le j\le11,\\
 0 &j\ge12 .
 \end{cases}
$$
These are nonincreasing and satisfy
$$
 a_q\ge 1/7+(6-q)\beta+\delta[q\ge7] .
$$
Checking through twelve suffices. Equality holds at five, six
and seven. Multiply (4) by $a_l-a_{l+1}$ and sum. The $P$ penalty
is covered since $P\le s$ and
$3a_6/2-9\beta/2=9\delta/2$. The $t$ saving contributes
$a_6 t\ge3\delta t/2$. Also $a_6-a_7=\delta$.
Each of the $c_s-c_+$ other small components has an acceptance
at $j\le3$, whose weight includes an extra $2\delta$ saving.
This proves
$$
 k+5\delta(k-k')\ge
 \sum_q a_q+\delta(3k_3+6k_4+\tfrac92s+\tfrac32t+2c_s)
                   +a_{11}k_0-O(N/L).
$$
In particular the extra weight on phases seven through eleven is paid
for by retaining $k'$ in (2). With $B_+=F-M_6$ the weight sum
is at least $F/7+6\beta(F-N)+\beta T+\delta B_+$. Using
$\beta\ge\delta$ and (2) gives
$$
 (1+5\delta)k\ge (1/7+\delta)F+6\beta(F-N)
                     +a_{11}k_0-O(N/L).
$$
Substitute $F=N+1-b$ and divide by $1+5\delta$ to obtain
$$
                  k\ge \rho N-Ab+2k_0/29-O(N/L).                  \tag{5}
$$

## Reading cost

Use the [forest record](rechecking-short-cycles-in-the-flag-mother.md#reading-the-extra-pairs)
on the final graph, of cycle rank $k+D_0$. Extend its forest as
each cycle is added, then to a spanning tree of $Q$. Each
nonautomatic addition raises the rank by at least one. Whenever
its intersection with a previously met component is disconnected
it raises the rank by at least two. Indeed contracting old
components gives a connected closed trail of new edges with
degree at least four at the repeated component. There are thus
at most $D_0+k_0$ such additions. A connected intersection uses
paths of length at most eleven on the old part of the cycle. For
disconnected intersections all visits can be linked with $O(L)$
old edges, by the distance rule for a large component and by its
size for a small one. Together with the new forest edges these
paths witness each new cotree registration. The per-source
instructions cost $O(N)+O(L)(D_0+k_0)$ bits. A missing step
waits until its edge is known, so no chronology is sent.

The remaining $N+1-k-D_0$ rows have defect at most $b$. Supply at
most $b+\theta(N+1-k-D_0-b)$ more registrations, with the stated
row overhead. Inserting (5) supplies the negative log credits
$-\theta(D_0+2k_0/29)\log(N+1)$. Take
$L=\max(1,\lfloor\varepsilon\log(N+1)\rfloor)$ with a sufficiently
small fixed $\varepsilon>0$ to absorb the instructions for
disconnected intersections. This proves (1).

[Exact weights, batch histories and contact checks](verify_used_turns_and_batches.py)
