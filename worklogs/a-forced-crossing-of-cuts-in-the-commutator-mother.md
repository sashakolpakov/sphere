# A forced crossing of cuts in the commutator mother

Normal generation does **not** force the
[binary rotation test](binary-rotation-test-for-commutator-returns-with-omissions.md),
even allowing all its cuts and deletions. There is a fixed action on
30 names which can be inserted into **any** balanced rooted pass.
Each insertion forces at least one omission inside its own copy for
that test to succeed, even if one chooses the omissions anew.

In particular three insertions suffice to rule out every choice of
retained returns that normally generates the point stabilizer and
passes that test. This costs 45 extra pairs, with only polynomial
ambiguity. The argument uses only the permutations and their
noncommuting return equations.

Use $\Lambda=C_2*\mathbb Z$ acting by $B,V$ on $2q$ names, $B$
fixed-point-free, $W=BV$, $B'=V^{-1}BV$. Assume transitivity and
$c(V)+c(W)+o(B,B')=q+3$. As usual omit the $W$ and $D$ returns
through the root, where $D$ denotes a return of $bv^{-1}bv$ on
each joint orbit of $B,B'$. Call this a rooted pass if normal
generation holds.

## The action and the group

Take $q=15$, root zero, $Bi=i+15$ modulo 30, and
$$
\begin{aligned}
 V={}&(0,18,20)(1,29,28)(2,19,22)(3,21,15)(4,23,11)\\
     &(5,16,26)(6,17,24)(7,10,13)(8,9,14)(12,27,25).
\end{aligned}
$$
The $W$ cycles are
$$
 \begin{array}{l}
 (0,3,6,2,4,8,24,21),\quad (1,14,23,26,20,15,18,5),\\
 (7,25,27,10,28,16,11,19),\quad (9,29,13,22,17),\quad (12).
 \end{array}
$$
For $D$ use the following three cycles of $BB'$.
$$
                  (0),\quad (1,24,18,11,17,23),\quad
                     (4,29,25,27,22,21,5,13).
$$
Each entry $i$ gives $h_i h_{B'i}^{-1}$ on the graph of pairs.
Thus the first $D$ walk uses just $0,15$. We have $10+5+3=15+3$.

Pin the tree of edges $0,\ldots,11,19,25$ in the graph of pairs,
where edge $i$ goes from $i\bmod15$ to $Vi\bmod15$. The $V$ rows
and the singleton $W$ row give
$$
 \begin{aligned}
 a&=h_{18}=h_{20}^{-1},& b&=h_{29}=h_{28}^{-1},&
 c&=h_{21}=h_{15}^{-1},\\
 d&=h_{16}=h_{26}^{-1},& e&=h_{17}=h_{24}^{-1},
 \end{aligned}
$$
with all other labels one. The remaining $W$ rows are
$$
              d^{-1}a^{-1}c^{-1}a=1,\quad b^{-1}d=1,\quad be=1.
$$
The remaining $D$ rows are
$$
              e^{-1} a d e d^{-1}=1,\qquad b c a b=1 .
$$
Consequently $d=b=e^{-1}$, then $a=1$, then $c=b^{-1}$ and
$b=1$. This proves the pass.

## What survives all deletions

Call the walks other than the three through edge zero the internal
walks. Thus the three excluded edge sets are
$$
        \{0,18,20\},\qquad \{0,3,6,2,4,8,24,21\},\qquad \{0,15\}.
$$
They intersect only at zero. Every edge except zero is in at least
two internal walks. If these walks are all retained, none of their
pieces can be the first to be deleted by a uniquely occurring edge.
Cuts preserve the total number of occurrences of every edge.
Consequently all edges in the following argument stay marked. They
are each in three internal walks.

At pair $j$ use end numbers $0,1,2,3$ for $O_j,O_{j+15},I_j,I_{j+15}$.
The matching $V$ exchanges an end with its bitwise exclusive-or by 2,
$W$ by 3, $D$ by 1. Call the four bits at a pair its local bits.
These are the marked edges needed below, with source and target
written as (pair, end).
$$
\begin{array}{c|cc@{\qquad}c|cc}
 i&\text{source}&\text{target}&i&\text{source}&\text{target}\\\hline
 1 &(1,0)&(14,3)&29&(14,1)&(13,3)\\
 28&(13,1)&(1,2)&13&(13,0)&(7,2)\\
 7 &(7,0)&(10,2)&10&(10,0)&(13,2)\\
 12&(12,0)&(12,3)&25&(10,1)&(12,2)\\
 27&(12,1)&(10,3)&&&
\end{array}
$$

A cut at a vertex in one family is possible only if the original
walk in that family visits the vertex twice. It splits the cyclic
word into intervals. The new matching joins the entrance of each
visit to the exit of the other. Other cuts may prevent this cut
but never change which matching it would produce. In particular
two alternating pairs of visits in one walk cannot both be cut.

For the six vertices in the table these are the only possible cuts.
The letter after the arrow is the matching which replaces the
matching of the cut family.
$$
\begin{array}{c|l}
 1,14&\text{none}\\
 13,7&D\to W\\
 10&W\to V,\quad D\to V\\
 12&V\to W,\quad D\to W
\end{array}
$$
This follows by following the displayed cycles. For clarity the $D$
walk containing 7 and 13 visits pairs in the order
$$
             0,5,1,13,7,4,8,14,13,10,12,12,10,7,2,6.
$$
Here a visit refers to the turn at a pair, so the successive turns
alternate between incoming and outgoing ends. The two visits to 7
alternate with those to 13.

Normalize the local bits of 1 to zero. Those of 14 are one.
At 13 the bits at ends 3 and 1 are therefore zero and one. A cut
is forced there. Thus the $W$ matching occurs twice, making the
bits at ends 0 and 2 one and zero, respectively. The crossing
forbids the cut at 7. All its bits are zero by edge 13.
Edges 7 and 10 now force the bits at ends 2 and 0 of pair 10
both to be one. Neither cut at 10 is possible since either would
make these bits opposite by the repeated $V$ matching. All its
bits are one. Edges 25 and 27 force the bits at ends 2 and 1 of
pair 12 both to be zero. The loop 12 requires a cut there, and
either cut would make these bits opposite by the repeated $W$
matching. This contradiction proves the obstruction.

## Insertion into any action

Start with any balanced rooted pass and append $k$ disjoint copies
of the displayed action. In each of the $k+1$ actions select its
root edge $e_i$. Keep $B$ unchanged and replace $Ve_i$ by the
old $Ve_{i+1}$ cyclically. Use the first root as the new root.

This joins the selected $V$ cycles into one and does the same for
$W$. It also joins the selected $D$ walks into one. Indeed on the
graph of pairs all three turn matchings are unchanged, and the
operation attaches each selected outgoing end to the next selected
incoming end. In each family the interrupted walks are paths between
the two selected ends in their respective copies. Thus each of the
three counts decreases by $k$ from its disjoint total. Balance
persists.

For the group, in each old action delete its selected edge and
its $V$ walk. This preserves connectivity and the trivial group
since both other walks through that edge were omitted. Take the
union of these graphs and restore the $k+1$ reattached edges,
with $k$ of them in a spanning tree joining the parts. All labels
in each part are now forced to one by the internal products.
The joined $V$ walk kills the last edge. The joined $W,D$ walks
are precisely the two omitted walks. This proves the rooted pass.

The internal walks in each appended copy are unchanged. The three
joined walks do not visit any of the six obstructing vertices in
that copy. Hence for the binary test, regardless of how the omitted
walks are chosen, at least one internal walk must be omitted in each
copy. On the other hand the stabilizer has free rank $q+1$ for a
connected action with $q$ pairs, by counting edges and vertices
after collapsing $B$. Among $q+3$ walks, normal generation therefore
allows at most two omissions. For $k\ge3$ the two requirements are
incompatible.

For fixed $k$, marking the $k+1$ selected edges in cyclic order
allows one to reverse the permutation of the targets, at polynomial
cost. Thus even the class failing the binary test for **all** choices
of normally generating returns contains a recoverable copy of the
entire balanced rooted count. The obstruction concerns this particular
test. The inserted pieces themselves can be separated by undoing
the operation.

For the single action on 30 names the [exact lift test](lifting-balanced-commutator-actions-to-the-positive-quotient.md#the-pair-permutations)
already holds. Indeed $c(W)=5$ and $B'0=B0$ so skipping the root pair
leaves $l$ unchanged. For insertions into a general action the bounded
extra pairs in that lift can all be placed on the external root edge.
They leave the internal walks of every inserted copy unchanged. Thus
the failure also occurs among the positive quotients with the full
prescribed half-turn coefficient.

The [checker](verify_forced_commutator_crossing.py) verifies the protected
edges, the crossing and the binary contradiction, and checks normal
generation in several cyclic joins by free substitutions.
