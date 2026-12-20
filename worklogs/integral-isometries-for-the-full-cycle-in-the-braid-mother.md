# Integral isometries for the full cycle in the braid mother

Use $F(U,V)$ with $W=UVU(VUV)^{-1}$. Write
$$
               K=VU,\qquad T=UK .
$$
Then $U=TK^{-1},\ V=K^2T^{-1},\ W=T^2K^{-3}$.
All permutation matrices in this note act by $K e_i=e_{Ki}$,
with products rightmost first. Put
$$
       N=K+K^2,\qquad A=I+K+K^{-1},\qquad M=N-T .
$$
Thus $M$ is the **transpose** of the exponent matrix of
$$
                       x_{K i}x_{K^2 i}=x_{T i}.                 \tag{1}
$$
These are exactly the [braid mother equations](matching-cycles-of-the-braid-word-in-the-free-mother.md#derivation-of-the-two-tables)
after shifting the starting site by $K$.

## A reversible parametrization

Fix $K=(0\,1\,\ldots\,n-1)$ with $3\nmid n$.
The permutations $T$ with $|\det M|=1$ are in bijection with
**all** integral matrices $R$ satisfying
$$
       R^\top A R=A,\qquad R\mathbf{1}=\mathbf{1},\qquad
       |\det(N^\top+R)|=3 .                                    \tag{2}
$$
The inverse formulas are
$$
     R=M^{-1}A-N^\top,\qquad
     T=(I+N R)(N^\top+R)^{-1}.                                  \tag{3}
$$
In particular the displayed rational expression for $T$ is
automatically an ordinary permutation matrix. The form is
indefinite for $n\ge4$ under the coprimality assumption.

For the forward direction let $D=N^\top+R=M^{-1}A$. Use
$NN^\top=I+A$ to see that $TD=I+NR$. Expanding
$D^\top D=(I+NR)^\top(I+NR)$ gives the isometry. The constant
vector is fixed since $M\mathbf1=\mathbf1$ and
$A\mathbf1=3\mathbf1$. Finally $|\det A|=3$. Indeed
$KA=I+K+K^2$ has eigenvalue three on constants. On the
complement the product of its eigenvalues is one, since
$z\mapsto z^3$ permutes the nonidentity $n$-th roots of unity
and $1+z+z^2=(z^3-1)/(z-1)$ there. The eigenvalues of $A$
are $1+2\cos(2\pi j/n)$, giving the signature assertion.


Conversely take (2) and put $D=N^\top+R$. The same Gram
identity makes $T$ orthogonal. The lattice $D^{-1}\mathbb Z^n$
contains $\mathbb Z^n$ with index three. It contains
$\mathbf1/3$ since $D\mathbf1=3\mathbf1$. Thus it consists
exactly of integer vectors plus multiples of $\mathbf1/3$.
Since $(I+NR)\mathbf1=3\mathbf1$, the matrix $T$ is integral
and fixes $\mathbf1$. An integral orthogonal matrix fixing
$\mathbf1$ is a permutation matrix. Now $(N-T)D=A$, so that
$M$ is unimodular, proving the inverse.

## The three cycle counts

Let $f(X)=\dim_{\mathbb Q}\ker(I-X)$. Then
$$
     c(U)=f(K^3R),\qquad
     c(V)=f(R),\qquad
     c(W)=f(RK^3 R).                                            \tag{4}
$$
Indeed
$$
 \begin{aligned}
  (T-K)D &= K^2(R-K^{-3}),\\
  (T-K^2)D &= K(R-I),\\
  (T^2-K^3)D &= M(RK^3 R-I).
 \end{aligned}                                                   \tag{5}
$$
The first two follow from $TD=I+NR$. For the last use
$K^3N^\top=N$ and $TN^\top-I=MR$. Now take nullities.
In particular $R,K^3R,(RK^3R)^{-1}$ have product the
identity. Their common fixed space is exactly the constants,
since $K^3$ is full.

Equations (5) also explain the singular case. For arbitrary $K$
and invertible $M$, form $R$ by the first equation of (3).
The Gram identity and (5) still hold, but $D$ has kernel
$\ker A$ of dimension twice the number of $K$ cycles of length
divisible by three. For a left factor $B$ of $D$ in (5) the
exact nullity is
$$
 \dim\ker B=\dim\ker(BD)-\dim\ker A+
             \dim\operatorname{pr}_{\ker A}(M\ker B).
$$
Indeed $\operatorname{im}D=M^{-1}(\ker A)^\perp$. This is
the correction to (4). The coprime full cycle below avoids
the correction entirely.

## Why the full coprime cycle suffices

For $3\nmid n$, let $I_n$ count the matrices in (2) with
$$
                  f(K^3R)+f(R)+f(RK^3R)=n+2                     \tag{6}
$$
for which (1) presents the trivial group. One can additionally
require that $K^2T^{-1}$ be an involution. For an absolute $C$
and $n\ge3$ the comparisons are
$$
     I_n\le C^n S_{6n},\qquad
     S_N\le C^N\max_{\substack{360N\le n<508N\\3\nmid n}} I_n.   \tag{7}
$$
Both inequalities hold with or without the extra requirement.

For the first, (4) gives the first table equality. If its
action had several orbits, a function $h$ constant on the
orbits of $U,W$ would give the additive solution
$x_i=h_{K i}-h_i$ of (1), using $K^2=(W^{-1}U) K U$.
As $K$ is full, triviality forces transitivity.
Up to simultaneous renaming the first table has at most
exponentially many possibilities by its cycle equality.
For each representative the [three-block comparison](matching-cycles-of-the-braid-word-in-the-free-mother.md#counting-matches-rather-than-relabelled-actions)
bounds the number of roots by $48n S_{6n}$. Numbering any full
$K$ in the fixed cyclic order costs only $n$ further choices.


For the converse stop the
[full-cycle construction](one-perfect-matching-on-the-full-cubic-clock.md)
just before removing its fixed sites. Its matching is $V$ here.
The construction uses fewer than $420N+4(22N-1)$ sites and
includes consecutive $V$-fixed sites. If the size is divisible
by three, insert a single new $V$-fixed site immediately after
a $V$-fixed site $i$ along $K$. In $U=V K$ this just inserts
that site after $i$. The conjugate $Y=K V K^{-1}$ gains a
fixed point since both the old and new successors of $i$ are
fixed under the new $Y$. Hence $W=U Y^{-1}$ gains one site
within a cycle, and the cycle equality persists.

In the [signed equations](one-perfect-matching-on-the-full-cubic-clock.md#the-mother-group)
$s_j s_{K j}=s_{K V j}$ with $s_{V j}=s_j^{-1}$ and the
fixed letters one, only the tautological row at $i$ is affected
and the new row is tautological as well. Mark the inserted
site for reversal, at a cost of at most $n+1$ choices including
the option of no insertion. This proves the second comparison,
since the old recovery losses are at most exponential, and
triviality of (1) forces unimodularity.


## Which reflections keep the determinant

This parametrization also gives an exact change of one pair of
images. For a column $u$ perpendicular to $\mathbf1$ with
$d=u^\top A u\ne0$, let
$$
                   J_u=I-2u u^\top A/d.
$$
For $R,T$ as above,
$$
        \frac{\det(N^\top+J_u R)}{\det(N^\top+R)}
                      =\frac{\|Mu\|^2}{d}.                      \tag{8}
$$
Indeed the determinant lemma gives
$1-2u^\top A R D^{-1}u/d$. But $A R D^{-1}=A-N^\top M=N^\top T-I$.
Expand the ordinary squared norm to get (8).

In particular take $u=M^{-1}(e_i-e_j)$ for two distinct
names, with $e_i$ the coordinate vectors. Interchanging $i,j$
in the images of $T$ preserves unimodularity **exactly when**
$d=\pm2$. Indeed if $e=e_i-e_j$, the new presentation matrix
is $M'=M+e e^\top T$ and
$$
            \det M'/\det M=1+e^\top T u=d/2
$$
by $Nu=Tu+e$. In this case the new isometry is $J_u R$.
To see this, the inverse update gives $R'-R=-2u e^\top T D/d$.
Since $TD=I+NR$ and $MR=TN^\top-I$, we have
$M^\top T D=(N^\top T-I)D=A R$, proving the claim. Conversely
an integral $u$ perpendicular to $\mathbf1$ with $d=\pm2$
can keep (2) under reflection only if $\|Mu\|^2=2$ by (8).
Its image therefore has the form $\pm(e_i-e_j)$.

The reflection criterion governs the integral abelianization.
For the full group one may use this sufficient condition.
In the old presentation replace each right side $x_i,x_j$ by
$z x_i,z^{-1}x_j$, respectively, using one new generator $z$.
If this group is cyclic then the switched group is cyclic too.
Indeed adding $z=x_j x_i^{-1}$ yields precisely the switched
relations. Thus in this case $d=\pm2$ suffices for triviality.
The new cycle equality must still be checked.

[Checks of the integral inverse, fixed spaces and reflections](verify_full_cycle_isometries.py)
