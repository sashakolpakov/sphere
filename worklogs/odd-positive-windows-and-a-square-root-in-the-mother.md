# A square root and variable odd cycles in the positive mother

All products act rightmost first. On $d$ names take $D,J$ with
$J$ having only odd cycles of lengths $2k_i-1\ge 3$. Use $k_i$ for
the parameter of the cycle through $i$. Put
$$
              L=D^{-1}J,\qquad M=DJ,\qquad H=D^2 .
$$
Require
$$
        \langle D,J\rangle\text{ transitive},\qquad
                    cL+cM+cH=d+2.                                   \tag{1}
$$
On letters $z_i$ use the abbreviations $u_i=z_i z_{D^{-1}i}$.
Require triviality of the group
$$
 u_{Ji}=z_i^{-1}u_i z_i,\qquad
       z_i z_{Ji}\cdots z_{J^{2k_i-2}i}=u_i^{k_i}.                  \tag{2}
$$
Only one instance of the second relation per $J$ cycle is needed,
by conjugation using the first.

Write $n=\sum_i(2k_i+1)$. At fixed $n$, the number of simultaneous
classes passing these tests is at most $48\cdot 2^n S_{30n}$.
A superexponential family gives the desired lower bound. There is a
square-root formulation with an additional permutation forced by
integral rank, described below.

## Two positive words per name

Set $R=J^2$, $S=JD$. Use letters $x_i,y_i$ and positive cyclic
words
$$
 (x_i x_{Ri}\cdots x_{R^{k_i-1} i})\,y_i,\qquad
 (x_{S i}x_{R S i}\cdots x_{R^{k_{Di}-2} S i})\,y_i .               \tag{3}
$$
Write $a_i,b_i$ for the parenthesized parts. Elimination gives
$a_i=b_i$. In this group define $z_i=a_i$ and let $u_i$ be
the product starting at $x_i$ around its $R$ cycle. We have
$R^{k_i}=J$ on this cycle, so
$u_{Ji}=z_i^{-1}u_i z_i$, and the product of $z$ around that $J$
cycle is $u_i^{k_i}$. Also $b_i z_{Di}=u_{S i}$ by concatenation,
since $R^{k_{Di}-1}S i=D i$. Thus
$z_i z_{Di}=z_{Di}^{-1}u_{Di}z_{Di}$, giving the required
abbreviation in (2).

Conversely put
$$
 x_i=u_i^{-1}z_i z_{Ji}=z_{D^{-1}i}^{-1}z_{Ji}.
$$
This recovers the original $x_i$ in (3), because concatenating
$z_i z_{Ji}$ reads a full $R$ cycle and one more $x_i$.
Starting from (2), multiplication of $r$ consecutive $x$ letters
along $R$ gives
$$
          u_i^{-r}\,z_i z_{Ji}\cdots z_{J^{2r-1}i}
$$
by the conjugation relations. At $r=k_i$ this is $z_i$, and at
$r=2k_i-1$ it is $u_i$. Hence $b_i=z_i$ follows from
$b_i z_{Di}=u_{S i}$. These substitutions are mutually inverse.

## The positive commutator

Let $q$ advance the words in (3). For each $x_i$ name its positions
in the first and second families $A_{j,i}$ and $B_{j,i}$, respectively,
where $j$ is the zero-based position within the parenthesis. These
exist exactly once for $0\le j<k_i$ and $0\le j<k_i-1$, respectively.
Write $U_i,V_i$ for the corresponding two occurrences of $y_i$.
Let $p$ swap $U_i,V_i$ and rotate each list
$$
        A_{0,i}, B_{0,i}, A_{1,i}, B_{1,i},\ldots,A_{k_i-1,i}.
$$
Thus $cp=cq=2d$ on $n$ sites. These two permutations are jointly
transitive since the $x$ names at $i,Ri,S i$ are connected via the
two words and the $y_i$ positions. Here $R$ generates $J$ on each
cycle.

Write $A_{*,i}=A_{k_i-1,i}$ and $B_{*,i}=B_{k_i-2,i}$. Following
the four steps of $p q^{-1}p^{-1}q$ gives
$$
\begin{array}{ll}
 A_{*,i}\longmapsto A_{*,J^{-2}D J i},&
 V_i\longmapsto V_{S i},\\
 U_i\longmapsto B_{*,J^{-2}i},&
 B_{*,i}\longmapsto A_{0,J^{-1}D^{-1}J^2 i},\\
 A_{0,i}\longmapsto U_{L i}.
\end{array}
$$
All other sites are fixed. In particular the first return on $U$
is $D^{-2}$. On $A_*$ the permutation is conjugate to $L^{-1}$
and on $V$ it is conjugate to $M$. Hence the commutator has
$n-5d+cL+cM+cH=n+2-4d$ cycles by (1).

Apply the [positive commutator theorem in the Nielsen mother](an-exact-commutator-test-for-positive-returns-in-the-nielsen-mother.md)
with $t=q,\ v=p$. Its commutator is the inverse of the one just
computed, and the positive words are (3). This gives at most
$48 S_{30n}$ simultaneous classes of the resulting pairs. The
$p$ transpositions identify the $y$ letters. Mark the $U$ site
of each in one bit. The $x$ letter at $qU_i$ is indexed by $i$,
the one at $q^2 U_i$ by $Ri$ and that at $qV_i$ by $Si$.
Thus $R,S$ and then $J,D$ are recovered up to renaming, since
$J$ is the unique square root of $R$ preserving every $R$ cycle.
This proves the count.

## Two consequences of rank

First, $\langle L,M\rangle$ is transitive. Work additively over
the binary field and write $w_i=a_i-b_i$ for the rows in the $x$
letters. They are independent by triviality. For every function $f$
constant on $L,M$ orbits,
$$
           \sum_i f_i w_i=\sum_i f_i x_i
                     =\sum_i f_{J^{-1}i}w_i.
$$
For the first equality, $b_{Li}$ is the tail of $a_i$ after its first
letter, since $S L=R$. For the second, $b_i$ is $a_{S i}$ without
the last letter and $f_{J^{-1}i}$ is constant on $S$ cycles since
$J^{-1} S J=M$. The last letter in $a_i$ is $x_{J^{-1}i}$.
Independence now gives $f_i=f_{J^{-1}i}$, so $f$ is constant by (1).

Thus $(L,M)$ is a connected plane pair by (1), with
$M L^{-1}=H$. Up to simultaneous naming these two permutations cost
only exponentially many choices, by the plane map code for rotations
$L,M^{-1}$. The remaining choices are among square roots $D$ of $H$,
with $J=DL$. In particular an unbounded rate requires freedom to
pair cycles of $H$.

Second, triviality forces a further permutation $\pi$ on the $J$
cycles. Let $B$ have the indicator columns of those cycles and
$K$ be diagonal with their parameters $k$. Let $Tz$ denote the
vector with entry $z_{D^{-1}i}$ at $i$. Abelianizing (2) makes $u$
constant on each $J$ cycle. Retaining one variable per such cycle
gives a square unimodular matrix
$$
      A=\begin{pmatrix}I+T&-B\\-B^\top&K\end{pmatrix}.
$$
Solve $A(z,u)^\top=(0,v)^\top$ in block notation. Then
$$
 u=(I+\pi)v.                                                       \tag{4}
$$
Indeed $(I+T)z=Bu$ and $B^\top z=Ku-v$ give
$$
  u^\top(2K-I)u=\|(I+T)z\|^2=2z^\top(I+T)z=2u^\top(Ku-v).
$$
Thus $v\mapsto u-v$ preserves Euclidean norm and is integral.
It fixes the all-ones vector by the solution $z=\mathbf1$,
$u=2\mathbf1$ at $v=\mathbf1$. Hence it is a permutation.

Over any field $-B^\top$ identifies $\ker(I+T)$ with
$\ker(I+\pi)$. For $z$ in the first kernel the system with $u=0$
gives $v=-B^\top z$. Conversely by (4) every $v$ in the second
kernel arises this way, uniquely by invertibility of $A$.
The real and binary dimensions therefore give
$$
        e(\pi)=e(D),\qquad c\pi=cD,
$$
where $e$ counts even cycles. In particular $cH=cD+e(D)\le cJ$,
and the number of paired $H$ cycles, counted in pairs, is
$e(D)\le cJ/2$. For each even $D$ cycle its vector of alternating
signs, summed separately on the $J$ cycles, must change sign under
$\pi$. For each $D$ cycle its vector of counts on the $J$ cycles
modulo two must be fixed by $\pi$. In each test these projected
vectors are linearly independent.

[Checks of the return lists, group substitutions and forced permutation](verify_odd_positive_windows.py).
