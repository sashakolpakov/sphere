# One cut per child suffices for the permutation test

Take the [optimized crossing test](free-products-at-the-crossings-of-a-permutation-and-its-inverse.md)
in the free mother $F(t,p,q)$. Its search for an unbounded rate
reduces to the **direct** crossing price on a single shape of tree.
Every nontrivial shuffle cuts once in each child. One child is
always a new pair. The other cut always uses an original pair,
selected exactly once over the construction.

Explicitly, for each $m$ there is an injection $t\mapsto K(t)$
from permutations of $m$ entries to such orders of $16m$ entries,
with an absolute $C$ satisfying
$$
       C^{-1}(m+T_0(t))\le B(K(t))\le C(m+T_0(t)).               \tag{1}
$$
Here $T_0$ allows the two variable representatives at every site
and $B$ measures only the time and value words in an arbitrary
common free basis. Conversely $T_0(u)\le9B(u)$ on every order.
Thus any superexponential improvement from the optimized permutation
test can be realized in this one-cut family, with only constant
size and cost factors. No equivalence between this test and the
unrestricted sphere count is needed.

## From differences to individual prefixes

Use the [insertion price](removing-the-endpoint-gauges-in-four-positions-per-site.md#the-auxiliary-order)
$I(u)$ on a permutation $u$ of $n$ positions. Insert the independent
$w_i$ at $u_i$ in time order. Write $P_i$ for the product strictly
before the insertion, ordered by position. Put
$$
 W=\sum_i |w_i|,\quad R=\sum_{i<n}|P_i^{-1}P_{i+1}|,\qquad
 I(u)=\min(W+R),\quad A(u)=\min\left(W+\sum_i|P_i|\right).
$$
Make $J(u)$ by listing $(n+1-i,n+u_i)$ for $i=1,\ldots,n$.
Then
$$
                        I(u)\le2A(J(u)),\qquad
                     A(J(u))\le I(u)+3n.                         \tag{2}
$$

Before every insertion put a letter $y_i$ at the front. Its
preceding product is empty. The product before the original
insertion becomes
$$
                        Q_i=y_i\cdots y_1 P_i.
$$
Take $Q_i$ to be fresh letters, with $Q_0=P_0=1$, by setting
$$
               y_i=Q_i P_i^{-1}P_{i-1}Q_{i-1}^{-1}.              \tag{3}
$$
This is a free change of coordinates by the displayed inverse.
The extra length is at most $2n+R$ on the $y$ and $n$ on
the prefixes, since $P_1=1$. For the reverse direction use
$P_i^{-1}P_{i+1}=Q_i^{-1}y_{i+1}^{-1}Q_{i+1}$. Rewriting in
the right coset graph of the $w$ subgroup and retaining just
the non-tree edges gives a metric on these letters at no extra
cost. This proves (2).

## One cut at each merge

For a permutation $a$ of $r$ entries take $r$ initial pairs in
increasing order, using only concatenations to assemble them.
Add $r$ successive parents to the tree, always putting a single
new pair on the high side. In order **from the root down**,
number these parents $1,\ldots,r$. At parent $i$ use the original
pair at index $r+1-a_i$ in the low child, and the sole pair
of the high child. At this merge the order is $L_0 H_0 L_1 H_1$,
where $H_0,H_1$ are singletons. Call the resulting order $M(a)$.

Each high pair has its first entry between the members of its
chosen original pair and its second entry in the final tail.
Indeed the tree is assembled from parent $r$ back to parent one.
No later cut separates those first entries from their chosen
pairs. This proves recovery of $a$ and gives $4r$ positions.

We claim $B(M(a))$ and $A(a)$ are within absolute factors.
Use the [two gap products](two-gap-products-at-a-shuffle-in-the-free-mother.md)
and their price (3), denoting the generators at node $i$ by
$g_i,h_i,p_i$ with $p_i$ the initial switch. At each parent
$d=1$ since $H_0$ is a singleton. The only changing gaps in
the low child are within previously selected original pairs.
They carry $(1,g_i)$ after selection. In particular the
$C$ product of $L_1$ at step $i$ is
$$
                 c_i=\prod_{\substack{l<i\\a_l<a_i}}
                               ^{\text{decreasing }a_l} g_l .     \tag{4}
$$
Indeed the earlier selected pairs have been restored in the
current projection, and those at larger original indices are
precisely the listed ones. The other previously added gaps
are in high children outside this subtree. Taking $g_i=w_i^{-1}$
gives $c_i=P_i^{-1}$, including the order of factors.

The contribution of this parent in price (3) there is
$$
     |c_i|+|g_i|+|h_i|+|p_i|+|h_i^{-1}p_i g_i c_i|.
$$
Using extra unit letters for $h_i,p_i$ bounds the sum by
$2A(a)+4r$. The $r-1$ initial concatenation nodes each cost
one more. For the converse retain $\sum_i(|c_i|+|g_i|)$
and erase a spanning tree in the right coset graph of the
$g$ subgroup. The inverse assignment $w_i=g_i^{-1}$ in
(4) proves the other inequality. Arbitrary mixing with the
other free generators cannot defeat this lower estimate.

## Composition

Use $G(t)=(2,4,\ldots,2m,2t_1-1,\ldots,2t_m-1)$.
The [replacement calculation](removing-the-endpoint-gauges-in-four-positions-per-site.md#writing-a-replacement-as-two-insertions)
gives $T_0(t)\le4I(G(t))$ and $I(G(t))\le 6T_0(t)+36(m-1)+5$.
Now take
$$
                         K(t)=M(J(G(t))).
$$
All three operations are injective, of factors $2,2,4$ in
the number of entries. Combining (2), (4) and the replacement
estimate proves (1), since $B(K(t))\ge16m-1$.

The [unit prefix obstruction](noncrossing-decoder-for-ancestor-shuffle-prices.md#corollary-for-the-unit-prefix-basis)
applies to a particular basis of the gap calculation. In (4)
the $w_i$ are measured in an arbitrary basis. The freedom to
change that metric is essential to the reduction.

[Checks of the prefixes, tree inverse, two-gap records and direct words](verify_one_cut_per_merge.py)
