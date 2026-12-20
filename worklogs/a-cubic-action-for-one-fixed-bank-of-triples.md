# A cubic action for one fixed bank of triples

Consider the [commuting-register action](commuting-permutations-and-signed-packets-in-the-braid-mother.md)
on the full order
$$
                 C:\ A_i\to B_i\to D_i\to A_{S i}
$$
where $S$ is a full cycle on $m$ indices. Write $k+1=3l$ and
$L=S^l$, so $\sigma=C^{k+1}$ acts by $L$ on each bank.
Let
$$
             R=U^{-1}:\ A_i\to D_{p i},\quad
                       D_i\to B_{q i},\quad B_i\to A_{r i}.
$$
Products act rightmost first. Require $rqp=1$ and assume
$\Delta=C^{-1}\sigma R\sigma^{-1}R$ fixes $A$ pointwise.
There is **no** requirement that it fix $B$ as in the
[two fixed banks](the-braid-equation-for-cyclic-triple-returns.md).

## Parametrization on $m$ indices

Choose permutations $T,N$ satisfying
$$
       Y=L^{-1} T L T^{-1} L,\qquad N^2=L N Y .               \tag{1}
$$
Thus for fixed $L,T$ one has a cubic mother equation with
specified coefficients. Define
$$
 \begin{aligned}
 f&=L^{-1}N,\qquad u=L^{-2}N,\qquad v=L u L^{-1},\\
 p&=T^{-1}v^{-1}u,\qquad q=u p^{-1},\qquad r=u^{-1},\\
 Q&=T^{-1}v^{-1}u v u^{-1},\qquad V=S^{-1}T .
 \end{aligned}                                               \tag{2}
$$
Then $\Delta$ acts by $1,Q,V$ on $A,B,D$ respectively.
Every input above is obtained uniquely in this way. The exact
numerical tests for the commuting-register transfer are
$$
       S^{-1}u^{-1}p u p^{-1}\text{ full},\qquad
                         c(Q)+c(V)=m+1.                     \tag{3}
$$

Indeed, use a prime for conjugation by $L$ on the left.
The three actions of $\Delta$ are $q'p,p'r,S^{-1}r'q$.
Set $u=qp$ and $f=L u$. The condition $q'p=1$ is equivalent
to $p^{-1}L p=f$, also to $p'=p v$. Putting $T=r'q=v^{-1}u p^{-1}$
now gives (2). Substitute $p=T^{-1}v^{-1}u$ in $p^{-1}L p=f$.
The successive equivalent equations are
$$
 T L T^{-1}=v^{-1}u f u^{-1}v
             =L f^{-1} L^{-1} f L f L^{-1},\qquad
 f L f=L f Y,\qquad (L f)^2=L(L f)Y .
$$
This proves both directions of (1). The permutation
$F=C^{-1}\sigma R\sigma^{-1}$ is conjugate to $C^{-1}R$,
whose first return to $A$ is $q S^{-1}r p$. Conjugate this
by $q^{-1}$ on the left to get the first test in (3).
Since $R$ consists of $m$ triples the second test gives
$c(R)+c(\Delta)=3m+1$.

## Exact group and a rank test

Write
$$
    X=u^{-1} Q u,\qquad Z=u p^{-1} V p u^{-1}.
$$
Use labels $x_i,z_i$ constant on $X,Z$ cycles respectively.
The entire group before the last word is
$$
               x_i z_{f i} x_{L f i}
                   =z_{u i} x_{f i} z_{f^2 i}.               \tag{4}
$$
To apply the primitive relation, recover the labels
$$
        d_{B_{u i}}=x_i,\qquad d_{D_{p u^{-1} i}}=z_i,\qquad
                      d_{A_i}=a_i=x_i z_{f i}x_{L i}^{-1}.
$$
At one site $j$ append
$$
 \left(\prod_{h=0}^{k-1}d_{R^{-1} C^{-h}j}
                                  d_{C^{-h-1}j}^{-1}\right)
                         d_{R^{-1} C^{-k}j}=1
$$
in increasing $h$. With (3) and triviality of this presentation
the transfer costs $108m+8k+4$ tetrahedra. For fixed $S,l$ the
number of passing named $(T,N)$ is bounded by
$48(3m)6^{9m} S_{108m+8k+4}$, since numbering $C$ from $A_0$
recovers $R$ and hence both permutations.

To check the equations use $\tau=F\sigma$.
The products $d_j d_{\tau j}$ at $A_i,D_{p i},B_{u i}$ are
$$
                a_i x_{L i},\qquad z_{u i}a_{f i},\qquad
                            x_i z_{f i} .
$$
For the first, $L p i=Q u L i$ and the $B$ labels are
$Q$-constant. For the last, $S^{-1}L i=V T^{-1} L i$
and $T^{-1}L i=p u^{-1}f i$. Equating the three products
and eliminating $a_i$ gives exactly (4).

For matrices only, use the **pullback** notation $([g]w)_i=w_{g i}$, so $[g h]=[h][g]$. Set
$$
                          K=[f]+[L]^{-1}-I .
$$
On abelianization the equations (4) read
$$
                           K^\top x=K z .                     \tag{5}
$$
Indeed, moving the $x$ terms to the left and the $z$ terms
to the right gives (5) multiplied on the left by $[f]$.
By (3) there are $m+1$ independent column variables before
imposing these $m$ linear equations. If any one more word kills
the group, (5) must have row rank $m$ over every field, with
the indicated restrictions to $X,Z$ cycles. In particular
$$
                       \ker K\cap\ker K^\top=0                \tag{6}
$$
even on the unrestricted $m$-dimensional space. A common kernel
vector would annihilate all columns on the left and right.

## A quotient test for every choice of coefficients

On every orbit of $\langle L,N\rangle$ the smallest invariant
equivalence relation imposing
$$
                 L^2=N^3=L N L^{-1} N=1
$$
must collapse the whole orbit. This uses only (6).
When $L N L^{-1}=N^2$ already holds, the first two relators
suffice.

Here are the details for the three-relator test. The quotient
acts through $S_3$ and its functions pull back compatibly with
$K$ and $K^\top$, since transposes of permutation operators use
the inverse permutations. In this quotient $L$ and $f=L^{-1}N$
are involutions, so the two matrices agree. On a transitive
two-site quotient $N=1$ and $L$ interchanges the sites. The
vector $(1,-1)$ is in the kernel of $2[L]-I$ over $\mathbb F_3$.
On three sites take $N=(0\,1\,2)$ and $L=(1\,2)$. Then
$K[L]=[N]+I-[L]$ kills $(1,0,-1)$ over $\mathbb Q$. A transitive
action on six sites is regular and has a three-site quotient.
This proves the test.

## The reflection choice

Suppose $T$ is a reflection of $S$, meaning $T i=a-i$ when
$S i=i+1$ on $\mathbb Z/m$. If the group can be killed by one
more word then **$N=1$ and $L$ has odd order**. In particular
the possible high multiplicity of roots in this specialization
does not supply an unbounded rate.

Indeed $Y=L^{-1}$ and $L N L^{-1}=N^2$. Thus $N$ has odd order,
so all powers with denominator a power of two make sense modulo
that order. Direct substitution in (2) gives
$$
       v=L^{-2}N^2,\quad p=T N^{-1},\quad
             Q=T B,\qquad B=N^{-3/4}.
$$
Here $B$ denotes a permutation on indices. Its cycles are the
$N^3$ cycles. For every $\langle L,N\rangle$ orbit the subgroup
$\langle L^2,B\rangle$ is normal, since
$N L^2 N^{-1}=N^{-3}L^2$ and $L B L^{-1}=B^2$. By the quotient
test this subgroup must be transitive on that orbit. Hence $L^2$
is transitive on its $B$ cycles, and $L$ acts as a single cycle
of odd length on them. Each such orbit has odd size, since
the $B$ cycles have equal odd sizes there. All cycles of $L$
have the same length $d$ because $L$ is a power of $S$.
Thus $d$ is odd. If $d=1$, the equation $N=N^2$ suffices.

For $d>1$ there is no $B$ cycle preserved by $L$. Otherwise
$L$ preserves its containing $N$ cycle and acts on it in cyclic
coordinates by $j\mapsto 2j+c$. This map has a fixed point,
which is impossible. Hence each $L$ orbit of $B$ cycles has
odd length at least three.

As $T$ and $S^{-1}T$ are successive reflections, their cycle
counts sum to $m+1$, so (3) gives $c(TB)=c(T)$. Let $o$ be
the number of joint orbits of $T,B$ and $e$ the number of
fixed sites of $T$. The permutation cycle inequality gives
$$
           c(T)+c(B)+c(T B)\le m+2o,\qquad e\le 2o-c(B).
$$
If an orbit contains $j$ cycles of $B$ it contributes $2-j$
to $2o-c(B)$. A single cycle needs at least one fixed site
of $T$ by odd size. Consequently equality holds throughout,
each orbit contains one or two cycles, and each two-cycle
orbit has no fixed site of $T$. The cycle inequality is also
an equality on every joint orbit separately.

In fact $T$ permutes whole $B$ cycles. If the image of a cycle
$A$ met two cycles $A_1,A_2$, then $T L^j A$ would meet
$L^{-j}A_1,L^{-j}A_2$. Its joint orbit contains only two cycles.
Thus $L^{2j}A$ belongs to $\{A_1,A_2\}$ for every $j$, contradicting
the length at least three. When $T$ exchanges two cycles, $T B$
exchanges them too. Equality on that joint orbit gives half as
many $T B$ cycles as sites. All lengths are even, so $(T B)^2=1$
there and $T B T=B^{-1}$.

Finally $T$ reverses the $L$ order on $B$ cycles. On each such
odd order it either moves the whole order elsewhere or fixes
exactly one cycle as a set. Choose adjacent $A,L A$ both
exchanged by $T$. At $i\in A$,
$$
      B^{-1} L i=T B T L i=T L^{-1} B^2 T i
                    = L T B^2 T i=L B^{-2}i .
$$
Since $L^{-1}B^{-1}L=B^{-1/2}$ this forces $B^3i=i$. All the
$B$ cycles in that $L$ order have the same size, so $B^3=1$
everywhere. Hence $N^9=1$. Conjugation by $L^d$ gives
$N=N^{2^d}$, and $2^d-1$ is coprime to three for odd $d$.
This proves the assertion.

[Checks of the permutation identities, elimination and rank tests](verify_one_fixed_triple_bank.py)
