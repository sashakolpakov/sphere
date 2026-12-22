# Common orbits of several differences

Let $\mathcal A$ be a family of ordered $r$-tuples of permutations
on $n$ names. For each pair $U,V$ use the orbits of
$$
          \Lambda(U,V)=\langle U_i^{-1} V_i : 1\le i\le r\rangle .
$$
Let $p_j$ be the fraction of names in joint orbits of size $j$,
and let $H(U,V)=\sum_{p_j>0}p_j\log(1/p_j)$. All logarithms
are natural. Repeated sizes are pooled **before** taking entropy.

**Bound.** If $H(U,V)\le h$ for all comparisons then
$$
          |\mathcal A|\le
              \exp\!\big((r+1)n(6h+8)\big).                     \tag{1}
$$
This is a joint version of the
[cycle-length bound](counting-by-the-entropy-of-relative-cycle-lengths.md).
A joint orbit need have no element of the group acting there as a
full cycle. For instance unboundedly many orbits of a single large
size, together with any number of singleton orbits, give
$H\le\log 2$. One can also allow arbitrarily many exceptional
sizes concentrated on $O(n/\log n)$ names.

There is a second bound for repeated sizes. If the **number of
distinct orbit sizes** is at most $k$ in every comparison, even
allowing unlimited repetitions and different sizes in each pair,
then
$$
          |\mathcal A|\le \left(\frac{k(k+3)}2\right)^{(r+1)n}.
                                                                    \tag{2}
$$
Both proofs work with ordinary unsigned colours.

## Joint orbits as a rank calculation

For an alphabet $X$ of variables use the power sum
$P_j(X)=\sum_{x\in X} x^j$. For a type $\mu$ use $P_\mu$ for
the product of these power sums, one per part. Write $u$ for
a colouring of the $n$ names with the alphabet. With $\mu$
the orbit type of $\Lambda(U,V)$, we have
$$
 P_\mu(X)=\sum_u\left(\prod_{j=1}^n u(j)\right)
       [\, (U_i u)_i=(V_i u)_i\,] .                              \tag{3}
$$
Indeed the condition is precisely constancy on every joint orbit.

After any linear functional on these polynomials the matrix on
$U,V$ has rank at most $d^{(r+1)n}$ for $d$ colours. For each $u$
the equality matrix factors through the possible transported
$r$-tuples of colourings. More precisely, if only a collection
of $N$ colourings contributes and it is closed under permutation
of names, the rank is at most $N^{r+1}$. We will use functionals
separating $1^n$ from all other allowed types. The resulting
matrix is the identity because $1^n$ means $U_i=V_i$ for every $i$.

## Distinct sizes

On $i$ variables the power sums with any $i$ distinct positive
indices are algebraically independent over the rationals. Their
Jacobian determinant is a nonzero scalar times an alternant
with distinct exponents, whose determinant terms are distinct
monomials. Differentiating a polynomial relation of minimal
degree and inverting the Jacobian over rational functions would
give relations of smaller degree in characteristic zero.

Use $k$ disjoint alphabets of sizes $1,2,\ldots,k$ and a reserve
alphabet of size $k$. Suppose there is a nonzero linear relation
among the $P_\mu$ for types with at most $k$ distinct lengths.
From the terms with nonzero coefficients select the lexicographically
smallest increasing support list $l_1,\ldots,l_t$, padding every
list by infinities.

For $i=1,\ldots,t$, take degree $l_i$ in alphabet $i$.
At this stage surviving competitors must already start with
$l_1,\ldots,l_{i-1}$. Any further length is at least $l_i$ by
the lexicographic choice. Thus the contribution on this alphabet
is either $P_{l_i}$ or a product of earlier power sums. By
independence on $i$ variables, use a linear functional retaining
the former with value one and killing all the latter. This
forces one factor of length $l_i$ into the alphabet and forces
the next support entry as claimed. The argument uses the
original support lists when comparing prefixes.

After these steps no competitor can extend the selected list,
since an extra finite entry beats the infinity padding. Set unused
alphabets except the reserve to zero. On the reserve the survivors
are distinct monomials in the $P_{l_i}$, each with one fewer
factor of each length and its coefficient multiplied by the product
of the original multiplicities. They are independent, a contradiction.
Therefore a functional separating the identity exists on these
$d=k(k+3)/2$ colours. Equation (3) proves (2).
## Weight of a monomial and differentiation

To prove (1) we keep the preceding alphabet but restrict the
coefficients inspected. First work in one alphabet $x_1,\ldots,x_s$.
Give $x_i$ weight $v_i=\log i$. For a nonzero polynomial let
$\nu$ be the least total weight of a monomial with nonzero
coefficient. It is additive on products, by multiplying the
lowest weight parts. Set $\nu(0)=+\infty$.

Use indices $a_1>\cdots>a_s>0$ in **decreasing** order. For a
polynomial $F$ in the power sums $P_{a_j}$, evaluate both $F$
and its formal derivatives in these $s$ variables. Then
$$
 \nu(F)\le \nu(\partial_{P_{a_j}}F)+
         a_j v_j+\sum_{i>j}a_i(v_i-v_{i-1}).                      \tag{4}
$$
To prove this use the matrix $J_{ij}=a_j x_i^{a_j-1}$.
Its determinant has weight $\sum_i (a_i-1)v_i$ by matching the
largest exponents with the lowest weights. The same rule gives
each minor. In Cramer's rule for the $j$-th derivative the
cofactor deleting row $t$, column $j$ multiplies
$\partial_{x_t}F$, of weight at least $\nu(F)-v_t$.
The loss is therefore at most the largest value over $t$ of
$v_t+\nu(\det J)-\nu(\det J_{\widehat t,\widehat j})$.
For $t\ge j$ this is
$$
            a_j v_j+\sum_{i=j+1}^t a_i(v_i-v_{i-1}),
$$
and for $t<j$ it is
$a_jv_j-\sum_{i=t}^{j-1}a_i(v_{i+1}-v_i)$.
This proves (4), including when terms of equal weight cancel.
In particular differentiating at most once in each generator
costs in total at most
$$
                 \sum_i a_i(1+\log i),                          \tag{5}
$$
since $(i-1)\log(i/(i-1))\le1$ for $i>1$.

## Extracting the first copy of each size

Take any nonzero formal combination of $P_\mu$ with allowed
types. We show that its evaluation contains a monomial of low
weight. Use the same lexicographically first support
$l_1<\cdots<l_t$ as before. The functional on alphabet $i$
retaining $P_{l_i}$ can use just coefficients of weight at most
$$
           b_i=\sum_{j<i}l_j\log\left(\frac{i-j+1}{i-j}\right).
$$
Indeed any linear combination of degree $l_i$ power-sum products
on the first $i$ indices containing $P_{l_i}$ with nonzero
coefficient has a nonzero constant derivative in that generator.
Apply (4) at the largest index. Its low-weight coefficients
cannot all vanish. Hence the coefficient of $P_{l_i}$ factors
linearly through just those inspected coefficients, as required.
Summing these bounds gives
$$
             \sum_i b_i=\sum_{j=1}^t l_j\log(t-j+1)
                       \le\sum_{j=1}^t l_j\log(n/l_j).
$$

For the full alphabet label the reserve by $d=0$, and the
first-copy alphabets used above by $d=t-i+1$. A variable at
position $j$ in alphabet $d$ has global weight
$\log(\max(1,d))+\log j$. We may permute whole alphabets into
these slots since a power sum is symmetric. Use a common alphabet
of pairs $(d,j)$, $0\le d\le n$, $1\le j\le n$, setting unused
variables to zero. The total cost of the first-copy tests,
including alphabet names, is at most
$$
              2\sum_{j=1}^t l_j\log(n/l_j).                      \tag{6}
$$
Indeed $t-i+1\le n/l_i$. After the tests we have a nonzero
polynomial on the reserve whose surviving types have used one
copy of each of their lengths.

## Repeated lengths

Work formally in the power sums on the reserve. At each round
let $S$ be the union of the supports of all monomials still
present. Select a monomial with the largest number of distinct
generators. Differentiate once in **each** generator of this
monomial. Every survivor had to contain that support, hence had
exactly that support. Distinct survivors remain distinct. The
result is nonzero, and the successive supports chosen are nested.
Stop on reaching a nonzero constant.

In each round use (5) on $|S|$ variables, ordering $S$ by decreasing
length. The reserve can be reduced to this many variables before
applying (5), since setting the rest to zero can only increase
$\nu$ and the surviving generators are algebraically independent
on the reduced alphabet. The losses therefore sum to an upper
bound on the original reserve valuation.

Fix an original type $\lambda$ surviving to the end, with
multiplicities $m_l$. If length $l$ is in $S$ at round $a\ge1$,
it has already been extracted once in the first-copy tests
and differentiated in each of the previous $a-1$ rounds.
It follows that $m_l\ge a$. This applies simultaneously to all
members of $S$. Hence the rank of $l$ in decreasing order in
$S$ is at most $n/(al)$. The total loss in (5) is bounded by
$$
 \begin{aligned}
     \sum_l l\sum_{a=1}^{m_l}(1+\log(n/(al)))
       &\le \sum_l lm_l\big(2+\log(n/(lm_l))\big) \\
       &= n(2+H(\lambda)).
 \end{aligned}
$$
Here we used $\log(m!)\ge m\log m-m$.
Also
$$
    \sum_{l:m_l>0} l\log(n/l)
          \le n H(\lambda)+\sum_{l:m_l>0}l\log m_l
          \le n H(\lambda)+n/e .
$$

Combining with (6), some monomial in the original polynomial
has global weight at most $K=n(3h+2+2/e)$. Indeed every test on
the first alphabets was a linear combination of coefficients
within the stated weights. A nonzero coefficient on the reserve
must come from at least one nonzero coefficient before those tests.

Thus projection to monomials of weight at most $K$ is injective
on the span of the allowed power-sum products, with those products
linearly independent. The functional separating $1^n$ may use
only these monomials. There are at most
$$
        e^{2K}\left(\sum_{d\ge0,j\ge1}
                    \frac{1}{\max(1,d)^2 j^2}\right)^n
              \le e^{2K}6^n
$$
ordered colourings of weight at most $K$, by summing the
exponential of minus twice their weight. This set is invariant
under all permutations of names. Apply (3) to prove (1),
using $2(2+2/e)+\log 6<8$.

## The positive cube

For two [cube solutions](the-positive-cube-suffices-for-an-upper-bound.md)
$W,V$ at the same pair $C,D$, write
$$
      q=W^{-1}V,\qquad P=CW,\qquad Q=WCW .
$$
Then
$$
          (Q^{-1}qQ)(P^{-1}qP)q=1 .
$$
The joint group of these three permutations is already generated
by $q$ and $P^{-1}qP$. They generate the same group as the two relative
permutations for the tuple
$$
                           W\longmapsto (W,WCW).
$$
Indeed $(WCW)^{-1}(VCV)=(P^{-1}qP)q$,
so the **groups** agree even though the second generators
differ by $q$. The upper bounds apply with $r=2$.

There is a useful simultaneous necessary condition. Choose any
fixed number of auxiliary tuples
$W\mapsto(W,F_2(W),\ldots,F_r(W))$, with lengths bounded
independently of the degree. The extra permutations may be
arbitrary functions of the candidate and the fixed data.
An unbounded normalized logarithm for the family forces,
for every fixed $s,h$, some $s$ different candidates on which
**every pair in every tuple** has joint orbit-size entropy
greater than $h$. One may in addition require that none of
the differences $W^{-1}V$ have any cycle length divisible by
any prime in a prescribed finite set.

Indeed the functional in each proof gives, on the whole family,
a matrix with diagonal one and zeros at every off-diagonal
comparison of entropy at most $h$, since the tuple includes
$W$ itself. Its rank is bounded by (1). Multiply entrywise over
all tuples and include the prime filters in the
[cycle argument](counting-by-the-entropy-of-relative-cycle-lengths.md#ignoring-specified-divisors).
This still costs only exponential rank over the complex numbers.
Any subset with no desired pair therefore has at most exponential
size. Apply the same finite Ramsey bound as in that argument.

[Checks of the coefficient projections, weights and joint orbit
identity](verify_joint_orbit_packets.py).
