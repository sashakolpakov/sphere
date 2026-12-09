# Retaining thirteen twenty-fifths of a row-three matrix

Every nonsingular square matrix of order \(s\) over any field, with at most three nonzero entries per row, has an invertible block-triangular submatrix of order at least \(13s/25\). Its diagonal blocks have order at most \(1024\). The orders of the rows and of the columns can be chosen independently. There is no degree bound on the columns. This improves the [previous bounded-block fraction](bounded-block-three-entry-minors.md). Two different size bounds will be used: \(K_0=13\) for extracting subsets of rows, and \(K_1=1024\) for taking components of degree-two columns.

## Local reductions and separation of squares

For any set of \(1\le t\le13\) rows meeting \(u\le2t-1\) columns, take \(t\) columns giving an invertible block on those rows. Remove all \(u\) incident columns. From the other rows select a nonsingular square matrix of order \(s-u\) on the remaining columns, which vanish on the chosen rows. The new block can be placed before the residual certificate. The retained proportion \(t/u\ge13/25\) pays for every removed column. A column with a single entry can instead be removed with its unique row as a private singleton block, placed after the residual certificate. Likewise if two degree-two columns have the same two incident rows, those columns are independent and supported on these two rows. Their whole nonsingular two-by-two block can be removed at no loss and placed after the residual certificate. Iterate all three reductions. Denote the final order by \(v\), and suppose it is positive.

In its bipartite support graph, put two row nodes next to each other in the row graph if they share a column. Each support component has more than 13 rows, since every component is square and invertible. The distance in the row graph between the two-row sets of distinct incidence squares (four-cycles in the bipartite graph) exceeds 10. Indeed a shortest connecting path of length \(d\le10\), together with the two squares, uses at most \(d+3\) rows if the row sets are disjoint, and at most four when they overlap. Its connected incidence graph has cycle rank at least two. For its \(t\) rows and all their \(u\) neighbouring columns, connectedness and the degree-three row bound give \(2\le 3t-t-u+1\). This would permit the first reduction. The same argument applies if squares share a column, since that column only shortens the connecting path.

The radius-five balls around the two-row sets of these squares are disjoint. Each has at least seven rows: it starts with both rows and grows by at least one at each radius until it fills the whole component, which has more than 13 rows. At most \(2v/7\) rows belong to a square. Such a row lies in only one square, and its two columns on that square have just one other common row. Its third column, if present, shares no further adjacent row with either. The two columns on the square do not both have degree two, by the third reduction.

## Priority ordering with the dependency at one square

Give the rows independent uniform priorities. Each row that comes first in at least one incident column chooses one such column. The resulting pivots are triangular because that column has no earlier row. Conditional on a row priority leaving fraction \(u\in[0,1]\) of priorities above it, the probability to come first in a degree-\(d\) column is \(u^{d-1}\). For a row outside every square its incident column events are conditionally independent. Pad its list to three columns using null events with degree \(\infty\). The AM–GM inequality on the three failure probabilities bounds the probability of some success from below by one third the sum of \(1-(1-u^{d-1})^3\) over the three degrees. After integration, the contribution from a degree \(d\) in this local benchmark is \(F(d)/3\), where
\[
 F(d)=3/d-3/(2d-1)+1/(3d-2),\qquad F(\infty)=0 .
\]

On a square row, the shortfall from this same benchmark is at most \(1/35\). To see this let \(a,b\) be the degrees of its two overlapping columns and \(c\) the remaining degree (possibly infinity). If \(a+b\ge8\), the difference between independent conditional success and actual conditional success is at most \(u^{a+b-3}(1-u)\): the one shared adjacent row changes just the intersection of the first two tests, and the third is independent. Its integral \(1/[(a+b-2)(a+b-1)]\) is at most \(1/42\). The independent benchmark applies before making this correction.

For the remaining integer degrees assume \(a\le b\). The actual shortfall after integration, which may be negative, is exactly
\[
 D(a,b,c)=\frac1{a+b-2}+\frac1{a+c-1}+\frac1{b+c-1}
       -\frac1{a+b+c-3}
       -\sum_{d=a,b,c}\frac1{2d-1}
       +\sum_{d=a,b,c}\frac1{3(3d-2)} .
\]
Here all expressions involving an infinite \(c\) are interpreted by limits. This is inclusion–exclusion using the single overlapping neighbour. Since \((2,2)\) was removed, only five pairs remain. The table gives the maxima for \(2\le c\le23\) by substitution in this displayed rational expression.

| \(a,b\) | maximizing \(c\) | maximum | \(D(a,b,\infty)\) |
|---|---:|---:|---:|
| \(2,3\) | 3 | \(1/35\) | \(-29/420\) |
| \(2,4\) | 3 | \(-1/84\) | \(-23/210\) |
| \(2,5\) | 3 | \(-31/819\) | \(-317/2340\) |
| \(3,3\) | 3, 4 | \(11/420\) | \(-23/420\) |
| \(3,4\) | 4 | \(11/840\) | \(-13/210\) |

For \(c\ge24\) the shortfall is at most \(D(a,b,\infty)+2/(c+1)\le-23/420+2/25<1/35\). The two added terms \(1/(a+c-1),1/(b+c-1)\) each cost at most \(1/(c+1)\); the remaining terms depending on \(c\) have nonpositive sum.

Across all rows, the benchmark counts a column of degree \(d\) with weight
\[
 g(d)=dF(d)/3=1-\frac{d}{2d-1}+\frac{d}{3(3d-2)}.
\]
The derivative is \(1/(2d-1)^2-2/[3(3d-2)^2]>0\) for \(d\ge2\). The first two weights are \(1/2\) and \(19/35\). Write \(p\) for the fraction of columns of degree two. The expected fraction of pivots is therefore at least \(19/35-3p/70-2/245\). For \(p\le1/3\) this is at least \(51/98>13/25\).

## Taking tree blocks and an additional pivot

View each degree-two column as an edge joining its two rows. This graph on all \(v\) rows includes its isolated vertices. Independence of the columns implies each component is a tree or is unicyclic. On a tree \(C\) of \(t_C\) rows its \(t_C-1\) edge columns have rank \(t_C-1\) and are supported inside \(C\). On a unicyclic component its edge columns span the entire component row-coordinate space. The quotient by the span of all degree-two columns therefore has one scalar coordinate for each tree and none for each unicyclic component. There are \((1-p)v\) tree components. Each tree coordinate can be obtained by a nonzero linear functional killing its \(t_C-1\) private edge columns.

The other \((1-p)v\) columns project to a basis of this quotient, since the original matrix is nonsingular. A determinant matching of the quotient matrix assigns to each tree \(C\) a distinct column \(\mu(C)\) having nonzero quotient coordinate there. At most \(t_C+2\) remaining columns meet \(C\) in the *original* matrix: its rows have at most \(3t_C\) nonzeros, of which \(2(t_C-1)\) occur in private columns. Order the remaining columns uniformly. Select a tree of size at most \(K_1\) when \(\mu(C)\) is last among all remaining columns meeting it, including those whose quotient coordinate cancels.

For each selected tree take all of its rows and the square block of its private columns together with \(\mu(C)\). The latter column lies outside their span on \(C\), so the block is nonsingular. Order these blocks by increasing position of their matched column. A later matched column cannot meet an earlier selected tree by its selection rule; private columns stay within their own tree. After these blocks, append the tree-edge pivots of every unselected tree, removing leaf rows successively and omitting the final isolated row. Their private columns vanish on all previously selected trees. For a unicyclic component peel its pendant trees by leaf rows and retain the remaining square cycle block if its order is at most \(K_1\). Its columns remain independent on the cycle rows because cycle edges are supported there. For each longer cycle omit one column and take the remaining tree-edge pivots. Different components have disjoint private supports. This assembles the whole certificate in the original matrix using no quotient row operation in its decoder.

The private-column count loses at most \(v/K_1\) columns from long cycles. In expectation the small selected trees add at least \(\sum_C1/(t_C+2)-v/K_1\), since there are at most \(v/K_1\) excluded large trees. Cauchy–Schwarz and \(\sum_Ct_C\le v\) bound this sum over all trees from below by \((1-p)^2v/(3-2p)\). Thus the achievable retained fraction is at least
\[
 p+\frac{(1-p)^2}{3-2p}-\frac2{1024}.
\]
The first two terms have sum \((1+p-p^2)/(3-2p)\), increasing on \([0,1]\). For \(p\ge1/3\) this fraction is at least \(11/21-2/1024>13/25\), including the case with no tree component. Combining with the priority argument and all initial reductions proves the theorem.

## Application at the original tetrahedron count

The contracted graph of repeated corner parts has at most three nonzero meridian entries in each cotree row. Apply the theorem to a nonsingular minor of order at least \(h'-t\), where \(h'\) is its cycle rank and \(t=b_1(M;\mathbb Q)\). For \(h'>t\) this leaves at most \(t+(12/25)(h'-t)\) unforced pairs. For \(h'\le t\) directly pairing the \(h'\) edges suffices. The signed-port decoder works with block bound \(1024\): at an unfinished nonsingular block its true mates are at distance at most \(2047\) in the bounded-degree graph of strand endpoints; after installing any pair only a constant-size neighbourhood changes. This costs \(C_D^N\) further choices and uses the original tetrahedra. [Contracted incidence graph](three-strand-link-clusters.md#components-determined-by-repeated-corners) · [Signed decoder](bounded-block-three-entry-minors.md#consequence-for-the-averaged-homology-count)

For completeness combine with the [short-meridian forest bound](native-short-meridian-packing.md). Set \(0\le\theta<1/3,\ s=1/3-\theta,\ \kappa=12/25,\ c=3/19\), and \(\delta=cs^2\). Failure of the low-rank count to reach exponent \((1/3-\delta)N\) forces \(h-t>(s-\delta)N/\kappa\) whenever \(t\le\theta N\). With \(x=(s-\delta)/\kappa<3/4\) the limiting forest saving is \(x^2/[3(9/2+11x/2)]>\delta\). Indeed \((1-cs)^2\) decreases and \(3c[9\kappa^2/2+(11/2)\kappa(s-cs^2)]\) increases up to \(s=1/3\), where the former exceeds the latter by \(2592/225625\). The strict margin absorbs separator errors by choosing \(D\) sufficiently large for each fixed \(\theta\), as in the short-meridian proof. The resulting count is
\[
 C_\theta^N N^{(1/3-(3/19)(1/3-\theta)^2)N}.
\]
At zero Betti number this is \(C^N N^{6N/19}\), for rational or finite-field homology spheres and in particular for \(S^3\). The limiting zero-Betti coefficient from the two estimates is approximately \(0.31558030\). The same coefficient applies with the ordinary oriented flag weighting and positive determinant weight, whose costs are exponential or smaller. This does not establish an exponential sphere upper bound.

## Comparison with covering sequences, matchings and sparse elimination

For singleton diagonal blocks the maximum order has an exact description from the support alone. Regard columns as vertices and the support of each row as a hyperedge. Order the selected rows so each covers a previously uncovered column and take that column as pivot. This is a Grundy covering sequence. Equivalently the chosen row–column pairs are a uniquely restricted matching in the incidence graph. Bonato and coauthors identify the same maximum with the number of vertices minus the lazy burning number in Corollary 3. Brešar, Henning and Rall's Theorem 6.3 and Proposition 8.3 give at least half the order of the matrix as singleton pivots for a connected cubic bipartite support other than the complete three-by-three support. Their regular-graph hypothesis bounds both parts. Baste, Rautenbach and Sau's Theorem 2 for connected subcubic bipartite graphs approximates the optimal uniquely restricted matching within a factor of five ninths. [Brešar–Henning–Rall, Theorem 6.3 and §8](https://arxiv.org/pdf/1601.07525#page=12) · [Bonato et al., Corollary 3](https://doi.org/10.1016/j.tcs.2025.115529) · [Baste–Rautenbach–Sau, Theorem 2](https://arxiv.org/pdf/1611.06815#page=6)

The difference between numerical blocks and single pivots can already be measured over the rationals. A direct sum of \(t\) nonsingular three-by-three matrices with all entries nonzero has order \(3t\) and at most \(t\) singleton pivots. Two chosen matching edges in a single complete bipartite component form an alternating square. All \(3t\) pivots are available using diagonal blocks of order three. Thus support-only singleton bounds cannot by themselves yield the numerical fraction above.

In sparse Gaussian elimination, Richardson and Urbanke study greedy approximate triangularization and its gap for specified low-density parity-check code ensembles. Iketo and Nozaki use row and column permutations to extract diagonal and cycle blocks from sparse parity-check matrices. Their §III.A uses the graph whose edges are the weight-two columns, the same construction used here. Their Theorem 1 gives a cycle block followed by diagonal submatrices for a nonbinary cycle code with connected associated graph. Their general sparse-matrix procedure also allows a large approximately triangular block. The comparison sought here is a worst-case retained fraction for square nonsingular matrices over every field, with row weight three, unrestricted column weights, and diagonal blocks bounded independently of the matrix size. The targeted search in these literatures located no published theorem with that guarantee. Historical priority remains undetermined. [Richardson–Urbanke, §§III–IV](https://www.csie.ntu.edu.tw/~mku/research/LDPC/asset/papers/encode/efficient_encode_LDPC.pdf) · [Iketo–Nozaki, §III and Theorem 1](https://arxiv.org/pdf/2103.01560)
