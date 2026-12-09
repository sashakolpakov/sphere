# Limits of compressing the peripheral return test

Set \(N\) equal to the number of tetrahedra, \(r=N+1\), and choose a prime \(\ell\). For a free subgroup \(H\) of index \(12N\) in \(\Gamma=A_4*_{C_3}S_3\), the integral meridian matrix \(D_H\) has \(r\) rows, one column per primal edge. A based homomorphism to \(\mathbb F_\ell^k\) is an arbitrary \(k\times r\) matrix \(M\). On an ordered selection of \(r\) edge ends the matrix of return vectors is \(MX\), where \(X\) consists of the corresponding oriented columns modulo \(\ell\). The full-rank test at \(k=r\) gives the positive count of nonsingular maximal minors. [Wreath formula and normalizations](positive-homology-count.md)

## Lower bound for all positive rank tests of reduced dimension

Fix \(1\le k\le r\). Let \(\phi\) be any nonnegative real function on \(k\times r\) matrices over \(\mathbb F_\ell\) invariant under right multiplication by \(\mathrm{GL}_r(\mathbb F_\ell)\), with \(\sum_M\phi(M)>0\). This includes every function of rank and permits dependence on the actual image subspace of the return tuple. Define the weight of a selected \(r\)-column matrix by
\[
            W_\phi(X)=\frac{\sum_M\phi(MX)}{\sum_M\phi(M)}.
\]
Every nonsingular \(X\) has weight one. If \(X\) has rank \(d\ge k\), then
\[
 W_\phi(X)\ \ge\
 \prod_{i=0}^{k-1}\frac{1-\ell^{i-d}}{1-\ell^{i-r}}
 \ \ge\ \gamma_\ell:=\prod_{j=1}^\infty(1-\ell^{-j})
 \ \ge\ \gamma_2>0 .
\]
These bounds are uniform in \(r,k,\ell\). The first inequality is optimal for every \(d\ge k\) simultaneously. It is attained by taking \(\phi\) supported on surjective matrices.

Indeed the right-group orbits consist of all maps with a prescribed image subspace \(U\subseteq\mathbb F_\ell^k\). Write \(a=\dim U\). The denominator for that orbit is \(\prod_{i=0}^{a-1}(\ell^r-\ell^i)\), by counting surjections. For \(MX\) to have image \(U\), the restriction of \(M\) to \({\rm im}(X)\) must surject onto \(U\); the remaining \(r-d\) independent source directions are arbitrary in \(\mathbb F_\ell^k\). Thus the orbit's ratio is zero if \(d<a\), and otherwise is
\[
 \ell^{(k-a)(r-d)}
       \prod_{i=0}^{a-1}\frac{1-\ell^{i-d}}{1-\ell^{i-r}} .
\]
For \(d\ge k\) every product factor is at most one, so increasing \(a\) both decreases the initial power of \(\ell\) and introduces factors at most one. The minimum occurs at \(a=k\). Averaging these ratios with the nonnegative denominator weights of \(\phi\) proves the claim. This uses the usual count of full-rank rectangular matrices. [Fulman–Goldstein, Appendix A](https://arxiv.org/pdf/1211.0504#page=39)

Sum \(W_\phi\) over \(r\)-element primal edge sets and the actual free subgroups at size \(N\), with zero contribution when fewer than \(r\) edges exist. Denote the result by \(Z_{N,k}(\phi)\). The order and orientation of each edge set do not affect the weight. This sum also gives a lower bound on the positive wreath statistic that allows all ordered selections of \(r\) distinct projected cycles before dividing by \(2^r r!\). The selections taking one end of each marked edge are included and every additional term is nonnegative.

At \(N=3d_0\) set \(b=\min\{r-k,d_0-1\}\). For \(b\ge1\), one has
\[
 Z_{N,k}(\phi)\ \ge\
 \gamma_2\,\frac{d_0!}{72d_0(b+1)(d_0-b-1)!}
 \ \ge\ N^{b}\exp[-O(b+\log N)].
\]
To prove this take the three-tetrahedron branched-cover construction with meridian permutations \(x,y\) on \(d_0\) sheets. Take \(x\) to be a full cycle and \(y\) one \((b+1)\)-cycle with the other letters fixed. The covers are connected and have underlying space \(\#^{b}(S^1\times S^2)\), since the graph obtained by attaching meridian disks has rank \(d_0+1-\#\mathrm{cycles}(x)-\#\mathrm{cycles}(y)=b\). There are \((d_0-1)!\,d_0!/[(b+1)(d_0-b-1)!]\) labelled pairs; sheet relabelling loses at most \(d_0!\) and forgetting the projection loses at most \(72\). Each resulting triangulation gives at least one actual subgroup. It has \(E=N+V\ge r\) primal edges and \(\operatorname{rank}_\ell D_H=r-b\). Extend \(r-b\) independent columns to an \(r\)-set. Its weight is at least \(\gamma_2\), since \(r-b\ge k\). Finally, the geometric mean of the largest \(b+1\) numbers in \(1,\ldots,d_0\) is at least \((d_0!)^{1/d_0}\ge d_0/e\). This gives the last bound. [Branched-cover construction](branched-lower-bound.md) · [Topology of the covers](cover-enumeration.md#topology-from-the-meridians)

If \(r-k\gg N/\log N\) along sizes \(N=3d_0\), the positive sum is already superexponential. If \(k\le(2/3+o(1))r\) there, its logarithm is at least \((1/3-o(1))N\log N\). The counted examples have positive first Betti number. The full-rank \(k=r\) test assigns zero to their maximal minors. The obstruction also applies to a random surjective projection of the named \(r\)-basis onto \(k\) coordinates, averaged uniformly over all surjections. Its test is precisely the normalized surjective-matrix orbit above. Averaging just the target basis of a fixed array of \(r\) prescribed vectors in dimension \(k<r\) preserves its particular kernel. Such a test need not satisfy right invariance; the quantitative obstruction does not cover every fixed array.

## An exact per-minor obstruction on a single sphere

For \(N\ge3\), take the join \(T_N\) of a one-edge generalized circle and an \(N\)-edge circle. It triangulates \(S^3\) with \(N\) tetrahedra. Its primal graph is the \(N\)-rim wheel with a loop attached at the hub. Given \(3\le s\le r\), let \(U\) consist of \(s-2\) consecutive rim vertices. There are \(s-2\) spokes and exactly two rim edges in the cut between \(U\) and its complement. Both induced subgraphs are connected. Select a spanning tree in each and add the hub loop. This gives a set \(J\) of \(N\) edges, since the graph has \(N+1\) vertices. Its complementary \(r\)-set \(S\) contains all \(s\) edges of the cut. [Join triangulation](wreath-peripheral-character.md#a-sphere-with-highly-atypical-peripheral-cycle-type)

The only primitive integral relation on the columns of \((D_{T_N})_S\), up to sign, is the signed cut of \(U\). Indeed integral column relations for a sphere are precisely primal vertex coboundaries. A coboundary supported in \(S\) comes from a potential constant on each of the two components of \(J\). Furthermore, replacing the hub loop in \(J\) by any one cut edge gives a primal spanning tree. Its complement is a unimodular column basis, showing that the other \(r-1\) columns of \(S\) obtained by removing this cut edge freely generate a primitive summand. Consequently, for **any** finite abelian target \(A\), prescribed values on \(S\) extend to a homomorphism of the free group \(H\) if and only if their signed cut-sum is zero. When they extend there are exactly \(|A|\) extensions. [Integral complementary-minor theorem](homology-projector-estimates.md#a-positive-determinant)

Suppose a prescribed-return test uses \(r\) nonzero elements of \(A\), pairwise distinct up to sign, and must reject every singular maximal minor for every ordering and choice of ends. If two subsets of the prescribed elements have equal sums, cancel their intersection. The resulting signed relation has support \(s\ge3\) by the distinctness assumptions. Order the selected edges of \(T_N\) to place that support on its \(s\)-edge cut and choose the endpoint signs to realize the relation. The two ends read opposite orientations: in the flag group \(u=ab\) is an involution exchanging edge ends and \(u(b^{-1}t)u=(b^{-1}t)^{-1}\), using \(ata=t\). Thus this singular selection passes the prescribed-return test. It follows that all \(2^r\) subset sums must be distinct, in particular \(|A|\ge2^r\). For exact selection modulo two the original choice \(A=\mathbb F_2^r\) attains this lower bound. A false positive on an individual minor of this sphere concerns exactness; it places no lower bound on the number of non-sphere triangulations accepted by an arbitrary fixed array.

These results leave open the one-sided peripheral-event comparison in the actual connected amalgam law at full dimension. They also leave open an approximate, non-invariant reduced-dimensional test with a controlled total contribution from singular edge sets. [Full-dimensional event and current upper estimate](positive-homology-count.md#the-proved-bound-for-the-actual-subgroup-ensemble)
