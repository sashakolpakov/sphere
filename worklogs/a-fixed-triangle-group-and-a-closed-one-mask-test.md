# A fixed triangle group and a closed one-mask test

In the [one-mask positive equations](one-mask-and-six-cycles-in-the-universal-positive-square.md)
we can prescribe **both cycle lengths** and close the masked
permutation in advance. Take the triangle group
$$
      \langle p,q\mid p^{12}=q^6=(pq)^2=1\rangle.
$$
Write $P,Q$ for its generators in an action on $12m$ names, and set
$$
                T=PQ,\qquad V=Q^{-1}TQ^{-2},\qquad J=Q^3.
$$
Permutations compose rightmost first. For deleted arrivals $E$ use
the tests of transitivity, triviality of the group
$$
             u_i\,u_{Pi}^{[Pi\notin E]}\,u_{Qi}=1
$$
and $c(T)+c(L_P L_Q)=12m+2$.
Write $k^s$ for $s$ cycles of length $k$.

**The unrestricted growth question already occurs with all the
following constraints together.**

* $P,Q,T$ have types $12^m,6^{2m},1^{2m}2^{5m}$ respectively.
* Each $P$ cycle carries the same mask pattern of five marks.
  Exactly one site is marked in each $T$ cycle that meets $E$,
  so [closing the partial permutation](pairing-the-closed-cycles-in-the-one-mask-mother.md)
  does nothing.
* The pair $T,V$ consists of $m$ copies of one plane action on
  eleven sites and $m$ singletons, with all marks specified locally.
* Even after adjoining $J$ to $T,V$, all orbits have size at most 144.

The construction works for arbitrary square permutations.
Only the last restriction uses
[bounded local actions for six-cycles](two-bounded-local-actions-inside-the-universal-six-cycle-mother.md).

## Twelve roles

Write $x_{t,i},a_{t,i},b_{t,i}$ for sites, $t=0,1,2,3$,
$i$ one of $m$ indices. Omit commas and indices when unambiguous.
Put $B=(0\ 1)(2\ 3)$. Use arbitrary permutations $X,Y$ on
the indices. Define
$$
      Q x_{t,i}=a_{t,i},\quad Q a_{t,i}=b_{t,i},\quad
      Q b_{t,i}=x_{Bt,i}.
$$
The involution $T$ is the product of the following pairs for each $i$.
$$
 (a_{0,i},a_{1,i}),\quad(a_{2,i},a_{3,i}),\quad
 (b_{1,i},x_{3,Xi}),\quad (b_{2,i},x_{2,Xi}),\quad (b_{3,i},x_{1,Yi}).
$$
Set $P=TQ^{-1}$ and mark all $b$ sites and all $x_0$ sites.
The fixed sites are $b_0,x_0$.
The cycle of $P$ beginning at $x_{0,i}$ reads
$$
\begin{split}
  x_{0,i},\ x_{3,Xi},\ x_{2,X^2 i},\ x_{1,YX^2 i},\
  b_{0,YX^2 i},\ a_{1,YX^2 i},\\
  b_{3,X^2 i},\ a_{2,X^2 i},\ b_{2,Xi},\
  a_{3,Xi},\ b_{1,i},\ a_{0,i}.
\end{split}
$$
This verifies the types and masks. The orbits of $P,Q$ correspond
precisely to the orbits of $X,Y$. Indeed the $Q$ cycles give
two sets of six sites over each index. The $b_2$ pair moves by $X$
between sets of the second type, the $b_1$ pair links the two types
with the same $X$, and the $b_3$ pair then gives $Y$.
The same argument recovers all index alignments after marking just
the roles. In particular $b_{1,i}$ and $b_{2,i}$ are identified by
$T$ sending them into the same $Q$ cycle. The $b_2,b_3$ pairs now
give $X,Y$ up to common renaming.

## Exact group and numerical equations

Use $x,a,b$ for the respective letters. The rows at $a_{t,i}$ give
$a_{t,i} b_{t,i}=1$. The rows at $b_{t,i}$ give
$b_{t,i}a_{Bt,i} x_{Bt,i}=1$, so $a_{t,i}=a_{Bt,i} x_{Bt,i}$
and $x_{Bt,i}=x_{t,i}^{-1}$. The four rows at the $x$ sites give
$$
\begin{array}{ll}
 a_{0,i}=(x_{0,i} x_{3,Xi})^{-1},&a_{1,i}=x_{1,i}^{-1},\\
 a_{2,i}=(x_{2,i} x_{1,Yi})^{-1},&a_{3,i}=(x_{3,i} x_{2,Xi})^{-1}.
\end{array}
$$
Consequently $x_{0,i}=x_{2,Xi}$. Put $v_i=x_{2,i}$.
The remaining equations are exactly
$$
                       v_{Xi}v_{XYi}=v_i.                         \tag{1}
$$
For clarity, $a_{3,i}=a_{2,i}x_{2,i}$ gives
$v_{Xi}^{-1}v_i=x_{0,Yi}$, which is (1). The substitutions are
reversible. On setting $D=XYX^{-1}$ and $Z=X^{-1}$,
(1) is precisely $v_j v_{Dj}=v_{Zj}$ at $j=Xi$.
Every choice of $D,Z$ is obtained uniquely.


For the numerical calculation number roles $x_t,a_t,b_t$ by
$t,4+t,8+t$ respectively. Role $s$ on copy $k$ of the
[doubled rotation](two-rotations-on-the-active-letters-of-the-positive-square.md)
is numbered $2s+k$. The following table lists the cycles of
$L_P L_Q$ on roles and the transports at each nonidentity step.
$$
\begin{array}{c|l}
 \text{roles in traversal order}& \text{source role and transport}\\\hline
 (0,9,5,14,2,11,6,15,7,12,3,8,4,13,1,10,16)
 & 9:Y^{-1},\ 14:YX,\ 11:X,\ 15:X^{-1},\
      12:Y,\ 8:X^2,\ 13:X^{-1}\\
 (18,22)&18:Y^{-1},\ 22:X^{-1}\\
 (20)&20:X^{-1}\\
 (17),(19),(21),(23)&
\end{array}
$$
One obtains the entries by applying $J_Q E_Q J_Q$ then
$J_P E_P J_P$ with the displayed $P$ cycle. For instance doubled
role 9 is $a_0$ on copy 1. Its $L_Q$ step goes to $x_1$
on copy 0. The preceding $P$ step is retained, so $L_P$
sends this to the preceding $x_2$ on copy 1 by $Y^{-1}$.
Multiplying the transports gives
$$
    c(L_P L_Q)=4m+c(X)+c(XY)+c(XY^2XY^{-1}).
$$
The last three counts equal $c(Z),c(ZD^{-1}),c(ZDZD^{-2})$
respectively. Thus with $c(T)=7m$ the cycle test becomes
$$
                  c(Z)+c(ZD^{-1})+c(ZDZD^{-2})=m+2,
$$
exactly the square test.

## The fixed rotation pair

Set $U=(1,YX,X^2,XY)$ and $W=(Y,Y,X,X)$ as arrays on the
four roles. In this paragraph give the sites in each column $i$
the following local names.
$$
 \widehat x_{t,i}=x_{t,U_t i},\qquad
 \widehat a_{t,i}=a_{t,i},\qquad
 \widehat b_{t,i}=b_{t,W_t i}.
$$
Suppress hats and the index in these new names. Direct substitution
gives
$$
\begin{split}
  T&=(a_0\ a_1)(a_2\ a_3)(b_1\ x_3)(b_2\ x_2)(b_3\ x_1),\\
  V&=(a_0\ b_2\ a_2\ b_0\ b_1\ a_3\ b_3\ a_1).
\end{split}
$$
The eleven sites other than $x_0$ form one orbit. The cycle sum
on them is $6+4+3=13$. Thus the prescribed pair is plane
componentwise and does not require any knowledge of $X,Y$.

The matching $J$ pairs $a_t,b_t$ to $a_{Bt},b_{Bt}$ respectively
within the same column. Its $x_0,x_1$ pairs attach each singleton
once. Its $x_2,x_3$ pairs run from column $i$ to column
$$
                  U_3^{-1}U_2 i=Y^{-1}X i.
$$
Thus each $(T,V,J)$ orbit has size twelve times a cycle length
of $Y^{-1}X$. This permutation has the cycle type of $(ZD)^{-1}$.
Use the bounded local six-cycle comparison with $D=C$, $Z=q$.
There $ZD=R$ has maximum cycle length twelve, giving the promised
bound 144.

## Counting consequence

If $F_m$ counts the simultaneous classes in the stated sector,
the two-rotation reading inequality gives $F_m\le96(29m)S_{174m}$.
The role inverse and the bounded local comparison give
$$
          S_N\le K^N\max_{216N\le m\le240N} F_m
$$
for an absolute $K$. The marks cost at most $12^{12m}$ assignments
and no additional factor for naming the columns.

[Checks of the triangle group action, free words and transports](verify_twelve_triangle.py).
