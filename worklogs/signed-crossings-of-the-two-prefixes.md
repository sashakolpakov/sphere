# Signed crossings of the two prefixes in the cubic mother

Use the [pinned action](two-prefixes-one-cubic-pin.md) with
$T=w^{-1}u$ full on $k$ names, $P\le T$ and $Q=u^{-1}Pu\le T^{-1}$.
Write $p=k-c(P)$ and $b=k+1-c(u)-c(w)$. The argument about
crossings works for permutations of any orders. We apply it to
the cubic case using the
[square determinant](the-square-determinant-at-the-cubic-cycle-rank.md).

On each $P$ cycle choose a centre $a$. Use the $p$ ordered pairs
$(a,i)$ with $i\ne a$ on that cycle, in any fixed enumeration.
Form a cyclic list $F$ on two copies of every name by reading
$$
                  -i,\ +u i
$$
for $i$ in $T$ order. The signs distinguish copies.
For row $(a,i)$ and column $(d,j)$ put
$$
     X_{(a,i),(d,j)}
        =1_{\{+d\in(-a,-i)\}}-1_{\{+j\in(-a,-i)\}},              \tag{1}
$$
using open forward intervals of $F$. This matrix uses just
the two noncrossing partitions in the interleaved order and
their identification on the chosen stars. It ignores how $u$
matches the singleton cycles of the partitions.

For a subset $I$ of the pairs, let $P_I$ keep each centre and
just the selected other names in that cycle in their original
cyclic order. All omitted names are fixed. Put $Q_I=u^{-1}P_Iu$.
We have over **every** field
$$
  c(TQ_J P_I^{-1})=1+|I|+|J|-2\operatorname{rank}X_{I,J}.          \tag{2}
$$
In particular $X$ is totally unimodular.

Take the [integral flow basis](the-square-determinant-at-the-cubic-cycle-rank.md)
of the incidence graph of $u,w$. Use the $p$ differences
$y_i-y_a$ on the chosen pairs to define the $p$ by $b$ matrix
$D$ of the flow map. This amounts to an integral basis change
from differences around each $P$ cycle. There is a unimodular
alternating matrix $M$ of order $b$ with
$$
                   X^\top-X=D M D^\top .                          \tag{3}
$$
Thus rank $b$ of the left side is equivalent to full column
rank of $D$ over any field. Every cubic group pass has this
rank over every field. Indeed a nonzero flow constant on
$P$ cycles vanishes at every singleton and solves the additive
rows with the pin. On a triple the sum of the other two
entries is the negative of the entry in question.

At $p=b$ we obtain the exact equality
$$
                \det(X^\top-X)=(\det D)^2 .                       \tag{4}
$$
This gives the pinned exponent determinant by multiplying by
$3^{|\operatorname{Fix}u|+|\operatorname{Fix}w|-2}$ in the cubic case.
In particular a pass then requires $\operatorname{rank}X\ge p/2$
and $\ker X\cap\ker X^\top=0$ over every field.

## Integrating the two sets of differences

On negative names let $A$ act by $P_I$ and on positive names
by $P_J^{-1}$. On each shore the cycles of $A$ follow the
$F$ order and are noncrossing by the two prefix hypotheses.
The permutation $FA^{-1}$ alternates shores and its square
on negative names acts by $TQ_J P_I^{-1}$.

Count functions $h$ constant on cycles of $FA^{-1}$ by their
increments
$$
              z(x)=h(Fx)-h(x)=h(Ax)-h(x).
$$
They must sum to zero on every $A$ cycle. Conversely any list
with these zero sums integrates around $F$ up to an additive
constant. For the second equality one needs zero sums on the
open forward gaps from $x$ to $Ax$ at all nonsingleton
cycles. Singletons just require $z(x)=0$. On the same shore,
every such gap contains only whole other cycles, so only the
opposite shore matters. For one block the conditions are
equivalent to zero opposite sums in the intervals from its
centre to each other member, by adding or subtracting successive
gap sums. The last gap follows from the total opposite sum.

Expand $z$ in the basis with coordinate vectors $e_a-e_i$
on the chosen stars of each shore. The negative tests on the
positive coordinates give $X_{I,J}$, and the positive tests on
the negative coordinates give $-X_{I,J}^\top$ by reversal of
the signed crossing. This proves (2) including the one constant.
Any nonzero square minor stays nonzero over every prime field
by (2), proving total unimodularity.

## All edge differences before restricting to the stars

Use the $k$ by $k$ signed crossing matrix $K$ of the intervals
$(-i,+i)$. Its $ij$ entry is the indicator for $-j$ minus
the indicator for $+j$ in that interval. It is alternating.
Its image over the integers is **exactly** the integral
flow lattice. To see this, integrate increments $z_i,-z_i$
at $-i,+i$ around $F$ into a function $h$. Then
$$
   (Kz)_i=h(+i)-h(+u i)=h(-w^{-1} i)-h(-i).
$$
The two expressions give the zero sums around $u,w$.
Conversely, given a flow $y$, integrate these two separate
differences to equal $y_i$ around the two sets of cycles.
Taking $z_i=h(+u i)-h(-i)$ gives the stated opposite increments
and $Kz=y$.

Let $H$ have an integral flow basis as columns. The lattice
is primitive since defined by zero sums. Hence there is an
integral left inverse $L$ of $H$. Since $K$ and its transpose
have image inside this lattice,
$$
                 K=H M H^\top,\qquad M=L K L^\top .
$$
The exact image proves $M$ is onto, hence unimodular.
An invertible real alternating matrix has positive determinant,
so $\det M=1$, also in order zero.

## Restricting to the stars

Let $E$ have columns $e_a-e_i$. We prove
$E^\top K E=X^\top-X$, which gives (3) with $D=E^\top H$
up to negating all the rows of $D$.

Cut $F$ anywhere and write
$B(v,z)=\sum_{x<y}v(x)z(y)$ in this order. On vectors with
zero total in both arguments this is independent of the cut,
as is seen by moving the first name to the end. Write $v^-,v^+$
for the copies of a vector on the two shores, and $Cv=v^--v^+$.
Then
$$
               v^\top Kz=B(Cv,Cz)+v^\top z .
$$
For basis vectors this reads the open interval between the two
ends, with the dot product correcting the diagonal.

For columns $v,z$ of $E$, the two mixed terms in $B(Cv,Cz)$
give the corresponding entry of $X^\top-X$, by (1).
The same-shore terms vanish for different blocks, since
the two pairs are noncrossing there. Within one block the
positive and negative orders are reversed by the two prefix
conditions. Their contributions therefore sum to
$B(v^-,z^-)+B(z^-,v^-)=-v^\top z$. This cancels the diagonal
correction, proving the claim.

## A full cycle on two complementary halves

For $p=b=2h$ let $J$ denote the complement of an $h$-element
subset $I$, and $\epsilon(I,J)$ the sign of putting $I$ before
$J$ with each list in its inherited order. Then
$$
         |\det D|=
          \left|\sum_{|I|=h}\epsilon(I,J)\det X_{I,J}\right|.      \tag{5}
$$
Indeed expand the Pfaffian of $X-X^\top$ by the matching
formula. Each term chooses one row and one column endpoint
from each matched pair, hence such $I,J$. Grouping by $I$
gives the displayed sum up to the common sign
$(-1)^{h(h-1)/2}$ for interleaving rows and columns. Squaring
the Pfaffian gives the determinant in (4).

By (2) each term is zero unless $TQ_J P_I^{-1}$ is a single
cycle, in which case the minor is $1$ or $-1$. A cubic group
pass therefore has an odd number of these complementary
choices, with signed sum of absolute value one. A unique
choice suffices for the unit flow determinant. The
noncommuting rows still require a separate check.

[Checks of the crossing formulas, integral determinants and complementary halves](verify_prefix_crossings.py)
