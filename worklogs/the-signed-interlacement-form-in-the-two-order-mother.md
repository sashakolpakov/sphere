# Splitting the signed interlacement matrix in the two-order matching test

Use left permutations. Assume the matching group test as well as
the hypotheses of the
[common-order count](interlacement-of-a-spanning-tree-in-a-common-order-of-the-mother.md).
Write
$$
    r=c(U)-1,\quad b=c(W)-1,\quad r+b=m,
    \quad G=R U^{-1},\quad H=R W^{-1},\quad D=U W^{-1}.
$$
Here $c(G)=b+1$, $c(H)=r+1$, $G^{-1}H=D$.
For each $P$ let $C_P$ be the matrix of indicator columns of its
cycles except for one chosen cycle. Write $(\partial_P g)_i=g_i-g_{P i}$.
Orient the $m$ pairs of $R$ and give $E$ the columns $e_i-e_j$
for their ordered ends. Put
$$
   A=C_U^\top E,\qquad B=C_W^\top E,\qquad
   M=C_W^\top\partial_D C_G .
$$
Under the matching group test, the vertical stack of $A,B$ is
unimodular by abelianization.
Unimodularity of that stack and of the smaller $b$ by $b$ matrix $M$
are equivalent. Empty square blocks have determinant one.

For **every** common full order $L$ let $J$ be the signed
interlacement matrix of all the matched pairs in this order.
For distinct pairs $(i,j),(p,q)$ the entry is
$1_{p\in[i,j)}-1_{q\in[i,j)}$ using the cyclic interval of $L$.
The diagonal is zero. There is a unique integral $r$ by $b$ matrix
$X$ with
$$
     J=A^\top X B-B^\top X^\top A .
$$
In fact put $Y=U L^{-1}$ and $Z=W L^{-1}$. In every field,
$$
  \tfrac12\operatorname{rank}J=\operatorname{rank} X
       =c(G)-o(Y,G)=c(H)-o(Z,H).                                    \tag{1}
$$
At fixed $U,W,R$ there is no need to compute any interlacement
entries to minimize this whole rank over common orders.
Enumerate $Y\le D$ with $|Y|=r$ and $Y^{-1}U$ full, and take the
minimum in (1). Indeed $YZ^{-1}=D$ and $|Z|=b$, so these $Y$ give
exactly the common orders $L=Y^{-1}U$. If $D$ is a perfect matching,
they are precisely its spanning trees on $U$ vertices. Then (1)
is twice the graphic rank of such a tree on the $G$ vertices
for the whole interlacement matrix.

## Pairings and direct sums

Let $V(P)$ denote the vectors summing to zero on every $P$ cycle.
The pairing
$$
       \omega_P(v,\partial_P f)=v^\top f,\qquad v\in V(P)
$$
is well defined on $V(P)$, which is the full image of $\partial_P$
over the integers or over any field. On one cycle it sends
$(e_i-e_j,z)$ to the sum of $z$ over $[i,j)$. If $P\le L$, the
restriction of $\omega_L$ to $V(P)$ is $\omega_P$, since every gap
between consecutive members of a block contains only whole other
blocks. The matrix of $\omega_L-\omega_R$ on the oriented $R$-pair
columns is exactly $J$.

Compatibility gives
$$
   V(U)\cap V(R)
     =\operatorname{im}(\partial_U C_G)
     =\operatorname{im}(\partial_R C_G).
$$
The two displayed maps are identical because $g_{U i}=g_{R i}$
on $G$-constant lists. They have rank $b$ by transitivity.
The intersection has dimension $b$ by compatibility and
$V(U)+V(R)=V(L)$. This proves equality over every field and
integrally as well, since the image remains full column rank
modulo every prime. Moreover $J$ vanishes on this intersection
paired with itself, since $\omega_L$ and $\omega_R$ there
evaluate with the same potential. The same holds with $W,H$
in place of $U,G$.

The map $A$ is onto by transitivity. The columns $\partial_U C_G$
in the $E$ basis are a basis of its kernel. On these columns
$B$ becomes $C_W^\top\partial_U C_G=M$, by summing over $W$
and using $U=D W$. Thus the full stack is unimodular exactly when
$M$ is. The two intersections above are now complementary, and
the coordinates $A,B$ identify $J$ with an off-diagonal skew
form, proving the assertion about $X$. As a dual description,
$M^\top=C_G^\top\partial_{D^{-1}}C_W$ and
$\partial_{D^{-1}}C_W=\partial_{U^{-1}}C_W$ has image
$V(D)\cap V(U)$ by the same dimension count. Hence $M^\top$ is
the dual incidence test on $U,G$ with $D$ in place of $R$,
including arbitrary cycle lengths of $D$.

## Computing the off-diagonal part

Take $g=C_G t$ and $f=\partial_Ug=\partial_Rg$.
Solve $\partial_L h=f$. Then $\partial_U h=f$ as well by the
prefix restriction, so after a constant adjustment $h-g=C_U x$.
For an arbitrary pair list $v$ and $Ew=f$ this yields
$$
    v^\top Jw=(Ev)^\top (h-g)=(A v)^\top x,\qquad B w=M t.
$$
Thus $X M t=x$. The map $t\mapsto x$ vanishes exactly when
$g$ is constant on $Y$ as well as $G$. Indeed this is precisely
$\partial_L g=\partial_U g$.
This proves (1) by counting dimensions, using the symmetric argument
on $W,H$ for its last equality.

The computation can also use only two graphs. The incidence of the
$U$ and $Y$ cycles is a tree by $U\le L$. Choose one site $j$ in
every $Y$ cycle, and for each other site $i$ in that cycle impose
$$
    (C_U x)_i-(C_U x)_j=g_j-g_i .
$$
These are tree differences on the left and ordinary incidence
differences on the $G$ vertices on the right. They give exactly
$x=X M t$ because $h$ is $Y$-constant.


[Checks](verify_mixed_interlacement.py) evaluate the integral determinant,
the signed matrix and the tree difference formula on 1,017 common orders.
