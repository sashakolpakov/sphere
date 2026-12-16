# How much information survives a return to the same register block?

Let a visit word have length $n$ on $g$ ordered labels. In a fixed ordered binary tree on the labels, project the word to each internal node and read its sequence of left and right children. Let $A$ be the total number of child changes in these projections. A bracketed run is a maximal run with a visit of the opposite colour on each side.

There are two different counting results here. Even when *every* bracketed run returns to its first label, there are words with arbitrarily large entropy per unit of $n+A$. Requiring that label to be the run's facing extremum gives the bound
$$
  \#\{w: |w|=n,\ A(w)\le a,\ \text{every bracketed run returns to its facing extremum}\}
  \ \le\ 2^{O(n+a+g)}
$$
on a fixed balanced tree. The constants are absolute. The [recursive crossing calculation](recursive-register-crossings-at-returning-extrema.md) prices precisely the second condition. The count identifies the two residual intervals on a returning run as a place where further savings could change the sphere bound.

## An unbounded rate with identical run endpoints

Use a balanced tree with $g=2^L$ leaves. Fix its leftmost leaf $x$ and designate one leaf $y_i$ in each of the $L$ sibling subtrees along its path. Make a word
$$
                 x,y_{i_1},x,y_{i_2},x,\ldots,y_{i_m},x .
$$
In a node containing $x$, the visits to its off-path child are singletons, while every bracketed run in the child containing $x$ begins and ends at $x$. Elsewhere at most one leaf of the node is used. Thus every bracketed run returns to its first leaf, and $A=2m$. Each excursion changes child twice at exactly its divergence node, and nowhere else. The projections omit unused leaves. One can equivalently discard them and use the resulting ordered comb on $L+1$ active labels.

Prescribe the first $L$ excursions in numerical order of their indices. The anonymous partition alone now recovers the labels of every subsequent excursion by first appearance. The last $m-L$ indices are independent, giving $L^{m-L}$ distinct partitions. Even if each nonanchor leaf is required to appear equally often, one can use independent permutation laps after the naming lap. This gives $(L!)^{(m-L)/L}$ partitions when $L\mid m$. Both logarithms have order $m\log L$ for $m\ge2L$ as $L\to\infty$. The anchor has its own larger multiplicity.

At a run containing the anchor, the two unpriced tails in the [single exchange](exchanging-register-crossings-across-a-multivisit-run.md) cover the *same numerical open interval*, from $x$ to the run's facing extremum. They can be in different cell versions with other occurrences in between. If, for arbitrarily large $L$, these star-shaped words can be compiled preserving the marked partition in $F(L)+m\,o(\log L)$ columns uniformly as $m\to\infty$, the inventory gives an unbounded lower sphere rate. Indeed the naming cost and $F(L)$ vanish with $L$ fixed first, and forgetting the fixed site markings costs only $O(B)$ logarithmic units on a presentation with $B$ columns. The proven recursive estimate currently needs the two intervals empty. It does not price the star words at $O(m)$.

## A decoder when each return is extremal

Give the leaf counts, the first child of each nonempty internal projection, and the lengths of its first and last monochromatic runs. In a one-colour projection simply supply the full length twice. At a node with projected length $t$, the run lengths use $O(1+\log(1+t))$ bits since the leaf counts determine $t$. The counts have a unary description of length $n+g$. Pad to a full balanced tree of height $\lceil\log_2 g\rceil$, or use the same depth count directly. At depth $d$ the sum of projected lengths is at most $n$, so concavity bounds the logarithmic contribution by $2^d\log(1+n/2^d)$. Measured at $k$ levels above the last level, this is $O(g2^{-k}(k+\log(1+n/g)+1))$. Summing gives $O(n+g)$ bits.

The decoder maintains the prefix seen at each node. To emit the next visit in a subtree for the first time, follow the previously supplied first-child choices. Otherwise let $x$ be the most recent visit in that subtree. Give a token for equality, increase, or decrease. Equality emits $x$. For an increase the divergence node is an ancestor of $x$ inside the subtree with active left child. Among such nodes the decoder searches from the top for the first **eligible** node using the following rules.

* A first run is eligible exactly at its supplied ending index, if another run follows.
* A final run is ineligible. This is recognized from the supplied final length and the current index.
* In any intervening run, eligibility means that its first leaf is $x$.

The true divergence is eligible. Its most recent projected visit was $x$, so an intervening run that now closes must have started there. A higher candidate cannot precede it. For a higher candidate ending its first run, the next projected visit would have to leave that child. For a higher candidate in an intervening left run, $x$ is its first leaf and hence its maximum. A larger new leaf inside its current child would violate that maximum. These facts force the divergence. For a decrease use right children and minima. To finish the choice, recurse inside the opposite child of the divergence using that child's own last visit and prefix state. Update the saved projections once the entire new leaf has been decoded.

Every increase or decrease token consumes exactly one child change in one projected word. One visit can consume several tokens on entering subtrees with previous histories, but these changes are at distinct nodes, and no change can be charged on two visits. There are at most $n$ equality or first-visit terminations. This gives $O(n+A)$ tokens over a fixed alphabet. Together with the initialization it proves the bound on the number of words, hence also on the number of their anonymous partitions in this family. The bound is for the $n+A$ accounting of this construction. A smaller physical cost for a subset of its words would need its own estimate.

The [decoder check](verify_returning_visit_entropy.py) recovers words from these side data and direction tokens and tests the returning star inventory independently.

## Which records can be shared on the one-sided comb?

Write the anchor as zero and the other leaves as $1,\ldots,L$, with level $j$ separating $j$ from the smaller leaves. Repeat a word of excursions periodically, with every leaf occurring in one period. Consider the strict prefix and suffix maxima charged on the anchor side in the *original* streams, before any auxiliary visits or time cuts. For $i<j$, a forward record at $i$ in a gap between successive $j$'s occurs exactly when the preceding visit in the word projected to $[i,j]$ is $j$. Occurrences between them are either smaller than $i$ or larger than $j$. Conversely this condition makes $i$ a new strict maximum among the smaller excursions since $j$. The backward record is the reverse transition. Thus the two orientations together count exactly the adjacent unlike extremes in the cyclic word projected to $[i,j]$.

There is an independent way to read their sum. On keys $1,\ldots,L$ build the binary search tree whose heap priorities are last visit times, most recent first. Before a visit to $j$, an $i<j$ is an ancestor of $j$ exactly when its last time is the maximum on $[i,j]$. This follows by taking the root of the Cartesian subtree spanning the two keys. The condition says precisely that the previous visit in this projection was $i$. The same argument applies from the right. Total strict original records therefore equal the sum of the access depths over the period. Given the initial tree, a left/right path and a termination token specify each successive choice, and moving that key to the top priority updates the tree uniquely. The tree shape costs $O(L)$ bits. Charging separately for all these original records would already cover the word's logarithmic inventory.

For the repeated order $1,2,\ldots,L$, the formula gives $L(L-1)/2+L-1$ records per lap. There is one transition from $j$ to $i$ at the wrap of each projected interval, and an additional transition from $i$ to $j$ precisely for consecutive keys. Nevertheless the [native search-tree compiler](sublogarithmic-interval-cost-for-repeated-equal-block-visits.md) prices these star laps in $O(L)$ columns per lap. Keep the anchor at the root and the remaining keys initially on a right spine. Promote each next key to the right-child position by one rotation. After the increasing scan restore the initial spine in at most $L-1$ rotations, and the reverse-time scan has the reflected trace. All anchor accesses and both endpoint searches at a transition have bounded cost outside these rotations. Thus a chain of records can be paid jointly on these scans. The [recursive compiler](subdividing-record-hit-rows-into-virtual-register-visits.md) counts records after virtual visits and cuts have changed the projections. Its statistic need not equal the sum of the original access depths.
