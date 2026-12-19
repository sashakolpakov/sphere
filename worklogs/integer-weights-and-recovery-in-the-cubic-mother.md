# Integer weights and recovery in the cubic mother

The [flag mother](one-product-test-at-the-original-index-for-all-vertex-counts.md) is $\Gamma=A_4*_{C_3}S_3$. Take one row per pair of triples, one column per alternating circuit, and three signed occurrences in each row. The signed matrix $M$ has size $g\times c$ and includes the effects of cancellations. All the arguments below retain the individual occurrences. On a pass $M:\mathbb Z^c\to\mathbb Z^g$ is onto. In the [cubic mother](three-occurrences-on-both-sides-in-at-most-seven-times-the-size.md) $\Lambda=S_3*_{C_2}S_3$ one also has $c=g$ and every column has three occurrences.

## One bit of discrepancy per product

For **every** $\delta\in\{-1,1\}^g$ the equation
$$
                              Mx=\delta
$$
has a solution with all entries odd. Indeed $M\mathbf1$ is odd in every coordinate, so solve $Mz=(\delta-M\mathbf1)/2$ over the integers and take $x=\mathbf1+2z$.

Direct each circuit by the sign of $x_j$ and put $h_j=|x_j|=2d_j+1$. At each triple the resulting signs are mixed, since three positive odd terms cannot sum to $1$ or $-1$. Invert a row when necessary to place its lone minority on the right in the group product. If the majority sign before row inversion was $\sigma_i$, the resulting ordered product and its weights satisfy
$$
     s_a s_b=s_p,\qquad
     d_p=d_a+d_b+e_i,\qquad e_i=(1-\sigma_i\delta_i)/2\in\{0,1\}.     \tag{1}
$$
Changing column signs here means reversing whole circuits. The cyclic order of the factors in the group equation is the one given by the corresponding choice of triple. This gives the mixed signs directly at $g=N+1$ even for $c>g$.

For $c=g$, write $m_j$ for the support size of row $j$ of $M^{-1}$. The entries of $M^{-1}\delta$ are automatically odd. Under a uniform choice of $\delta$,
$$
 \Pr(d_j<K)\ \le\ 2K\,2^{-m_j}\binom{m_j}{\lfloor m_j/2\rfloor}
                    = O(K/\sqrt{m_j})\quad(K=1,2,\ldots).           \tag{2}
$$
Change independent signs to make the nonzero coefficients positive. Subsets giving a fixed sum form an antichain. A uniform maximal chain contains at most one and hits a given set of size $l$ with probability $1/\binom{m_j}l$. This proves the bound for each of the $2K$ possible odd values. In particular the number of zero weights can be made $O(\sum_j m_j^{-1/2})$.

## Two compatible directions and a forest

Now use the cubic mother. Choose sign vectors $\eta,\delta$ maximizing $\eta^T M^{-1}\delta$. Set
$$
 A=\operatorname{diag}(\delta) M\operatorname{diag}(\eta),
 \qquad h=A^{-1}\mathbf1,\qquad k=A^{-T}\mathbf1.
$$
All entries of both $h,k$ are positive odd integers. Indeed for fixed $\delta$ each sign $\eta_j$ has to agree with the nonzero odd $j$th entry of $M^{-1}\delta$. For fixed $\eta$ the same applies to the transpose. The signs on the occurrences of $A$ are now mixed at **both** ends. At every vertex of the cubic bipartite incidence multigraph draw an arrow along the unique minority occurrence. It goes to a neighbour of greatest opposite weight. The scaled weights $(h-1)/2$ and $(k-1)/2$ obey (1) on their respective sides, with $e=1$ exactly at vertices of negative majority.

**The chosen edges form a forest with one mutually chosen occurrence in each tree.** Indeed, an edge chosen at precisely one end joins opposite majorities. On a directed cycle with no mutual edge the majorities would therefore alternate. The weights on each shore are nondecreasing every two steps, with strict increase across every vertex of negative majority by (1). This is impossible. The same proof applies to a two-step cycle using two different parallel edges. In a finite graph of outdegree one every weak component has a unique directed cycle, which must therefore use the same edge in both directions. Counting its edge just once gives a tree.

The maximizing choice and the random choice in (2) serve different purposes. The bound (2) makes no assertion about the maximizing pair.

## Counting without sending weights

Use either of the [two rotations](uniform-reset-on-the-doubly-cubic-mother.md#the-two-rotations) in the cubic mother. On the variable side the rotation is $Z=JJ'$ and the turn matching is $T=JW$. Thus $JT=W$ has the product rows as its cycles in opposite pairs. That calculation uses only full rank for connectedness. It applies without a reset hypothesis or a prescribed output count. In particular, after forgetting the pairing, the connected coefficient rotation on this side costs $O(g)$ bits too. One may record an ordered spanning tree, the counts of remaining ends in its corners, and the noncrossing pairing of those ends. Include constant marks at the poles for signs and one of the three possible reversing registrations at every paired triple.

For a direction (1) let $U=\{j:d_j=0\}$. At each fixed positive level join variables $p,a$ when a row of (1) has $d_p=d_a$ at this level. The remaining input necessarily belongs to $U$. Include the analogous edges for the other input. Keep loops and isolated vertices. Call a component rooted if one member occurs as an output with both inputs at strictly lower levels. Take a set $S$ consisting of $U$ and one variable per unrooted component. If $z$ counts variables never used as outputs, then
$$
                             |S|\le z+4|U|.                            \tag{3}
$$
Indeed an isolated unrooted vertex with no loop has no output occurrence. Each remaining unrooted component uses at least one distinct occurrence of a member of $U$, and each such member has only three occurrences.

Once the pole matches for $S$ are known, install the rest in order of increasing level. A rooted component starts by its strictly lower inputs. Then a spanning tree of each component suffices, since each edge uses one already known variable of that level and one member of $U$. At each step a cyclic word of length three has just one uninstalled occurrence. Mark a starting dart at that occurrence. Follow three turn edges, crossing the registered poles at the intervening two occurrences. The resulting dart is its mate. The decoder retries every waiting mark until all are read. An available instruction is always correct and at least one is available by the order just proved. The decoder needs neither that order nor the levels.

Consequently the conjugacy classes admitting $|S|\le s$ number at most
$$
                               C^g s!.                                 \tag{4}
$$
Indeed two subsets of poles and their bijection suffice to register the initial pairs. In particular $s=O(g/\log(2g))$ gives an exponential bound. A convenient sufficient condition follows by averaging (3) over the signs,
$$
                   \mathbb E z+\sum_j m_j^{-1/2}=O(g/\log(2g)).
$$
The same argument applies with the two roles transposed.

## Matching many seeds by differences of inverse rows

A large $S$ still need not cost $|S|!$. Work over $\mathbb F_2$ and put $v_j=e_j^T M^{-1}$. These rows of the binary inverse are used only by the encoder. Adjoin a vertex $0$ with $v_0=0$. Take any forest on $S\cup\{0\}$ rooted once per component, at $0$ in its component. Write $r$ for the number of other roots, and put
$$
       L=\sum_{ij\text{ in the forest}} |\operatorname{supp}(v_i+v_j)|.
$$
**Bound.** The classes admitting such a certificate with $r\le R$, $L\le D$ number at most
$$
                          2^{O(g+D)} R!.                               \tag{5}
$$
This holds for any set of initial pairs that suffices for the three-turn recovery, including the full set. Thus it is enough to have linear total difference length after allowing $O(g/\log(2g))$ arbitrary roots. Individual inverse rows can have large support throughout.

To prove this, take the union of the turns of the product words indexed by $\operatorname{supp}(v_i+v_j)$. It has at most three edges per selected word. Each occurrence uses one dart at each pole of its variable. Since $(v_i+v_j)M=e_i^T+e_j^T$ with $e_0=0$, the only odd vertices are the two poles of each nonzero endpoint of this forest edge. For an edge from $0$ a path therefore connects the two poles of its child. For an edge between two real vertices, decompose the turns into trails pairing the four odd vertices, and discard closed trails. Either the child's own two poles are joined or two trails go from the two parent poles to the two child poles. All these walks take a bounded number of bits per step in the known trivalent rotation.

In the first case detach that child from its parent and send its own path, marking its starting pole by a bit in the rotation. Treat the children of $0$ the same way. Register the $r$ arbitrary root pairs using subsets and a permutation. From these two kinds of installed roots, in a fixed order, traverse the remaining rooted trees. Send unary child counts and for each child the two walks from the already registered parent. Their endpoints give both poles of the child. No index for a child is needed. The total lengths are at most $3L$, and the remaining instructions cost $O(g)$ bits. This proves (5).

In particular one can minimize
$$
       L+r\log_2(2g)
$$
by a minimum spanning tree on $S\cup\{0\}$ with edge weights given by the binary distances and an alternative edge of weight $\log_2(2g)$ from $0$ to every variable. Deleting the alternative edges gives the forest above. The same minimization can be done after switching the two rotations. A uniform linear estimate on one of the resulting costs would imply the unrestricted exponential bound via the [cubic comparison](../cubic-peripheral-amalgam.md). Neither the minority forest nor (2) alone supplies that estimate.

[Checks of the weights, both directed forests and the path certificates](verify_cubic_mother_weights.py)
