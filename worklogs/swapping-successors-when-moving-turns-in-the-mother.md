# Swapping successors when moving turns in the mother

Use $F(t,p,q)$ with $t,p,q,pt,qt,qp^{-1}$ as returns. In the
[two-order test](inserting-four-names-in-two-orders-of-the-mother.md)
one can use two arbitrary matchings of slots in place of the
activation orders. The following variation lets the two
matchings use different choices of sides. It changes the
registration products by explicit transpositions.

Fix cyclic orders $\pi,S$ on $m$ names. At each name use a
list of slots in the $\pi$ order, and corresponding slots in
reverse order in $S$. The total number of slots in each order
is $2l$. Pair them by a matching $J_\pi$ on the first list
and $J_S$ on the other. Read a word on each alternating
component, using the correspondence to change lists at
each slot. Read $y_i^{-1}$ when going from $S$ to $\pi$ at
name $i$ and $y_i$ when going the other way. Pin one $y$ to
one. In addition, for permutations $A,B$ define registration
by one word per cycle of $BA$,
$$
                      \prod_{i\ \text{on the cycle}}
                                y_i^{-1}y_{A i}.              \tag{1}
$$
Interchanging $A,B$ and inverting all letters gives the same
relations up to cyclic starts.

When both slot matchings are noncrossing, take $A=\pi,B=S$.
Indeed on each of the two vertices of the bipartite transfer
put these slots in the interval between incoming and outgoing
registration slots, in opposite orders at the two ends of each
edge. The other interval is empty. All matching turns split
rotation circuits by noncrossing. Reverse the rotations at
one vertex as in the cited test. The same proof works with
two separate noncrossing matchings on each vertex, using both
intervals, provided the corresponding slots use the same side
in the two lists.

## A rule allowing different sides

On either circle $C=\pi,S$ choose some turns to move. Require
the unchosen turns to be noncrossing. Give each chosen turn
an orientation from a slot at $i$ to one at $j$. Use $k=C^{-1}j$
and $h=C i$. Require the following conditions.

* $i,j$ are distinct and $h\ne j$. The cuts after $i$ and
  after $k$ are all distinct on that circle.
* The pairs of cuts $(i,k)$ are noncrossing on that circle.
* In the unchosen matching, insert one new slot in each cut.
  Replace each chosen turn by two turns to its new slots, from
  the old $i$ slot to the slot after $i$ and from the slot
  before $j$ to the old $j$ slot. Require this matching to be
  noncrossing.
* On the other circle the gap after $h$ is not a cut of a
  chosen turn there.

Write $W_C$ for the product of the chosen $(i\,k)$ on that
circle and $e$ for the number of chosen turns in total. Use
the original alternating words and (1) for
$$
                         A=\pi W_\pi,\qquad B=S W_S .           \tag{2}
$$
These permutations may have several cycles. At fixed $m,l,e$
the number of $\pi$ admitting data of this kind with trivial
group for prescribed $S$ is at most
$$
                      K^{m+l+4e} S_{4(m+l+4e)}
$$
for an absolute $K$. The positions counted by $l$ include the
chosen turns. No length is charged for the arcs between cuts.

## The two new names

For a turn on $C$ take two private names $a,b$. Insert $a$
immediately after $i$ and $b$ immediately before $j$ in $C$.
In the other circle insert $a,b$ together, in that order,
immediately after $h$. The assumptions keep all insertions
in distinct gaps except for the prescribed consecutive pairs.

On the first side use the replacement turns specified above
at the cuts, with the two new slots carried by $a,b$. Join the
corresponding slots of $a,b$ on the other circle, where they
are adjacent. On the second side join one more slot of $a$ to
one more slot of $b$ on each circle. These turns are noncrossing
by the cut condition and adjacency. They impose $y_a=y_b$.
Thus the first-side path across $a,b$ has the same word after
substitution as the old turn. This holds simultaneously even
if two consecutive turns are both moved.

It remains to calculate the registration. First take $C=\pi$,
writing $D$ for the other permutation. Before insertion the
arrows at the cuts are $i\mapsto h$ and $k\mapsto j$. After
insertion they run via $a$ and $b$ respectively. In $D$ the
step out of $h$ is replaced by $h,a,b,Dh$. In the new product
permutation $a$ is fixed. Its word gives $y_a=y_h$. The two
remaining changed paths in the product are
$$
                    i\to b\to Dj,\qquad k\to Dh.
$$
After using both pins, the first path contributes
$y_i^{-1}y_a y_b^{-1}y_j=y_i^{-1}y_j$ and the second contributes
$y_k^{-1}y_b=y_k^{-1}y_h$. These are precisely the products
for the swapped successors. No other step changes. For $C=S$
use the interchange and inversion following (1).

This calculation works for arbitrary permutations of the
remaining names. A swap at two cuts leaves intact all sites
of insertion for other moves, by distinctness and the condition
on the other circle. Eliminate the new names in any order to
get (2). In particular, when the original alternating words
already present the trivial group, there is no further
registration condition.

The new cyclic orders have $m+2e$ names. The new nonregistration
words have $2l+4e$ slots per order, giving the stated size.
Marking registration, its directions and the original names
as a subset recovers the original cyclic orders by taking first
returns. There are only exponentially many marks and choices of
origin. This proves the count.

[Free-group and permutation verification](verify_swapping_successors_for_turns.py)
