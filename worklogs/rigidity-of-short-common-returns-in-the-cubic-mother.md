# Rigidity of short common returns in the cubic mother

Use the [two actions](aligning-two-actions-on-the-same-return-in-the-cubic-mother.md)
of the index-six subgroup of $\Lambda=S_3*_{C_2}S_3$. Compose
permutations rightmost first. We have
$$
 K^2=YKZ,\quad Y^2=1,\quad W=Y^{-1}Z,\quad
 A=Z^{-1}YZ,\quad J=K^{-1}Z,\quad K=ZJ .
$$
In particular $J$ is an involution, $Z=WA$, $WJ=KZK^{-1}$ and
$$
                   JZJ=AJZ,\qquad K^2=WJZ .                   \tag{1}
$$
Assume both $\langle W,A\rangle$ and $\langle W,J\rangle$
transitive. Require every $Z$ cycle to have length two or three.
Call a name short if $W^2$ fixes it. All others are long.

**Theorem.** For $n>6$, a solution with invertible binary matrix
$$
                (T_K x)_i=x_i+x_{Ki}+x_{Zi}
$$
is determined among all numerical solutions with the stated
transitivities by $Y,Z$ and the pairs of $J$ on long names,
including fixed points there. An edge with just one long end
need never be specified. In particular **all** fixed points and
two-cycles of $W$ can be omitted from the alignment of the two
actions. Neither their permutation nor their shifts are needed.

The proof uses no cycle equality. The argument also locates the
obstruction for larger sets of cycles.

## A short name has a long partner

Let $H=A$ or $J$. The cycles of $WH$ all have length two or
three. There is a long name. Otherwise $W,H$ would be two
involutions generating a transitive action, and $\langle WH\rangle$
of index at most two in that group would have at most two orbits,
giving $n\le6$.

Suppose $x$ long, $Hx=u$ short. Write $v=Wu$. If $Hv=t$
is also short, the first two $WH$ steps from $x$ end at $v,Wt$,
both short. Hence $H Wt=W^{-1}x$. But the first three steps
from $W^{-1}x$ then end at $t,u,Wx$ in order, impossible since
$W^{-1}x\ne Wx$. Thus $Hv$ is long. The long names and their
$H$ partners are closed under $W,H$, so they exhaust the action.
In particular there are no short-to-short pairs or fixed short
names in either involution.

## A difference forces a whole orbit of K

Here is a version that works beyond short names. Suppose $U$ is
any union of $W$-cycles with $AU\cap U=JU\cap U=\varnothing$.
Suppose $J'$ is another solution with $J'U\cap U=\varnothing$
and the same restriction to pairs wholly outside $U$.
Include fixed points in this restriction. Both send $U$ onto
the same set $C$ outside it.

In fact $JW^{-1}J$ on $C$ can be read from this information.
For $x\in C$, put $y=JW^{-1}Jx\in C$. The $WJ$ cycle runs
$y\to Jx\to Wx$. If $Wx\in C$, this must be a two-cycle since
two successive names in $C$ are impossible ($WJ$ sends $C$
into $U$). Thus $y=Wx$. Otherwise $y=WJWx$ and the middle
$J$ step is known. This proves the assertion for both solutions.

Let $L\subseteq U$ be the names where $J$ changes. Agreement
at a name of $U$ implies agreement at its $W^{-1}$ successor
by the recovered permutation on $C$. Thus $L$ is $W$-invariant.
The full difference support is
$$
        S=L\sqcup V,\qquad V=JL=J'L .
$$
Suppose it is nonempty. Write $h=\mathbf 1_L$ and
$x=\mathbf 1_S$, so $x_i=h_i+h_{Ji}$ over $\mathbb F_2$.

In the three positions $i,ZJi,Zi$ no row has just one member
of $S$, counting occurrences. Indeed, in $J Z J i=A J Z i$
any two agreeing arrows force the third. If just $Ji$ were
changed, the value $J Z J i$ would be unchanged and its
preimage $ZJi$ under $J'$ would still be $ZJi$, impossible.
The other cases are immediate. Thus $(T_K x)_i=1$ precisely
for rows with all three occurrences in $S$. Call these rows
full. At least one exists by invertibility.

Full rows are paired by $J$ since $x_i=x_{Ji}$. They occur an
even number of times on every $Z$ cycle. In fact in the sum
of $T_K x$ around that cycle the $i,Zi$ terms cancel, and
$$
                x_{Ki}=h_{Ki}+h_{KZi}
$$
by $WJK=KZ$. These terms also sum to zero.

In a full pair choose $i\in L$. Now $Zi=WAi$ lies outside
$U$, so $Zi\in V$. Hence $JZJi=AJZi$ is outside $U$ as
$JZi\in L$. This forces $ZJi=Ki\in L$. Every $Z$ cycle
contains at most one name of $L$, since $ZL\cap L$ is empty
and the length is at most three. On the cycle through $Ji$,
any full name in $V$ must immediately precede a name of $L$,
by the same argument. Thus $Ji$ is the only such name in $V$.
Even parity forces $Ki$ itself to be full. Iterating proves
that **a whole $K$ cycle consists of full names in $L$**.

In particular, for an independent set of cycles $U$ as above,
the alignment outside $U$ suffices whenever $U$ contains no
whole $K$ cycle. This criterion allows any lengths in $U$.

## The remaining orbit on short names

Take $U$ to consist of all short names and let $t_i$ be the
cycle just found, with $Kt_i=t_{i+1}$ and indices modulo its
length $m$. Use the following long names,
$$
 b_i=A t_i,\qquad d_i=J t_i=A W t_{i+1},\qquad
 v_i=J W t_i .
$$
The formula for $d_i$ follows from $Z d_i=t_{i+1}$ and
$W^2 t_{i+1}=t_{i+1}$. We have $d_i,v_i\in V$. By (1)
$$
                 W b_i=Z t_i=v_{i+2}.
$$

In the $WJ$ cycles we have $v_{i+2}\to t_{i+2}\to W d_{i+2}$.
Thus either $b_i=d_{i+2}$ or $J b_i=W d_{i+2}$ is long.
In the latter case $b_i\notin S$ since $J$ takes $V$ into
the short names. Equivalently
$$
       b_i\in S\iff b_i=d_{i+2}\iff W t_i=t_{i+3}.           \tag{2}
$$
This also says $b_i\in S$ exactly when $W t_i$ lies anywhere
in the displayed $K$ cycle, by the formula for the $d$'s.

Suppose $b_i,b_{i+3}\notin S$. Then $Z b_i=W t_i\in L$,
so the no-singleton rule forces $Z J b_i\in S$. But a $Z$
cycle runs
$$
                  b_{i+3}\to W t_{i+3}\to W d_{i+2}=J b_i.
$$
It cannot have length three, since then $ZJ b_i=b_{i+3}\notin S$.
Thus
$$
        b_i,b_{i+3}\notin S\quad\Longrightarrow\quad
                   J b_i=W d_{i+2}=b_{i+3}.                \tag{3}
$$

If some $b_i\in S$, then $W t_i=t_{i+3}$, so $W t_{i+3}=t_i$.
By (2) $b_{i+3}\in S$ and $m$ divides six. Now
$$
                 W b_{i+1}=v_{i+3}=d_i,\qquad
                 W b_{i+4}=v_i=d_{i+3}.
$$
If $b_{i+1}\in S$, then $b_{i+4}\in S$ too, and (2) gives
$d_i=b_{i+4}, d_{i+3}=b_{i+1}$. This would make $b_{i+1}$
short. Otherwise both are outside $S$ and (3) gives
$W d_{i+3}=b_{i+4}$, making $b_{i+4}$ short. This excludes
the case.

Consequently (3) holds for all $i$. Since $J^2=1$, again $m$
divides six. The five lists
$$
              t_i,\qquad W t_i,\qquad b_i,\qquad d_i,\qquad v_i
$$
are closed together under $J$ and $Z$. For $J$ this follows
from their definitions and (3). For $Z$ the cycles are
$(b_i,W t_i)$ and $(d_i,t_{i+1},v_{i+3})$. Indeed $v_{i+3}$
cannot be $d_i$, since $W t_{i+3}$ lies outside the $t$ list.
As $\langle J,Z\rangle=\langle K,Z\rangle$ is transitive,
these lists exhaust the names. Also
$W b_i=v_{i+2}$, $W d_i=b_{i+1}$ and $W v_i=d_i$. For the
last equality use $WJ=KZK^{-1}$ on $W t_i$, whose preimage
under $K$ is $b_{i-3}$. If $3\mid m$, colour $t_i,W t_i,d_i,v_i$
by $i$ modulo three and $b_i$ by $i+2$. Both $W,J$ preserve
this nonconstant colouring, a contradiction.

It remains that $m=1$ or $2$. The second solution agrees on
all the $b_i$ arrows. Applying (1) at $b_i$ shows
$J' W t_{i+3}=A J' W t_i$. In particular $J'W t_i\in V$
and its $A$ partner is also in $V$. This rules out all $d_j$,
whose $A$ partners are short. Hence $J't_i=d_{\rho i}$ for a
permutation $\rho$, and $J'W t_i=v_{\rho i}$ by agreement of
$JW^{-1}J$ on $V$. Write $\rho i=i+a$ modulo $m$. Applying (1)
at $t_i$ for $J'$ gives $d_{i+2a+1}=d_{i+1-a}$, so $3a=0$
modulo $m$. Thus $a=0$, contrary to $t_i\in L$. This proves
the theorem.

## Count

Use the [universal involution reduction](an-involution-and-short-cycles-in-the-universal-twisted-square.md)
before adding any exceptional cycles to force the symmetric group.
It has exactly the required $Z$ lengths. For prescribed transitive
coefficients with $c(Y)+c(Z)+c(W)=n+2$ the number of passing
extensions satisfies
$$
              \#K\ \le\ C^n\prod_{\ell\ge3}m_\ell! ,         \tag{4}
$$
where $m_\ell$ counts the $\ell$-cycles of $W$. Indeed the
[common return reduction](aligning-two-actions-on-the-same-return-in-the-cubic-mother.md#counting-actual-cycle-permutations)
charges at most exponentially many second action types and
offset lists. Matching only long cycles then supplies exactly
the required long-to-long pairs. The bounded sizes $n\le6$
are absorbed into $C$. Thus short cycles can have arbitrary
multiplicities even in the exponential range
$\sum_{\ell\ge3} m_\ell\log(1+m_\ell)=O(n)$.

There is a version for *any* union $U$ of cycles independent
in both actions. Suppose it contains no whole $K$ orbit.
Mark its two lists of cycles by bitmaps and use in (4) only
the multiplicities of the cycles **outside** $U$, now including
any short ones outside it. The first part of the proof gives
the required uniqueness. The choice of $U$ can depend on the
extension. For instance any such sets leaving
$O(n/\log(2n))$ cycles outside suffice for an exponential count.
There is no claim that these sets always exist.

[Checks of the short-name rules and orbit argument](verify_short_common_returns.py)
