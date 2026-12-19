# Independent free voltages and the rank of the return stabilizer

Fix a finite transitive table of roles in the flag mother $\Gamma$, with stabilizer $J$. The table may refine a pre-existing block quotient. Decorate its arrows by words in $F_t$, $t\ge2$, consistently with the mother relations. Pinning a tree gives a homomorphism $\phi:J\to F_t$. Assume it is onto. Realize the $t$ letters by permutations of $k$ sheets. This tests independence in the precise sense that these permutations may be chosen separately. One specified letter may instead be a prescribed full cycle.

Choose one based return per $p$ cycle in the role table, where $p=b^{-1}t_0$ in the mother. One may omit conjugate inverse copies. Apply $\phi$, omit trivial words and cyclically reduce, obtaining $v_1,\dots,v_q$. Let $L=\sum_i |v_i|$ and write $c$ for permutation cycle count.

**Rank bound.** Any transitive specialization passing the full return normal-generation test satisfies
$$
                          \sum_i c(v_i)\ \ge\ 1+(t-1)k.             \tag{1}
$$
Indeed its stabilizer in $J$ is the inverse image of a sheet stabilizer in $F_t$. The latter is free of rank $1+(t-1)k$, by pinning a spanning tree of its $t$-generator Schreier graph. Every lifted peripheral return maps to a conjugate of a first return of one of the $v_i$, or to the identity. Each cycle supplies one normal relator, up to conjugacy in the sheet stabilizer. Normal generation of the stabilizer upstairs implies normal generation of its image below; the rank of its abelianization gives (1). This argument permits arbitrarily many modular $P$-orbits.

**For a fixed template**, the probability of success for independent uniform permutations is at most $k^{-\delta k}\exp(O(k))$ with some $\delta>0$ depending only on the word list and $t$. The same holds with a prescribed full clock. In particular one may not vary the free letters arbitrarily on all sheets while retaining the full normal-generation test for every choice. The estimate still permits thin superexponential stocks.

Here are details of the count. When $q=0$ the rank bound is impossible. Otherwise take $B=\max(1,\lceil 2q/(t-1)\rceil)$ and $R=B\max_i |v_i|$. At least $(t-1)k/2$ of the cycles in (1) must have length at most $B$, by subtracting the long cycles. Choose a starting site on each short cycle. Any site is chosen at most $q$ times. Starting there, some nonempty cyclically reduced $v_i^j$, $j\le B$, gives a closed walk of length at most $R$ in the permutation graph. It contains a simple cycle of at most that length, allowing loops and parallel edges. Regard each directed generator assignment as a separate edge, so immediate reversal of an edge would cancel a letter. The graph has degree at most $2t$.

There are at least $(t-1)k/(2q)$ chosen sites within distance $R$ of such cycles. Take a maximal vertex-disjoint family of those simple cycles. Every witnessed cycle meets a member of the family, so the chosen sites lie within distance $2R$ of these members. Each member covers at most $R(1+2t)^{2R+1}$ such sites. Thus at least $\delta_0 k$ disjoint cycles are needed, for a fixed $\delta_0>0$.

For an integer $h$ count ordered embeddings of $h$ disjoint simple cycles of specified lengths $\le R$ and specified oriented generator names, then divide by $h!$. If their total length is $m\le k$, the embeddings use at most $(k)_m$ choices of vertex names. With $m_j$ distinct arrow assignments for generator $j$, the probability of all assignments is $\prod_j (k)_{m_j}^{-1}$ when consistent, zero otherwise. Here $\sum_j m_j=m$, and $\prod_j(k)_{m_j}\ge(k)_m$. Thus the expected number of unordered families is at most $(R(2t)^R)^h/h!$. Taking $h=\lceil\delta_0 k\rceil$ and decreasing the constant if necessary proves the probability estimate. Conditioning one uniform permutation to be a full cycle costs only the factor $k$. By simultaneous conjugation, a prescribed full cycle gives the same probability as a uniformly chosen one.

**For varying templates** there is also the uniform estimate
$$
             \mathbb P(\text{success})\ \le\
                 \frac{C q^{1/3} L^{2/3}}{(t-1)k^{1/3}}.           \tag{2}
$$
In particular positive density requires $qL^2=\Omega((t-1)^3 k)$.

To see this, take a nontrivial cyclically reduced word of length $\ell$. Starting from any sheet, expose a path of $j\ell$ steps for its $j$th power. Before the first vertex collision the next arrow is fresh: immediate reversal is excluded by cyclic reduction. For a uniform permutation its other endpoint is uniform among the unused possibilities. For a uniform full cycle one must additionally exclude the endpoint closing a previously exposed proper chain into a cycle. The remaining choices are equiprobable, as is seen by arranging the exposed chains in a cyclic order. For $j\ell<k/2$ the union bound gives collision probability $O((j\ell)^2/k)$; for larger $j\ell$ the trivial bound on the fixed-site count suffices. In particular $\mathbb E|\operatorname{Fix}(v^j)|\le C(j\ell)^2$. For any $B\ge1$,
$$
 \mathbb E\,c(v)\le k/B+\sum_{j=1}^B\mathbb E|\operatorname{Fix}(v^j)|/j
               \le k/B+C\ell^2 B^2 .
$$
Using $B$ of order $(k/\ell^2)^{1/3}$ when $\ell\le\sqrt{k}$, and $c(v)\le k$ otherwise, gives $C k^{2/3}\ell^{2/3}$. Sum over the list, use $\sum_i |v_i|^{2/3}\le q^{1/3}L^{2/3}$, and apply (1) and Markov's inequality.

The assumption on the voltage group matters. Nonidentity torsion words in an amalgam can act in uniformly short cycles, and a point stabilizer there can have much smaller first Betti number than in $F_t$. Neither of these sources of compulsory returns is available for independent uniform free voltages.
