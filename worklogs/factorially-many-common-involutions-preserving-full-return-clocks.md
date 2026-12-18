# A common involution can preserve many full first-return clocks

Let $A_1,\ldots,A_q$ be full cycles on the same $m$ named cosets. They can have different cyclic orders. Write
\[
                  R_q=3^{2^{q-1}}+1 .
\]
If $m\ge R_q$, take $s=\lfloor(m-R_q)/4\rfloor+1$. There are at least
\[
 \frac{2^s}{(2s)!}
       \prod_{j=0}^{s-1}\frac{\binom{m-4j}{4}}{\binom{R_q}{4}}              \tag{1}
\]
distinct involutions $p$ with $2s$ transpositions such that **every** $A_i p$ is full. For fixed $q$ this has logarithm $\tfrac12m\log m-O_q(m)$. Even for $2^q=o(\log m)$ the logarithm is $(\tfrac12-o(1))m\log m$. These conclusions refer to the return-clock tests themselves. Additional stabilizer relators may impose further conditions.

Start with $p=1$. Read any $R_q$ currently unused sites in the order supplied by the first cycle $A_1p$. After choosing origins in the other cycles, the Erdős–Szekeres monotone-subsequence bound gives four sites that occur in the same or reversed order in all $A_i p$. Indeed a subsequence of length $L$ of one of these two types exists in every permutation on $(L-1)^2+1$ sites. Iterating for $q-1$ orders gives the stated $R_q$. Modifying an origin only rotates the relevant cyclic order.

On these four points there is one pairing $\tau_1,\tau_2$ whose two pairs alternate in every current cycle. Right multiplication by the first transposition splits a full cycle at its two endpoints; the endpoints of the other transposition lie in distinct resulting cycles, so the second joins them back. Both transpositions use fresh sites, and replacing $p$ by $p\tau_1\tau_2$ keeps $p$ an involution. When $M$ sites are unused, count the $R_q$-subsets containing each admissible four-subset. There are at least $\binom M4/\binom{R_q}4$ choices of its four sites. A final involution with $2s$ transpositions admits at most $(2s)!/2^s$ ordered groupings into $s$ unordered pairs of transpositions. This proves (1).

For the estimate, put $h=m-4s<R_q$. The product of the binomial numerators is $m!/(h!\,24^s)$. The denominator contributed by the $R_q$-subsets costs $O(m 2^q)$ in the logarithm. With $q$ fixed, $h$ is bounded. With $2^q=o(\log m)$, one has $h=m^{o(1)}$ and $m2^q=o(m\log m)$. Stirling's estimate now gives both assertions. If a prescribed initial involution already makes all the clocks full, the same construction works on its fixed sites, with their number in place of $m$ and the old transpositions left intact.

## Exact single-clock inventory

Fix one full $A$ on $m$ sites. For $r$ even, the exact number of involutions with $r$ transpositions making $Ap$ full is
\[
                 \binom m{2r}\frac{(2r-1)!!}{r+1};
\]
for $r$ odd it is zero. The value for $r=0$ is one. First choose the support of $p$. Removing the other sites by first return in $A$ does not affect fullness of $Ap$. It suffices to find the probability that the product of a fixed $d=2r$ cycle and a uniform perfect matching is full.

For completeness, the class-product character formula expresses that probability as
\[
 \frac1d\sum_{j=0}^{d-1}
       \frac{\chi^{(d-j,1^j)}(2^r)}{\binom{d-1}j}.
\]
Indeed only hook characters are nonzero on the full-cycle class, where their values are $(-1)^j$ and hence their squares are one. Their degrees are $\binom{d-1}j$. The hook characters are exterior powers of the standard representation. On a matching its eigenvalues are $r-1$ copies of $+1$ and $r$ copies of $-1$, giving their generating polynomial $(1+t)^{r-1}(1-t)^r$. The beta integral $1/\binom{d-1}j=d\int_0^1 x^j(1-x)^{d-1-j}\,dx$ now converts the sum into $\int_0^1(1-2x)^r\,dx$, as claimed.

In particular, on $2k$ live cosets with $k$ odd one can move all but two of them, with exactly $\binom{2k}{2}(2k-3)!!/k$ involutions passing the clock test. This applies when several first-return clocks coincide as well.
