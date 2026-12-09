# A square grid of large directed owner weights

For every $d\ge2$ there is a permutation on $n=8d^2$ keys with $\Lambda=14d^2+d-3$ whose occupied owner graph contains a subdivided $d$-by-$d$ grid, every edge of weight at least $d$. In particular, even the optimal maximum-weight forest rejects logarithmic weight at least $(d-1)^2\log(1+d)$. This disproves a uniform $O(n+\Lambda)$ estimate for the sum of logarithms outside that forest. All indices below run from $1$ through $d$. [Exact card-weight formula](upper-run-populations-and-owner-transfers.md#exact-census-of-the-directed-gate-weights)

First specify the increasing rank order. A bottom band of $2d^2$ distinct low pivots precedes all other ranks. For each successive column $i$, place the $q_{1i},\ldots,q_{di}$ in increasing order, then the old probe and witness pairs
$$
 z_{i1}<y_{i1}<z_{i2}<y_{i2}<\cdots<z_{id}<y_{id},
$$
then $x_{1i}<\cdots<x_{di}$. All ranks of column $i$ precede those of column $i+1$. Above all of these put $d$ fresh bands in increasing wave order, each with the same alternating order $Z_{j1}<Y_{j1}<\cdots<Z_{jd}<Y_{jd}$.

In the chronological word, initialize the old bands in increasing column order. For each successive old probe $z_{ik}$ emit a previously unused low pivot followed by that probe. Next perform wave $j=1,\ldots,d$. Issue its $d$ fresh probes in increasing order, each preceded by the next unused low pivot. Then scan all columns in increasing order, emitting $q_{ji},x_{ji}$ in each column. All low pivots throughout the word are emitted in increasing order. Finish by querying all reserved old and fresh witnesses in increasing rank order. There are $2d^2$ lows, $2d^2$ probes, $2d^2$ scan entries, and $2d^2$ witnesses.

**Vertical edges.** At $q_{ji}$ with $j>1$, each of the $d$ old probes $z_{ik}$ is in a different upper run, separated by low pivots. Its own unqueried witness $y_{ik}$ belongs to that population. Every subsequent query between $z_{ik}$ and $q_{ji}$ is either below $q_{ji}$, or above $y_{ik}$; this includes the scan splitters $x_{ti}$ and every higher column. Thus the last upper below $y_{ik}$ is exactly $z_{ik}$. The maximum lower rank following this run is $q_{j-1,i}$. Earlier-column splitters in the current wave are smaller, and all later columns in previous waves exceed $q_{ji}$. A low precedes each probe and this donor follows it, so the run uses neither free end. Therefore $q_{j-1,i}\longrightarrow q_{ji}$ has weight at least $d$.

**Row edges.** At $q_{ji}$ with $i>1$, all $d$ fresh runs of wave $j$ have their still-unqueried witnesses $Y_{jk}$, and the greatest later lower rank is $x_{j,i-1}$. At $x_{ji}$ the same runs all have greatest later lower rank $q_{ji}$. They are again internal paid runs. Keep the edges $q_{ji}\longrightarrow x_{ji}\longrightarrow q_{j,i+1}$ for $i<d$. With the vertical edges these give exactly one horizontal-edge subdivision of the square grid: $d^2+d(d-1)$ vertices and $3d(d-1)$ edges. Its cycle rank is $(d-1)^2$. Any forest misses at least that many of these edges regardless of its choices elsewhere. In particular neither arbitrary co-parent lifetime arguments nor a different choice of spanning forest can give the proposed universal bound.

For completeness the rising empty-pair count follows by scanning the earlier word backward and recording successive maxima strictly below each query. Its individual counts below are in the same zero-tie rank order as the construction.

| Query type | Incoming counts |
|---|---|
| Low pivot | First 0, every other 1 |
| Old probe | First 1, every other 2 |
| Fresh probe | Normally 2, first probe of any wave after the first 3 |
| Column query $q_{ji}$ | First wave 1, later waves 2 |
| Splitter $x_{ji}$ | Always 2 |
| Old witness | Normally 2, first of a column after the first 3 |
| Fresh witness | Normally 2, first of the entire fresh tail 3 |

Each old or fresh probe sees its preceding low and, if present, the preceding smaller probe. A scan between two fresh probe bands exposes its last splitter between those two ranks. At a first-wave column query the last lower is already the largest lower. Later waves expose also the preceding query in its own column. At a splitter the immediate column query is followed in the backward scan by the preceding same-column splitter, or by the last old probe in that column during the first wave. In the increasing tail the preceding tail point blocks all smaller ranks. Apart from the boundary between bands only its own probe lies in the intervening rank gap. At the first old witness there are two records, namely the last first-column query and its old probe. Crossing an old-band boundary exposes also the last query of the new column, while entering the fresh tail from the old exposes the last splitter. Summing the table gives $14d^2+d-3$. [Symbolic-family verifier](verify_staggered_owner_grid.py)

These words impose a deliberately staggered schedule in which unchanged old populations are visited by successive fresh populations. The calculation is independent of the random single-cut family; it places no lower bound on that family's rejected cost or on the size of an optimally triangulated sphere.

## Independent grid and probe sizes

Keep $d$ columns, $d$ waves and all $2d^2$ scan entries. In each old column and fresh wave take exactly $k\ge1$ probe–witness pairs, and use $2dk$ low pivots. The same proof supplies weight at least $k$ on every edge of the subdivided $d$-by-$d$ grid. The number of vertices, the number of rising empty rectangles and the number $r$ of chronological descents are exactly

$$n=2d^2+6dk,\qquad \Lambda=4d^2+10dk+d-3,\qquad r=2dk+d.$$

In the visibility table the scan entries still contribute $(2d^2-d)+2d^2$. Each of the old and fresh probe lists now has $dk$ entries, as does each witness list; the exceptions at a column or wave boundary still depend on $d$. For the descent count the chronological word has $2dk$ ascending low–probe runs, $d$ ascending scans and one final ascending witness run. Every boundary between these runs is a descent. The [verifier](verify_staggered_owner_grid.py) takes independent parameters and checks all three counts along with the heavy edges.

Taking $d=k^3$ gives $\Lambda=O(n)$ and $r\log n=o(n)$, while every owner spanning forest rejects logarithmic weight at least $(d-1)^2\log(1+k)=\Omega(n\log n)$. Consequently the proposed bound $O(n+\Lambda+r\log n)$ fails even for permutations with a vanishing fraction of descents. The conclusion concerns this owner-forest cost functional; the construction gives no lower bound on triangulation size, and the balanced cap family has additional restrictions.
