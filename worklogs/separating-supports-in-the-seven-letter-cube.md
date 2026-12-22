# Separating the supports in the seven-letter test

Use rightmost-first products and the [seven-letter test](arbitrary-permutations-in-the-seven-letter-cube.md).
Allow an arbitrary permutation $X$ on $m$ names and put
$$
 \delta=X^3,\qquad \lambda=X^2,\qquad T=\delta H,\qquad
 V=\lambda^{-1} A T A^{-1}\lambda .
$$
For fixed coefficients $H,A,V$ let $b(H,A,V)$ count the $X$
satisfying this equation and the order-three group test
$$
 G=\left\langle x_i\ \middle|\
 x_{X^{-1}i}x_i x_{X i}=r_{A T^{-1}i}^{-1}r_{A i},\
 r_i=x_i x_{X i} \right\rangle \simeq C_3 .
$$
Here the $r_i$ abbreviate words. Require transitivity of $H,A,V$
and the cycle equality $c(A)+c(HA^{-1})+c(V)+c(HV)=2m+2$.

**The supports can be separated at cost four.** For each
$k=3s+1$ with $s\ge1$, there is one fixed numerical triple
$H',A',V'$ on $km$ names with
$$
 b(H,A,V)\le b(H',A',V'),\qquad
 \operatorname{supp}(A')\cap\operatorname{supp}(V')=\varnothing .
$$
Each $H$ cycle of length $l$ becomes one of length $kl$, and
likewise for $X$. Thus an exponential upper bound for disjoint
supports and uniform $H'$ cycles of length $4l$ suffices for
arbitrary supports and uniform $H$ cycles of length $l$. Taking
all lengths at once, it suffices to treat the disjoint case with
all $H'$ cycle lengths divisible by four. The same assertions
hold when counting only full $X$.

## Allowing different lengths

Choose nonnegative integers $p_i$ and replace the arrow from
$i$ to $Xi$ by a path of $1+3p_i$ arrows using $3p_i$ fresh
names. This defines $X'$ on $M=m+3\sum_i p_i$ names. Call
the original names active. The first return of $X'$ to them
recovers $X$.

Put $\delta'=(X')^3$ and $\lambda'=(X')^2$. Following $\delta'$
from $i$, the first return to the active set is at $\delta i$,
after
$$
                d_i=1+p_i+p_{Xi}+p_{X^2 i}
$$
steps. Indeed only after traversing three old arrows does the
expanded distance first become a multiple of three. This holds
also for $X$ cycles of length one or two. The distances sum to
$M$, so all names are used. Give them numerical names $(i,j)$
for the $j$th $\delta'$ step from $i$, $0\le j<d_i$.
The first two old arrows have expanded length $2+3e_i$ where
$$
                          e_i=p_i+p_{Xi}<d_i.
$$
Consequently $(\lambda')^{-1}$ takes $(\lambda i,0)$ to $(i,e_i)$.

Let $T',A'$ act by $T,A$ on the zero slots and fix the rest.
Take $H'=(\delta')^{-1}T'$. In the numerical names this is
$$
       (i,0)\longmapsto(Hi,d_{Hi}-1),\qquad
       (i,j)\longmapsto(i,j-1)\quad(j>0).
$$
It follows that $V'=(\lambda')^{-1} A' T'(A')^{-1}\lambda'$
acts by $V$ on the $e_i$ slots and fixes the rest. All three
coefficients depend only on the old coefficients and the two
lists $d_i,e_i$ attached to the original numerical names.
For the constant choice $p_i=s$, both lists are independent
of $X$ and the selected slots are disjoint since $e_i=2s>0$.

Each $H$ cycle $B$ now has length $\sum_{i\in B} d_i$.
The first returns of $H'$ to the two selected lists of slots
both give $H$. Every $H'$ cycle meets both lists, so transitivity
is unchanged. Likewise
$$
   c(H'(A')^{-1})=c(HA^{-1}),\qquad c(H'V')=c(HV),
$$
by first return to the zero slots and to the $e_i$ slots respectively.
Both $c(A')$ and $c(V')$ increase by $M-m$, preserving the cycle
equality.

## The full group

On a path from $i$ to $Xi$ write $y_j$ for the letter at the
$j$th $X'$ step, including the endpoints. Each interior position
is fixed by $T'$. Its relation is therefore
$$
                         y_{j-1}y_j y_{j+1}=1 .
$$
From two consecutive such equations $y_{j+2}=y_{j-1}$. Thus
the letters repeat with period three along the path. With the
original endpoint letters $x_i,x_{Xi}$ prescribed, the unique
list is
$$
                   x_i,\quad x_{Xi},\quad (x_i x_{Xi})^{-1}
$$
repeated up to and including position $1+3p_i$. For $p_i=0$
this just means the two endpoints. In particular the first
letter after $i$ is $x_{Xi}$ and the last before $Xi$ is $x_i$.
All the remaining rows, at the active positions, are the original
seven-letter relations. This gives inverse substitutions in
arbitrary groups and preserves the entire presented group.

## Prescribing the expanded cycle lengths

The variable version separates the supports provided
$p_i+p_{Xi}>0$ at every $i$ moved by **both** $A,V$.
For a desired common cycle length $L$ of $H'$ it suffices to
solve the nonnegative integer equations
$$
     \sum_{i\in B}(p_i+p_{Xi}+p_{X^2 i})=L-|B|
                \qquad (B\text{ a cycle of }H).
$$
Each unit of $p_i$ adds one at the three $H$ cycles containing
$i,X^{-1}i,X^{-2}i$, with multiplicities.
For a family with $M=O(m)$, profiles chosen even after seeing
$X$ cost only exponentially many coefficient choices. Indeed for
each $M$ there are at most $\binom{M-1}{m-1}$ ordered positive
length lists and at most $\prod_i d_i\le 2^M$ slot lists.
Restrict to one pair of lists and use the same decoding above.

## The case of one trivial coefficient

For $A=1$ the unexpanded test is exactly the
[positive cube](a-positive-cube-equation-in-the-klein-mother.md)
with $W=X^{-1}$, $C=H^{-1}$ and $D=V^{-1}$. Indeed
$V=X H X^2$, and inversion gives $D=W^2 C W$. The cycle sums
and transitivity agree. Cancelling $r_i$ in the seven-letter
relation gives $x_j x_{Xj} x_{X^2 H j}=1$ at $i=Tj$. Put
$z_i=x_{X^2 i}^{-1}$ and invert the relation to obtain
$z_{C^{-1}j} z_{Wj} z_{W^2j}=1$. In particular the uniform
$H$ case includes every positive cube with all cycles of $C$
of the specified length.

[Checks of the lifts, group substitutions and cycle lengths](verify_separating_supports.py).
