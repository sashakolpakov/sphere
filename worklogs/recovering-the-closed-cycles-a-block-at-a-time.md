# Recovering the closed cycles a block at a time

Use the [closed one-mask test](pairing-the-closed-cycles-in-the-one-mask-mother.md).
Write $n=3p$, let $Q$ consist of triples, take the closed permutation
$T$ and put $T'=Q^{-1}TQ$. There are $a$ closed cycles of $T$ in
the sense of that test. The two rotations and the matches on the
open cycles have already been recovered at exponential cost. A match
specifies both the right cycle and the offset of the order-preserving
bijection from its left copy. This bijection is $Q^{-1}$.

For each triple take its occurrence row on the closed cycles, counting
multiplicity. Choose **any** $a$ rows giving a nonsingular matrix
$A$ over a field. Such a choice is available over the binary field
under the binary rank hypothesis of the closed one-mask test.
Choose a nonzero determinant term to match each closed cycle to one
of the selected rows. Make a directed graph on these cycles, drawing
an arrow from each cycle to every closed cycle occurring in its matched
row. Include every occurrence here, even when its multiplicity vanishes
in the chosen field. Let $k_1,\ldots,k_s$ be the sizes of the strongly
connected components, called blocks.

Up to an exponential factor the number of registrations is at most
$$
                   \prod_{b=1}^s k_b^{\lfloor k_b/2\rfloor}.       \tag{1}
$$
More precisely, for any class of inputs use the largest product
needed in that class, choosing the rows and term separately for each
input. No factor for identifying the blocks by name or choosing
their order is needed. In particular the count is exponential
whenever one can achieve
$\sum_b k_b\log(2k_b)=O(n)$. This includes bounded blocks and
triangular eliminations. A single large block can still carry the
original factorial-scale cost.

## Visible links of a block

Order the blocks for the proof with dependencies first. Each selected
triple belongs to the block owning its matched cycle. The other closed
cycles it visits belong either to this block or to earlier ones.
Each diagonal block of $A$ is invertible by block triangularity.

An edge named $i$ goes from the left $T$ cycle of $i$ to the right
$T'$ cycle of $i$, the latter being the right copy of the $T$ cycle
of $Qi$. Mark the three edges of each selected triple by a single
bitmap of their union. Mark each of their ends as local if its cycle
belongs to the block owning that triple, and as through otherwise.
The endpoints of one visit, namely the right end of $Q^{-1}i$ and
the left end of $i$, have the same status.

Consider the following graph on selected ends.

* Join the two ends of each selected edge.
* At every left or right cycle join all its local ends together.
* At every through visit join the incoming and outgoing ends by
  the true match of this cycle.

The last kind of join will be made only when the match is known.
Each join stays inside one block. There is at least one local end
on each copy of every closed cycle since it occurs in its matched
row. Every selected triple has a local visit for the same reason.

**The completed graph has exactly one component per block.**
Indeed, assign a value in the chosen field constant on each component.
For a closed cycle $v$ take $d_v$ equal to the value at its left
local ends minus that at its right local ends. On any selected triple
the sum of left values minus right values vanishes by the edge joins.
The through visits cancel by their joins. The resulting sum is therefore
the occurrence row on the owning block applied to $d$. Invertibility
of each diagonal block forces all $d_v=0$. Since this holds for
every assignment, the two copies of each closed cycle have their
local ends in one component. Now each selected triple is connected
through all three visits, and every arrow inside a block connects
its two cycles. Strong connectivity finishes the proof.

## No chronology data

At first use just the joins available from the marks and the
already known open matches. When any other match becomes known,
splice its through visits, pairing the right end of $Q^{-1}i$ with
the left end of $i$. Take the first unprocessed component in a
fixed order with no unspliced through end. It is already a whole
block, by the completed-graph statement. There is always one
available, since the earliest unresolved block in the proof order
has all its dependencies known. New joins cannot touch a processed
component. Thus even if disjoint blocks are resolved in a different
order the process requires no schedule.

At this point the left and right copies in the selected block
are known as two lists of local stars. An arbitrary bijection
would cost $k_b!$ choices. One cyclic offset per paired star costs
only $O(n)$ bits in total, since the sum of their lengths is at
most $n$. This already proves the exponential conclusion for
small blocks.

## The half-block saving

Within a block of size $k$ use the two propagation rules of the
closed one-mask test, restricted to the selected edges of this
component. Give one initial closed match if needed. Two known
visits in a triple force the third from an edge with both ends
matched. When one visit is known and the other two belong to the
same unknown cycle, mark the known visit in advance. If that
visit is $i$, its match determines the left cycle of $Q^{-1}i$
and edge $i$ already gives the right copy of that cycle. Supply
its offset. Only true witnesses are marked.

Whenever the rules stall after the initial match and the block
is unfinished, some selected triple meets a known local cycle and
an unknown one by connectivity of the block. It must have two
distinct unknown cycles. A single supplied match forces at least
one other match. This uses at most $1+\lfloor(k-1)/2\rfloor$
supplied matches in total. The left seed cycles can all be marked
at once, with their right partners specified by ordinals in this
block. Giving them early preserves every forced deduction.
Witness marks and seed marks are bitmaps, and one offset per
cycle suffices, for instance by giving the image index of the
canonical first port relative to the canonical order of the
chosen right cycle. The possible extra factor $k$ per block is
absorbed by $\sum_b\log_2(2k_b)=O(n)$. All ordinals are read only when the
two local lists are known. Rounding a logarithm up to a whole bit
costs at most one bit per seed, and summing over shorter records
costs a factor of two. This proves (1).

## Few rows with three distinct local cycles

The same code gives the smaller exponent
$\min(\lfloor k/2\rfloor,t)$ on a block of size $k$ with
$t$ selected triples visiting three distinct local cycles.
Allow the initial match in the exponential factor as before.
Every further seed is chosen on a triple with a known local
visit and two distinct unknown cycles. A through visit of that
triple would already be known. Another occurrence on the known
local cycle would also be known. Thus the chosen triple is
one of the $t$, and no such triple is used twice. In particular
the exponential conclusion holds with unbounded blocks if
$\sum_b t_b\log(2k_b)=O(n)$.

The check below isolates the decoder. It uses arbitrary rotations
realizing the conjugator and binary full-rank blocks, without
assuming the plane or nonlinear group conditions.

[Check of block recognition, replay, and the local propagation](verify_block_proof.py).

## The unrestricted flag mother uses the same decoder

In the [universal order-three conjugator test](a-universal-order-three-conjugator-with-one-fixed-site.md)
fix the named $v,w$, count $\phi$ with $\phi v\phi^{-1}=w$
and use one letter per $v$ cycle, the fixed-site pin and one
positive relation per triple. The same bound (1), including the
smaller exponent using $t_b$, applies to **all** these passing
conjugators. Here the columns of $A$ are the $v$ cycles other
than the pinned one and rows are selected among the triples
of $\phi$. The product in the upper bound can be minimized over
the choices for each passing $\phi$ before taking the maximum.

Indeed specify the fixed site $o$ in linearly many choices.
This matches the whole $v$ cycle of $o$ with its $w$ cycle,
including the offset by $\phi o=o$. Use $v,w$ for the left
and right rotations and $\phi$ for the matching, so the next
cycle across edge $i$ is the left cycle of $\phi^{-1}i$. Thus
the role of $Q$ is played by $\phi^{-1}$. Remove the edge $o$
from the selected-edge computation. The full group test gives
binary column rank on the unpinned cycles, since a kernel vector
would itself give a solution in the additive group of order two.
This supplies the required rows. All the other steps above use
only the named rotations and their matched offsets. In particular
they do not use which of the two rotations is inverted in the
numerical cycle test, or the one-mask words.

Consequently the [unrestricted comparison](a-universal-order-three-conjugator-with-one-fixed-site.md)
gives, with $h=36N+1$ names and the maximum taken over the passing
inputs there,
$$
 S_N\le C^N\max_{v,w,\phi}\min_{A,\text{ term}}
              \prod_b k_b^{\min(\lfloor k_b/2\rfloor,t_b)} .
$$
For the original one-mask problem the matching on the open cycles
was recovered by splitting circuits. Here a single pinned cycle
starts the same argument with the two rotations already supplied.
The [alternating quotient for a different conversion](an-alternating-quotient-for-the-triple-action-of-the-flag-mother.md)
concerns only the attempt to change the group equations as well.
