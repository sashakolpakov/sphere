# A linearithmic positive return for every matching in the two-clock shear

The [two-clock shear](quadratic-routing-of-a-factorial-family-on-the-two-clocks.md) for $(n-2)!$ numerical matchings has a passing positive return on $O(n\log n)$ sites with the entire original matching recoverable. The raw routes can have quadratic total length. The shortening uses the [native product substitution](shortening-positive-words-in-the-flag-mother.md) only on consecutive occurrences in forward column order. No orientation changes of columns or free-group substitutions are required.

## The column orders and the interval queries

Use numerical holes $0,\ldots,n-1$ and write $v_0,\ldots,v_{n-1}$ for the cycle path starting at $0$ and ending at $n-1$. Let $f$ be its inverse, so $f(v_j)=j$. The closing row visits only the exterior zero corridor. Orient every other row's shear arc in increasing abscissa. Its zero corridors, in visiting order, have the increasing gap indices $a$ satisfying
$$
 \min(v_j,v_{j+1})\le a<\max(v_j,v_{j+1}), \qquad
 \min(f(a),f(a+1))\le j<\max(f(a),f(a+1)).
$$
The first test puts the numerical gap in the horizontal extent of the segment. For the second, the segment is strictly in the open height strip $(j,j+1)$ between its endpoints, so it crosses the sloping portion of the shear at gap $a$ precisely when its two integer heights straddle that strip.

**In forward column order every active zero-gap list has increasing $j$.** For an increasing shear step the crossing abscissae increase with the height strip: the segments have disjoint height ranges and meet the sloping shear from above. The arc departs the primary clock there, at an $A$ list in forward order. At a decreasing shear step crossing abscissae decrease with height and the arcs arrive at a $B$ list in reverse order on the primary clock. These two reversals again give increasing forward list order. The reverse boundary order on the secondary clock gives the identical forward list order there. In the private intermediate $D_i$ the two lists match without interleaving, in common forward order. Each numerical corridor is used in only one direction, so one product substitution per used corridor replaces its two successive positive steps by a single active representative. There are $O(n)$ new defining sites so far. A row uses any old gap at most once, so the raw shear also satisfies the $H=2$ hypothesis in the shortening theorem.

## The ordered products

Take the balanced binary interval decomposition of gaps $0,\ldots,n-2$. An interval $J=[l,h)$ has incident hole indices $l,\ldots,h$. At $J$ isolate each rank $j$ for which either endpoint of the segment $v_j,v_{j+1}$ belongs to these hole indices. Between isolated ranks use maximal intervals in rank order. This gives $O(|J|+1)$ rank intervals including the isolated singletons. These partitions refine those of both children. Within each nonsingleton rank interval:

* The set of gap indices of $J$ passing the height test is constant. Changes occur only across the ranks $f(a)$ of incident holes.
* For each row its abscissa interval covers all of $J$ or misses all its gaps. Intervening rows missing $J$ contribute no active occurrence there.

Process $J$ after its two children. For the rows covering $J$ in one rank interval, the subsequence of visits in a nonempty child product has one representative at this point. The representatives for a given child constitute a consecutive forward interval on one letter, in increasing rank order. This is true at leaves by the column order just proved. At a parent the rank interval is contained in one child rank interval. Taking the subinterval of ranks retains consecutiveness: any intervening participating row also covers the entire parent, and a row missing the parent contributes nothing to either child. At an isolated rank use the single covering row if there is one.

If both children are nonempty in the chosen rank interval, the two representatives form successive factors in each covering row. Use one native product substitution for the entire pair of occurrence intervals. The new column lists its product occurrences in increasing rank order after the defining occurrence. If one child is empty, the other representatives already give the required interval. There are never overlapping selected source and target sites since the two children have disjoint numerical supports. Substitutions for disjoint rank intervals clip the old lists at their boundaries only. Rows covering merely part of $J$ retain their products from the lower levels. This proves the induction, including the case of an unvisited child and rows in rank order with holes that the trajectories never traverse.

At height $h$ of the binary tree the gap intervals are disjoint, so their total length plus their number is $O(n)$. There are $O(n\log n)$ substitutions in total, each adding five defining sites. In the $j$-th active row the full horizontal range is a numerical interval, covered by at most $2\lceil\log_2 n\rceil+2$ maximal dyadic intervals. Each contributes at most one remaining active occurrence. Including the potential step in each row and the single exterior closure gives $O(n\log n)$ active sites as well. All $37n$ original sites remain. Taking first returns to them recovers the cut positive pair and thereby the matching up to a rotation, as in the original construction. The resulting sphere size is $O(n\log n)$ tetrahedra. This matches the order of the logarithm of the factorial stock; it does not yet give an unbounded rate.

The same argument restricted to numerical blocks of length $k$, with a single forward step between successive blocks, costs $O(n\log(2k))$ sites for the $((k-2)!)^{n/k}$ block family. The dyadic argument adds defining rows at all active scales. Treating these rows as part of the kept data already costs up to the full linearithmic size, so a second application of the shortening estimate alone does not provide another power saving.

[Native verification of all gap orientations, substitutions, words and both restricted permutations](verify_dyadic_matching_shear.py)
