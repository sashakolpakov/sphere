# The leading coefficient for uncoloured closed 3-manifold triangulations

The sharp multiscale argument gives \(U_{N,V}\le C^N N^{(N-V)/3}\) for all \(V\), hence \(\log U_N=(N/3)\log N+O(N)\). It also gives an exponentially small tail above \(A N/\log N\) vertices for sufficiently large fixed \(A\). The argument below is the earlier single-scale derivation. [Sharp multiscale theorem](sharp-multiscale-planar-links.md) · [Intermediate multiscale bound](multiscale-planar-links.md)

Let $U_{N,V}$ count combinatorial isomorphism classes of connected generalized triangulations of closed 3-manifolds with $N$ tetrahedra and $V$ vertices, with either orientability. Distinct face occurrences are paired affinely, including different faces of the same tetrahedron. Uniformly in $V$,
\[
 U_{N,V}\ \le\ N^{(N-V)/3}\exp\!\big(O(N\log\log(N+3))\big).
\]
Write $U_N=\sum_V U_{N,V}$. The all-size lower construction gives $U_N\ge N^{N/3}\exp(-O(N))$. Hence
\[
 \lim_{N\to\infty}\frac{\log U_N}{N\log N}=\frac13 .
\]
The lower construction is orientable, so the same conclusion holds if only orientable manifolds are counted. [All-size lower construction](branched-lower-bound.md)

For a uniformly chosen unlabelled triangulation in this class, its vertex count is $O(N\log\log N/\log N)$ with high probability. In fact the lower bound for $U_N$ and the displayed vertex-sensitive estimate give
\[
 \Pr(V\ge L)\ \le\ 4N\exp\!\left(CN\log\log(N+3)-\tfrac{L}{3}\log N\right)
\]
for some absolute $C$ and all sufficiently large $N$. Taking $L=A N\log\log N/\log N$ with $A$ sufficiently large gives an exponentially small upper tail. In their model of labelled, properly coloured, orientable triangulations, Chapuy and Perarnau obtain the stronger $O(N/\log N)$ vertex estimate. [Chapuy–Perarnau, Theorem 3](https://arxiv.org/pdf/1807.01022#page=3)

## Partitioning the vertex links

Take a labelled tetrahedral face table. Every tetrahedron contributes four corner triangles to the closed surface links of its vertices. Their dual graphs are planar cubic multigraphs, with $4N$ nodes in total. Fix an integer $D\ge2$. In each link partition the corner triangles into sets of at most $D$ triangles by cutting in total at most $C N/\sqrt D$ dual edges, with $C$ absolute. Call the sets clusters. Different vertex links have disjoint clusters.

To prove the bound, apply the Lipton–Tarjan separator theorem recursively to each component of size $s>D$, using the underlying simple planar graph. Make each separator vertex a singleton cluster and remove its incident dual edges. At most $3C_0\sqrt s$ edges are removed, and each remaining component has at most $2s/3$ vertices. Charge $3C_0/\sqrt s$ to each of the original $s$ nodes at this stage. The sizes along an individual node's sequence of internal ancestors decrease by a factor of at least $3/2$ at each transition. The charges therefore sum to $O(D^{-1/2})$ per node, also if the node is itself removed into a singleton. Loops and parallel edges preserve the degree bound and introduce no further adjacencies between components. The total follows. [Lipton–Tarjan, A Separator Theorem for Planar Graphs](https://doi.org/10.1137/0136016)

Call a paired 3-dimensional face exceptional if one of its three corner-side identifications crosses a cut in a link. Each cut dual edge belongs to the link of one corner of a single face pairing. Thus the number $b$ of exceptional paired faces is at most $C N/\sqrt D$.

## Recording four colours per tetrahedron

Put $q=\lceil N^{1/3}\rceil$. For each cluster $A$ let $k_A\in\{1,2,3,4\}$ be its maximum number of occurrences among the four corners of any single tetrahedron. Give the $K=\sum_A k_A$ labels $(A,j)$, $1\le j\le k_A$, independent uniformly random colours in $\{1,\ldots,q\}$. Each cluster is nonempty, giving $K\ge V$.

In a tetrahedron record the partition of its four numbered corners by their clusters. If $A$ occurs $m$ times, record the colours of $(A,1),\ldots,(A,m)$ in this order. Order the parts by their least corner number. This takes at most $15q^4$ choices per tetrahedron. For each of its four face occurrences form a triple of labels: for each cluster present $h$ times on that face take $(A,1),\ldots,(A,h)$. This is always a subset of the tetrahedron's four labels. Its three labels are distinct even when the clusters repeat. The tetrahedron record determines the unordered multiset of their three colours. On the two sides of a nonexceptional face, the underlying corner-cluster multisets agree under the face map, so the colour multisets agree. Face maps will be recorded separately. In particular, assigning the first $h$ labels does not require assigning a single fixed label to each tetrahedral corner in all its incident faces.

There are $4N$ face occurrences. Call two distinct occurrences compatible if they have the same multiset of three colours. For a fixed face occurrence, at most $9D$ other occurrences use a cluster shared with it. Indeed a cluster contains at most $D$ corner triangles, and each is incident to three tetrahedral face occurrences. If two occurrences use disjoint clusters, all six labels have independent colours. The chance that the unordered triples coincide is at most $6/q^3$. Therefore the expected total number of compatible unordered pairs is at most $C_1N(D+1)$. At least half the $q^K$ colourings have at most $2C_1N(D+1)$ compatible pairs. This bound includes the exceptional faces if their colours happen to agree.

## Counting face tables

In addition to the $N$ tetrahedron records, indicate which of the $4N$ face occurrences are exceptional. Pair those $2b$ occurrences arbitrarily at a cost at most $(4N)^b$. The remaining $2N-b$ face pairs must be chosen among at most $2C_1N(D+1)$ compatible pairs of occurrences, computable from the tetrahedron records. A perfect matching is determined by its subset of at most $2N$ such pairs. The number of subsets of size at most $2N$ is at most $(C_2(D+1))^{2N}$ for an absolute $C_2$, by the binomial bound. For each selected or exceptional pair record its affine map, with at most six choices. These data recover the labelled face table; the global cluster partition is not required by the decoder.

For the multiplicity count fix one permissible cluster partition per labelled input table. Every label $(A,j)$ occurs in a tetrahedron record by the definition of $k_A$. Thus for a fixed face table and its fixed partition, two different colourings give different records. Distinct input tables have disjoint codes since decoding gives the entire labelled table. There are at least $q^V/2$ good codes per input table. The number of labelled tables at $(N,V)$ is consequently at most
\[
 2q^{4N-V}\,15^N\,2^{4N}\,(4N)^{CN/\sqrt D}\,
     (C_2(D+1))^{2N}\,6^{2N}.
\]
The group relabelling tetrahedra and their four corners has order $24^NN!$. The stabilizer of a connected table has at most $24N$ elements, by propagation from one tetrahedral flag. Each isomorphism class gives at least $24^NN!/(24N)$ labelled tables. Set $D=\max(2,\lceil(\log(N+2))^2\rceil)$. The exceptional pairings cost $\exp(O(N))$ and the compatible-subset choices cost $\exp(O(N\log\log(N+3)))$. Substitution and Stirling's formula give the stated bound. The number of possible $V$ is at most $4N$, which does not affect the leading coefficient.

If every vertex link has at most a fixed $D$ corner triangles, use the entire link as its sole cluster. There are no exceptional faces, and the error improves to $\exp(O_D(N))$. In particular, an ordinary cover of any fixed $t$-tetrahedron, $v$-vertex triangulated manifold preserves the bound on link size. Applying this case at $(N,V)=(dt,dv)$ gives
\[
 \limsup_d\frac{\log\max(1,s_d(\pi_1 M))}{d\log d}\le\frac{t-v}{3}.
\]
Here actual subgroups count sheet-marked covers, and forgetting the sheet and projection loses at most $24td$. [Ordinary-cover normalization and projective reconstruction](cover-growth-review.md)

## Small face-table verification

The [encoding verifier](verify_planar_link_growth.py) constructs the six and 27 oriented triangulations at sizes one and two from their affine face tables. For each table it tests every set partition of the corner triangles refining the actual vertex links, including partitions with disconnected parts. On every nonexceptional face it compares the three **slot labels themselves** from both sides, giving an identity valid for every colouring. This gives 158 face-and-partition tests at size one and 338,900 at size two. It also encodes and decodes every binary colouring of every size-one partition and of every 251st size-two partition in its fixed enumeration. The 1,264 and 29,936 round trips recover the entire labelled face table and check distinct records for distinct colourings of a fixed partition. The asymptotic estimate follows from the argument above.
