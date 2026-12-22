# Counting by the entropy of relative cycle lengths

For a permutation $q$ of $n$ names write $m_j(q)$ for its number
of cycles of length $j$. Define
$$
          p_j(q)=j m_j(q)/n,\qquad
          H(q)=\sum_{p_j>0}p_j\log(1/p_j).
$$
This is the entropy of the length of the cycle containing a
uniformly chosen **name**. It gives weight by names, including
fixed points. All logarithms are natural.

**Theorem.** For any set $\mathcal A$ of permutations on $n$
names, if $H(U^{-1}V)\le h$ for all $U,V\in\mathcal A$, then
$$
                   |\mathcal A|\le p(n)\,4^n e^{2nh},             \tag{1}
$$
where $p(n)$ counts integer partitions of $n$ and is at most
$2^{n-1}$. In particular if every difference has at most $k$
distinct nontrivial cycle lengths, then
$$
                   |\mathcal A|\le (2k+2)^{2n}.                  \tag{2}
$$
The lengths themselves may vary arbitrarily between pairs.
A further option is to impose the entropy condition only for
differences having no cycle length divisible by any prime in a
prescribed finite set $\mathcal P$. This costs a factor at most
$4^{n|\mathcal P|}$ in either bound.

These apply at fixed coefficient permutations in the
[positive cube reduction](the-positive-cube-suffices-for-an-upper-bound.md).
In the $C_3*C_3$ mother with three blocks, the three transports are
$WD^{-1},WC,W$. For two solutions $W,V$ the three corresponding
differences are conjugate to $q=W^{-1}V$. Thus the entropy in
(1) is also the entropy of the return length of a random coset
under the relative permutation of the two extensions.

## A triangular test on cycle types

Use $d$ pairs of formal variables $x_a,t_a$. For the cycle type
$\mu$ of $q$ form
$$
       F_\mu=\prod_{\ell\in\mu}\sum_{a=1}^d
                   \big(x_a^\ell-(x_a-t_a)^\ell\big).            \tag{3}
$$
Treat equal parts as separate factors. Take $d$ at least the
largest number of distinct lengths in any one type under
consideration. For a type $\lambda$ list its distinct lengths
$l_a$ and multiplicities $r_a$, padding with zeros if necessary.
Use the coefficient test
$$
       L_\lambda(F) =
          \left[\prod_a t_a^{r_a}x_a^{(l_a-1)r_a}\right]F .
$$
The matrix $L_\lambda(F_\mu)$ on these types is invertible over
the rationals. Indeed each factor in (3) has $t$-degree at least
one. A nonzero entry requires $\#\mu\le\#\lambda$, counting parts
with multiplicity. In case of equality every factor contributes
its linear term $\ell x_a^{\ell-1} t_a$. Consequently the parts
of $\mu$ have been grouped into packets of $r_a$ parts with
average $l_a$ in packet $a$. In particular
$$
          \sum_{\ell\in\mu}\ell^2
             \ \ge\ \sum_a r_a l_a^2,
$$
with equality only for $\mu=\lambda$. The diagonal is positive
since the grouping by length always contributes. This is triangular
in increasing number of parts, breaking ties by decreasing sum
of squares.

Include the identity type $1^n$. There is therefore a linear
combination $L$ of these tests which gives one on $F_{1^n}$
and zero on every other type under consideration.

## A small rank for each test

Use words of length $n$ in $2d$ colours, a positive and a negative
colour for each $a$. A permutation acts by transporting the
colours and multiplying by the sign of its induced bijection
between the ordered sets of negative positions before and after
transport. The signs compose, giving a signed permutation
representation $\rho$. Define a diagonal matrix $T$ by giving each
word the product of $x_a$ for positive entries and $x_a-t_a$ for
negative entries, times $(-1)$ to the number of negative entries.
Then
$$
                \operatorname{tr}(T\rho(q))=F_{\mathrm{type}(q)} .
$$
Indeed a contributing word is constant on each cycle. A negative
cycle of length $\ell$ has sign $(-1)^{\ell-1}$ from transport
and $(-1)^\ell$ from the diagonal, giving the minus in (3).

For any coefficient functional $L$ the matrix on $U,V\in\mathcal A$
with entries
$$
          \operatorname{tr}\big(L(T)\rho(U)^{-1}\rho(V)\big)
$$
has rank at most the square of the dimension, by expanding the
trace as a sum of separated products of entries. With the $L$
just constructed this matrix is the identity. Using $d=k+1$
gives (2).

For a single $L_\lambda$ the computation can be restricted to
words with exactly $n_a=l_a r_a$ entries of colour pair $a$.
Indeed $T$ has the corresponding degree in $(x_a,t_a)$ and
the space on such words is invariant. Its dimension is
$$
               2^n\binom{n}{n_1,\ldots,n_d}\le 2^n e^{nH(\lambda)} .
$$
The inequality follows by retaining one term in the multinomial
expansion of $(\sum n_a/n)^n$. Summing the squared dimensions
for the at most $p(n)$ functionals proves (1).

## Ignoring specified divisors

For each selected prime $s$ choose a primitive $s$-th root $\zeta$.
For a permutation matrix $P_q$,
$$
   \frac{\det(I-\zeta P_q)}{(1-\zeta)^n}
      =\frac{\prod_{\ell\in\mu}(1-\zeta^\ell)}{(1-\zeta)^n}
$$
is one at the identity and zero whenever a cycle length is
divisible by $s$. Its matrix at $q=U^{-1}V$ has rank at most
$4^n$. Indeed expand the determinant as a sum of traces of
exterior powers with coefficients $(-\zeta)^i$, and use the
same separated expansion on the direct sum of dimension $2^n$.
Entrywise multiplication multiplies the rank bounds by expanding
separated products. Construct $L$ on the types avoiding the selected
divisors and multiply by all these factors. This proves the
additional assertion.

## Implication for a search in the mother

If a sequence of fixed-pair solution sets has unbounded normalized
log count, it contains pairs whose differences have arbitrarily
large $H$, even after excluding any fixed finite list of prime
divisors from **all** cycle lengths. The same is required of the
upper-reduction families if the unmarked sphere counts have
unbounded normalized logarithm. A single complicated difference
does not give a lower bound.

For example, neither a bounded number of exceptionally long
lengths nor many distinct lengths confined to $O(n/\log n)$
sites provide the required entropy when the other sites use
a bounded number of lengths. In the latter case first record
which set contains the random name, then use at most $\log n$
on the exceptional set. The entropy remains bounded.


In fact for any fixed $s,h,\mathcal P$ there must be $s$
extensions with this property **simultaneously on all pairs**.
Join pairs avoiding the primes and having $H>h$. An independent
set has size at most the right side of (1) times the prime cost,
say at most $R=\exp(O_{h,\mathcal P}(n))$. A graph without
an $s$-clique or an independent set of size $R+1$ has fewer
than $\binom{s+R-1}{s-1}$ vertices, by induction separating the
neighbours and non-neighbours of one vertex. This is still
exponential for fixed $s$.

The divisor restriction alone cannot be assumed. In image lists
on $0,\ldots,6$, take
$$
\begin{array}{c|rrrrrrr}
 C&6&4&5&2&3&1&0\\
 D&3&5&6&0&1&2&4\\
 W&5&2&3&6&4&0&1\\
 V&2&3&6&4&0&1&5
\end{array}
$$
Both solutions have positive group $C_3$, the cycle sum is nine
and $W^{-1}V$ is a seven-cycle. Its entropy is zero.

[Checks of triangularity, signed colour actions and the degree-seven
example](verify_relative_cycle_entropy.py).
