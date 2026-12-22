# Eliminating nilpotent differences between cube solutions

Keep the [positive cube](the-positive-cube-suffices-for-an-upper-bound.md)
and its [block notation](cyclic-quotients-and-subnormal-stabilizers-in-the-positive-cube.md).
Composition is rightmost first. The next restriction needs just
the **ordinary determinant**. It allows a nonregular coefficient
action with a point stabilizer that normally generates the whole
group.

Fix $b$ blocks with the same name set $\Omega$ in each. Prescribe
the block permutations $c,d,p$ of $C,D,W$ and fix all of $C,D$.
Denote the transports on the fibre by $A_i,B_i,U_i$ respectively.
Put $a=pi$, $j=ca$, $k=pj$. Then $W^2 C W=D$ reads
$$
                        U_k U_j A_a U_i=B_i.                      \tag{1}
$$
Suppose the exponent matrix of $w_x w_{CWx} w_{WCWx}$ has
determinant of absolute value three, as it must if the positive
group is $C_3$.

**Theorem.** Let $N\le\operatorname{Sym}(\Omega)$ be nilpotent,
normalized by the $A_i,B_i,U_i$. Any second solution of (1)
with transports $U_i q_i$ for $q_i\in N$ is identical to the
first. No group or determinant test is required of the second
solution. In particular the transport cosets modulo a normal
nilpotent subgroup already determine every lift that passes.

## Integral calculation

First allow any normalized subgroup $N$. Put
$$
                  P_i=A_a U_i,\qquad Q_i=U_j A_a U_i .
$$
The exponent matrix $M$ acts on $b$ columns of functions on
$\Omega$ by
$$
                  (M t)_i=t_i+P_i^{-1}t_j+Q_i^{-1}t_k,           \tag{2}
$$
where $g e_x=e_{gx}$ on indicator vectors. Indeed the evaluation
at $x$ of $P_i^{-1} t_j$ is $t_j(P_i x)$.

Let $I$ be the sublattice of $\mathbb Z^\Omega$ of vectors
whose sum on every $N$ orbit is zero. The quotient is free on
the orbits. Formula (2) preserves $I^b$. On the quotient the
induced matrix has row sum three and integral entries. Its
determinant is divisible by three and divides $\det M$ by
block triangularity in an adapted integral basis. Consequently
the restriction of $M$ to $I^b$ is unimodular.

For each $N$ orbit $O$ put
$$
                T_O=N/([N,N]N_x),\qquad x\in O.
$$
Here $N_x$ fixes $x$. This is an abelian quotient independent
of the chosen $x$ since the stabilizers in one orbit are
conjugate in $N$. There is a surjection
$$
           I\longrightarrow T=\bigoplus_O T_O,\qquad
           e_{g x}-e_x\longmapsto [g]_O\quad(g\in N,\ x\in O).  \tag{3}
$$
To see this use differences from one basepoint per orbit as
a basis. The choice of transporter is immaterial modulo its
stabilizer, and subtracting differences gives exactly the
formula at any other point. A permutation normalizing $N$
carries $T_O$ to the group for the image orbit by conjugation.
Thus (3) intertwines all the operators of (2). The induced
endomorphism on $T^b$ is surjective by the unimodular restriction
and hence invertible by finiteness.

Subtract the two equations (1) multiplicatively. They give
$$
               (Q_i^{-1}q_k Q_i)(P_i^{-1}q_j P_i)q_i=1 .
$$
Apply the map $q\mapsto ([q]_O)_O$ from $N$ into $T$. This
map is equivariant under the normalizer. Its images of $q_i$
therefore lie in the kernel of (2) on $T^b$. They all vanish.
In particular the differences belong to the smaller candidate
$$
                  N'=\bigcap_{x\in\Omega}[N,N]N_x .              \tag{4}
$$
This is again normalized by all the transports.

If $N$ is nontrivial and nilpotent, take a moved point.
Its stabilizer is contained in a maximal proper subgroup, which
is normal by the normalizer property of finite nilpotent groups.
The quotient by that maximal subgroup is cyclic of prime order,
so (4) is proper. Iteration ends at the identity and proves the
theorem. In general one may iterate until every point stabilizer
maps onto the abelianization of the current group.

## Consequences on a fibre

* For prescribed affine coordinates on a vector space over a finite
  field, if all three transports are affine, their linear parts
  determine the missing translations uniquely. The normal subgroup
  here consists of the translations. No assumption on the linear
  group is needed.
* For two or three points per block there is at most one lift
  above $p$. Indeed the signs of two solutions differ by a
  homogeneous solution of the block equations over $\mathbb F_2$.
  The matrix on block names has determinant $\pm3$ by the same
  orbit-sum argument, using the whole fibre as one orbit. Thus
  the signs agree and $A_2,A_3$ are nilpotent.
* On four points the same sign argument puts all differences
  in $A_4$. Modulo its normal Klein four group $V$, at most
  $3^b$ possibilities remain. The theorem applied to $V$ gives
  at most one lift for each of these possibilities. The three
  solutions in the [degree-four example](cyclic-quotients-and-subnormal-stabilizers-in-the-positive-cube.md#the-stabilizer-hypothesis-matters)
  occupy the three different cosets for $b=1$.

There is a more precise four-point test. Set
$\sigma_i=\operatorname{sgn}(P_i)$ and
$\tau_i=\operatorname{sgn}(Q_i)$, determined by the fixed data
and the forced signs. Form the matrix
$$
           (S t)_i=t_i+\sigma_i t_j+\tau_i t_k .
$$

Conjugation on $A_4/V$ acts by sign, so projecting the
multiplicative difference equation gives $St=0$ modulo three.
Relative to a fixed passing solution the vector $t$ determines
the cosets modulo $V$. Hence the number of passing lifts is at
most $3^{\dim_{\mathbb F_3}\ker S}$. In particular it is at
most three if all transports are even. More generally $S$ is
invertible modulo two by the block determinant, hence has
nonzero integer determinant and the same bound is at most the
three-part of $|\det S|$.

The three-lift bound with even transports is already attained
on two blocks. On $0,\ldots,7$ take the consecutive blocks of
four. Use $C=(1\,2\,3)$ and $D$ with image list
$(5,4,7,6,3,1,0,2)$. Fix $p$ to interchange the blocks. There
are three passing lift pairs $(U_0,U_1)$, in local names
$0,1,2,3$,
$$
 \big(1,(0\,1)(2\,3)\big),\qquad
 \big((1\,3\,2),(0\,2\,3)\big),\qquad
 \big((0\,2\,1),(0\,1\,3)\big).
$$
They occupy the three constant vectors relative to the first
choice in the quotient $A_4/V$. The pair $C,D$ satisfies the
cycle equality. The check below eliminates the group words
and verifies the restriction of (2) on all six integral
difference coordinates.

[Checks of relative products, the integral restriction and
the four-point test](verify_cube_augmentation.py).
