# More than half the rank from bounded diagonal blocks

**Superseded fraction.** The [tree-block and square-dependency argument](three-entry-tree-pivots.md) now retains $13/25$ of the order over every field. This note preserves the earlier $513/1024$ proof and its signed decoder.

Let \(A\) be a nonsingular square matrix of order \(s\), over any field, with at most three nonzero entries in each row. It has an invertible block-triangular submatrix of order at least \(\alpha s\), where
\[
                  \alpha=\tfrac12+\tfrac1{1024}.
\]
All diagonal blocks have order at most \(K=256\). The row and column permutations used to obtain triangular form need not be the same. The previous half-rank conclusion allows block sizes one and two. The improved fraction here uses the fixed larger bound on block size. [Half-rank lemma](anchored-half-rank.md#a-sparse-matrix-lemma)

## Removing small sets of rows

Write \(\Gamma(R)\) for the set of columns met by a row set \(R\). If \(1\le |R|\le K\) and \(u=|\Gamma(R)|\le2|R|-1\), choose \(|R|\) columns in \(\Gamma(R)\) giving an invertible diagonal block on these rows. Such columns exist by independence of all rows. Discard the other columns in \(\Gamma(R)\). All \(s-u\) remaining columns vanish on \(R\), and their restrictions to the remaining rows are independent. Choose \(s-u\) of these rows to give a nonsingular residual square matrix. Any block-triangular certificate there extends by putting the chosen block first, as it vanishes on all residual columns. The ratio of retained pivot columns to columns removed at this step satisfies
\[
       |R|/u\ge K/(2K-1)>1/2+1/(4K).
\]
Separately, any column of degree one can be removed with its unique row, leaving a nonsingular complementary matrix by expansion in that column. Put this pivot after all residual pivots since the surviving rows vanish in its column. Iterate either allowed reduction until neither applies. All remaining columns have degree at least two; its rows still have weight at most three. Counting removed columns telescopes even when the two reductions are interleaved.

## Few rows can occur on incidence squares

Use the bipartite support graph on the residual rows and columns. Every connected component has the same number of rows and columns by nonsingularity, and hence has more than \(K\) rows, as a smaller whole component would have been removed. In the graph on rows joined whenever they share a column, two distinct bipartite four-cycles must lie at distance greater than \(K-3\), where the distance is the minimum between a row in either cycle. Indeed a shortest such path of length \(d\) joins the two four-cycles in a connected incidence subgraph on at most \(d+3\) rows when they are disjoint, and at most four rows when they meet. Since the two cycles are distinct its cycle rank is at least two. Enlarging to the connected incidence graph on these rows \(R\) and all their neighbours preserves that lower bound. There are at most \(3|R|\) incidence edges, so
\[
                      2\le 3|R|-|R|-|\Gamma(R)|+1 .
\]
This contradicts termination of the reduction whenever \(d\le K-3\). Choose one representative row per four-cycle. Balls of row-graph radius \(126\) around the representatives are disjoint, and each contains at least 127 rows, since its component has more than 256 rows. If the residual order is \(s'\), at most \(2s'/127\) rows belong to any four-cycle.

## Priority ordering and the degree-two columns

Order the residual rows uniformly at random. A row that is first at one or more incident columns chooses one of those columns as its pivot. The chosen columns are distinct, and each avoids every earlier row. They therefore give an invertible triangular submatrix. For a row outside all incidence four-cycles, the other rows incident at one of its columns are disjoint from the other rows at each of its other columns. Generate the random order by i.i.d. continuous priorities. Conditional on the chosen row having a fraction \(u\in[0,1]\) of the priority interval above it, its probabilities of coming first are \(u^{d_i-1}\), independently across its columns of degrees \(d_i\). Pad to three events with zero success probability. By the arithmetic and geometric mean inequality, the probability of one or more successes is at least the average of the three quantities \(1-(1-u^{d_i-1})^3\), with the padded terms zero. This follows by bounding the product of the three failure probabilities by the mean of their cubes.

Integrate in \(u\) and sum across rows. Using the lower bound for the rows off four-cycles costs at most one per excluded row because each row's average is at most one. A column of degree \(d\) contributes at all its \(d\) incidences, hence contributes
\[
 g(d)=\frac d3\left(\frac3d-\frac3{2d-1}+\frac1{3d-2}\right)
     =1-\frac d{2d-1}+\frac d{3(3d-2)} .
\]
This is increasing for \(d\ge2\), since its derivative is \(1/(2d-1)^2-2/[3(3d-2)^2]>0\). Its first two values are \(g(2)=1/2\) and \(g(3)=19/35\). Thus if the degree-two columns account for at most \(13s'/25\), the number of pivots achievable in this way, divided by \(s'\), is at least
\[
                 \frac{13}{25}\cdot\frac12+
                 \frac{12}{25}\cdot\frac{19}{35}-\frac2{127}
                 >0.504>\alpha .
\]

If there are more than \(13s'/25\) degree-two columns, view each as an edge between its two row indices. The columns are independent, so every component of this multigraph has at most as many edges as vertices. Each component is thus a tree or contains a unique cycle, including a parallel-edge pair. Trees and pendant trees on unicyclic components are eliminated by leaf-row single pivots, retaining all their edges. A remaining cycle of length at most \(K\) gives an invertible square block on its rows, since these columns are independent and supported there. From each longer cycle omit one column and use leaf pivots on the resulting tree. There are at most \(s'/K\) such omissions, by disjointness of cycle vertices. The resulting fraction is at least \(13/25-1/256>\alpha\). This proves the theorem, including for arbitrary signed entries or positive characteristic.

## Consequence for the averaged homology count

Use the contracted link-incidence graph with cycle rank \(h'\) and rational first Betti number \(t\). Its meridian span on the nontree rows has rank at least \(h'-t\), and each such row has support at most three. Choosing a nonsingular square minor and applying the theorem above gives at least \(\alpha(h'-t)\) bounded-block pivots when \(h'>t\). In the signed-port decoder a final nonsingular block of size \(j\le K\) has all its remaining exposed ends on its \(2j\) participating ports. Each component of the partner-path graph balances each pivot circuit's signed entries separately. Invertibility forces the two ends of each true pair to belong to one component, hence their distance is at most \(2K-1=511\). The bounded-degree ball of this fixed radius has constant size. Gluing a port pair changes only boundedly many path endpoints and thus only boundedly many pairs at distance at most 511. After some of the paired rows have been removed, the surviving rows of each diagonal block retain independent restrictions to that block's original columns. Choose just as many of those witness columns to keep a nonsingular block on the surviving rows. These are precisely the steps of the signed-port decoder with the distance bound enlarged from 3 to 511. Over \(\mathbb Q\) its preliminary cancellation pairs are genuine opposite strand ends. [Signed-port decoder](signed-port-count.md#encoding-port-pairings) · [Contracting repeated corners](three-strand-link-clusters.md)

Thus the full low-rank count improves to
\[
                  C_D^N N^{(1-\alpha)h'+\alpha t}.
\]
For \(h'\le t\) this follows by specifying all \(h'\) freely paired rows as before. The proof applies to the entire class with the stated ranks and includes all spherical realizations. Its improvement concerns the low-rank term of the unconditional triangulation and determinant bound; the high-rank term still requires an independent meridian-packing estimate. No claim of an exponential full sphere count follows.

The singleton-pivot ordering is a legal hyperedge covering sequence in the terminology of Grundy domination. The blocks used here also allow nonsingular square restrictions of several rows over the coefficient field. The argument uses no published asymptotic estimate for that numerical block problem. [Brešar et al., Grundy covering sequences](https://users.fmf.uni-lj.si/klavzar/preprints/GrundyZ-RS.pdf#page=10)
