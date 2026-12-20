# Queues on the boundaries of a binary tree in the free mother

Use the [insertion and deletion test](inserting-and-deleting-free-factors-in-the-six-return-mother.md)
in $F(t,p,q)$ with first returns $t,p,q,pt,qt,qp^{-1}$. The states
below are shared between two halves of a time interval. Only their
successive differences and some products of states are charged.
The common free basis used to measure length can depend on the
entire input.

## The matching and its count

Take a complete ordered binary tree of height $d\ge1$. Each leaf
is a bucket of $d$ times, with buckets consecutive from left to
right. Write $N=d2^d=2n$. For every internal vertex $v$ of depth
$j=0,\ldots,d-1$ assign to $v$ exactly
$$
                        m_v=2^{d-j-1}
$$
times from each of its two child subtrees. Use each time once.
Pair the $k$th assigned time from the left child with the $k$th
from the right child, counting both lists in increasing time order.

There are exactly
$$
            \prod_{j=0}^{d-1}
            \binom{(j+1)2^{d-j-1}}{2^{d-j-1}}^{2^{j+1}}          \tag{1}
$$
distinct matchings. Process vertices from the bottom up. Each
child starts with $dm_v$ times. Each of the $d-j-1$ deeper
levels has used $m_v$ of them, so $(j+1)m_v$ remain available.
At the root the two available lists are used up. The lowest
common ancestor of the two buckets of a pair determines the
assigned vertex. This recovers every choice from the matching.

One can require the $d$ times in each bucket to specify a
permutation of the $d$ depths along its path. This assigns one
time per bucket to each ancestor, giving the required counts
and exactly $(d!)^{2^d}$ matchings. Thus even this restriction
has logarithmic count $N\log d-O(N)$.

## Queue states and price

Take independent free letters $P_{v,k}$ for $1\le k\le m_v$,
put $P_{v,0}=1$, and measure in any one free basis. Write
$$
         z_{v,k}=P_{v,k}P_{v,k-1}^{-1},\qquad
         Z=\sum_{v,k}|z_{v,k}|.
$$
The state of $v$ starts at one. During its left subtree, after $k$
assigned times from that subtree, the state is $P_{v,k}$. During
its right subtree, after $l$ assigned times there, the state is
$P_{v,m_v}P_{v,l}^{-1}$. It is one again after the subtree.

At a time $t$ assigned to $v$ follow the path from $v$ to the
bucket of $t$. Keep the strict descendants of $v$ on that path
where the turn is the same as at $v$. Let $Q_t$ be the product
of their current states in the tree’s inorder traversal.
For a left turn at $v$
this reads deepest first. For a right turn it reads shallowest
first. These states do not change during edit $t$.

**The matching has an edit realization at price**
$$
                         b\le 3Z+2\sum_t |Q_t|.                   \tag{2}
$$
In particular, if $F(d,B)$ counts assignments with the right
side at most $B$, or more generally with the exact price (3)
below at most $B$, then
$$
            F(d,B)\le K^{n+B}
               \sum_{a=7n-2}^{7n-2+B} a\,S_{4a}
$$
for an absolute $K$. This follows from matching recovery and the
insertion and deletion test. A price $o(N\log d)$ on
$\exp(\Omega(N\log d))$ assignments would suffice for the
superexponential lower bound. Formula (1) counts candidates
before the price restriction.

## Exact motion

Place one queue at each internal vertex, between its two child
subtrees. At its $k$th left event insert $z_{v,k}$ at the
left end of the queue, and at its $k$th right event delete this
same factor from the right end. These factors form a free basis
by taking successive products. The live queue after $k$ insertions
reads $z_{v,k}\cdots z_{v,1}=P_{v,k}$, and after $l$ deletions
reads $z_{v,m_v}\cdots z_{v,l+1}=P_{v,m_v}P_{v,l}^{-1}$.
This proves the state formula.

Use the bucket itself as a reference gap. From it to the near
end of the queue at $v$, the intervening queues are precisely
those selected in $Q_t$. A displacement between gaps is the
word on the intervening list, inverted on moving left. Write
$A_t,B_t$ for displacements from the reference gap to the gap
immediately before the edited factor, using the list before and
after the edit, respectively. An insertion uses the original gap
before the edit, and a deletion uses the merged gap afterwards.
Consequently
$$
              (A_t,B_t)=
 \begin{cases}
       (Q_t,Q_t) &\text{at an insertion},\\
       (Q_t^{-1}z_{v,k}^{-1},Q_t^{-1}) &\text{at a deletion}.
 \end{cases}
$$
The extra inverse at a deletion crosses the last factor in the
queue on the way from its right end.

Put $H_t=1$ within a bucket. Between consecutive buckets there
is exactly one internal vertex $v$ in this traversal, and its queue
is full. Put $H_t=P_{v,m_v}$ at this boundary. The exact edit price
for the chosen coordinates is
$$
                 b=Z+\sum_{t<N}|B_t^{-1}H_t A_{t+1}|.           \tag{3}
$$
Indeed the three displacements go from the edit gap back to its
reference gap, then to the next reference gap, then to the next
edit gap, all in the same live list after edit $t$. Their
product therefore equals the difference of the two edit prefixes.
This allows cancellation between successive paths. Each $v$
is used in just one $H_t$, giving $\sum_t|H_t|\le Z$. The
deletion terms cost another $Z$ beyond the two traversals of
the $Q_t$, proving (2).

## Permuting the partners within a vertex

At each $v$ one may also choose any bijection between its lists,
and any order of its factors in the live list. Use the restriction
of this order at each edit. The matching still determines both
the assignments and all bijections, increasing (1) by the factor
$\prod_v m_v!$. The chosen live orders are witnesses only.
The logarithm of this additional factor is
$(\log 2)N(d-1)/4+O(N)$ by summing
$2^j\log((2^{d-j-1})!)$ over the depths.

Use actual queue products in $Q_t$ and the full ordered queue product
in $H_t$. The $z_{v,k}$, indexed by the left events, may be any
free basis. At an insertion write $U_t$ for the product in the
queue strictly before the new factor. At a deletion write $V_t$
for the product strictly after the factor being removed. Set
$$
 (A_t,B_t)=
 \begin{cases}
    (Q_t U_t,Q_t U_t) &\text{at an insertion},\\
    (Q_t^{-1}V_t^{-1} z_{v,k}^{-1},Q_t^{-1}V_t^{-1})
       &\text{at the deletion of }z_{v,k}.
 \end{cases}
$$
These are again the two displacements, so (3) still holds.
The right side of (2) gains at most
$2\sum_{\rm insertions}|U_t|+2\sum_{\rm deletions}|V_t|$.
In this version the full candidate logarithm has order $Nd$,
but one must also control the motions within each queue.

[Checks of assignment counts, recovery, states, exact motion and the six returns](verify_queues_on_boundaries.py)
