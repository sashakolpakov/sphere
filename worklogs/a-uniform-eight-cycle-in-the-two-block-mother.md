# A uniform eight-cycle in the two-block mother

Use rightmost-first products. In the [two-block mother](two-block-actions-of-one-involution-and-one-shift.md) we can impose $s^8=1$ and require every cycle of $s$ to have length eight. There is one fixed quotient on eight blocks. The simultaneous conjugacy count on the fibres reduces to **one permutation on the block indices**.

On $m$ names prescribe two involutions $U,V$ (fixed points allowed) and any $T$. Require
$$
 \langle U,V,T\rangle\text{ transitive},\qquad
 c(U)+c(V)+c(UT)+c(T^{-1}V)=2m+2.                    \tag{1}
$$
Count permutations $p$ satisfying
$$
 \begin{split}
                p T p &= V p^3 U,\\
 \langle x_i\mid x_i x_{p i} x_{p^2 i}
                      &= x_{U i}x_{T p U i}\ \ (1\le i\le m)\rangle=1 .
 \end{split}                                                    \tag{2}
$$
Let $D_m$ be the maximum for one prescribed triple. For $m\ge1$,
$$
             D_m\le 192m S_{24m},\qquad
 S_N\le C^N\max_{360N+4\le m\le420N+5}D_m.                     \tag{3}
$$
In particular a construction with unbounded $\log D_m/m$ suffices. There is also a version in which $U,V,T$ are all outputs and (2) has **no numerical equation to solve**, below.

## Coefficient action in the mother

Take
$$
 M_8=\langle s,v\mid s^8=v^2=1\rangle,\quad a=vs^{-1},
 \qquad \phi(s)=s,\quad \phi(v)=a^2va^{-2}=y .
$$
Use the two banks $0,1$ of the two-block proof, now with $4m$ names per bank. In each bank use roles $A,C,D,F$, each indexed by the same $m$ names. Within a bank put
$$
 Z=\prod_i(A_i\,C_i\,D_i\,F_i),\qquad
 Y(A_i)=A_{U i},\quad Y(D_i)=D_{V i},\quad Y(C_i)=F_{T i},
 \qquad Y^2=1 .
$$
Prescribe $\lambda(s)$ exchanging banks by transports $1,Z^{-1}$, and $\lambda(v)=(1,Y)$. We count $\pi\phi=\lambda$ with $\pi(v)$ fixing bank 0 pointwise. The based first returns of $s,v,ys^{-1}$ must normally generate the point stabilizer. The transport of $s$ has only eight-cycles, so every conjugate of $s^8$ is already killed in the stabilizer of the original mother. Passing to $M_8$ preserves its quotient exactly.

Collapsing $Z$-cycles shows that coefficient transitivity is equivalent to the one in (1). The square of $YZ$ acts by $UT$ on $A$ and by $T^{-1}V$ on $C$, interchanging the roles $A,F$ and $C,D$ in one step. Hence
$$
 c(Y)=m+c(U)+c(V),\quad c(Z)=m,\quad c(YZ)=c(UT)+c(T^{-1}V).
$$
This is exactly the coefficient equality on $4m$ names.

Write $\pi(v)=(1,B)$, $K=BZ$. The two-block proof gives exactly
$$
 K^2=Y K Z,\qquad K B K^{-1}=Y,\qquad
 \langle X_i\mid X_i X_{K i}=X_{Z i}\rangle=1 .                \tag{4}
$$
Here $i$ runs over all $4m$ names in one bank. The first two permutation equalities are equivalent for $B=KZ^{-1}$, and either makes $B$ an involution.

## Two binary calculations force the quotient

Write the role as two bits $(l,h)$ by numbering $A,C,D,F$ as $l+2h=0,1,2,3$. The low bit is preserved by $Y$ and toggled by $Z$. Thus the values
$d_i=l(K i)+l(i)+1$ in $\mathbb F_2$ satisfy $d_i+d_{K i}=d_{Z i}$ by (4). They vanish by the group test. Hence $K$ toggles the low bit.

The high bit under either $Y$ or $Z$ increases by the old low bit. Set $e_i=h(K i)+h(i)$. Then
$$
 h(K^2 i)=h(Y K Z i)=h(K Z i)+l(i)=e_{Z i}+h(i).
$$
Thus $e_i+e_{K i}=e_{Z i}$ as well. It follows that $K$ acts on the roles by $(A\,C)(D\,F)$, so $B$ acts by $(A\,D)$, fixing the roles $C,F$ setwise. Together with the bank action this proves the asserted quotient on eight blocks. Even vanishing binary abelianization suffices here.

## Recovery and full group calculation

Write $B$ on the four roles as
$$
 A_i\leftrightarrow D_{p i},\qquad
 C_i\mapsto C_{r i},\qquad F_i\mapsto F_{t i}.
$$
The $K$ images of the roles $A,C,D,F$ are respectively
$C_{r i}, A_{p^{-1}i}, F_{t i}, D_{p i}$.
Consequently $KBK^{-1}=Y$ is equivalent to
$$
 U=p^{-1}r p,\qquad V=p t p^{-1},\qquad T=t p r .
$$
Solving the first two equations determines $r,t$ uniquely. The last says $T=p^{-1}V p^3 U p^{-1}$.

For the words, put $g_j=X_{Z^{-1}j}$. The equations are
$g_j g_{ZB j}=g_{Z j}$. At a fixed point $g_j=1$, and at paired names the letters are inverse. Put
$$
 g_{A_i}=x_i,\quad g_{D_{p i}}=x_i^{-1},\quad
 g_{C_i}=u_i,\quad g_{F_i}=w_i .
$$
The $C,F$ rows express
$$
       u_i=x_{p^{-1}i}^{-1}x_{p^{-1}r i},\qquad
       w_i=x_i x_{t i}^{-1}.
$$
These formulas already give the inverse and fixed-point identities on those roles. The $A$ row gives $x_i w_{p i}=u_i$, and the $D$ row is redundant. At $i=p j$, substitution gives (2) because $p^{-1} r p=U$ and $t p^2=T p U$. These are reversible substitutions in arbitrary groups.

Distinct $p$ give distinct named actions. The [twisted-square transfer](two-block-actions-of-one-involution-and-one-shift.md#lifting-the-twisted-square-over-two-blocks) gives $6(4m)$ tetrahedra and at most 48 readings up to simultaneous relabelling. The centralizer of the transitive $Y,Z$ acts freely, so costs at most $4m$. This proves the first part of (3). For the second set $U=1$. Right cancellation of $p$ gives $p^2=V p T$. Cancel $x_i$ on the left of each word and reindex by $p i$. This gives precisely the [universal involutive square](two-block-actions-of-one-involution-and-one-shift.md#the-equivalent-count) with coefficients $V,T$. In the opposite specialization $V=1$ the square is $p^2=T p U$, and the words cancel on the right.

## Generating candidates without solving for a root

Choose an arbitrary permutation $p$ and two arbitrary involutions $R,S$ on the same names. Set
$$
 U=p^{-1}R p,\qquad V=p^2 S p^{-2},\qquad T=p S R.              \tag{5}
$$
This parametrizes all numerical solutions of (2) exactly once. Indeed the first two substitutions force the last, and both are invertible at fixed $p$. At $j=p^{-1}i$ the words read
$$
 x_i=(x_{p^{-1}i}^{-1}x_{p^{-1}R i})
             (x_{p S i}x_{p i}^{-1}).                           \tag{6}
$$
Thus each of the two matchings compares letters in one direction of $p$. A fixed point of one of them deletes that entire factor. A common fixed point pins the letter.

For this version test (1) on the outputs of (5) and require the group of (6) to be trivial. The number of simultaneous classes of passing $(p,R,S)$ is at most $192 S_{24m}$. Indeed an isomorphism of the $Y,Z,B$ data may carry the role system to a different one, but the role of one name determines the roles everywhere by transitivity. For a fixed system the $Z$-cycles carry the four roles in the prescribed order, so there is only simultaneous renaming of their indices. The four possible role systems multiply the reading bound of 48 by at most four.

[Checks of the coefficient lift, binary forcing, signed words and the inverse substitutions](verify_uniform_eight_cycle.py)
