# A single permutation and a Nielsen automorphism in the flag mother

There is a version of the sphere growth problem with **one free
permutation on two rows**. The constraints are one cycle count and
one group test. In the group test even the permutation of a fixed
free basis suffices, with no signs or words to specify.

On names $u_i,v_i$ for $1\le i\le m$ let $N$ be the fixed free
group automorphism $u_i\mapsto u_i v_i,\ v_i\mapsto v_i$.
Take any permutation $\rho$ of the $2m$ names. Require that every
cycle use both rows and that joining $u_i,v_i$ as well as following
$\rho$ connects all the names. Let $\tau,\nu$ be its first returns
on the $u$ and $v$ rows, using their indices. Define
$$
     A(u_i)=v_i,\qquad A(v_i)=u_{\nu\tau i}.
$$
Count those $\rho$ satisfying
$$
 \begin{split}
            c(\rho)+c(A\rho^{-1})&=m+2,                       \tag{1}\\
 \langle u_i,v_i\mid \rho(u_i)=u_i v_i,\ \rho(v_i)=v_i\rangle
                   &=1.                                     \tag{2}
 \end{split}
$$
Here $c$ includes fixed points. In (2) the symbol $\rho(u_i)$
is just one of the $2m$ generators.

Let $r_m$ count the answers up to simultaneous renaming of the
$m$ indices. There is an absolute $K$ with
$$
        r_m\le48 S_{30m},\qquad
        S_n\le K^n\max_{360n\le m<420n} r_m .                 \tag{3}
$$
The forward construction uses the three-block action of the
free colour kernel in $\Gamma=A_4*_{C_3}S_3$.
In particular an unbounded value of $\log r_m/m$ suffices
for the desired lower bound.

## Reading the group and the numerical equality

Use the [five-site paths](five-site-alternating-paths-are-universal-for-the-matching-equation.md)
with roles $0,\ldots,4$ on each index. In path coordinates set
$$
 B=(0\,1)(2\,3),\qquad Y=(1\,2)(3\,4),\qquad
 V=BYB=(0\,3)(2\,4).
$$
Index the two ordered $B$ pairs by $u,v$ in the displayed order,
and independently the two ordered $V$ pairs by $u,v$. Map the
$B$ pair named $\rho(e)$ to the $V$ pair named $e$ by $Z$,
preserving the orders within the pairs. Set $Z(4_i)=1_{\theta i}$
for any permutation $\theta$ for now. This gives $ZBZ^{-1}=BYB$.

Use the [signed pair presentation](an-involution-and-short-cycles-in-the-universal-twisted-square.md)
with values $u_i,u_i^{-1},v_i,v_i^{-1},1$ in role order.
The quotient of endpoint values on a $V$ pair is $u_i v_i$ or
$v_i$, giving precisely (2), independently of $\theta$.

The first entries of the $B$ pairs are also the first entries of
the $V$ pairs, so $Z$ acts on those by $\rho^{-1}$. On the other
entries take first return to roles 1 and 3. The return permutation
is $A_\theta\rho^{-1}$ where $A_\theta(u_i)=v_i$,
$A_\theta(v_i)=u_{\theta i}$. Consequently
$$
                c(Z)=c(\rho)+c(A_\theta\rho^{-1}).
$$

To read $YZ$, start at $2_i$. On first entries follow $\rho^{-1}$
until next meeting a $v$ name. Each intervening $u$ gives role 0
and the next $v$ gives role $1_{\nu^{-1}i}$. Now on second
entries follow $\rho^{-1}$ from that $u$ name until reaching
another $u$. Each intervening $v$ gives role 3, then the $u$
gives role $4_{\tau^{-1}\nu^{-1}i}$. The next step returns to
role 2 via $\theta$. Since each $\rho$ cycle uses both rows,
all circuits meet role 2. Hence
$$
                c(YZ)=c(\theta\tau^{-1}\nu^{-1}).
$$
Taking $\theta=\nu\tau$ gives $m$ cycles, and $c(Y)=3m$.
Thus (1) gives the common-prefix equality on $5m$ names.

For connectivity, $Y,B,Z$ together act transitively by the
assumed connectedness of the names. Triviality in (2) forces
$B$ to preserve the orbits of $Y,Z$ by the [orbit calculation
in the twisted square](a-twisted-square-in-the-three-block-mother-action.md#lifting-the-equation),
applied to $D=BZ$. Thus $Y,Z$ themselves are transitive.
They have a common full cycle and produce a passing sphere action
on $30m$ tetrahedra. In fact the chosen value of $\theta$ is
optimal. Returning from any other $\theta$ to $\nu\tau$ by a
shortest sequence of transpositions increases the $YZ$ count
by one per step and reduces the $Z$ count by at most one per
step. Transitivity for every $\theta$ bounds the total by
$5m+2$. If any $\theta$ works, this canonical one does.

From $B,Y$ one reads each path starting at the unique $Y$ fixed
point. Thus the roles are intrinsic, and $Z$ recovers $\rho$
up to the common renaming. Each unmarked sphere supplies at
most 48 readings up to simultaneous conjugacy in the three-block
construction. This proves the first inequality of (3).

## Why even alternating permutations suffice for universality

Start with $D^2=Y_0 D Z_0$ from the
[pure square theorem](universality-of-the-pure-twisted-square-in-the-flag-mother.md).
Put $p=D,\ q=Z_0D^{-1}$. Define
$$
         \rho(u_i)=v_{q i},\qquad \rho(v_i)=u_{p i}.
$$
Then $\tau=pq,\ \nu=qp=Z_0$ and $Y_0=pq^{-1}p^{-1}$.
In (2) eliminate $u_i=v_{p^{-1}i}$. The remaining equations are
$v_j v_{p j}=v_{q p j}$, precisely the old group. Also
$$
 c(\rho)=c(Z_0),\qquad
 c(A\rho^{-1})=c(q)+c(q p^2 q p^{-1})
               =c(Y_0)+c(Y_0^{-1} Z_0).
$$
The last products in the two expressions differ by cyclic
rearrangement. So (1) follows from transitivity and the two
prefixes. The connectedness assumption follows since $p,q$
generate a group containing $Y_0,Z_0$. For one fixed pair of
prefixes at most $m$ distinct solutions can give one common
renaming class, by transitivity of that pair. The second
inequality of (3) follows upon absorbing this factor in $K^n$.

## One permutation and an arbitrary function

Follow $\rho$ from $v_i$ until its first $u$, say $u_{f(i)}$.
The $v$ relations identify $v_i=u_{f(i)}$. The $u$ relations
reduce exactly to
$$
                 u_i u_{f(i)}=u_{\tau i}.                     \tag{4}
$$
Conversely any permutation $\tau$ and any function $f$ on its
names specify all the candidates, with a linear order chosen on
each fibre. Place the list of $v_i$ with $f(i)=j$ immediately
before $u_j$ in the cycles of $\tau$. These lists can be empty.
Every $\tau$ cycle must meet the image of $f$ for (4) to be
trivial, since an untouched cycle can be given an independent
constant value, with all other values one. A pure $v$ cycle in
the original formulation would also obstruct (2) by the
dependence of its rows in abelianization. Thus the mixed cycle
requirement loses no trivial groups.

For example, if the image of $f$ has size $c(\tau)$, give each
cycle its unique image point as a starting letter. Elimination
along that cycle leaves exactly the positive cyclic word in the
letters $u_{f(i)}$ along its successive positions. In general
the arbitrary fibre orders influence only (1). This allows a
search to perform the normal-generation calculation before
choosing any of the orders.

[Checks of the permutation and group identities](verify_nielsen_permutation.py)
