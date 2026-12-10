# Comparing three Hamiltonian returns with all permutations at the same degree

Fix an odd degree $m\ge3$, write $\gamma=(1\,\ldots\,m)$ and let $t_m(\pi)$ be the tetrahedron count of a smallest permutation tangle with the two prescribed boundary banks. Put
$$
U_m=\{b\in S_m:\ b\text{ and }\gamma^{-1}b\text{ are full cycles}\}.
$$
For every family $A\subseteq S_m$ there is a map to $U_m$ with
$$
 t_m(b)\le t_m(\pi)+Cm,\qquad
 |\{\pi\in A:\ \pi\mapsto b\}|\le \exp(O(m^{3/4}\log m)).                 \tag{1}
$$
The constants are absolute, including for arbitrarily rare families. The original filling ball stays intact. In the associated bipartite cubic graph with matchings $1,\gamma,b$, all three pairs of colours give Hamiltonian circles. [Fixed-boundary port convention](rectangular-permutation-products-in-sphere-tangles.md) · [Hamiltonian returns and their population](three-full-returns-at-nearly-the-original-schreier-degree.md)

## Obtaining two small cycle counts

Let $q=r^2$ be the largest square at most $m$ and put $Y_0=[q]$. On these sites postcompose the input by the three-round random permutation $F$ used in the line-cover construction. It fixes the other $m-q=O(\sqrt m)$ sites. For every $P\in S_m$ the first return of $FP$ on $Y_0$ is $F P_{Y_0}$, where $P_{Y_0}$ denotes first return under $P$. Cycles disjoint from $Y_0$ stay unchanged. Thus
$$
 \mathbb E\,c(FP)\le O(q^{3/4})+(m-q)=O(m^{3/4}).
$$
Here $c$ counts cycles including fixed points. The single-line orbit estimate sums $\Pr(L\le j)/(j(j+1))$ for the orbit length $L$ of a starting point. A full description of the mask uses $3r\log r$ nats and its port costs $O(m)$. [Cycle estimate and relative construction](masked-line-permutations-and-rank-four-sphere-hosts.md#a-linear-cost-perturbation-for-short-cycles)

Apply the estimate to $P=\pi$ and $P=\pi\gamma^{-1}$. By conjugation the latter gives the cycle count of $\gamma^{-1}F\pi$. Choose a single mask for which their sum is $O(m^{3/4})$, and write $\alpha=F\pi$. Equivalently, at each degree one can fix a list of $O(m\log m)$ masks that works for *every* input. Indeed Markov's inequality gives success probability at least $1/2$ at twice the uniform expectation bound. Independent trials and a union bound over $m!$ inputs give such a list. The larger complete mask catalogue already fits the fibre bound in (1).

## Repairs in the output collar

Pick the least letter of each $\alpha$-cycle and let $a$ cycle these letters in decreasing order. Then $\beta=a\alpha$ is full. Multiplication by $a$ uses at most $c(\alpha)-1$ transpositions and changes the number of cycles of $\gamma^{-1}\alpha$ by at most this amount, since $\gamma^{-1}a\gamma$ has the same support size. Therefore $f=c(\gamma^{-1}\beta)=O(m^{3/4})$. The sign of $\gamma^{-1}\beta$ is positive and $m$ is odd, so $f$ is odd.

Let $X$ be the minima of the cycles of $\gamma^{-1}\beta$, set $Y=\gamma X$, and let $d$ act on $Y$ by first return under $\beta$ and fix the complement. Put $b=d\beta$. The permutation $\gamma^{-1}d\gamma$ cycles one letter on each cycle of $\gamma^{-1}\beta$, so $\gamma^{-1}b$ is full. Every $b$-orbit meets $Y$ and the first return there is $d^2$. This is a full cycle on $Y$ because $f$ is odd. Hence $b\in U_m$. From $b$ and $Y$ one recovers $d$ on $Y$ as the $(f+1)/2$ power of that first return, including $f=1$. [Two cycle reconnections](three-full-returns-at-nearly-the-original-schreier-degree.md#two-operations-along-material-circles)

A permutation on $s$ selected outputs, fixing the other $m-s$ outputs, has a relative port of size $O(m+s\log(2+s))$. Extract the selected outputs in numerical order by a stable binary partition, put any required permutation on those $s$ strands, then reverse the extraction. For $s=O(m^{3/4})$ this costs $O(m)$. Apply it to $a$ and $d$ in order after the mask. The order of $d$ comes from computation on $\beta$ and the correction itself is built entirely on the output boundary. Each of these three ports stacks after the original filling with $O(m)$ additional tetrahedra in the fixed boundary chart. This gives the additive estimate in (1). [Stable extraction](matching-conjugator-cost.md#one-bit-involutions) · [General permutation port](entropy-priced-recursive-merging-of-registered-tangle-banks.md)

For the inverse, record $Y$, the set of minima cycled by $a$, and the mask. Undo $d$, then $a$ in its prescribed order, then $F$. Both subsets have size at most $C m^{3/4}$, giving the claimed bound on the logarithm of the fibre.

## The two fractions

Let $p_m(t)$ be the fraction of $S_m$ with cost at most $t$, and $v_m(t)$ the corresponding fraction of $U_m$ in the same fixed boundary convention. Since $|U_m|=2(m-1)!/(m+1)$, (1) and inclusion give
$$
 v_m(t+Cm)\ \ge\ \frac{m(m+1)}2\,e^{-O(m^{3/4}\log m)}p_m(t),
 \qquad
 p_m(t)\ \ge\ \frac{2}{m(m+1)}\,v_m(t).
$$
This controls the fractions even below $e^{-cm}$ for every constant $c$. Any unbounded logarithmic count per tetrahedron already present in a local library survives imposing the three Hamiltonian returns. Establishing such a count at the original local cost is still required for the sphere lower bound.

## An injection with sublinear additional degree

At a degree $L=m+O(m^{3/4})$ one can retain **every input permutation with a unique inverse**, still with tangle cost at most $t_m(\pi)+O(m)$. Choose one odd $d=O(m^{3/4})$ large enough that $|U_d|$ exceeds the total number of inverse records above. Such a $d$ exists because $\log|U_d|=d\log d-O(d)$ and the masks and two subsets together need $O(m^{3/4}\log m)$ nats. Increase $d$ by at most two if needed to have $3\nmid L=m+d-1$. Fix an injection of the records into $U_d$. Write $\eta$ for the element encoding the record of the repaired $b\in U_m$.

Use consecutive supports $A=[1,m]$ and $B=[m,L]$, sharing just $m$. Write $\gamma_A,\gamma_B$ for their increasing full cycles. Their product in that order is the numerical $L$-cycle $\gamma_L$. Regard $b,\eta$ as permutations fixing the complements of $A,B$. The product $w=b\eta$ is full since its factors are cycles meeting at a single letter. Also
$$
 \gamma_L^{-1}w
 =\bigl(\gamma_B^{-1}(\gamma_A^{-1}b)\gamma_B\bigr)
  (\gamma_B^{-1}\eta).
$$
The two factors are full on $\gamma_B^{-1}A$ and $B$, meeting just at $\gamma_B^{-1}(m)$. Thus $w\in U_L$. Taking first returns of $w$ on $A$ and $B$ recovers $b$ and $\eta$ respectively. Decoding the record recovers $\pi$. A generic $d$-strand port for $\eta$ costs $O(d\log d)=o(m)$. Extend both supplied ports by straight strands on their consecutive complements and pass the strands through the $\eta$ port first, then the $b$ port. The two shells cost $O(L)$ in total and the original ball occurs once. This proves the injection, including its geometric cost. If the input degree is even, append one fixed point before applying the odd-degree construction. [Direct sums and fixed boundaries](rectangular-permutation-products-in-sphere-tangles.md#the-relative-construction)

Finally the three-site marker for $U_L$ recovers the origin of the numerical circle from the unbased action. Applied here it yields distinct index-$(L+3)$ point-stabilizer conjugacy classes and distinct normal kernels in the **two-generator** free group for every input. Their graphs admit sphere hosts of size $O(t_m(\pi)+m)$. The code removes all subgroup identifications at the stated degree overhead. Counting unmarked sphere triangulations still requires controlling their tetrahedron cost and the possible graph readings in one sphere. [Three-site marker and unmarked counting estimate](three-full-returns-at-nearly-the-original-schreier-degree.md#a-three-site-marker-for-full-symmetric-monodromy)

For long arrays of rows, a shared positive integration rule attains the exact product of the uniform three-return fractions at additive linear cost. [Exact joint transfer](exact-positive-transfer-for-hamiltonian-return-fractions.md)
