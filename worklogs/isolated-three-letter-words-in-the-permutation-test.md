# Isolated three-letter words in the permutation test

Use the [crossing test](free-products-at-the-crossings-of-a-permutation-and-its-inverse.md)
in $F(t,p,q)$ with first returns $t,p,q,pt,qt,qp^{-1}$.
Consider permutations of the form
$$
                 (r+1,a_1,\ r+2,a_2,\ \ldots,\ 2r,a_r) .        \tag{1}
$$
Here $a$ permutes $1,\ldots,r$. Use the time basis $z$ and the
value products $q$ in (1) of the crossing test. Count a permutation
once if it admits **one common free basis** such that

* $|z_{2j-1}|\le2$ and $|q_k|\le2$ for $k\le r$, with the first
  inequality for all $1\le j\le r$,
* $q_{r+j}=z_{2j}$ has length at most three for $1\le j<r$.

The second equality follows from the order alone. In particular every
three-letter time word is isolated and appears intact on the value side.
Write $L_r$ for this count.

Then $\limsup_r r^{-1}\log(1+L_r)=\infty$ is equivalent to an
unbounded logarithmic rate per unit of price in the **optimized**
permutation test, including both variable representatives at every
position. Either conclusion suffices for the sphere lower bound.
This equivalence concerns the permutation test only.

## Exact formula for the low products

Use the [insertion price](removing-the-endpoint-gauges-in-four-positions-per-site.md#the-auxiliary-order)
on $u=a^{-1}$. Write $w_k$ for the factor inserted at position
$j=u_k$ at instant $k$. Let $P_k$ be the product of earlier factors
strictly to its left, in position order. Use the convention
$P_{r+1}=1$. Put
$$
 z_{2j-1}=A_j^{-1},\quad z_{2j}=B_j\ (j<r),\quad B_r=1,\qquad
               w_k=A_j B_j^{-1}\quad(j=u_k).
$$
Then for $1\le k\le r$,
$$
 q_k^{\epsilon_k}=P_{k+1}^{-1} P_k A_j,\qquad
 \epsilon_k=\begin{cases}
  +1&k<r,\ u_k<u_{k+1},\\
  -1&\text{otherwise}.
 \end{cases}                                                     \tag{2}
$$

For $k<r$ write $J$ for the product strictly between the two positions,
using earlier factors only, in increasing position order. Every such
factor contributes its inverse to $q_k$ in reverse position order.
On a rise, the crossing from the initial low entry contributes $B_j$
on the right, and $P_{k+1}=P_k w_k J$. On a fall the crossing into
the low entry $k$ contributes $A_j^{-1}$ on the left, and
$P_k=P_{k+1}J$. At $k=r$ the return to the first high entry gives
$A_j^{-1} P_r^{-1}$. This proves (2). Between consecutive high entries
the unique contributing letter is $B_j$.

In particular the exact sum of the two lengths is
$$
 \sum_{k=1}^r
   \left(|A_{u_k}|+2|w_k^{-1}A_{u_k}|
               +|P_{k+1}^{-1}P_k A_{u_k}|\right).                \tag{3}
$$
This allows the short side of a split to depend on the jump to
the next prefix.

## Splitting a free generator

Start with a witness for the insertion price $I$ on $n$ sites.
Write $W$ for the total factor length and $R$ for the sum of
distances between consecutive prefixes. By the
[front insertion identity](one-cut-per-merge-suffices-for-the-permutation-test.md#from-differences-to-individual-prefixes),
insert one extra factor at the front immediately before each old
insertion. The new prefixes are alternately $1,Q_i$ for fresh
independent letters $Q_i$. Explicitly the extra factor is
$Q_i P_i^{-1}P_{i-1}Q_{i-1}^{-1}$ using the **old** prefixes and
$P_0=Q_0=1$. These words and the old factors form a basis, by
recovering $Q_i$ successively. Their total reduced length is
$$
                     r=W+R+2n-1.                               \tag{4}
$$
Indeed both end letters are fresh and the first factor uses just $Q_1$.

For every resulting factor with reduced spelling $c_1\cdots c_s$
in individual signed letters, introduce its own fresh letters
$f_1,\ldots,f_{s-1}$. Put $f_0=f_s=1$ and form the block
$$
                   f_{l-1}^{-1} c_l f_l\quad(1\le l\le s).        \tag{5}
$$
The block product recovers the original factor. The block products
together recover all the old measuring letters, then the successive
partial products recover the new $f_l$. This is a basis, since the
number of generators increases by exactly the number of new letters
and a finite rank free group is Hopfian.

Keep each block in the indicated spatial order. Insert its factors
**rightmost first**, consecutively in time. They all have the same
preceding product since earlier members in time lie to the right.
Other blocks still see exactly the old product whenever this block
lies to their left. Thus in the expanded order $u$ of size $r$,

1. every prefix has length at most one and adjacent prefixes are at
   distance at most one, including the last return to one,
2. each $w_k$ has length at most three, and when the length is three
   the next prefix equals the current one,
3. the factor at spatial position $r$ has length at most two. If it
   has length two it starts a block in time and the next prefix agrees.

## Choosing the time basis

For each $j<r$ take an independent new letter $h_j$. At $j=u_k<r$
choose $A_j=h_j$ if $|w_k|\le2$. If $|w_k|=3$, choose
$A_j=c h_j$ for the first signed letter $c$ of $w_k$. In both
cases put $B_j=w_k^{-1}A_j$. At $j=r$ take $A_r=w_{a_r}$.
The time words are a free basis. Indeed their differences recover
every $w_k$, hence the measuring letters of (5), and then each $h_j$.
There are $2r-1$ letters in total.

Each $A_j$ has length at most two. Every $B_j$ has length at most
three, using cancellation of $c$ in the longer case. Whenever
$|A_j|=2$, the step to the next prefix is trivial, including the
case $j=r$. Thus (2) bounds every low word by two.

## Recovering the input and counting

Read $u$ from the low entries of (1). Mark the block starts in time
by a subset of the $r$ indices. The positions of any one member per
block, ranked in their own order, recover the front-augmented
permutation. Keep the even instants and rank once more. This
recovers the original input at a loss of at most $2^r$ possibilities.
No letters and no choices of measuring basis are recorded.

In particular if $H_b$ counts the insertion orders of all positive
sizes with $I\le b$, (4) and $n\le W$ give
$$
                   H_b\le\sum_{r\le 3b}2^r L_r.                 \tag{6}
$$
The [four-position comparison](removing-the-endpoint-gauges-in-four-positions-per-site.md)
injects optimized orders of size $m\ge2$ and price $T_0$ into
insertion orders with $I\le 6T_0+36(m-1)+5$. In the reverse
direction every order counted by $L_r$ has direct price at most
$10r-6$, hence optimized price at most $9(10r-6)$ by the crossing
test. Together these comparisons prove the equivalence. The direct
test transfers the orders to the six-return mother with linear
degree and at most exponential loss.

[Word, basis and recovery checks](verify_isolated_three_letter_words.py)
