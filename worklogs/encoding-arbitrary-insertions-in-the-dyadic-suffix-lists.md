# Encoding arbitrary insertions in the dyadic suffix lists

The [extra-site criterion](extra-sites-in-dyadic-rows-and-independent-suffix-products.md)
has the same unbounded-rate question as the optimized insertion
test. Even one selected level per fine column at each start
suffices for the transfer **into** the dyadic criterion.

Use the [absolute insertion price](one-cut-per-merge-suffices-for-the-permutation-test.md#from-differences-to-individual-prefixes).
Let $G_m(B)$ count permutations of $1,\ldots,m$ with a free
basis $w_1,\ldots,w_m$ indexed by spatial position, for which
$$
          W+Q=\sum_i |w_i|+\sum_t |P_t|\le B.
$$
Here $P_t$ is the product of earlier inserted factors to the left
of the site visited at $t$, in increasing spatial order. Use
$m\ge2$ and $B\ge m$. By the front insertion identity the
unbounded rate for this price is equivalent to that for the
price charging consecutive prefix changes.

## Available intervals

Take $d=4m$, $N=2^d$. Use the notation $T,\tau,J_{T,s},F_{T,s}$
from the extra-site criterion. At each positive start $T$ with
$2m\le\tau<4m$, divide column coordinates by $W_\tau$ so the
width is $2^\tau$. Thus the grid cells at level $s$ have
width $2^{\tau-s}$. Use only levels $0,\ldots,m-1$ for
selections. In each grid cell at level $m-1$ take as many
disjoint sets of $2m$ consecutive **interior** column boundaries
as possible, in a fixed manner. Each such set is a round.
These boundaries are interior at every coarser level too.

The cell width is $L=2^{\tau-m+1}\ge 4m$. Since
$\lfloor(L-1)/(2m)\rfloor\ge L/(4m)$, there are between
$2^\tau/(4m)$ and $2^\tau/(2m)$ rounds per such start. There
are $N/2^{\tau+1}$ starts for each $\tau$, so their total
number $K$ satisfies
$$
                            N/4\le K\le N/2.                      \tag{1}
$$

## Letters of one round

Read the $2m$ chosen columns from **right to left**. Mark one
level at each. At a mark in column $j$ the interval ending at
$j$ receives a fresh label. A later column in this traversal
sees that label at the same level until the next mark there,
because there is no grid boundary inside the round. Use
independent measuring alphabets across rounds.

Take an input permutation $u$ counted by $G_m(B)$. Use letters
$p_0,\ldots,p_{m-1}$ private to this round and put $p_m=1$.

1. In the first $m$ columns mark levels $m-1,\ldots,0$
   in this order. At level $s$ set the label to $p_s^{-1}p_{s+1}$.
2. For the remaining $m$ columns mark level $s=m-u_t$ at
   step $t$. Set its new label to
   $p_s^{-1} w_{u_t}^{-1} p_{s+1}$.

This prescribes a measuring basis. The first labels recover
the $p$ letters backwards, then the second labels recover
the old basis, and there are $2m$ labels. The total inventory
of the round is at most $4m+W$.

At a first-stage mark every level above it through $m-1$ has
already received its first label. The product in increasing
level is $p_{s+1}^{-1}$. At a second-stage mark the product
through $m-1$ is exactly
$$
                         p_{s+1}^{-1}P_t^{-1}.                   \tag{2}
$$
The internal $p$ letters cancel. The already updated higher
levels correspond to the smaller spatial positions, in
**decreasing** spatial order, with inverse letters as required.
This computation uses no label from an earlier round.

## The unselected levels

For each start, the nonidentity labels at levels $m,\ldots,\tau$
are on a nested family of dyadic half-open intervals. More
precisely two such intervals are disjoint or one contains the
other. Give each interval $I$ its own letter $z_I$. Use the
label $z_{\operatorname{parent}(I)}^{-1}z_I$, where the parent
is the smallest strict containing interval in the family.
Use one for the missing parent of a root. This is a basis by
induction from the roots. At every column the nonidentity
labels in this level range telescope along a single ancestor
chain, at cost at most one. All other labels outside the
rounds can be left as private unit letters. Thus the round's
contribution to the suffix cost $E$ is at most $4m+Q$.

## Counting

With $s_0=(d+2)N/2$ base sites off the axes, the total size
and prices satisfy
$$
 \begin{aligned}
 n&=s_0+2N+1+2mK,\\
 U+E&\le 2s_0+K(8m+B),\\
 6U+6E+4n&=O(N B).
 \end{aligned}
$$
The choices give $G_m(B)^K$ different occupied sets. Indeed the
row identifies $s$ and $T$ of an extra site and the second-stage
columns recover $u$. Recording the two lists of row and column
counts costs $O(n)$ bits, so the logarithmic count of distinct
permutations is at least $K\log G_m(B)-O(mN)$. Equations (1)
and (2) therefore transfer an unbounded logarithmic rate. The
forward implication follows from the extra-site price bound
and the same recording of counts.

This is a transfer of the search. It does not give a saving
over the input price.

[Checks of the disjoint rounds, inverse products and telescoping tails](verify_dyadic_round_transfer.py)
