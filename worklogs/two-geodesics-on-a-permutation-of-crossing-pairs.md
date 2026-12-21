# Two geodesics on a permutation of crossing pairs

Use [the conjugator test](one-conjugator-and-two-positive-words-in-the-commuting-mother.md)
with $K=1$. In this note a letter is a cycle of $h$ and $A$ is the
successor in each positive word. Set $p=A^{-1}h A$. Thus the
requirements on $d$ occurrences are
$$
 \langle A,h\rangle\text{ transitive},\qquad
 |h^{-1}p|=2c(h)-2,\qquad
 \left\langle x_j\ (j\text{ a letter})\ \middle|\
       \prod_{i\in C}^{A}x_{[i]_h}=1\ (C\text{ an }A\text{ cycle})
 \right\rangle=1.                                                   \tag{1}
$$
The length is transposition length. A second identical list of
positive words makes no change to the group. By the conjugator
test, transitivity of $h,p$ then follows automatically.

The construction retains an arbitrary permutation of $k$ packets
in the positive word list, even on forgetting all cyclic orders on
the occurrences of each letter. It realizes the entire permutation
family in $O(k\log(2k))$ occurrences. Any improvement to
$o(k\log k)$ for $\exp(\Omega(k\log k))$ different orders, retaining
the two indicated rows, would suffice for a superexponential lower
bound by the conjugator transfer.

## Rows of permutations

For a sequence of permutations $P_t$ of $g$ letters use one row of
occurrences per $t$, containing every letter once. Give each letter
the cyclic order of the rows. In row $t$ take all the cycles of
$$
                           A_t=\pi P_t
$$
as positive words. Here $\pi$ is any fixed permutation and $A$ is
the union of the $A_t$. On each row $h^{-1}p$ acts by
$P_{t+1}^{-1}P_t$, including at the cyclic seam. Thus (1) has its
length equality whenever we go from the identity to a full cycle
$C$ by one geodesic in transposition length, returning by another.
At a forward step of either geodesic we may insert any previously
unused letter into the active cycle, in its relative order in $C$.
This is a transposition. Start with one active pivot $0$. Inactive
letters are fixed. Use the two common end rows just once each.

Take $g=4m+1$ with a pivot and two pairs of letters per index $i$
from $1$ to $m$. Name the pairs $a_i,\bar a_i$ and $b_i,\bar b_i$.
Let $\pi$ interchange mates and fix the pivot. The order in $C$ is
the pivot, the blocks $(a_i,b_i)$ in first order, then the blocks
$(\bar a_i,\bar b_i)$ in any second order. At the identity end
the words set the pivot to one and the barred letters equal to
inverses. Write $x_i,y_i$ for $a_i,b_i$ respectively after this
substitution. Put $U_i=x_i^{-1}y_i$ and $V_i=x_i y_i^{-1}$.

When a subset of blocks is fully activated and none is partially
activated, $\pi P_t$ has just one cycle on the active letters.
Starting at $0$, the word after removing the pivot reads all $U_i$
in their first order and all $V_i$ in their second order, restricted
to these blocks. Indeed the successor of $\bar a_i$ is $b_i$, the
successor of $b_i$ is the next $\bar a_j$ in first order, and
similarly $a_i$ leads to $\bar b_i$ then to the next $a_j$ in
second order. At the two ends these lists concatenate through
the indicated cycle. In particular the row with $P_t=C$ gives
transitivity.

**Common activation order.** Activate entire blocks in any order
common to the two forward geodesics. In the first insert
$a_i,\bar a_i$ before $b_i,\bar b_i$. In the second do the opposite.
After the first two insertions the unique active cycle has split
in two, one through $a_i$ and one through $\bar a_i$ in the first
geodesic. Indeed the two new letters have been inserted into the
cyclic list, but $\pi$ interchanges them on output, cutting the
old cycle at the two incoming positions. This also holds if the
two letters are consecutive in the list, in which case one becomes
a singleton. All other letters of the two words are old, so if
the earlier blocks have been killed this forces $x_i=1$. The same
argument on the second geodesic forces $y_i=1$. Induction gives (1)
for **every** second order.

## Two different activation orders

Group the indices into $k$ packets of eight blocks each, so $m=8k$.
Both the first and second orders have whole packets consecutively.
The packet permutation is arbitrary. Within each packet number the
indices from $1$ to $8$ in first order, using second order
$$
                         6,1,4,7,2,5,8,3 .
$$
Thus the second positions of the first-order indices are
$2,5,8,3,6,1,4,7$.

On the first geodesic insert all unbarred letters, then the barred
letters in second order. On the second geodesic insert all barred
letters, then the unbarred letters in reverse first order. A block
with just one side activated contributes adjacent inverse pairs and
can be erased from a word. For example, if $a_j$ is active and
$\bar a_j$ fixed by $P_t$, the cycle visits
$\bar a_j,a_j$ consecutively. Thus at the step activating
$\bar a_i$ in the first geodesic, one of the two cut cycles has
the earlier $U_j$ in first order up to $i$, followed by
$x_i^{-1}$. At the step activating $b_i$ on the second geodesic,
one cut cycle similarly gives the later $V_j$ in second order
followed cyclically by $y_i^{-1}$. In symbols, writing $<_1,<_2$
for the two orders, these rows give
$$
 x_i=\prod^{1}_{j<_1 i,\ j<_2 i}U_j,\qquad
 y_i=\prod^{2}_{j>_1 i,\ j>_2 i}V_j.                                  \tag{2}
$$

At any one packet the outside factors in the $x$ equations give
a common left factor $L$, and those in the $y$ equations give a
common right factor $R$. Replace each $x_i,y_i$ there by
$L^{-1}x_i,L^{-1}y_i$. This keeps the $U_i$ unchanged and
conjugates the $V_i$ by $L^{-1}$. The equations now have left
factor one and right factor $T=L^{-1}R$. In these normalized
variables (2) reads
$$
\begin{array}{ll}
x_1=1, & y_1=V_4 V_7 V_2 V_5 V_8 V_3 T,\\
x_2=U_1, & y_2=V_5 V_8 V_3 T,\\
x_3=U_1 U_2, & y_3=T,\\
x_4=U_1, & y_4=V_7 V_5 V_8 T,\\
x_5=U_1 U_2 U_4, & y_5=V_8 T,\\
x_6=1, & y_6=V_7 V_8 T,\\
x_7=U_1 U_4 U_6, & y_7=V_8 T,\\
x_8=U_1 U_2 U_4 U_5 U_6 U_7, & y_8=T .
\end{array}
$$
Substitution gives
$$
 x_2=x_4=y_1,\quad x_3=y_2,\quad
 x_5=y_2 y_1^{-1}y_4,\quad x_7=y_4 y_6,\quad
 x_8=y_5 y_4^{-1}y_7 .
$$
But $y_5=y_7=V_8 T=x_8$, whence $y_4=y_7$. Now
$y_6=V_7 y_7=x_7=y_4 y_6$, forcing
$y_4=y_5=y_7=x_8=1$. The $y_4$ equation gives $y_6 x_5=1$
and the $y_2$ equation gives $y_2=x_5 T^{-1}y_2$, so
$x_5=T,\ y_6=T^{-1}$. Finally $y_1=V_4 V_7 V_2 y_2=y_1 y_6 y_1$,
which gives $y_1=T,\ y_2=T^2$.

Thus all normalized letters in the packet are powers of $T$. The
eight exponents of $U_i$ in first order are
$1,1,-1,-1,-1,-1,1,1$, summing to zero. The exponents of $V_i$
are their negatives. Hence the product of $U_i$ in first order
and the product of $V_i$ in second order are both one even in
the original variables. Consequently every $L,R$ is one and the
solution is trivial. This uses no commutativity assumption on the
target group.

## Independent packet schedules

There is no need to activate the packets in either of the
spatial orders. Take **two arbitrary permutations** of the
packets as schedules for the two forward geodesics. Within
each packet use the corresponding insertion order above,
finishing the packet before starting the next. For the current
packet $b$ and the set $S$ of earlier packets on that leg, put
$$
 T(b,S)=
 \left(\prod_{j\text{ in packets of }S\text{ later than }b
                          \text{ in second order}}^{2} V_j\right)
 \left(\prod_{j\text{ in packets of }S\text{ earlier than }b
                          \text{ in first order}}^{1} U_j\right).
$$
Use both products in the indicated order, including a packet
twice if it qualifies twice. Write $S_1,S_2$ for the two
previous sets at $b$.

In (2) restrict the displayed comparison sets to indices of
$b$. The new $x_i$ equations have the extra factor $T(b,S_1)$
on the **left** and the new $y_i$ equations have $T(b,S_2)$
on the **right**. Indeed in the split cycle through the pivot
the old first-order terms come first, followed by the local
terms up to the split, the new inverse letter, the local terms
after the split and the old second-order terms. On the first
leg there are no local terms after the split, and on the
second there are none before it, after cancelling incomplete
pairs. Reading cyclically from just after the inverse letter
puts the outside factors in the order defining $T(b,S)$.
All as yet unstarted packets occur only in separate pair cycles.

These outside factors have exactly the form $L,R$ used in the
packet calculation. Even if the two schedules disagree at every
packet, each packet still has both total products one. Hence
every outside factor vanishes and the full group is trivial.

### Keeping only the necessary words

We may keep the two endpoint rows and just the indicated split
cycle through the pivot for each of the $16k$ equations. Delete
all other words, shortening each $h$ cycle by first return. More
generally any subset of the other words may be kept.

Here is the justification of the length condition under deletion.
The plane pair $h,p^{-1}$ is the incidence graph of the two
families of cycles with the occurrences as edges. Erasing whole
$A$ cycles restricts both rotations by first return since the
retained set is $A$-invariant and $p=A^{-1}h A$. Deleting edges
preserves the cycle equality on each resulting component.
For an edge away from degree-one vertices, deletion either
joins two alternating circuits or splits one. In the separating
case both sides of the edge are in the same circuit since that
circuit must come back across the cut, so the split offsets the
new component. Otherwise the cycle inequality forces a join.
A leaf deletion loses a vertex and an edge, with the one-edge
component discarded if necessary.

The retained positive presentation is trivial by the calculation
above. The endpoint rows give transitivity of $A,h$. To check
transitivity of $h,p$, give rational values $u$ constant on
their joint orbits. Use $y_{Ai}=u_{Ai}-u_i$. Since $h A=A p$ this is constant on
$h$ cycles of the target and its sums telescope on $A$ cycles.
Thus $u$ is $A$-invariant and constant. We again have (1).
In particular the short list, the full schedule, and all
intermediate selections give valid actions.

## Replacing a repeated interval

The following substitution applies to consecutive rows on a common
alphabet, with $h$ advancing from one row to the next. The two
boundary rows are kept. In rows $0,\ldots,\ell+1$ let
$a_{1,t},\ldots,a_{r,t}$ be the occurrences in row $t$ of the
same ordered list of $r$ distinct letters. Suppose each list is
a contiguous proper interval of a cycle of $A$ in its row. Its
predecessor and successor can change with the row.

In each of rows $1,\ldots,\ell$ replace this interval by a new
letter $y$, with occurrence $y_t$. Add the words
$$
                 (a_1,\ldots,a_r,z),\qquad (z,y).
$$
Call the occurrences in the first word $b_1,\ldots,b_r,z$ and
in the second $z',y'$. In each old letter order put $b_j$ in place
of the deleted run $a_{j,1},\ldots,a_{j,\ell}$. Use orders
$(y_1,\ldots,y_\ell,y')$ and $(z,z')$ on the two new letters.
Eliminating $z,y$ restores exactly the original words.

The transposition length of $D=h^{-1}A^{-1}h A$ increases by four,
as required for the two additional letters. Here are the details.
Regard $a_{r,t}$ as renamed to $y_t$ for $1\le t\le\ell$.
For every $j<r$ the sites $a_{j,t}$ for $0\le t\le\ell$ were
fixed by $D$, and their replacements $a_{j,0},b_j$ are fixed.
Write $e_t=A^{-1}a_{1,t}$ in the old rows. In all surviving $D$
cycles the changes are precisely these insertions.

* Just after $e_0$ insert $z'$, and just after $e_\ell$ insert $z$.
* Just before $a_{r,0}$ insert $y'$, and just before $y_\ell$
  insert $b_r$.

Indeed the former arrows $e_t\mapsto h^{-1}e_{t+1}$ are unchanged
for $0<t<\ell$. At the ends they now go through $z'$ or $z$ by
the two added words. For the terminal letters the old $A$ outputs
are unchanged under the renaming. In the last $h^{-1}$ step
$y_1$ now leads to $y'$ and $a_{r,\ell+1}$ to $b_r$. Applying
the new $D$ at these two extra sites gives $a_{r,0}$ and $y_\ell$
respectively. All other arrows follow the same sequence of
targets as before. This proves the length change.

There is a simpler rule for a whole cycle unchanged on the
interval of rows. Erase it from all interior rows, skipping the
deleted occurrences in $h$. Only fixed sites of $D$ are lost.
The identical word at the boundary is kept.

## Cost of both geodesics

Use each geodesic separately with its endpoint rows protected.
For any current interval of rows, let $W$ be the sum of the
numbers of changed outgoing arrows between consecutive rows.
Split its common alphabet into chains along all arrows of $A$
which agree throughout the interval. These give disjoint paths
and cycles, with a singleton counted as a path if it has no
common arrow. There are at most $W$ paths, since the final slot
of each path must change its outgoing arrow. A path can form
a whole cycle in some rows if its last slot returns to its first
slot there. To keep the proper-interval hypothesis, set aside the
last slot of each path and compress the remainder when it has at
least two slots. Erase the unchanged cycles by the simpler rule.
The interior rows now each have at most $2W$ slots, and the
auxiliary words use at most a constant times the incoming alphabet
size. The interior still has a common alphabet and chronological
orders of occurrences. A changing arrow still runs from the last
slot of one path to the first of another or its own, with only
the target name possibly changed. The total movement inside the
shortened range therefore does not increase.

If at most three interior rows remain, keep them. Otherwise retain
the first, middle and last interior rows, and apply the procedure
to the two subintervals between those three rows with their ends
protected. The two subintervals share a boundary row, and the
sum of their movements is at most the old movement. Their boundaries
are kept unchanged, so the operations are compatible. The number
of recursion levels is $O(\log(2g))$. At every depth the sum of
movements is at most $2(g-1)$ per geodesic. After the first depth
the sum of incoming alphabet sizes is bounded by four times the
sum of the preceding movements. This gives $O(g\log(2g))$ total
occurrences including every auxiliary word.

The two shared endpoint rows survive. The letters they use stay
connected by the full cycle row and each added pair of letters
is connected to an old letter through the added words. Thus (1)
still holds. Mark the two endpoint rows by marking their
occurrences. Their letters are in bijection, so the two successor
lists recover $\pi,\pi C$, hence $C$. With the pivot as origin
this recovers the order of all the barred blocks relative to
the first order. For $d$ occurrences the marking cost is
$O(g\log(2d/g))$ bits by the binomial bound. This works on the
positive words alone, without using a choice of $h$ rotations.


[Checks](verify_twin_geodesics.py) verify the split formulas as
free words, check independent packet schedules, eliminate the eight-block packet leaving the external
parameter free, and recompute the transposition length and both
transitivity conditions after the repeated-interval substitutions.
