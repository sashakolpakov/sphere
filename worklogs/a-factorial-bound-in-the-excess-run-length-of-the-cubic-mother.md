# A factorial bound in the excess run length of the cubic mother

Let $t$ be the full numerical successor, $H=tp$ for an
[ordinary permutation](one-ordinary-permutation-and-cyclic-products-in-the-mother.md).
Use just the cycle equality and binary test
$$
 c(p)+c(H)+c(tHt^{-2}H)=n+2,\qquad
                 u_i+u_{ti}=u_{Hi}\implies u=0.
$$
For the maximal cyclic runs of sites moved by $H$, let
$$
              e=\sum_{\text{runs }L}\max(0,|L|-2).
$$
If all sites move use one run of length $n$. For every $E\ge0$
the number of lists with $e\le E$ is at most
$$
                        C^n\lfloor E/2\rfloor ! .                 \tag{1}
$$
In particular it is exponential for $E=O(n/\log(2n))$.
When every run has length three, the factorial argument can be
taken to be half the number of runs, rounded down. This case
[already carries the full growth question](erasing-the-order-of-runs-in-the-ordinary-cubic-list.md#length-three-already-carries-the-entire-count).
The bound concerns named permutations in the given cyclic order.

## A stronger parameter with both kinds of cuts

Use any of the
[allowed cuts](erasing-the-order-of-runs-in-the-ordinary-cubic-list.md#a-more-general-cut-rule)
at gaps $j\mid tj$.

* For $Hj\ne j,\ H(tj)=tj$ cut with type F and omit row $j$.
* For $Hj=tj,\ H(tj)\ne t^2j$ cut with type P and omit row $tj$.

With at least one cut, take the resulting segments $D$. In a
segment join the endpoints of every internal gap $j\mid tj$
satisfying $Hj=j$ or $H(tj)=t^2j$. Let $s_D$ be the number of
pieces after these joins. One may replace $e$ in (1) by
$$
                    e_*=\sum_D\max(0,s_D-2).
$$
In fact it suffices that *some* choice of cuts has $e_*\le E$.
If we use all F cuts and no P cuts, each segment consists of fixed
sites followed by one run, so $s_D$ is at most that run length.
This proves the original implication when there are both fixed and
moving sites. The identity is immediate. With all sites moving
apply the [paired forest bound](paired-forests-for-arbitrary-deletions-in-the-ordinary-mother.md)
to the empty disclosure. The difference of at most one factorial
step is absorbed by $C^n$.

## Selecting rows before ordering the segments

In each segment supply the type at each cut and mark each row $i$
with $Hi=i$ or $Hi=ti$, distinguishing the two. Use the arrows
$$
              A_i:ti\to Hi,\qquad B_i:t^{-1}i\to t^{-1}Hi .
$$
As in the cut rule, the marked rows supply all these arrows without
knowing the segment order. Each gives a loop and a join internal
to a segment. At an F cut put the loop on the left and the join
on the right. At a P cut do the reverse. The resulting components
are precisely the pieces counted by $s_D$. No omitted row is marked.

From the unmarked, nonomitted rows choose an inclusion-maximal set
whose pairs of arrows together form a forest after contracting these
pieces. Every such row uses two sites in its source segment and
two in its target segment, since $ti,t^{-1}i$ are internal for a
nonomitted unmarked row and $Hi$ cannot be a segment start.
Group the segments by the connections from these chosen rows.
A group $G$ with $q_G$ segments and $j_G$ chosen rows satisfies
$$
                      2j_G\le\sum_{D\in G}s_D-1 .
$$

Describe each group without giving the cyclic order of its segments.
First choose a tree of $q_G-1$ chosen rows joining its segments.
This is a tree **on segments**. It may use any spanning tree of
their connected graph, ignoring directions. Give it as an ordered
rooted tree. Mark parent and child slots using the row's source and
$H$-target slots, with directions, ordering children by a fixed order
on these local slots. Each slot is used at most once. The tree,
segments, lengths in unary and marks cost $O(\sum_{D\in G}|D|)$ bits.
The remaining chosen rows cost only subsets of slots and one bijection
of size
$$
     j_G-q_G+1\le\frac{1+\sum_{D\in G}(s_D-2)}2
                \le\frac{1+e_G}2,\qquad
     e_G=\sum_{D\in G}\max(0,s_D-2).
$$
Thus the factorial costs multiply to at most
$$
   \prod_G\lceil e_G/2\rceil!
       \ \le\ 2^{\sum_G e_G}\prod_G\lfloor e_G/2\rfloor!
       \ \le\ 2^{e_*}\lfloor e_*/2\rfloor! .                     \tag{2}
$$
This step uses local names in each group. There is no permutation
of the groups in (2).

## Why the groups can now be connected at linear cost

On the sites of a group take the graph of the marked and chosen
rows. In its components give all internal arrows of the remaining
nonomitted rows by slot marks and noncrossing parentheses as in the
paired forest bound. Each supplied arrow recovers its other arrow
by the internal positions of the source and target. It does not
leave the group. Add all such partners.

We claim the known graph now connects every group. Indeed every
nonomitted row still missing had two parallel arrows between
components before the last insertions, since otherwise it would
have enlarged the forest or had an internal arrow. For any binary
$f$ constant on the current components, including across all known
arrows, every nonomitted row therefore satisfies
$$
               f(ti)+f(Hi)=f(t^{-1}i)+f(t^{-1}Hi).
$$
For a parallel pair the two sides are the same sum even if the
orientations disagree. Hence $u_i=f(t^{-1}i)+f(i)$ satisfies the
binary equations except possibly at the omitted rows.

At a cut $j\mid tj$ the variable $u_{tj}$ occurs in just the omitted
row after cancellations. In type F it cancels in row $tj$ and in
type P in row $j$. The cuts are nonadjacent by the cut rule.
Adjust these private variables to satisfy the omitted rows as well.
Full rank forces every unadjusted variable to vanish. Thus $f$ is
constant throughout each segment and, by the chosen rows, throughout
each group. This proves the claim.

Finally order the groups by a rooted tree of the remaining arrows
connecting them in the full rotation. Use the group descriptions
in that traversal order, with parent and child slots marked and
children ordered by slot. The tree and marks cost $O(n)$ bits.
After the tree is inserted use the connected noncrossing code to
finish the rotation. The [two simultaneous deletions](erasing-the-order-of-runs-in-the-ordinary-cubic-list.md#two-simultaneous-deletions)
then recover the cut adjacencies and omitted rows. To distinguish
the omitted arrows from the other final insertions it suffices
to mark their slots. Giving the cyclic origin costs at most $n$
choices. Together with (2) this proves (1).

[Checks of mixed cuts, the two forests and connectivity](verify_run_excess.py)
