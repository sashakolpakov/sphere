# Choosing a reference by an exterior product in the involution mother

Fix jointly transitive permutations $Y,Z$ on $n\ge 1$ names with
$Y^2=1$. Let $\mathcal B$ be any nonempty family of involutions
satisfying $BYB=ZBZ^{-1}$. Write $x_B=YB$ and
$[x,y]=x^{-1}y^{-1}xy$ with rightmost-first products. A row with
reference $D$ reads $[x_D,x_B]=(DYB)^2$. Let $K$ be the maximum
number of distinct readings in any row with $D\in\mathcal B$. Then
$$
                 |\mathcal B|\le n 2^m K,
       \qquad m=\#\{\text{transpositions of }Y\}.
$$
A marked common fixed point of the family removes the factor $n$.
No order bound on $Z$ or path condition is needed. In fact at most
$2^m$ references, each used individually on its own portion of the
family, suffice. All references are chosen among the roots.

## The support obstruction

Use orthogonal permutation matrices on columns over $\mathbb Q$.
For any involution $D$ define
$$
  V_D=\ker(I-x_D)\cap\ker(I+Y)=\ker(I+D)\cap\ker(I+Y).
$$
A basis has one vector per alternating cyclic component of $D,Y$.
Such a component is an even circuit alternating the two matchings,
including a common pair as a circuit of two edges. Use opposite
signs on successive names. A path component contributes nothing
since an endpoint fixed by either matching has coordinate zero.

Suppose $B,C$ have the same reading at $D$. Put $M=CB$ and
$S=\operatorname{supp}M$. Equality of readings gives commutation of
$x_D$ with $x_C x_B^{-1}=YMY$, hence with $M$ since $Y$ inverts
$x_D$. In particular $x_D S=S$. Also $BS=CS=S$ as both roots
invert $M$. Therefore
$$
   v=(I-Y)1_S\in V_D,\qquad v=(I-x_B)1_S\perp V_B.            \tag{1}
$$
For the first containment $Y$ preserves the fixed space of $x_D$
since it inverts $x_D$. For orthogonality, the two matrices $I-x_B$
and $I-x_B^{-1}$ are transposes and $V_B$ is fixed by $x_B$.

If $V_D\cap V_B^\perp=0$, we get $YS=S$. Now
$$
            BZMZ^{-1}B=M^{-1}YMY                              \tag{2}
$$
by the two root equations. The left side has support $BZS$,
and the right side has support contained in $S$. Cardinality
and $BS=S$ give $ZS=S$. Thus $S$ is empty or full.
In particular $B$ is distinguished from every other root of that
reading by its image of any one prescribed name. Only the pairing
with $B$ needs to be nondegenerate in this direction.

## The choice of references

Take a nonzero top exterior product $w_D$ of the basis of $V_D$,
using $1$ in degree zero. These vectors belong to the exterior
algebra of the $m$-dimensional space $\ker(I+Y)$, of total dimension
$2^m$. Give different degrees orthogonal summands and use the
inner product induced by the ordinary dot product in each degree.
The Gram entry $\langle w_D,w_B\rangle$ in equal degrees is the
determinant of the matrix of pairings of the two bases.
A nonzero entry therefore implies $V_D\cap V_B^\perp=0$.

Select a basis of the span from these $w_D$. Each $w_B$ has nonzero
pairing with a basis element, since it has nonzero self-pairing.
Assign it to such a reference. Within each resulting class at most
$n$ roots have any one reading by (1) and (2). This proves the
bound. If the only degrees present are $t\in J$, the factor $2^m$
can be replaced by $\sum_{t\in J}\binom{m}{t}$.

## A bound at a prescribed reference

For a fixed involution $D$, in a single fibre put
$d_B=\dim(V_D\cap V_B^\perp)$. The subclass with $d_B=d$ has size
at most $n\binom{n}{d} n^d$. Indeed, fix a member $E$ of the fibre
and for every $B$ write $M_B=BE$ and $V'_B=M_B^{-1}YM_B$.
Choose $d$ coordinates $I_B$ where restriction is injective on
$V_D\cap V_B^\perp$. Record the subset $J_B=M_B^{-1}I_B$ and the
values of $V'_B$ on $J_B$, plus the value of $B$ at a fixed name.
If $C$ has the same data, then
$$
       (CB)^{-1}Y(CB)Y=M_B V'_C V'_B M_B^{-1}
$$
fixes all of $I_B$ because $V'_C,V'_B$ are involutions agreeing
on $J_B$. At each $i\in I_B$ this says $(CB)Yi=Y(CB)i$.
Thus $i$ and $Yi$ have the same membership in $S$, so $v$ in
(1) vanishes on $I_B$. The chosen coordinates force $v=0$,
and agreement at one name finishes as above. For $d>0$ even this
last agreement can be omitted since (2) has a fixed point.
