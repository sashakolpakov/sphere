# Sharing the prefix relations for every cyclic order

For every one of the $(m-1)!$ full permutations $T$ of $m\ge3$ named sites, the same star schedule now gives an unmarked sphere using $O(m\log m)$ tetrahedra. The construction stays in the six-word permutation action. In particular the cost of the original positive words, which is quadratic for the prefix list below, is no longer a necessary expense. The bound here is for the cost with explicit input recovery. An earlier, different construction already reached this order of growth for arbitrary matchings. [Earlier matching cost](symmetric-monodromy-on-the-one-face-chord-sector.md#spatial-cost-and-scope-of-the-reduction)

Fix an origin $o$ and an order on the other $m-1$ named sites independently of $T$. Starting at the identity, visit the transposition $(o,j)$ and return, for every $j$ in this prescribed order. This is a connected list of total transposition length $2m-2$. In the [selective six-word action](realizing-selected-permutation-cycles-in-the-six-word-action.md) there is a common order on the column sites before deletion, independent of $T$.

Write $k=m-1$, and list the names after $o$ in $T$-order as $x_1,\ldots,x_k$. Retain a full layer for $T$. At the visit to $(o,x_j)$ retain the daughter with word $x_1\cdots x_j$. These $k$ words, in their temporal order, form a permutation of the $k$ prefixes. The single-letter prefix and consecutive prefix relations kill every $x_j$ in the group, and the full word then kills $o$. The uncompressed selection costs $m+k(k+1)/2$ columns. We leave the full layer intact throughout.

## A simultaneous construction for the prefix words

Make a balanced binary interval tree on the ordered ranks $1,\ldots,k$ by dividing each interval of length at least two into two consecutive parts whose sizes differ by at most one. Let $d=\lceil\log_2 k\rceil$. Process the internal intervals from the leaves toward the root. Think of the queries as a linear time sequence starting after the protected layer.

For an interval $I=[a,b]$, cut that time sequence at the queries whose terminal ranks are $a,\ldots,b-1$, excluding the cut queries themselves. There are at most $|I|$ remaining runs. In one such run a query either contains the whole interval or misses it completely. In each run that uses the interval, combine its two children into one fresh variable. Do so only in the queries containing the interval, using the [ordered adjacent-pair substitution](compressing-a-common-consecutive-pair-in-the-native-cycle-presentation.md) once. The substitution adds the two positive definitions of combined length five. It is valid even when the run has a single use.

Here is why the required occurrences are consecutive in both variable orders. A cut for a child falls among the cuts for its parent. Each contributing row in the run therefore uses the same symbol for the left child and the same symbol for the right child. Their occurrences are consecutive within that row. Between two contributing rows there is no query in the run that touches either child without using the entire parent interval. For a leaf, the variable's occurrences initially run in temporal order, with the compulsory full layer at the linear cut. For a newly combined symbol the occurrences also run in temporal order and its extra occurrence in the definition comes just before the first use of that symbol. A prior substitution on a disjoint temporal span replaces the consumed occurrences of each child in their own cyclic slot. It cannot split a later span. This gives the consecutive lists with matching cuts required by the substitution, inductively. The two children have distinct variable names because they expand to disjoint rank intervals.

There are at most $kd$ substitutions, since the intervals at each internal level are disjoint and one interval uses at most its length in substitutions. At the end a query is the product of its maximal complete tree intervals. There are at most $d+1$ of these per prefix: at each depth at most one complete sibling lies alongside the path to the boundary of the prefix. With $B$ the actual number of final columns this gives
$$
                 B\le m + k(d+1) + 5kd .
$$
Failing to charge the final query lengths would omit the middle term. The added definitions give precisely the old group by eliminating the fresh variables. The fixed full layer and its column order survive every substitution.

For the implemented midpoint split the contribution from the final queries is exact and independent of the input. Write $Q(k)$ for this number of letters, excluding the protected word and all definitions. The left subtree has $l=\lceil k/2\rceil$ leaves and the right has $r=\lfloor k/2\rfloor$. Each proper nonempty prefix of the right subtree uses one extra left token; the full prefix is already one root token. Hence $Q(1)=1$ and $Q(k)=Q(l)+Q(r)+r-1$. Separating even and odd integers gives the same recurrence and initial value for
$$
                     Q(k)=1+\sum_{j=0}^{k-1}\operatorname{popcount}(j).
$$
In particular $Q(2^d)=1+d2^{d-1}$, and $Q(k)=\tfrac12 k\log_2 k+O(k)$ at all sizes. For the latter estimate, each binary position below $\lfloor\log_2 k\rfloor$ contributes $k/2$ up to an error bounded by its period; those errors sum to $O(k)$. Consequently the midpoint construction itself spends order $m\log m$ even before paying for definitions. With only one selected output per cyclic input, thinning the input or sharpening the bound on its definition count alone cannot yield an unbounded rate. The [joint matching construction](terminal-singletons-and-the-joint-matching-cost.md) has a different residual cost.

## Recovering the input with polynomial ambiguity

For $m\ge4$, the protected relator is the **unique** cycle of length $m$ in the final relator permutation. Each query has length at most $d+1<m$ and each definition has length two or three. Hence, after recovering the numbered native pair in at most $48B$ ways, the decoder reads the entire protected layer without any choice of a marked subset. Its inherited column order is the original fixed order on that layer, independent of $T$. Choosing its cyclic start costs at most $m$ possibilities and recovers $T$ in its original numerical names. For any $M_B$ distinct inputs at size $B$ this gives
$$
                         S_{10B}\ge\frac{M_B}{48Bm}.
$$
For $m=3$ the ordinary marked-layer bound applies.

In particular, put $L=m+k(d+1)+5kd$. At some $B\le L$ there are at least $(m-1)!/(48mL^2)$ distinct unmarked spheres, so
$$
               \log S_{10B}\ge \log((m-1)!)-O(\log m).
$$
The proved tetrahedron cost $10B=O(m\log m)$ is on the same scale as the logarithmic input count. Polynomial decoding ambiguity leaves room to use any thinner family whose logarithmic size grows faster than its cost.

The [deterministic checker](verify_shared_prefix_relations.py) performs the substitutions on the actual permutation columns, checks both noncrossing conditions after every substitution, expands the resulting words, and decodes the original cyclic input from the protected layer.
