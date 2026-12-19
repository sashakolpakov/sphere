# Long alternating cycles for extensions of the cubic mother

Work with [the fixed epimorphism of $P$ into $G_q$](universal-extensions-of-one-symmetric-action-in-the-cubic-mother.md) and its passing extensions to $\Lambda$. Write $K$ for the transport of $t$ from block 3 to block 0 and $B=K Z^{-1}$. Since $B=K^{-1} Y K$, this is an involution with $m$ pairs, where $2m=|\operatorname{supp}Y|$. Use functions composed rightmost first.

The restriction below applies to an **arbitrary** family of extensions. The members need not be [compatible under multiplication](products-of-changes-of-the-last-cubic-generator.md).

## Exact lower-bound criterion

Fix a passing reference $B_0$. Order and orient its pairs as $(u_i,v_i)$ for $1\le i\le m$. Keep the fixed points and replace the pairs by
$$
                          B_\pi(u_i)=v_{\pi i},\qquad
                          B_\pi(v_i)=u_{\pi^{-1} i}.
$$
For integers $L,r\ge1$, partition the indices into $r$ cells of sizes differing by at most one, allowing empty cells. Prescribe a single moved subset $S$ of indices. Count permutations $\pi$ satisfying all of the following.

* The support is exactly $S$, every cell is invariant, and every cycle on $S$ has length greater than $L$.
* Put $h=B_0 B_\pi$ and $J=B_0Y$. Require
$$
                       Z h Z^{-1}=(J h J^{-1})h .                \tag{1}
$$
* Use one letter on each $u_i$, its inverse on $v_{\pi i}$, and $1$ on fixed points. With these values $a_j$ impose
$$
              a_{u_i} a_{Z v_{\pi i}}=a_{Z u_i}\quad (1\le i\le m)
$$
and require the resulting group to be trivial.

Let $F_q(L,r)$ be the maximum over the prescribed data, including the same permitted $Y,Z$ as for $E_q$. Then
$$
      F_q(L,r)\le E_q\le (4 L\sqrt r)^q F_q(L,r).                \tag{2}
$$
An empty moved subset is allowed in the maximum. In particular for any fixed $L,r$ these data suffice for both growth bounds. If $\log E_q/q$ grows without bound along a subsequence, one can even take $L,r$ growing on that subsequence. At rate $f=(\log E_q)/q$, taking both equal to $\lfloor e^{f/3}\rfloor$ retains at least $\exp((f/2-\log 4)q)$ choices. Each alternating circuit of changed pairs then has length at least $2(L+1)$ and at most $2\lceil m/r\rceil$.

Indeed $h$ acts by $\pi$ on the $u$ names and by $\pi^{-1}$ on the $v$ names. The two matching equations $ZB Z^{-1}=BYB$ for $B_0$ and $B_\pi$ give (1) on multiplication. Since the first equation holds, the implication reverses. The last test is exactly the [signed pair presentation](an-involution-and-short-cycles-in-the-universal-twisted-square.md). Thus no extra extensions have been introduced.

## A rank estimate for cycle lengths

Let $\mathcal A\subseteq\mathfrak S_m$. There exists $\sigma\in\mathcal A$ with at least $|\mathcal A|/L^{2m}$ choices of $\tau\in\mathcal A$ for which $\sigma^{-1}\tau$ has no cycles of lengths $2,\ldots,L$, provided $\mathcal A$ is nonempty.

To see this, choose $\lambda_1,\ldots,\lambda_L$ to be the complex roots with multiplicities of
$$
                  \sum_{j=0}^L (-1)^j t^{L-j}/j! .
$$
Then $\prod_j(1-\lambda_j x)$ agrees with $e^{-x}$ through degree $L$. Taking the logarithmic derivative gives $p_1=1$ and $p_2=\cdots=p_L=0$ for $p_d=\sum_j\lambda_j^d$. Let $V=(\mathbb C^L)^{\otimes m}$, let $P_\pi$ permute the tensor positions by $\pi$, and put $D=\operatorname{diag}(\lambda_1,\ldots,\lambda_L)$. The matrix
$$
 M_{\sigma,\tau}=\operatorname{tr}(D^{\otimes m}P_\sigma^{-1}P_\tau)
       =\prod_{C\ {\rm cycle\ of}\ \sigma^{-1}\tau}p_{|C|}
$$
has rank at most $\dim\operatorname{End}(V)=L^{2m}$ by the trace pairing. The identity follows by summing over colourings constant on the cycles. The diagonal is one. The union of the supports of any row basis covers every column, since no column vanishes. Some row therefore has at least the indicated number of nonzero entries. This proof only uses exact identities over the complex numbers.

## Returning to one prescribed set of pairs

Start with a family realizing $E_q>0$. Keep a common support of $B$, losing a factor at most $2^q$. A random two-colouring of this support makes the two ends of every pair different with probability $2^{-m}$. Fix one colouring retaining at least this fraction. Each retained matching is a bijection from the first colour to the second. Partition the first colour into the prescribed balanced cells and keep a common ordered list of image sets, losing a factor at most $r^m$.

Apply the rank estimate to these bijections in any numbering of their two shores. Name the second shore by the reference $\sigma$, so every retained bijection now has the form $\pi=\sigma^{-1}\tau$ preserving the cells. Among the nonzero columns of that row choose a common support $S$, losing at most $2^m$. The product of all the losses is at most
$$
              2^q\, 2^m\, r^m\, L^{2m}\, 2^m \le (4 L\sqrt r)^q .
$$
This proves (2). In particular **all the other extensions are compared with a single passing reference**. No pairwise assertion among the surviving alternatives is needed.

## Weights that may depend on the reference

There is a stronger form of the rank argument. For each row $\sigma$ and each position $i$ choose an arbitrary $L$ by $L$ matrix $D_{\sigma,i}$ with nonzero trace. Replace $D^{\otimes m}$ in that row by $\bigotimes_i D_{\sigma,i}$. Its pairing with $P_\tau$ still uses just $L^{2m}$ coordinates. On a cycle the factor is now the trace of the matrix product around it, in reverse traversal order when $P_\pi$ sends the factor at $i$ to $\pi i$. The same row bound holds. In particular, if for every reference one can make some cycle factor vanish for each distinct rival, with a bounded $L$, this proves an exponential upper bound. The matrices can depend on the reference and on its full group presentation.

One may impose additional prime restrictions. For a prime $p$ and primitive $p$th root of unity $\zeta$, on the ordinary $m$-point permutation matrices $Q$ use
$$
              \det(I-\zeta Q_\sigma^{-1}Q_\tau)
                   =\prod_C(1-\zeta^{|C|}).
$$
This matrix has nonzero diagonal and rank at most $\sum_{j=0}^m\binom mj^2=\binom{2m}m$ by expansion in minors of $Q_\tau$. Each extra prime therefore costs at most $4^m$ in the row bound, by taking entrywise products and tensoring the factorizations. The primes can likewise be selected separately in each row. With the prime two, for instance, the retained permutations have only odd cycles. These estimates say how to restrict the count. They do not bound the number surviving (1) and the group test on long cycles.

[Exact checks of the tensor, cycle and word identities](verify_long_alternating_cycles.py)
