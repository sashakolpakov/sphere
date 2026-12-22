
# One matrix for both abelian tests at a bipartite pin

Let $G$ denote the stabilizer quotient in the [two transitive plane actions](two-commutator-actions-from-bipartite-pinned-matchings.md)
with $T=S^{-1}R$ full. Write $F=SRS^{-1}R^{-1}$, $a=c(S)=c(R)$ and
$b=c(F)$, so $2a+b=t+2$. The same two plane actions amount to transitivity
of $R,SRS^{-1}$ and $S,RSR^{-1}$ with the displayed cycle counts.
Use permutation matrices acting by $P e_i=e_{Pi}$, and put
$$
 A=I-S,\quad B=I-R,\qquad X=\partial_R\partial_S^\top ,
$$
where $\partial_P$ sums around cycles of $P$. The square matrix $X$
is the integral test for the [positive quotient](the-positive-quotient-and-the-abelian-test-at-bipartite-pins.md).
Let $Q$ consist of indicators of the $F$ cycles except any one cycle.
Use the single $(b-1)$ by $(b-1)$ matrix
$$
       D=Q^\top B A^\top Q
        =\sum_i (q_i-q_{Ri})(q_i-q_{Si})^\top,\qquad q_i=Q^\top e_i .
$$
Then
$$
       G_\mathrm{ab}\cong\operatorname{coker}(D+D^\top),\qquad
       |\operatorname{Pf}(D-D^\top)|=|\det X| .                       \tag{1}
$$
In fact there is a polynomial identity, deleting any one principal
coordinate on the left,
$$
 \det\big((A^\top B+z B^\top A)_{\widehat\imath}\big)
       =(-z)^{a-1}\det(D+zD^\top).                                   \tag{2}
$$
Every coefficient of the determinant on the right is divisible by
$\det X$. If this vanishes, the polynomial vanishes identically.
The empty determinant and Pfaffian are one.

## The symmetric specialization

The [group on commutator cycles](two-commutator-actions-from-bipartite-pinned-matchings.md#a-group-only-on-the-commutator-cycles)
uses one scalar per $C=S^{-1}F S$ cycle after abelianization. Set
the base scalar to zero, so the array is $h=S^\top Qx$. One may
normalize any one scalar since the equations use only differences.
The other arrays are $y=A^\top h$ and
$d=(R+S-T^\top-I)y$. Sum $d$ on each $C$ cycle, omitting the same
base. The resulting matrix is
$$
 \begin{aligned}
 Q^\top S (R+S-T^\top-I) A^\top S^\top Q
   &= Q^\top (R+S-S R^\top-I) A^\top Q\\
   &=-Q^\top(B A^\top+A B^\top)Q .
 \end{aligned}
$$
Here $Q^\top S R=Q^\top R S$ and $S R^\top S^\top Q=R^\top Q$.
For the latter use $S R^{-1}S^{-1}=R^{-1}F^{-1}$. This proves the first
assertion of (1).


## Two integer maps

The connected bipartite intersection graph of $S,R$ has integral
cycle lattice
$$
 E=\ker\partial_S\cap\ker\partial_R,\qquad \operatorname{rank} E=b-1 .
$$
Its dual $E^*$ is the quotient of $\mathbb Z^t$ by the sum of
$S$-constant and $R$-constant arrays. Indeed the vertex sums
map onto all pairs of lists with equal total by solving on a tree,
and the kernel is $E$. This description works with any abelian
coefficient group.

Write $U=\ker(I-F)/\langle\mathbf1\rangle$ in the coordinates $Q$.
Use the maps
$$
 \begin{split}
 H: U\longrightarrow E,\qquad &w\longmapsto A^\top B^\top w=B^\top A^\top w,\\
 J_z:U\longrightarrow E^*,\qquad &w\longmapsto [(S^\top+zR^\top)w].
 \end{split}
$$
The equality for $H$ follows from constancy on $F$ cycles. As
$Q^\top B A=Q^\top A B$, direct multiplication gives
$$
                     H^\top J_z=-(D+zD^\top).                      \tag{3}
$$

First, $\operatorname{coker}H\cong\operatorname{coker}X$.
Choose any integral $h$ with $A^\top h=f$ for $f\in E$, possible
by integration around $S$, and send $f$ to $\partial_R h$ modulo
$X$. The ambiguity in $h$ is exactly an $S$-constant. Given a target
list $k$ one can solve $\partial_R h=\partial_R S^\top h=k$
on the connected bipartite graph of $R,SRS^{-1}$, proving
surjectivity. The kernel is $A^\top$ applied to
$$
             L_R=\ker\partial_R\cap\ker(\partial_R S^\top).
$$
In turn $L_R=B^\top U$. Indeed for $w$ constant on $F$ cycles,
$R^{-1}w=S R^{-1}S^{-1}w$, giving inclusion. The map from $U$
is injective by transitivity of $R,SRS^{-1}$, and both ranks are
$b-1$. The image is primitive, being differences of vertex potentials
on the connected graph with vertices the $F$ cycles and edges $i,Ri$.
A tree of such differences provides integral coordinates. The same
proof gives $L_S=A^\top U$ on interchanging $R,S$.
This proves the claimed cokernel and the divisibility follows
from (3).

Second, $H$ and $J_{-1}$ have the same kernel over every abelian
coefficient group. If $Hw=0$, then $B^\top w$ is $S$-constant
and $A^\top w$ is $R$-constant, proving $J_{-1}w=0$.
Conversely set $K=S^\top-R^\top$ and write $Kw=p+q$ with $p$
$S$-constant and $q$ $R$-constant. Since $K$ commutes with
$A^\top$ on $w$,
$$
      K A^\top w=A^\top Kw=A^\top q=-K q .
$$
But $K$ has only constants in its kernel since $T$ is full.
Hence $A^\top w$ is $R$-constant and $Hw=0$.
Over the rationals and all prime power residue rings the kernels
therefore give identical Smith factors. Now (3) proves
$\det(D-D^\top)=(\det X)^2$, since this determinant is a square,
giving the second assertion of (1).


## The full polynomial

Write $Z_0$ for the sum-zero lattice. On
$\operatorname{im} A\oplus\operatorname{im} B$ use the map to $E^*$
given by
$$
        (v,u)\longmapsto [h_v-h_u],\qquad Ah_v=v,\quad Bh_u=u.
$$
It is well defined and onto. Its kernel consists exactly of
$(Ax,Bx)$ for $x$ modulo constants, since vanishing means the two
potentials can be made equal by adding an $S$-constant to the first
and an $R$-constant to the second. Adjoin the second output
$$
                    A^\top u+z B^\top v\in Z_0 .
$$
Eliminating the first output in integral bases gives the principal
minor in (2) up to sign. Indeed $x$ modulo constants is coordinatized
by fixing the deleted entry to zero, and $Z_0$ by dropping that entry.

Instead project the second output to $\partial_R,\partial_S$, two
lists with zero totals. This projection is onto the pair of sum-zero
lattices by the tree argument for $R,S$. The projected outputs are
$\partial_R A^\top u$ and $z\partial_S B^\top v$. Apart from the
factor $z$, each is onto by the analogous tree argument for $R,SRS^{-1}$
and $S,RSR^{-1}$. For instance, prescribe $\partial_R u=0$ and
$\partial_R S^\top u$ arbitrarily of total zero. Thus $u\in\operatorname{im}B$
and $\partial_R A^\top u=-\partial_R S^\top u$.
This contributes $z^{a-1}$ in the determinant, leaving $u\in L_R$
and $v\in L_S$. Write
$$
                  u=B^\top w,\qquad v=A^\top w',\qquad w,w'\in U.
$$
Now the second output in $E$ is $H(w+zw')$. In the variables
$w+zw',w'$ this contributes $\det H$, and on setting $w=-zw'$
the first output is $-J_z w'$ since $A^\top=-A S^\top$ and
$B^\top=-B R^\top$. This proves (2) up to sign by (3).
When $\det X\ne0$, evaluate at $z=-1$. Both determinants there
are squares and the right one is positive, fixing the sign as
stated. For $\det X=0$ both sides vanish identically.

[Checks of the two forms, the polynomial and the quotient index](verify_pinned_dual_pencil.py)
