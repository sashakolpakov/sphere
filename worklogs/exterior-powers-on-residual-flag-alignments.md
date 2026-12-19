# Exterior powers on residual flag alignments

A conditional exponential bound follows from a pairwise statistic of
two permutations. The statistic is the sum of certain permutation genera.
The determinant argument can discard an entire joint orbit as soon as
one specified word has a cycle of length divisible by a small prime on
that orbit. No component roots have to be supplied when counting the
induced matchings.

## The two named actions

Use the two actions of
[Two permutation actions on the residual flags](two-permutation-actions-on-the-residual-flags.md).
On the first set $\Omega$ of $n$ darts fix $T,R$. On the second set
$\Omega_0$ fix $R_0,C_0$. Write products rightmost first. An alignment
$p:\Omega\to\Omega_0$ is a bijection satisfying
$$
 pR=R_0p,\qquad C_p=p^{-1}C_0p,\qquad C_pTC_p=T^{-1}.
$$
Here $T$ consists of triples and $C_p$ is an involution matching
distinct triples in reverse order. Require the following binary test
for each candidate. Every $x:\Omega\to\mathbb F_2$ with
$$
 x_{Ri}=x_i,\qquad x_i+x_{C_pi}=x_{Ti}+x_{C_pTi}\quad(i\in\Omega)       \tag{1}
$$
is constant on each $\langle R,C_p\rangle$-orbit. In the flag mother
this follows from the absence of a nonzero binary character of the
native group, by the potential presentation on the two actions.

We count distinct $C_p$. One can choose just one alignment
per matching before applying the test on pairs. For the residual flags
$n=6(N+1)$, the tetrahedron tree gives the first action, and the second
is plane. Giving the tree and the unlabelled second action costs $O(n)$
bits in total by the cited reduction. The matching then determines all
residual face maps.

## The comparison permutations

For alignments $p,q$ put
$$
 C=C_p,\quad r=p^{-1}q,\quad C_q=r^{-1}Cr,\quad \pi=C C_q .
$$
In particular $r$ commutes with $R$ and $\pi$ commutes with $T$.
Take the two permutations $A=r^{-1}$ and $B=CrC$. Their product is
$\pi^{-1}$, so their joint orbits are those of $r,\pi$. On one such
orbit $J$ define
$$
 \gamma(J)=\frac{\operatorname{def}_J A+\operatorname{def}_J B+
             \operatorname{def}_J\pi}{2}-(|J|-1),
 \qquad \operatorname{def}_J a=|J|-c_J(a),                           \tag{2}
$$
where $c_J$ counts cycles including fixed points. This is a nonnegative
integer. Factor $A,B,\pi$ on $J$ into minimal transposition words,
using one tree per cycle. The concatenation represents the identity
and the union of its edges connects $J$. At least $|J|-1$ steps join
previously separate graph components and hence join permutation cycles.
An equal number of steps split cycles since the final product is the
identity. This proves the claim.

Fix a finite set of primes $\mathcal P$ containing $2,3,5,7,11$ and
a finite list $\mathcal L$ of words in two letters and their inverses
including the two single letters. For each ordered pair $p,q$ set
$$
 H(p,q)=\sum_J\gamma(J),
$$
summing only over the joint orbits $J$ on which **every** cycle of
**every** $w(r,\pi)$ for $w\in\mathcal L$ has length coprime to all
primes in $\mathcal P$. In particular one can just use $r,\pi$.
One may also replace $H$ by the sum over all joint orbits, a stronger
hypothesis.

**Theorem.** Suppose $H(p,q)\le h$ throughout a family $\mathcal F$
of alignments passing (1), with $h$ a nonnegative integer. Then
$$
 |\{C_p:p\in\mathcal F\}|
 \ \le\ \exp(O_{\mathcal P,\mathcal L}(n))\, (4h-1)!!,             \tag{3}
$$
using $(-1)!!=1$. In particular $h=O(n/\log(2+n))$ gives an
exponential bound. A uniform bound of this order for representative
families of the two residual actions would give an exponential bound
for the sphere count. The proof does not establish that hypothesis.

## A determinant on the remaining darts

In a subfamily maintain a common set $W\subseteq\Omega$ and the
following three conditions.

1. Every $C_p$ preserves $W$.
2. The image $pW=W_0$ is common to the subfamily.
3. Each $C_p$-pair outside $W$ either occurs throughout the subfamily
   or has at least one endpoint $i$ with $p(i)$ fixed throughout the
   subfamily.

Initially $W=\Omega$. For any two members, $r$ and $\pi$ preserve $W$,
so $W$ is a union of their joint orbits. It need not be a union of
$T$- or $R$-cycles.

Write $m=|W|$. On the current subfamily form the matrix
$$
 K(p,q)=\prod_{w\in\mathcal L}\ \prod_{\ell\in\mathcal P}
    \det\big(I-\zeta_\ell\, w(r,\pi)|_W\big),                       \tag{4}
$$
using permutation matrices and a primitive complex $\ell$-th root
$\zeta_\ell$. Its diagonal is nonzero. A cycle of length $a$ contributes
$1-\zeta_\ell^a$. Thus $K(p,q)\ne0$ implies that all joint orbits
in $W$ were included in $H(p,q)$ and that all nontrivial cycles of
$r,\pi$ in $W$ have length at least 12.

The rank of (4) is at most $\exp(O_{\mathcal P,\mathcal L}(m))$.
Indeed $r|_W=(p|_W)^{-1}(q|_W)$ and
$\pi|_W=(C_p|_W)(C_q|_W)$ each have two factors, each factor depending
on only one index. The common image $W_0$ supplies the same intermediate
coordinate set for all products involving $r$. For any word matrix $M$,
$$
 \det(I-zM)=\sum_{k=0}^m(-z)^k\operatorname{tr}(\wedge^k M).
$$
For a word with $b$ factors of the indicated kind, expanding the trace
takes at most $\binom mk^b$ terms. Each is a product of a function of
$p$ and a function of $q$. This gives at most $2^{O_b(m)}$ such products
after summing in $k$ for a nonempty word. The empty word gives a constant.
Multiplying a fixed number of these expansions proves the rank bound.

Choose rows spanning the row space from among the rows of $K$. Their
supports cover every column since no column is zero. Thus we need at
most $\exp(O_{\mathcal P,\mathcal L}(m))$ subfamilies, each indexed by
a pivot $p$ and consisting of candidates $q$ with $K(p,q)\ne0$.
This is a bound on the number of subsets in a cover. The pivot need
not be described as an arbitrary permutation.

## Shrinking the set

For the chosen pivot $p$ and a surviving $q$ work inside $W$ and put
$$
 S=\operatorname{supp}(r|_W),\qquad U=\operatorname{supp}(\pi|_W),
 \qquad W'=U\cap S\cap C_q S.
$$
The set $U$ consists of the endpoints of the changed matching edges.
It is invariant under both $C$ and $C_q$. The new set $W'$ consists
of the changed $C_q$-pairs with **both** endpoints moved by $r$.

Within this pivot's support, group the $q$ by the subsets $S,U,W'$ of
$W$ and $qW'$ of $W_0$. These four bitmaps have at most $2^{4m}$
possibilities. In each group $W'$ satisfies the three conditions.
Indeed it is $C_q$-invariant and its image was recorded. Outside
$W$ the previous conclusions persist. In $W$ all pairs off $U$ are
the pivot's pairs for every member of the group. Each pair in
$U\setminus W'$ has an endpoint off $S$, where every member agrees
with the pivot.

To estimate the new size let $k=|CS\setminus S|$. If $i\notin S$
then $C_q i=r^{-1}Ci$, so $i\in U$ exactly when $Ci\in S$. Hence
$|U\setminus S|=k$. No changed $C_q$-pair has both endpoints outside
$S$. Exactly $k$ of its changed pairs cross from $S$ to its complement.
Writing $|W'|=2d$, we have
$$
 d=|U|/2-k.
$$
Let $c_*(a)$ count the nontrivial cycles of a permutation inside $W$
and let $o$ count joint orbits on $S\cup CS$. This union of size
$|S|+k$ contains all the movement of $A,B$ in $W$. Summing (2) gives
$$
 \begin{aligned}
 \sum_{J\subseteq W}\gamma(J)
 &=|S|-c_*(r)+\tfrac12(|U|-c_*(\pi))-(|S|+k-o)\\
 &=d-c_*(r)-\tfrac12c_*(\pi)+o .
 \end{aligned}                                                     \tag{5}
$$
Here $B$ has the same cycle counts on $W$ as $r$ because $C$ preserves
$W$. The left hand side is at most $h$ on the selected support. Thus
$$
 |W'|\le 2h+2c_*(r)+c_*(\pi)\le 2h+m/4.
$$
While $m>4h$ this is at most $3m/4$. The logarithmic cost of the pivot
cover and the four bitmaps is $O_{\mathcal P,\mathcal L}(m)$ per stage.
The sum of the successive $m$ along any branch is at most $4n$.

## Terminal recovery without component roots

When $m\le 4h$, prescribe the matching on $W$, at a cost of at most
$(4h-1)!!$ choices. Take any two remaining candidates $p,q$ and set
$x_i=[p(i)\ne q(i)]$. This is constant on $R$-cycles. We claim
$$
              x_i+x_{C_pi}=[C_p i\ne C_q i]\quad\text{in }\mathbb F_2 .
$$
On a common pair the two endpoints are either both fixed or both
moved by $r$, since $r C_q=C_p r$. On a changed $C_p$-pair at least
one endpoint is moved by the same identity. The pair lies outside $W$
and cannot be common to the subfamily. The third condition supplies
a fixed endpoint, so precisely one endpoint is moved.

The right hand side is constant on each $T$-triple since both
involutions reverse $T$. Thus $x$ satisfies (1), making it constant
on each $\langle R,C_p\rangle$-orbit. In particular the left hand side
vanishes on every pair and $C_p=C_q$. This proves (3). The alignments
themselves may differ by automorphisms of $(R_0,C_0)$. If one arrow
is prescribed into each second-action component, the same proof forces
$p=q$ since each component then has a fixed dart.

## A density version

For any fixed $0<\delta<1$, require $\mathcal P$ to contain all
primes up to $6/\delta$ as well. Replace $H$ by
$$
 \sum_J \max\big\{0,\gamma(J)-(1-\delta)|J|/2\big\}
$$
over the same selected orbits. If this sum is at most $h$, the same
argument gives a bound $\exp(O_{\delta,\mathcal P,\mathcal L}(n)+
O_\delta(h\log(2+h)))$. Indeed the surviving nontrivial cycles now
have length greater than $6/\delta$, so (5) gives
$|W'|\le (1-\delta/2)m+2h$. Stop at $m\le 8h/\delta$. Above that
threshold the contraction factor is at most $1-\delta/4$.

## A limitation for arbitrary representatives

For a prime $s$ larger than all the chosen primes, take darts
$(a,b,j)\in\mathbb Z/s\times\{0,1\}\times\mathbb Z/3$.
Use $T(a,b,j)=(a,b,j+1)$ and let $E$ pair
$(a,0,j)$ with $(a+\alpha_j,1,-j)$, where
$(\alpha_0,\alpha_1,\alpha_2)=(0,1,0)$. Put
$$
 R=TE,\quad C(a,b,j)=(-a,1-b,1-j),\quad
 r(a,b,j)=(a+1,b,j).
$$
Use $(R_0,C_0)=(R,C)$ and the two alignments $p=1,q=r$.
They satisfy the equations since $r$ commutes with $R,T$ and $C$
reverses $T$. The first action is transitive, since $T$ changes $j$,
$E$ exchanges the two shores and $R^2$ adds $\alpha_j-\alpha_{j-1}$
at $(a,0,j)$. Thus $c(R)=s+2$ and $c(T)+c(E)+c(R)=6s+2$.

For $(R,C)$ the pairs of sectors $(0,j),(1,1-j)$ in the last two
coordinates are invariant. For $j=1,2$ each pair is one $R$-cycle.
For $j=0$ the $s$ separate $R$-pairs are joined by the reflection
$a\mapsto -a$ under $C$. Hence $v=2+(s+1)/2$ and $RC$, a reflection
on each of the six sectors, has $3(s+1)$ cycles. This gives
$c(R)+c(C)+c(RC)=6s+2v$. Both actions are plane. Any $R$-constant
potential has $x_i+x_{Ci}=0$ on the two long $R$-cycles. Every
$T$-triple meets those cycles, so (1) forces that sum to vanish
everywhere. The second alignment passes the same test by conjugation.

Here $\pi=r^2$. Every comparison word is a power of $r$, so all six
joint orbits survive any of the stated word tests. Each has genus
$(s-1)/2$, giving $H=3(s-1)$. Thus the plane equalities and binary
test alone allow linear $H$ for the given representatives. This
example concerns the two permutation actions. It does not assert that
the first action comes from a tetrahedron tree or rule out choosing
better representatives.

[Executable permutation checks](verify_exterior_residual_alignments.py)
cover the genus identity, the restricted determinant expansion, the
recursive conditions and recovery in a family with several components.
