# Only active letters cost on a reflected matching

Use the free mother $F(t,p,q)$ and an imprimitive pair of
involutions with blocks of size two. Erased occurrences cost zero
even when the numerical interval they formerly occupied is long.

## Test on the involutions

On $4m$ positions put
$$
     Q=(1,2,\ldots,2m,\overline{2m},\ldots,\bar 1),
          \qquad R(i)=\bar i.
$$
Choose a perfect matching $D$ of the $2m$ names. Lift each
pair $i,j$ either to $(i,j),(\bar i,\bar j)$ or to
$(i,\bar j),(\bar i,j)$. Write $\tau$ for the lifted matching.
Require $S=Q\tau$ to be a full cycle. Give the positions letters
with
$$
                  x_{\bar i}=x_i^{-1},\qquad x_{\tau i}=x_i^{-1}.
$$
These are $m$ free generators, one per original pair.

Retire the $2m$ transpositions of $\tau$ in any order. To retire
$(a,b)$, exchange the successors of $a,b$ in the current cycle
list, then erase both positions, dropping empty cycles. Start with
the single cycle $Q$. Retain any cycle words along the way. Write
$L$ for the total number of letters in the retained words. Let
$B_{m,L}$ count lifted matchings admitting a schedule with these
words presenting the trivial group at cost $L$. Each matching
counts once, regardless of the number of witnessing schedules.

For an absolute $C$,
$$
                      B_{m,L}\le C^M S_{4M},\qquad M=36m+L.       \tag{1}
$$

## The transposition word

Use the [compressed transposition calculation](compressed-transposition-words-in-the-free-mother.md)
with $n=4m$ and successor $S$, which we may relabel to numerical
order. Use $P_0=\tau R$ and $SP_0=QR$. The first has $2m$
transpositions and the second has two fixed points and $2m-1$
transpositions. Thus the initial condition holds. Perform every
transposition of $R$, reaching $P=\tau$, $SP=Q$. Then perform the
transpositions of $\tau$ in retirement order, ending at $P=1$.
There are $b=4m$ switches.

Use both complete cycle lists at the initial and middle states.
At the last state keep only the singletons of $P$. Initially
the letters are units. The first set of disjoint switches now
gives precisely the inverse condition across $R$. The middle
first list gives the condition across $\tau$, and its second
list reads a word followed by its inverse. In the second set of
switches each pair of new values is pinned to one by the final
singletons. Its comparison imposes only the existing inverse
condition on the two old values. All steps use reversible
eliminations in the full group.

At a retirement prefix with partial involution $A$, the second
list is $QA$. Its first return on positions still active gives
exactly the stated exchange-and-erase rule. Indeed changing
successors at two active positions exchanges their first returns
before deleting them. To include a test cycle temporarily include
the corresponding full cycle of $QA$. It reads the required word
with units inserted.

## Cyclic order of the site groups and bypass of units

Use the positions, slots and matching of the compressed
construction with these changes.

* Join consecutive positions by $R$-to-$L$ turns **within**
  each site group only. Omit the first $L$ and last $R$ slots
  at every site. There is no extra loop. Here $L,R$ as slot
  types are independent of the length and the reflection above.
  The resulting internal circuits are exactly the comparisons.
* Use all $2n$ site groups in cyclic order, with turns between
  adjacent groups for selected products, including across the
  old cut. The complete middle lists supply a turn at every gap.

For the local permutation test contract each path of internal
turns. In rotation notation a link between different vertices
is contracted by deleting its two slots and concatenating their
remaining rotation lists starting just after them. This preserves
the face count here and decreases the numbers of vertices and
links by one each. The contracted rotations have one block of
tops in chronological order and one block of bottoms in reverse
order. Each gap has parallel turns in the two opposite orders.
The result is a cycle of $2n$ vertices with nonempty bundles of
parallel links. It has two long rotation circuits and one digon
per extra link. Thus the required equality holds and the graph
is connected.

For an inactive name $i$ the terminal run is the matched pair
at $O_i,E_i$. Its final singleton gives a turn between these
ends. On the odd end the rotation after the last top slot
goes directly to this pin, since the final $R$ slot is absent.
On the even end the pin is followed by the corresponding bottom
slot. Only second-list occurrences besides the pin can appear
in these two top and bottom blocks. Remove the latest such use
by splicing its incoming and outgoing turns into a single turn.
This deletes its letter from its word. Continue in reverse
chronology until all the inserted units are gone.

The splice preserves the local plane test. Contract the pin,
whereupon these slots are consecutive in one rotation. Smoothing
two consecutive slots there preserves planarity, and the
contraction can be reversed with the prescribed orders.
The full middle turns and the paths within each site remain,
guaranteeing connectivity throughout. The retained test
words have active positions, so no last occurrence of a word
has to be deleted.

Internal slots cost $4b$ occurrences since each switch uses four
matching steps. The two complete states cost $4n$ and final pins
cost $n$. This gives $M$ as claimed. The
[signed walk transfer](a-single-walk-group-in-the-three-layer-action.md#arbitrary-words-and-triangles)
uses $4M$ tetrahedra and at most 48 readings. Mark the middle
lists, slot types and the two parities with a finite palette.
The middle second list gives $Q$ up to choice of origin and
direction. Its names are the matched position pairs, so the
middle first list reads $\tau$ in this order. All these choices
cost at most exponentially many marks, proving (1).

## A passing schedule for every input with $S$ full

Throughout the following algorithm the active order at the start
of a round is one cycle $V$, with $RVR=V^{-1}$ on these positions.
If $T$ is the remaining matching, $VT$ is one cycle as well.
Indeed after retiring an $R$-stable product $A$, the new order
is the first return of $VA$ and the new second permutation is
the first return of $VT$. Also
$$
                  R(VA)R=V^{-1}A=A(VA)^{-1}A.
$$
Since $A$ fixes every surviving position, taking first returns
restores the reversal condition. A fixed-point-free reversal
cuts an even cycle into two reflected halves.

* If a pair is exchanged between halves, its two chords have
  alternating ends. Retire one, keeping a shorter of the two
  open arcs as a test word. Retire the other, which joins the
  two cycles. The word contains the current generator exactly
  once, since one end of the other chord lies in each arc.
* Otherwise there must be two crossing chords in the first
  half. Indeed with no crossings every exchange splits, which
  contradicts $VT$ being a single cycle. Write the four chords
  as $a,b,\bar a,\bar b$. Retire them in order $a,b,\bar b,\bar a$.
  Keep the inner open arc of $a$ after the first retirement and
  the inner open arc of $\bar b$ after the third. The two top
  retirements do not change the order inside the bottom half.
  Each pair of retirements splits and rejoins the cycle. The
  first word contains the generator of $b$ exactly once and
  omits that of $a$. The second contains that of $a$ exactly
  once and omits that of $b$.

Thus each round returns to a single active cycle, unless
nothing remains. Solving backwards kills all generators.
There are $m$ test words, of total active length at most $4m^2$.
The test in (1) also permits entirely different schedules.

## Every matching of the blocks has a lift

Keep the names of $D$ in numerical order and add its pairs
one at a time, including the two reflected positions at the same
step. Suppose the current $Q\tau$ is full. After inserting
the four new positions in $Q$ but temporarily fixing them in
$\tau$, the product is still full, since this just subdivides
steps in the cycle. For the first pair the same assertion holds
with the four-cycle $Q$. The involution $\tau R$ reverses this
product since
$$
               (\tau R)(Q\tau)(\tau R)=\tau Q^{-1}.
$$
On the four new positions it agrees with $R$. Hence in their
induced order the mates under $R$ are in reverse order, with
no fixed points. Of the two permitted lifts of the new pair,
exactly one pairs opposite positions of this four-cycle.
That choice splits and rejoins the full cycle. Induction gives
a lift for each $D$.

Consequently at least $(2m-1)!!$ inputs have passing schedules.
To obtain a divergent rate from this entire stock it suffices
to reduce the total active length to $o(m\log m)$ on any
$\exp(\Omega(m\log m))$ of the inputs. A thinner stock can also
be used in (1) at its own logarithmic scale.

[Checks of the lifts, elimination, active costs and rotation cycles](verify_active_reflected_matching.py)
