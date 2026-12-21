# Two squares on four blocks in the flag mother

Use rightmost-first permutations on $d$ sheets. Let $T$ be the full
cycle advancing by one on $\mathbb Z/d$. Write $P\le D$ for a shortest
prefix in transposition length. Count **all triples** $(a,P,D)$
satisfying
$$
       a(0)=0,\qquad P\le D\le T,\qquad
       P a^2=(D a)^2 T .                                     \tag{1}
$$
Set $c=D a$. The remaining test is
$$
 \left\langle x_j\ (j\in\mathbb Z/d)\ \middle|\
        x_0=1,\qquad x_j x_{a j}=x_{Tj}x_{c Tj}\ (j\ne0)
                                                    \right\rangle=1 . \tag{2}
$$
If $M_d$ counts the triples passing (1) and (2), then
$$
                   M_d\le192\,[4(16d+1)]^4 S_{16(16d+1)}.     \tag{3}
$$
The maximum count over fixed $P,D$ has the same superexponential
threshold as the total. Indeed there are at most $16^d$ prefix pairs.

## The action in a wreath product

Work inside $S_d\wr S_4$ in the
[positive sequence test](positive-products-along-a-sequence-of-permutations.md)
of $\Gamma=A_4*_{C_3}S_3$, with $n=4d$ and $k=4$.
Take the following four block permutations and the final one
for the increment calculation, in image notation.
$$
 \bar P_0=(0,3,1,2),\quad \bar P_1=(1,3,0,2),\quad
 \bar P_2=\bar P_3=\bar P_4=(1,0,2,3).
$$
Their first four steps multiply to the successor $\bar g$ on the
blocks, with $\bar P_4=\bar g\bar P_0$.
Over the input blocks $0,1,2,3$ respectively use sections
$a,b,c,h$ for $P_0$, and keep $b,c,h$ unchanged for steps 1 through 4.
Over input 0 use respectively
$$
                       a,\quad P a,\quad D a,\quad D a,\quad T a
$$
for steps 0 through 4. Thus $g=P_4P_0^{-1}$ advances the blocks
and applies $T$ exactly when departing from block 0.
It is full. Starting at $(0,0)$ gives name $4j$ to $(0,j)$
and name $4(j-1)+i$ modulo $4d$ to $(i,j)$ when $i>0$.
This convention is independent of the unknown permutations.

The successive increments have lengths
$$
             d+|P|,\quad 2d+|D P^{-1}|,\quad 0,\quad |T D^{-1}|.
$$
Indeed the first base increment swaps 0 and 1, with return $P$
on their fibres. The second rotates the other three blocks
while fixing 1, with section $D P^{-1}$ there. The last one
acts only over block 1. Thus the required sum $4d-1$ holds
exactly for the indicated prefix chain.

## Eliminating three sections with their group labels

A section can carry a group label on each arrow. Compose these
decorated permutations by multiplying labels in traversal order.
The resulting group is a wreath product. Give $a,b,c,h$ arbitrary
labels, and $P,D,T$ identity labels. Thus each step contributes
precisely the input site's letter in the positive sequence test.

The block paths starting at $1,2,3$ visit respectively
$(1,3,2,2),(2,1,3,3),(3,2,0,1)$. Their equations, with the
decorations, are
$$
             c^2 h b=1,\qquad h^2 b c=1,\qquad b D a c h=1 .
$$
These are equivalent to $h=c$, $b=c^{-3}$ and $c=D a$.
In fact $h b=c^{-2}$ in the first equation gives $h=c$ in the
second, and the third now determines $c$. In particular the
labels on $c$ are exactly those on $a$ at the same input.

The remaining block path is $(0,0,1,0)$. Its permutation equation
on all sheets is
$$
                   D a c^{-3} P a^2=T.
$$
Multiply on the left by $c^3 a^{-1}D^{-1}=c^2$ to obtain (1).
On labels we make this same multiplication on both sides.
The equality at each starting sheet is preserved since the two
permutations agree there, so the appended labels cancel on the
right. In particular the missing relation at sheet 0 stays at
sheet 0. Writing $x_j$ for the labels on $a$ gives exactly (2),
including the pin since $a(0)=0$. All substitutions were reversible
over every group.

In the prescribed names $P_0$ recovers $a$, and $P_1,P_2$ recover
$P,D$. Thus no division by $d!$ occurs. Applying the positive
sequence bound with $q=16d+1$ proves (3).

## Two useful specializations

If $D=T$, then $P=c^3 a^{-3}$. The condition is simply
$c^3 a^{-3}\le T$. If also $P=T$, then $a^2=c^2$ commutes
with $T=c a^{-1}$ and fixes 0, so $a^2=c^2=1$. This gives
the [dihedral sections](imprimitive-sections-in-the-positive-sequence-test.md)
$a j=-j$, $c j=1-j$. Their group test reduces to $x_j=x_{j+1}$
for $j\ne0$.

At the other extreme, $P=1$ gives $a^2=c^2 T$.
For every choice the two permutations $a,c$ generate transitively
by (1) since $P\le D$ implies that $P$ preserves each cycle of
$D=c a^{-1}$. Thus $T=c^{-2}P a^2$ preserves each joint orbit.

[Checks](verify_nested_squares.py) compare the prescribed names,
increments, original words and reduced words in a free group.

## Reducing the group test to the cycle rank

Use the following three permutations and integer.
$$
 V=P^{-1}D,\qquad H=a^{-1}Da,\qquad K=a^{-2}Va^2,\qquad
 q=d+1-c(H)-c(K).
$$
Here $c(\cdot)$ counts cycles. We have
$$
                  K H=T^{-1},\qquad a K a^{-1}\le H.            \tag{4}
$$
The first assertion is (1) rearranged, the second follows from
$V\le D$. Form the connected bipartite graph on cycles of $H,K$
with one edge $i$ joining the cycle of $i$ in $H$ to the cycle
of $H i$ in $K$. Its cycle rank is $q$. It is even by permutation
signs.

**Exact reduction.** Choose any spanning tree. One can test (2)
by a group presentation with just $q$ generators and $q$ relators.
In particular $q=0$ always passes. No commutativity is needed.

Introduce $z_i=x_i x_{Hi}^{-1}$ on its edges. First impose just

* the product of the $z_i$ around each $H$ cycle in forward order,
* the product of $z_{H^{-1}j}$ around each $K$ cycle avoiding 0,
  in **reverse** order of $j$,

all equal to one. To see necessity put $y_j=x_j x_{a j}$.
Equation (2) at $T^{-1}i$ reads
$$
        x_{T^{-1}i} x_{a T^{-1}i}= x_i x_{a H i}
                       \qquad(i\ne T0)
$$
since $aH=D a$. Thus $z_i=y_{K H i}y_{H i}^{-1}$ there, giving
the second set of products. The first set telescopes directly.
Root the tree at the $K$ vertex containing 0. Solving these
products from the leaves towards the root eliminates each tree
letter once, leaving the $q$ other letters free.

For every $i$ let $m_i$ be the product of the $z$ letters on the
forward $H$ interval from $a H i$ up to but excluding $a K H i$.
Use the empty interval for equal ends. These ends lie in the same
cycle by (4). On a true assignment,
$m_i=x_{a H i}x_{a K H i}^{-1}$. On the free letters, even before
any further test, we have
$$
                  \prod_{j\text{ around a }K\text{ cycle}}
                          m_{H^{-1}j}=1                       \tag{5}
$$
in forward order. Indeed consecutive intervals concatenate, and
each complete turn has product one.

Starting at $x_0=1$, recover all $x$ along the full cycle by
$$
                 x_{T^{-1}i}=x_i m_i\qquad (i\ne T0).
$$
The final $q$ tests are exactly
$$
                z_i=x_i x_{H i}^{-1}
                    \qquad(i\text{ outside the tree}).          \tag{6}
$$
To see sufficiency process the same tree upwards again. At an $H$
vertex the one remaining identity follows from the product there.
At a nonroot $K$ vertex each verified incident edge says
$$
                 x_{K j}=z_{H^{-1}j}\,x_j\,m_{H^{-1}j}.
$$
The composite of these maps around the vertex is the identity by
the reverse $z$ product on the left and (5) on the right. Thus
the missing step holds too, giving the required identity on that
edge by cancellation. All edges now satisfy (6). Substitution
into the recovery of $x$ proves all the original relations.
Conversely the formulas recover the original $x$ from its $z$,
so this is an isomorphism of presentations.

## Where multiplicity can enter

The number satisfying (1) at cycle rank at most $q$ is
$\exp(O(d))d^{O(q)}$. Indeed $K H=T^{-1}$ has length excess
at most $q$, so the [prefix estimate](two-involutions-in-the-four-permutation-test.md#two-counts-for-the-unrestricted-number-of-cycles)
bounds the possibilities for $K,H$ in these names. Choose $D\le T$
and $E\le H$ in at most $16^d$ ways. A possible $a$ must send
$H,K$ to $D,E$ by conjugation and fix 0, so it is unique by
transitivity. Set $P=D(a^2 K a^{-2})^{-1}$.

Conversely the following construction uses only permutations on the
$d$ sheets. Take any $K H=T^{-1}$, any $D\le T$ and $E\le H$.
If the two ordered pairs $(H,K)$ and $(D,E)$ are conjugate by
a permutation $a$ fixing 0, this gives (1) with that $P$. Indeed
$a^2 K a^{-2}=a E a^{-1}\le D$, so $P\le D$, and (4)
reverses to (1). This gives a bijection. In these coordinates a
superexponential count requires $q\log d/d$ unbounded. The group
to test then has exactly the $q$ equations (6).

[Reduction checks](verify_square_cycle_rank.py) compare determinants
before and after both tree eliminations, and verify the free products
in (5) and all tree cases.
