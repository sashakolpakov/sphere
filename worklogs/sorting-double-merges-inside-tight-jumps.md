# Sorting double merges separately inside the jumps

Choose a maximal chain of [tight prefixes](jumps-between-tight-prefixes-in-the-free-mother.md)
from $1$ to $C^{-1}$. Here maximal means that no further
tight prefix can be inserted. Write $W_j=\tau_{j-1}^{-1}\tau_j$
and $m_j=|W_j|$. Starting from $A\tau_{j-1},B\tau_{j-1}$,
let $h_j$ be the minimum number of double merges among all
reduced words for $W_j$. With the original named $A,B$ given,
the partner $C$ has a code of length
$$
               O(n)+\sum_j h_j\log_2(2h_j),                     \tag{1}
$$
with the term zero for $h_j=0$. Thus
$\sum_j h_j\log(2h_j)=O(n)$
suffices for an exponential bound. This estimate combines
localization by the tight chain with the freedom to use a
different optimal word inside each individual jump.

## Localize using paths

In the [packet code](jumps-between-tight-prefixes-in-the-free-mother.md)
choose the word of every jump to be a product of paths.
For a cycle $(i_1\,\ldots\,i_d)$ use the transpositions
$(i_1\,i_2),(i_2\,i_3),\ldots,(i_{d-1}\,i_d)$ in that order.
Each site then has at most two dart appearances in a jump,
and distinct jumps in a layer have disjoint supports. Hence
after the packets are placed, matching the appearances of each
site across the two sides costs $O(n)$ bits altogether.

Read the graph $J$ joining the stars of the two sides.
Each component consists of exactly the darts of one jump.
Thus we already know each jump's set of physical sites, without
the pairing into transpositions. List these supports in each
layer by their least site. A support $S$ of a jump of length
$m$ has size at most $2m$.

## The local double-merge count

The minimum $h_j$ is unchanged if the jump is read first
in its assigned layer. Indeed for either side the columns
of the path word on its starting coarse blocks have the
same binary linear relations in both orders. This is the
[forest basis argument](jumps-between-tight-prefixes-in-the-free-mother.md#dependencies-and-layers-of-jumps)
for reordering the jumps. Every transposition that can occur
in any other reduced word for this jump joins two sites in
the same cycle of $W_j$. Its column on the coarse blocks
is therefore the binary sum of the columns on the path
between those sites. Consequently the ranks of every prefix
of any alternative word agree before and after the reordering.
The two coarse rank increases at each step specify both
cycle changes by the intermediate prefix formula.

Now restrict the current two permutations to $S$, bypassing
all other sites in their cycles. Right multiplying by a
permutation supported on $S$ commutes with this restriction,
since the first arrow out of a site of $S$ is the only one
changed before the next visit to $S$. Cycles disjoint from
$S$ are unaffected. Hence all split and merge types agree.
Every merge joins distinct coarse blocks even if we restart
the coarse partitions at the restricted current cycles, since
these partition classes refine the old ones.

## Pay only for the local front

Use [sorting of double merges](sorting-double-merges-in-the-free-mother.md)
on an optimal word for the jump in this restricted pair.
The middle product and the double-split suffix cost $O(|S|)$
bits. For the front product $H$ of length $h_j$, mark its
support inside $S$ and indicate which names start cycles
in the increasing-insertion code. This costs $O(|S|)$ bits.
The support of $H$ has at most $2h_j$ sites. Each of the
$h_j$ insertions after a smaller name thus costs at most
$\lceil\log_2(2h_j)\rceil$ bits if $h_j>0$.

The decoded product $W_j$ on its physical support replaces
any need to recover the original path word. The products of
one layer act on disjoint supports, so the decoder updates
the two permutations directly. The marks for the next layer
are the union of their supports, since a reduced factorization
uses exactly the moved sites. Summing $|S|\le 2m_j$ over the
jumps proves (1).
