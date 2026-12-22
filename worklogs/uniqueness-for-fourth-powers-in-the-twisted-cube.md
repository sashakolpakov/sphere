# A unique possible fourth-order root in the twisted cube

Consider the [twisted cube in the flag mother](three-letter-square-root.md)
on $m$ sites, using rightmost-first permutations,
$$
                  h^3=YhZ,\qquad
       G_h=\langle x_i\mid x_{Zi}=x_i x_{hi} x_{h^2 i}\rangle .
$$

**Theorem.** Fix any $Y,Z$. There is at most one $h$ satisfying
the numerical equation, $h^4=1$ and $|(G_h)_{\rm ab}|=2$.
This includes the required test $G_h=C_2$. It needs neither
transitivity nor a prescribed number of coefficient cycles.
Put $D=ZY^{-1}$. A candidate is possible only when $D$ is
a single odd cycle. In that case it must equal
$$
                       h=Z^{-1}D^{(m+1)/2}.                     \tag{1}
$$
For example, varying a square root by pairing many equal cycles
of $D$ never gives a second passing solution.

## A determinant bound retaining each even cycle

For a permutation $u$ write $(P_u x)_i=x_{ui}$.
Put $s=Zh$, so $s^2=D$ by $h^4=1$ and the cube equation.
Reindex the rows at $hi$ and add $x_i$ on both sides in the
additive presentation. The order of the abelianization is the
absolute determinant of
$$
        M=I+P_s-(I+P_h+P_h^2+P_h^3)
         =I+P_s-E\Lambda E^\top,                               \tag{2}
$$
with zero determinant meaning infinite order. Here $E$ has one
indicator column for each cycle $C$ of $h$, and the diagonal
entry $\lambda_C$ of $\Lambda$ is $4/|C|$.

Suppose $s$ has $b$ even cycles and $o$ odd cycles. Let $U$
have one column per even cycle, with alternating $+1,-1$ along
that cycle and zero elsewhere. Write $B=U^\top E$.
If $B$ lacks full row rank, $M$ is singular. Otherwise
$$
           |\det M|\ \ge\ 2^o\det(B\Lambda B^\top)
                            \ \ge\ 2^o (b+1).                  \tag{3}
$$
The determinant of the empty matrix is one.

Indeed, if $B^\top y=0$ for a nonzero $y$ then $Uy$ is a nonzero
kernel vector of (2). For the full row rank case let $R=I+P_s$,
$L=U^\top U$ and $U_0=UL^{-1/2}$. The columns of $U_0$ give an
orthonormal basis of $\ker R=\ker R^\top$. Let $R^+$ be the
inverse on its orthogonal complement and zero on the kernel.
On the complement the absolute determinant of $R$ is
$2^o\det L$. In fact an odd cycle contributes 2 and an even
cycle contributes its length after removing the eigenvalue zero.
These follow from the value or derivative of $x^\ell-1$ at $-1$.

Compute the determinant of
$$
         \begin{pmatrix} R & E\\ E^\top & \Lambda^{-1}\end{pmatrix}
$$
first by eliminating the last block, then instead by eliminating
$R$ on the complement. With $W=\Lambda^{-1}-E^\top R^+ E$ this gives
$$
         |\det M|
         =2^o\det\Lambda\,\left|\det
                      \begin{pmatrix}0&B\\ B^\top&W\end{pmatrix}\right|.
                                                                    \tag{4}
$$
The two occurrences of $L^{-1/2}$ from $U_0^\top E$ and its
transpose cancelled the factor $\det L$.

On the complement, $R^{-1}+R^{-\top}=I$ because
$R+R^\top=R^\top R$. Thus for $v$ in $\ker B$ we have
$$
               v^\top Wv=v^\top\Lambda^{-1}v-\tfrac12\|Ev\|^2
                           =-v^\top\Lambda^{-1}v,
$$
using $E^\top E=4\Lambda^{-1}$. Restricting $W$ to this subspace
therefore gives a negative definite symmetric part. Adding a
real skew matrix to it cannot decrease the absolute determinant.
Indeed normalize the symmetric part to $-I$ by congruence.
The skew eigenvalues occur in pairs $\pm i\alpha$, each contributing
a factor $1+\alpha^2$, with equality only for a zero skew part.

In (4) use an orthonormal basis adapted to $\ker B$ in the last
coordinates. Expanding along the first $b$ rows and columns leaves
only the compression of $W$ to $\ker B$, with absolute multiplier
$\det(BB^\top)$. Consequently replacing $W$ by $-\Lambda^{-1}$
is a lower bound. Elimination of this last block now gives the
first inequality of (3). For the second use Cauchy–Binet.
Every nonzero basis minor contributes at least one, and there
are at least $b+1$ such minors. For any one basis of $b$ columns,
each of its members can be exchanged with an outside column,
since $B\mathbf 1=0$. The $b$ replacements give distinct bases.

## The equality test

For $|\det M|=2$, $m$ must be odd. Indeed all row and column
sums of $M$ are $-2$. Its binary corank is one by the integral
determinant, so the adjugate is all ones modulo two. Its integer
row sums are $\pm1$, proving the parity. Hence $o\ge1$, and (3)
forces $b=0,o=1$. Since $s$ commutes with its square, the
centralizer of the full cycle $D$ gives (1).

For this single candidate the exact abelian test, assuming
$h^4=1$, is
$$
               E^\top\left(\sum_{j=0}^{m-1}(-1)^j P_s^j\right)E
                        = E^\top E.                              \tag{5}
$$
In fact $2R^{-1}$ is the alternating sum and equality in (3)
means precisely that $W$ is symmetric.

For a separate illustration, if both $h,s$ have type $4^a1$
and $t$ is any maximal minor of $B$ omitting one column, then
$|\det M|=2m t^2$. When $B$ has full row rank its kernel is
one dimensional, so the skew part there vanishes automatically.
The minors have equal absolute values because $B\mathbf1=0$. Their weights in Cauchy–Binet add to
$4a+1=m$. Rank deficiency makes both sides zero.

[Exact determinant and root checks](verify_twisted_cube_fourth_power.py)
