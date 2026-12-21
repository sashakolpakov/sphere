# A cyclic quotient for two commutator returns in the free mother

Use the [five-return calculation](four-cycle-equalities-for-the-five-returns-in-the-free-mother.md)
in $F(t,v)$, with $u=ac$ a full cycle and $a$ a shortest
prefix of $u$. Fix names in $\mathbb Z/n$ so that $iu=i+1$.
The variables are $a$ and $P=bu$. Write $K$ for the
stabilizer modulo the returns. No rank hypothesis is needed.

Let
$$
 \delta(i)=i-i a^{-1},\quad x_i=1+i-iP,\quad
 J=P a^{-1}P^{-1}a,\quad R=P u^{-1}P^{-1} u .
$$
Use any integer representatives and put
$$
 g=\gcd\left(n,\left(\sum_{i\in Z}(\delta(i)-\delta(iP))\right)_
         {Z\ {\rm cycle\ of}\ J}\right),
 \qquad d=\gcd(g,(x_i)_i).
$$
Then
$$
                            K\twoheadrightarrow C_{g/d}.        \tag{1}
$$
In particular, if $K=1$, the permutation $P$ must send every
residue class modulo $g$ to the next one. The condition $g=n$
only concerns sums on cycles of $J$. Equality of the
individual values $\delta(i)$ and $\delta(iP)$ suffices.

## Proof and count

Normalize the $a,c$ labels to zero on their incidence tree as
in the [original five words](palindromic-returns-at-arbitrary-depth-in-the-free-mother.md#from-the-free-group-to-two-commutator-words).
Give $b$, hence also $P$, the additive labels $x_i$ modulo $g$.
On $b$ these labels are $i-ib$. On $R$ the labels are
$x_i-x_{iR u^{-1}}=i-iR$. Thus both sets of cycle sums vanish.
On $J$ the label is
$$
              x_i-x_{iJ a^{-1}}
               = i-iJ+\delta(iJ)-\delta(iP).
$$
Its cycle sums vanish exactly by the choice of $g$. Each $x_i$
is the image of a based loop, by access and return through the
$a,c$ arrows. The subgroup they generate has order $g/d$.

Consequently at fixed $n,g$ the number of inputs with $|K|\le L$
is bounded by
$$
  4^n\sum_{\substack{d\mid g\\g/d\le L}}
        ((n/d)!)^d\ \le\ 8^n (Ln/g)^n.                         \tag{2}
$$
There are at most $4^n$ prefixes and $P$ moves each residue
class modulo $d$ to its successor. In particular the estimate
is exponential for bounded $L$ and $g$ at least a fixed
positive fraction of $n$. The argument also applies with $L$
bounding the largest order of a cyclic quotient of $K$.

## All depths and all layer permutations

In the [palindromic action](palindromic-returns-at-arbitrary-depth-in-the-free-mother.md#permutations-on-the-arms)
write $m$ for the number of arms and $h$ for their height, so
$n=2hm$. On the root use $\pi_0=\rho$, and on the successive
layers use arbitrary $\pi_1,\ldots,\pi_h$. Along $u$, each root
visit is followed by the outgoing and returning steps on the
next arm before the following root visit. Each role occupies
a single residue class modulo $2h$, with arm index increasing
by one every $2h$ steps. The permutation $a$ commutes with the
simultaneous unit increase of the arm index, namely $u^{2h}$.
Thus $\delta$ is constant on each role. Since $P$ preserves roles,
$g=n$ for **every** such action, even before proving any root
rotation by the rank test. Explicitly
$$
  d=\gcd\big(2hm,\ (1+2h(i-i\pi_j))_{0\le j\le h,\, i\in\mathbb Z/m}\big).
$$
It is coprime to $2h$ and divides $m$. Each $\pi_j$ advances
by the inverse of $2h$ modulo $d$ when $d>1$.
The cyclic quotient has order $2hm/d$, sharpening $2h$.

The finite-group construction in the original mother gives
index $N=6n|K|$ on taking the kernel of the return quotient.
Even allowing all heights and group orders, this construction
on these inputs gives at most $\exp(O(N))$ different kernels up
to conjugacy. Indeed for fixed $n,L=|K|$ there are at most
$8^n L^n$ inputs by (2), and each specifies one such kernel.
The possible factorizations $N=6nL$ cost a polynomial factor,
and $n\log L\le nL$. The same upper bound holds for all inputs
of (2) with $n/g$ bounded. This calculation concerns the kernel
construction only. In the full-prefix setting $g$ can be one.

[Checks](verify_commutator_residues.py) evaluate the labels on
the original return words, verify the divisibility in integral
abelianizations and compare both formulas on arbitrary layers.
