# A finite-rate comparison for the summed one-vertex star inequalities

For every integer q≥8 the positive integer sequence
\[
 B_n=\frac{q^{n+10}}{4096(n+10)^3},\qquad c_n=\lfloor B_n\rfloor\quad(n\ge1)
\]
satisfies both summed numerical inequalities below. It has \(\lim c_n^{1/n}=q\). Increasing q makes \(c_n\) dominate any prescribed counts on a finite set of sizes. Thus these inequalities, even with the maximum permitted chamber-mark weights, are compatible with finite exponential growth. The sequence is a numerical comparison, independent of the actual sphere inventory.

Write \(\alpha=1/4096\). The estimates \(B_n/2\le c_n\le B_n\) follow from \(B_1\ge2\) and \(B_{n+1}/B_n=q((n+10)/(n+11))^3>1\). At a star with k children use shifted sizes
\[
 X=n+10,\quad Y_i=m_i+10,\quad S=N+10=X+\sum_{i=1}^kY_i .
\]
All input sizes are positive, hence \(X,Y_i\ge11\). The common exponential factor on both sides of every comparison is \(q^S\).

## Chamber-marked stars with all child sizes

In the [marked-star estimate](supermultiplicativity-and-a-renewal-inequality-for-all-child-sizes.md#giving-every-child-size-a-geometric-weight), a flagged child of size m has at most m+4 admissible chamber marks at any specified rank. For all k and N the comparison holds even with every child weight set to \((m+4)c_m\):
\[
 {N\choose k}c_N\ \ge\ 216^k
 \sum_{n+\sum_i(m_i+10)=N}
 {2n\choose k}c_n\prod_{i=1}^k(m_i+4)c_{m_i}.
\]
The sum is over all ordered child sizes and parent sizes. For k=0 this is equality. For k≥1, only \(k\le2n\) contributes and \(N\ge n+11k\). Therefore
\[
 \frac{\binom{2n}k}{\binom Nk}
 \le\left(\frac{2n}{N-k+1}\right)^k
 \le (11/5)^k\frac nN .
\]
For \(f(t)=\mathbf1_{t\ge11}/t^2\), convolution on integer sizes gives \((f*f)(s)\le (4/5)f(s)\). Indeed one index is at least s/2. Bound its inverse square by \(4/s^2\), choose which index it is, and use \(\sum_{t\ge11}t^{-2}\le\int_{10}^\infty x^{-2}dx=1/10\) on the other. Iteration gives \(f^{*(k+1)}(S)\le(4/5)^k f(S)\).

Use \(nc_n\le\alpha q^X f(X)\) and \((m_i+4)c_{m_i}\le\alpha q^{Y_i}f(Y_i)\). The right side divided by \(\binom Nk B_N\) is then at most
\[
 \frac SN\big[216(11/5)(4/5)\alpha\big]^k
 <2\left(\frac{9504}{102400}\right)^k <\tfrac12,
\]
since \(N\ge12\). This proves the assertion with the floor. In particular the k=1 inequality sums every ordered split simultaneously. For any one split with m≥2, \(432(m+4)\ge216(m+10)\), so it also implies the two-piece comparison with the factor \(216(m+10)n/N\).

## Congruence stars without chamber marks

For fixed L≥7 the [unmarked-star estimate](size-congruences-for-unrestricted-one-vertex-sphere-centres.md) allows centres \(1\le n\le L-5\), positive children with \(L\mid (m_i+10)\), and \(\binom{2n}k\) face choices. Every such nonempty star satisfies \(Y_i\ge n\) for every i. We prove a stronger numerical inequality, summing all nonempty stars satisfying just that last size restriction:
\[
 c_N\ \ge\ \sum_{k\ge1}216^k
 \sum_{\substack{n+\sum_i(m_i+10)=N\\ Y_i\ge n\ \text{for all }i}}
 {2n\choose k}c_n\prod_i c_{m_i}.
\]
The contribution at k divided by \(B_N\) is bounded by
\[
 (432\alpha)^k S^3
 \sum_{\substack{X+\sum_iY_i=S\\Y_i\ge n}}
 \frac{n^k}{X^3\prod_i Y_i^3}.
\]
Every one of the k+1 shifted inputs is at least n. Choose a largest input, which is at least \(S/(k+1)\). Absorb the k factors of n into the k other denominators, reducing their exponents from three to two. The sum over these k other variables is bounded by \((1/10)^k\). Their values and S determine the chosen input, with at most k+1 choices of its index. The resulting bound is \((k+1)^4(432\alpha/10)^k\). As \((k+1)^4\le16^k\), summing k≥1 gives at most
\[
 \sum_{k\ge1}(27/160)^k=27/133<1/2 .
\]
This proves the stronger nonempty-star inequality with the floor. For the original fixed-L series, the empty term equals \(c_N\) only at \(N\le L-5\). Every nonempty output has \(N\ge L+1\), so its coefficient does not compete with the empty term. Consequently the full fixed-L series, with all its permitted centre and child sizes, satisfies the comparison for every L. This last argument uses the size restriction on unmarked stars. The chamber-marked bound in the previous section permits all positive sizes.
