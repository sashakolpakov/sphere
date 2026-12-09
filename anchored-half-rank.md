# Half of the peripheral return directions suffice with local incidence tests

Let \(r=N+1\), \(m=\lceil r/2\rceil\), \(k=\lfloor r/2\rfloor\), and let \(\ell\) be any prime. The [positive test using zero-return edges](anchored-peripheral-returns.md) works with the smaller target \(\mathbb F_\ell^k\) by allowing invertible pivot blocks of size at most two. For \(\ell=2\) the original singleton pivots already suffice. This is a support and normalization assertion; the exponential estimate on the resulting expectation remains open.

## A sparse matrix lemma

Let \(D\) be a matrix over a field, with \(r\) rows of weight at most three. Here the weight is the number of nonzero entries after collecting signed occurrences *in that field*. A subset \(J\) of columns is admissible if it can be exhausted by the following steps. Among the remaining columns of \(J\), find \(a\) rows supported on a common subset of \(a\) columns, with their \(a\)-by-\(a\) matrix invertible, where \(a=1\) or \(2\). Remove those columns. For the singleton version use only \(a=1\). Every admissible set is independent, by applying these row restrictions successively to any linear relation.

Admissibility is hereditary. Given an elimination sequence, restrict it to any subset of the initial columns. At each step the remaining columns of its pivot block are independent in that block's rows. Select the same number of rows yielding an invertible square restriction, or skip an empty block. The selected rows have zero entries in every other later surviving column. This also shows that removing any currently available block from an admissible set leaves another admissible set. Thus an arbitrary-choice greedy test is conclusive: if it stops with nonempty residue, no complete elimination existed. A direct implementation tries all pairs of rows at each step; their supports have size at most three, giving \(O(r^3)\) field operations for a fixed \(J\) of size at most \(r\).

**Lemma.** Every nonsingular square choice \(S\) of \(r\) columns contains an admissible subset of size \(m\). Over \(\mathbb F_2\), it contains a singleton-admissible subset of that size.

Restrict to \(S\) and split into connected components of the bipartite graph of its nonzero entries. A full determinant contains a perfect matching, and ranks of the diagonal components add, so each component is square and nonsingular. In one such component write \(s\) for its order. We construct at least \(s/2\) admissible columns. In a singleton step choose one nonzero among previously unprocessed columns on a row, retain that column as an anchor and mark all the as-yet unprocessed columns of the row processed. Future anchors avoid the witness row. Once some columns have been processed, connectivity ensures a row meeting both the processed and unprocessed columns until all are processed. Each such step processes at most two new columns for its one anchor.

It remains to start with no more than two processed columns per anchor on average. A row of weight one or two starts the procedure. Otherwise every row has weight three.

* Two rows with the same three-column support are independent by nonsingularity, so some two columns give a nonsingular \(2\)-by-\(2\) block on these rows. Retain those two, mark all three columns, and continue with singleton steps. This case cannot occur over \(\mathbb F_2\).
* Two rows sharing exactly two columns introduce three then one new column. Retain one new anchor at each step and continue.
* In the remaining case the rows have distinct supports and any two meet in at most one column. The bipartite incidence graph has \(3s\) edges on \(2s\) vertices, so it contains a shortest cycle, alternating between row and column nodes. If this cycle has \(p\) row nodes, \(p\ge3\). The cyclically adjacent row supports meet in their prescribed junction column alone. Each row's third column is private among the cycle rows. Indeed an extra incidence to a column node of the cycle gives a chord; a shared outside column between nonconsecutive rows gives a two-edge shortcut which, with the shorter cycle arc, makes a shorter cycle. Adjacent rows cannot share a second column. Thus, reading the \(p\) rows in cyclic order introduces successively \(3,2,\ldots,2,1\) new columns, in total \(2p\). Retain one new column on each row and continue with singleton steps.

In each case the seed matchings clear their own rows before all subsequent choices. Reversing the marking bookkeeping is unnecessary: in the listed forward order each witness block meets only its own and earlier retained columns. At the end all \(s\) columns have been processed and at least \(\lceil s/2\rceil\) anchors obtained. Combine the component certificates and choose exactly \(m\) anchors using heredity. This proves the lemma.

Singleton elimination is the triangular-submatrix condition associated with uniquely restricted matchings. Here sparsity is imposed on only one side of the support graph, numerical rank is a hypothesis, and an invertible two-row pivot may have multiple matching terms. [Sparse matrix pivots and uniquely restricted matchings](https://perso.lip6.fr/Charles.Bouillaguet/static/publis/PASCO17.pdf#page=4) · [Fürst, Henning and Rautenbach on subcubic graphs](https://arxiv.org/abs/1805.00840)

## The exact return count

Use a fixed based-isomorphism-invariant choice of dual spanning tree. Its meridian matrix \(D\) over \(\mathbb F_\ell\) has the required row weight. For each lift of a fixed transitive projected flag action to \(\mathbb F_\ell^k\wr S_n\), \(n=12N\), count admissible \(m\)-subsets of its zero-return primal edges, with each **subset** counted once independently of the number of certificates. Multiply by the product over the \(k\) different named basis vectors of their peripheral return-cycle counts. Write \(Y\) for the resulting statistic, \(q=\ell^k\), and \(a(S)\) for the number of admissible \(m\)-subsets of \(S\). Then
\[
 \frac{1}{2^k k!\,q^{n-1}}\sum_{\text{lifts of the fixed action}}Y
 =\sum_{\substack{|S|=r\\\det D_S\ne0}}a(S),\qquad
 1\le a(S)\le \binom rm .
\]
The marked zero columns are independent, and the remaining \(k\) marked peripheral ends have independent return vectors, hence the \(r\) columns form a basis. Conversely, on each basis a zero assignment to its admissible anchors together with a bijection and choice of ends on its other columns specifies one linear map. There are \(2^k k!\) such assignments counted with their end choices even in characteristic two; the \(q^{n-1}\) path trivializations preserve the marks. This is the earlier return-count identity with its admissibility test strengthened. [Normalization and fixed-action proof](anchored-peripheral-returns.md#the-wreath-product-statistic)

Consequently the normalized statistic is between \(B_\ell(H)\) and \(\binom rm B_\ell(H)\), where \(B_\ell(H)\) counts the nonsingular maximal minors. It detects the same full homology restriction. It uses the primal-edge and projected triangular-face incidences in addition to the peripheral return vectors, outside the hypotheses of the [compressed rank-test obstruction](compressed-peripheral-returns.md).

For a uniform labelled connected projected action followed by a uniform unrestricted lift, with \(f_N=|\mathcal H_N|\), the exact expectation is
\[
 \mathbb E Y=\frac{2^k k!}{q^r f_N}
       \sum_H\sum_{\substack{|S|=r\\\det D_S\ne0}}a(S).
\]
Since \(f_N/k!=N^m\exp(O(N))\), an exponential bound for the selected field-homology class is equivalent to
\[
             \mathbb E Y\le q^{-r}N^{-m}\exp(O(N)).
\]
The [proved homology upper bound](three-strand-link-clusters.md#combining-the-two-counts) currently gives only
\[
 \mathbb E Y\le q^{-r}N^{-m}C^N N^{8N/25},
\]
uniformly in the prime. The smaller target preserves the exact homology restriction; it does not by itself improve that asymptotic bound. For rational homology one may again choose \(\ell>3^r\), so that nonzero integral maximal minors remain nonzero in the field.

Over \(\mathbb F_2\), the zero-return factor alone is now evaluated: \(\mathbb E Z_m=q^{-m}N^{-m}\exp(O(N))\), with both bounds and a matching explicit construction. Let \(d\nu^*=Z_m\,d\nu/\mathbb E_\nu Z_m\). The remaining estimate is \(\mathbb E_{\nu^*}Y_1\le q^{-k}\exp(O(N))\), where \(Y_1\) is the product of named basis-return counts. Weighting by \(Z_m\) differs from conditioning on \(Z_m>0\). [Counting proof and exact law](zero-anchor-marginal.md)
