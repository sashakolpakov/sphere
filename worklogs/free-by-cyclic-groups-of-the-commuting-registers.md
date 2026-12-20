# Free-by-cyclic groups of the commuting registers

Use the [commuting register equations](cyclic-translations-in-the-commuting-register-mother.md)
on $n$ sites with rightmost-first compositions. Thus $\rho,\sigma$
commute, $F=\rho U^{-1}\sigma^{-1}$ is full,
$\Delta=F U^{-1}$, $c(U)+c(\Delta)=n+1$ and $\tau=\rho U^{-1}$.
The group **before the extra relation** is
$$
   G=\langle d_i\mid d_{\Delta i}=d_i,\
         d_i d_{\tau i}=d_{U i}d_{\tau U i}\rangle .
$$

In fact
$$
                   G\simeq F_{n-c(U)}\rtimes\mathbb Z.           \tag{1}
$$
This rules out the shortcut of producing cyclic $G$ except
for $U=1$. The extra primitive word is essential.

## Two free bases

Write $[i]$ for the $\Delta$ cycle of $i$. Choose a base site
$o$. Put $d_i=x_{[i]}t$ with $x_{[o]}=1$. Suppress brackets in
subscripts when unambiguous. The remaining equations are
$$
           t (x_{\tau i}x_{\tau U i}^{-1}) t^{-1}
                               = x_i^{-1}x_{U i}.              \tag{2}
$$
On each $U$ cycle omit one equation. It follows from the others
since products of both lists telescope in $U$ order.

The right words on the remaining indices are a free basis of
the free group on the $c(\Delta)-1=n-c(U)$ nonbase letters.
Indeed the incidence graph of $U,\Delta$ is connected by
fullness of $F$ and is a tree by the cycle sum. Replace each
$U$ vertex and its incident star by the path connecting its
neighbours in cycle order, omitting the selected closing edge.
This gives a tree on $\Delta$ vertices. Each path difference
determines the next letter from the previous one. Solving out
from the base expresses every letter uniquely for any assigned
edge values, over any group.

The words inside the conjugation on the left are another free
basis. Apply the same proof to $U,\tau^{-1}\Delta\tau$,
identifying the second vertices by $i\mapsto\tau i$. They
have the same cycle sum and their product is full since
$$
  \tau\Delta^{-1}\tau=F^{-1}\tau^2 U,\qquad
              U\tau^{-1}\Delta\tau=\tau^{-2} F\tau^2 .
$$
The first identity is $\rho\sigma=\sigma\rho$ and implies
the second. The equations therefore identify conjugation by
$t$ with an automorphism $\phi$ of the free group, proving
(1). Explicitly, both the semidirect product and the displayed
presentation map to each other on the same generators with
inverse composites.

## The primitive word in free coordinates

Suppose $C=\rho^{-1}\sigma$ is full and
$\rho=C^k,\ \sigma=C^{k+1}$. Use the
[primitive word](commuting-permutations-and-signed-packets-in-the-braid-mother.md)
of exponent vector $(k+1,-k)$. At a chosen site $i$ it is
$w_i t$ where
$$
  w_i=\left(\prod_{j=0}^{k-1}
             x_{U C^{-j}i} x_{C^{-j-1}i}^{-1}\right)x_{U C^{-k}i}.
$$
Consequently the group after imposing the word has presentation
$$
      \langle x_v,\ v\ne[o]\mid w_i^{-1}x_v w_i=\phi(x_v)
                                          \quad(v\ne[o])\rangle .
$$
It suffices to substitute $t=w_i^{-1}$ in (2), keeping the
same omissions. There is also a short description of the
action on abelianization. Let $A,B$ have columns the exponent
vectors of the left inner differences and the right differences
in (2), respectively. Both matrices are unimodular. The action
is $BA^{-1}$ and the filled abelianization is the cokernel of
$A-B$, independent of the initial site.

## Consecutive products in a free basis

The following reduction uses the same tree twice. In labels
before imposing the primitive word, the $C$ arrow at $j$ has label
$$
              z_j=d_j d_{U C j}^{-1}=x_j x_{J j}^{-1},
                 \qquad J=FC=\rho U^{-1}\rho^{-1}.
$$
Indeed $d_{U i}=d_{F i}$. The $J,\Delta$ incidence graph is a tree
since $J^{-1}\Delta=C^{-1}U^{-1}$ is conjugate to $F$ and
$c(J)=c(U)$. Hence all $z_j$ except one per $J$ cycle form a free
basis for the kernel of $G\to\mathbb Z$ in (1). The product along
each $J$ cycle is one. In particular $z_j$ is trivial in this
kernel exactly at a fixed point of $J$.

For a presentation after imposing the primitive word put
$$
   R=U^{-1},\qquad y_i=z_{\rho i},\qquad
   Q_i=y_{C^{-k}i}\cdots y_{C^{-1}i}.
$$
Use $Q_i=1$ when $k=0$. The consecutive-product equations become
$$
                    y_i=Q_i^{-1}Q_{R i}.                       \tag{3}
$$
For each $R$ cycle impose the ordered product of its $y$ letters
equal to one. Then impose (3) except at one index per cycle.
Indeed (3) gives the products by telescoping and with the products
any omitted equation follows. Eliminate one letter per cycle,
leaving $n-c(U)$ letters and the same number of equations.
This is an exact reduction by group substitutions. The expanded
word lengths need not be linear. The cost in the mother action
continues to use the single primitive word.

For a matching $U$ choose an orientation of each transposition
$(a,b)$, so $y_a$ is its letter and $y_b=y_a^{-1}$. Let $E$
have one column $e_a-e_b$ per transposition. Write
$(Lx)_i=\sum_{j=1}^k x_{C^{-j} i}$. From (3) at $a$ the filled
abelianization has relation rows
$$
                          I+E^{\mathsf T} L E .
$$
This matrix records the signed occurrences of each pair of
endpoints in the two intervals before $a,b$. The test of the
whole group remains (3) with ordered products.

[Checks of the two bases, the primitive word and reduced equations](verify_free_by_cyclic_registers.py)
