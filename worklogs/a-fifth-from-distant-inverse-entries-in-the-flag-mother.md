# A fifth from distant inverse entries in the flag mother

Let $N$ be the original number of tetrahedra, $g=N+1$, and let $b(H)$ be the first Betti number over a fixed field of the filled flag stabilizer. For every fixed integer $r\ge2$, put $c_r=r/(5r-1)$. Then

$$\log\#\{[H]: b(H)\le b\}\le [c_r N+(1-c_r)b]\log(N+1)+O_r(N\log\log(N+3)).$$

Uniformly for $0\le b\le g$, allowing $r$ to increase gives

$$\log\#\{[H]: b(H)\le b\}\le \frac{N+4b}{5}\log(N+1)+O\left(\frac{N\log(N+3)}{\log\log(N+3)}\right).$$

For unmarked three-spheres, and for rational homology spheres, take $b=0$. The estimate is at the original tetrahedron count in the [three-occurrence record of the flag mother](a-quarter-bound-in-the-flag-mother.md#the-return-matrix).

## Following the columns from one cubic-regular stage

Use the [cubic-row algorithm](recovering-seven-ninths-of-the-cubic-flag-rows.md). It operates over any field. An order-$n$ nonsingular minor has row degrees at most three. A free degree-two step merges its two columns, and a free degree-one step removes a column. If all rows have degree three and some column has degree at least four, its maximum-degree round uses one of the following two operations.

* A cofactor seed and at least five removed rows. First remove the chosen row and column, then prioritize all surviving rows formerly incident to the column until they are gone.
* A free inverse block removing at least two rows.

Further free degree-one or degree-two steps can follow either operation once the priority set is exhausted. To track the support of merged columns we stop counting a cluster as soon as the first extra free row pays its single outstanding deficit.

Suppose every row and column has degree three. Freeze the bipartite incidence graph at this moment as $G_0$. Histories in this paragraph refer to columns of this particular matrix. An untouched column has one such ancestor. A merge takes the union of input ancestors. Row labels persist until deletion. A nonzero entry at any later row and column comes from an edge in $G_0$ between that row and some ancestor of the column. Deleting a row at a cofactor seed can reduce the degree of an untouched column, wherever that row lies in $G_0$.

Set $R=2r-1$. If all nonzero inverse entries are at distance at most $R$, use their columns as terminal unit-vector witnesses. Otherwise choose nonzero inverse entry $(j_0,i_0)$ of distance greater than $R$. Seed $i_0$, discard $j_0$, and recover all three neighbours of $j_0$. This removes four rows for one seed. Call the three columns at $i_0$ the marked columns. They had degree three and lost the entry at $i_0$.

Consider any following maximum-degree rounds that use a seed, taking only the priority reductions in each round. After $s$ rounds including the first, every ancestor of every column that has been merged during these rounds is in the radius-$2s$ ball about $j_0$ in $G_0$. For the first round every priority row was next to $j_0$. Each input column it uses is a singleton at distance at most two or a previous merge of such singletons. Inductively, the column deleted at the next seed has degree at least four. It must be a merged column since an untouched column only loses entries. All its ancestors are therefore within distance $2s$. Every priority row has an original edge to some such ancestor and lies within distance $2s+1$. An untouched column removed or merged at one of those rows is within distance $2s+2$. Prior merges, including those already made in this round, use columns in the same ball. The seed deletion itself only discards the high-degree column and a single row. This also proves that no untouched column farther than $2s$ from $j_0$ is discarded in the first $s$ rounds.

The marked columns are at distance at least $2r$ from $j_0$, by parity and the choice of $i_0$. They survive unchanged as columns for the first $r-1$ rounds, each with degree at most two. Nonsingularity ensures that none of them has become a zero column. Whenever all remaining rows have degree three, the degree sum now forces a column of degree at least four. In particular a new cubic-regular stage cannot intervene before the $r$th round unless an extra free recovery or free block has already paid the original deficit.

Charge a cluster starting at each distant cubic-regular seed. The first round has one seed and four removals. Each subsequent seeded round removes at least five. End the cluster as soon as it reaches five removals per seed, including any extra free recovery or free block. Otherwise continue for $r$ seeded rounds and finish with at least $5r-1$ removals. The marked-column argument ensures it can always continue that far while the deficit persists. One-seed rounds outside these clusters remove at least five rows. The clusters are disjoint and this accounts for every seed, proving a total of at most $c_r n$.

## Uniform cost when the cutoff grows

A radius-$R$ ball from a column in a cubic bipartite graph meets at most $3(1+4+\cdots+4^{r-1})=4^r-1$ rows. In the terminal inverse batch each current column therefore appears in at most $4^r-1$ individual witnesses. The mass of the disjoint current column histories, now measured in the original flag return circuits, is at most $3g$. The literal programs for the terminal batch have total length $O(4^r g)$ by the [weighted-strand decoder](recovering-seven-ninths-of-the-cubic-flag-rows.md#reading-the-rows-from-named-coset-turns). All ordinary reductions use exactly the former small-block and package rules, independent of $r$.

With threshold $K=\lceil\log(3+g)\rceil$ the additional costs are $O(g/K)$ exceptional seeds and $O(g\log\log(3+g))$ bits. The $b(H)$ rows outside the initial minor are also seeds. The bound before choosing the cutoff is consequently

$$[b+c_r(g-b)]\log g+O(g\log\log(3+g)+4^r g).$$

Take $r=\max(2,\lfloor\tfrac14\log_2\log(3+g)\rfloor)$. Then $4^r=O(\sqrt{\log(3+g)})$ and $c_r=1/5+O(1/\log\log(3+g))$. This gives the uniform estimate at the beginning. For fixed $r$ the terminal program cost is linear.

The [finite-field verifier](verify_seven_ninths_cubic_rows.py) also checks the cutoff-dependent seed inequality and reverse witness recovery for $r=3,5,8$ on cyclic three-term matrices, including a degree-67 example that takes a distant seed at every tested cutoff.
