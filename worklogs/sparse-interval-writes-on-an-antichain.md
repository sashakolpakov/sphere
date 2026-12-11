# Recoverable writes of summable density

Fix \(L=2^d\) ordered base sites and the complete binary tree on them. A node of height \(j\) covers \(2^j\) consecutive sites. At every such node \(v\) independently choose \(k_j\) distinct sites in its interval. Install one marker of \(v\) at each chosen site. A site can receive writes at different heights.

The following two orders turn all the sites and markers into one permutation. In the first order visit the sites left to right, listing the original site and then its markers in increasing order of height. In the second order recursively list the right child before the left child, and then all the current node's markers in their first-order order. At a leaf list its original site. The second-order rank ranges of every node and of its own markers are known from \(d\) and the \(k_j\) alone. Thus the final ordinary permutation identifies the site and height of every marker. In particular the arbitrary choices at every height are recovered together, including repeated writes at the same site.

Put \(f_j=k_j/2^j\). The number of points and log cardinality are exactly

\[
       n=L\left(1+\sum_{j=1}^d f_j\right),\qquad
       \log A=L\sum_{j=1}^d 2^{-j}\log {2^j\choose k_j}.
\]

There is a fixed sequence of densities, independent of the final depth, giving a diverging information rate. For \(j\ge3\) take \(k_j=\lfloor 2^j/[j(\log j)^2]\rfloor\), and set \(k_1=k_2=0\). The total density is bounded, so \(n=\Theta(L)\). For large \(j\), \(f_j\) is between \(1/[2j(\log j)^2]\) and \(1/[j(\log j)^2]\). The inequalities \((s/k)^k\le {s\choose k}\le(es/k)^k\) give

\[
                      \log A=\Theta(L\log\log d).
\]

Thus the input permutations have log cardinality of order \(n\log\log\log n\) although the total number of writes per base site, summed over infinitely many levels, has bounded mean. This is an input count. The number of tetrahedra still depends on the membership cuts.

## The exact sets to be cut

Original sites are an antichain. The strict ideal of a marker at node \(v\) consists of the events belonging to \(v\) or its descendants that precede this marker in the first order. In fact disjoint subtrees have reversed order in the two coordinates, ancestor markers have greater second rank, and every proper descendant has smaller second rank. At the same node its markers are increasing. The inclusive ideal adds the single current event.

Here is one explicit price for these sets. Divide the heights, including the sites at height zero, into consecutive bands. Put height zero in its own first band. Write \(b(j)\) for the one-based band number of level \(j\). In each band connect its events as a path in the first order, joining its first event to the outside vertex. For a marker \(c\) at level \(j\), let \(h(c)\) count earlier markers of strictly greater height in the same band whose sites lie in the interval of its node. Each of the two ideals of \(c\) occupies at most \(b(j)+h(c)\) intervals across all the paths. In a lower band the eligible events form one prefix of the site's dyadic interval, and in a higher band none qualify. In the current band only the \(h(c)\) intruders can split the eligible prefix. Each interval costs at most two Hamming changes along its path from the outside. Consequently the [donor spanning-tree weight](a-cut-tree-for-donor-rectangle-loops.md) satisfies

\[
 M\le 2L+4\sum_c \bigl(b(j(c))+h(c)\bigr).
\]

For independent uniform site subsets this gives, for every fixed band partition,

\[
 \mathbb E M\le 2L+4L\sum_{j=1}^d f_j
 \left(b(j)+2^j\!\sum_{\substack{a>j\\ b(a)=b(j)}} f_a\right).
\]

Indeed a marker's node at height \(j\) lies in a single ancestor of each greater height \(a\). The expected number of that ancestor's markers in the node is \(2^j f_a\), independently of the choices at height \(j\). Requiring these markers to precede \(c\) only decreases the count. For the displayed summable densities, a stock of log cardinality \(\Omega(n\log\log d)\) with \(M=o(n(\log\log d)^2)\) would meet the [square-root geometric criterion](annular-sector-compression-for-donor-cut-trees.md). The density count and elementary band estimate do not establish that bound.

The [checker](verify_sparse_interval_writes.py) decodes the marker choices from their ordinary permutation and compares every formula for an ideal and the tree estimate with the actual coordinates, including multiple writes at one site.
