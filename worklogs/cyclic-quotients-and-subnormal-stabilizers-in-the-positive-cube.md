# Cyclic quotients and subnormal stabilizers in the positive cube

Use the [common cube test](the-positive-cube-suffices-for-an-upper-bound.md).
Permutations act rightmost first. Fix a transitive pair $C,D$ on
$n$ names. Count permutations $W$ with
$$
   W^2 C W=D,\qquad
   \langle w_x\mid w_x w_{CWx}w_{WCWx}=1\ \text{for all }x\rangle
                  \simeq C_3 .                                  \tag{1}
$$
These are the same words by $w_x=z_{Wx}$ and rotation. Every
letter equals the same generator since the constant assignment
onto $C_3$ is surjective. No cycle sum condition is used here.

**Uniqueness.** If a point stabilizer in $\langle C,D\rangle$ is
subnormal, there is at most **one** solution. More generally fix
an invariant partition into $b$ blocks of size $f$ and prescribe
the action of $W$ on the blocks. If the point stabilizer is
subnormal in its block stabilizer, there is at most one lift.
Existence forces $3\nmid f$. This includes arbitrary finite
nilpotent permutation groups on the fibres with no bound on
their order or class. If the fibre action of the block stabilizer
is regular, it must be cyclic whenever there is a solution.

The mechanism is automatic preservation of further blocks.
Even when no action of $W$ on these smaller blocks is prescribed,
a regular quotient of the coefficient action inside a block is
forced to be cyclic and $W$ must act by translations in its
coordinates. The proof uses the whole group condition in (1).

## Regular coordinates

Write $c,d,p$ for the actions of $C,D,W$ on the $b$ blocks.
The equations descend and the group on these blocks is also
$C_3$, being a quotient that maps onto $C_3$. Thus its exponent
matrix $M$ has determinant of absolute value three and rank
$b-1$ modulo three. In the row starting at $i$ write
$$
             a=pi,\qquad j=ca,\qquad k=pj .
$$
The three variable occurrences in that row have indices $i,j,k$.

Let $K$ be a finite group. Suppose a coordinate $s_x\in K$
attains every value on each block, and for $x$ in block $i$
$$
          s_{Cx}=\gamma_i s_x,\qquad s_{Dx}=\delta_i s_x .       \tag{2}
$$
There can be many names at a given coordinate. We assume no
formula for $s_{Wx}$.

Take any irreducible complex unitary representation $\rho$ of
$K$ of dimension $r$. Consider matrices $V_i\in U(r)$, one per
block, satisfying
$$
              V_k V_j \rho(\gamma_a) V_i=\rho(\delta_i)
                          \qquad (1\le i\le b).                  \tag{3}
$$
The exponent matrix is $M$. The [matrix count](a-matrix-count-for-group-equations-by-independent-translations.md)
gives existence. For any solution put
$$
        w_x=\rho(s_x)^{-1} V_i^{-1}\rho(s_{Wx}) .                 \tag{4}
$$
These satisfy (1). Indeed the product starts with
$\rho(s_x)^{-1}V_i^{-1}$, the next junction contributes
$\rho(\gamma_a)^{-1}$, the following junction cancels and the
last coordinate is $\rho(\delta_i)\rho(s_x)$. Equation (3)
finishes the cancellation.

Thus all expressions (4) equal one $h$, $h^3=1$. Choose $x_i$
of coordinate one in each block, and put $u_i=s_{W x_i}$.
Then
$$
       V_i=\rho(u_i)h^{-1},\qquad
       h^{-1}\rho(s_x)h=\rho(u_i^{-1}s_{Wx}).                    \tag{5}
$$
The second identity specifies the conjugation on all $\rho(K)$.
Two choices of $h$ therefore differ by a scalar by irreducibility,
and there are at most three choices by the cube relation.

All these matrix solutions are nonsingular. Indeed a vector in
the Jacobian kernel gives matrices solving (3) over complex
dual numbers, with $\epsilon^2=0$. Formula (4) is an assignment
in the group of invertible matrices over this ring, so it still
has a common value with cube one. In (5) the first-order change
of $h$ relative to its original value commutes with the irreducible
representation. It is scalar, and $(1+\epsilon t)^3=1$ forces
$t=0$. Thus every $V_i$ is unchanged to first order.

The absolute signed count in (3) is $3^r$. There are at most
three solutions, proving $r=1$. Since this holds for every
irreducible representation, $K$ is abelian. For clarity, the
regular representation splits into irreducibles by taking
orthogonal complements. Its matrices therefore commute and it
is faithful. Applying (5) to these one-dimensional constituents
now proves the full coordinate formula
$$
                           s_{Wx}=u_i s_x .                      \tag{6}
$$
For fixed $p$ the possible lists $(u_i)$ number at most
$|K[3]|$, where $K[3]=\{v:v^3=1\}$. Indeed
$u_k u_j\gamma_a u_i=\delta_i$ by (2) and (6). Dividing two lists
gives a solution of the homogeneous block words in the abelian
group $K$, hence a constant of cube one.

## Why the regular coordinate is cyclic

We first exclude a cyclic factor of order divisible by three.
Then we exclude a quotient $\mathbb F_q^2$ for each prime $q\ne 3$.
This suffices by the decomposition of finite abelian groups. Use
the images of the coordinates and transports in each quotient.

In fact $3\nmid n$ even without (2). The full exponent matrix
has determinant $\pm3$ and column sums three. It acts
unimodularly on the integral sum-zero lattice, since its action on
the rank-one quotient is multiplication by three. If $3\mid n$,
the all-ones vector belongs to this lattice modulo three and is
killed by the matrix, by the row sums. This is impossible. Thus
no order-three quotient in (2) is possible, since transitivity
makes the coordinate fibres within each block equally large.
Indeed any block loop carrying one coordinate to another acts by
a left multiplication and pairs the entire corresponding fibres.

If $q\ne3$, take the $q$ by $q$ unitary matrices
$$
       X e_t=e_{t+1},\qquad Z e_t=\exp(2\pi\mathrm i t/q)e_t
                  \quad(t\in\mathbb F_q).
$$
Use $\rho(s,t)=X^s Z^t$ as the chosen matrices for (3). They
multiply according to the group law up to scalars, so (4) and
(5) hold modulo scalars for every solution of (3). By (6) the
common projective class $h$ commutes with $X,Z$ projectively.
A representative conjugates each to a scalar multiple of itself,
with multipliers $q$-th roots by taking powers. Multiplying the
representative by suitable powers of $X,Z$ removes both multipliers.
A matrix commuting with both is scalar, since $Z$ has simple
spectrum and $X$ cycles the eigenspaces. Thus $h$ has order
dividing $q$ projectively, and $h^3=1$ makes it projectively
trivial.

Consequently each $V_i$ is a scalar times the prescribed
$\rho(u_i)$. Two such solutions differ only by scalar ratios
satisfying the homogeneous block words, allowing at most three
solutions. Again they are nonsingular. Reduce a dual-number
solution projectively modulo invertible scalar matrices.
The lifted $h$ is represented up to scalars by $I+\epsilon H$,
and its cube being scalar forces $H$ scalar. Therefore all
first-order changes are scalar multiples of the corresponding
$V_i$ and their coefficients are killed by $M$, hence zero.
The absolute signed count $3^q$ is impossible. This excludes all
the remaining primes and proves cyclicity.

## Counting lifts along a subnormal chain

Put $L=\langle C,D\rangle$. In the block containing a chosen
name let $B$ be the setwise block stabilizer and $H$ the point
stabilizer. Thus $[B:H]=f$. If $H\le N\triangleleft B$, choose
one $g_i\in L$ carrying this block to block $i$. In block $i$
the name $g_i bH$ has coordinate $bN\in B/N$. The transports
in (2) are the images of
$g_{ci}^{-1}C g_i$ and $g_{di}^{-1}D g_i$.
Thus **every** such quotient must be cyclic of order prime to
three on a pass. Moreover $W$ preserves the finer partition by
cosets of $N$. Its action there is unique, since $K[3]=1$.

Now take any chain
$$
                    B=B_0\trianglerighteq B_1
                      \trianglerighteq\cdots
                      \trianglerighteq B_s=H
$$
with each subgroup normal in the preceding one. At every step
the new setwise block stabilizer at the chosen name is $B_i$.
Each successive action is forced, down to individual names.
Multiplying indices shows $3\nmid f$. There is no charge for
the chain, which depends only on the coefficient action and
given partition. Taking the indiscrete partition gives uniqueness
for the entire pair when $H$ is subnormal in $L$.

For the nilpotent assertion take the induced permutation group
of $B$ inside the block. Each proper subgroup of a finite
nilpotent group is strictly smaller than its normalizer. Indeed
take the first term of the upper central series outside that
subgroup. Its commutators with the subgroup lie in the preceding
term. Iterating normalizers and taking preimages gives the required
chain. For a regular induced action $H$ itself is normal in $B$,
so the one-step estimate applies directly.

## Two consequences without a subnormality assumption

One can canonically repeat this procedure. At each step take
$N$ to be the normal closure of $H$ in the current block
stabilizer $B$. Stop when $N=B$. Starting with the indiscrete
partition, the action of $W$ on the resulting partition is
unique and the number of blocks is prime to three. Any remaining
choices lie inside blocks whose stabilizer is normally generated
by the point stabilizer. A natural symmetric action on at least
three names already has this latter property.

Also the simultaneous centralizer of $C,D,W$ is cyclic of order
prime to three. Indeed it is free on names by transitivity of
$C,D$. Its orbits are blocks for all three permutations. Identify
each orbit with the centralizer by naming $s^{-1}$ applied to a
chosen representative by $s$. The maps $C,D$ commute with the
action, so their transports in these coordinates are left
multiplications. Apply the regular-coordinate assertion.

Even one overlap of a relabelling with its conjugate forces it to
be an automorphism. Set $Z=\operatorname{Cent}(C,D)$. Then
$$
              Z\cap W^{-1} Z W=\operatorname{Cent}(C,D,W).
$$
For $z_0$ on the left put $z_i=W^i z_0 W^{-i}$. Both $z_0,z_1$
commute with $C,D$. Since $D=W^2 C W$, commutation of $z_1$
with $C$ gives $D z_0 D^{-1}=z_3$, so $z_3=z_0$. Now
$D z_1 D^{-1}=z_1$ gives $C z_2 C^{-1}=z_2$. Commutation of $z_0$
with $C$ in turn gives $D z_2 D^{-1}=z_2$. Thus
$\langle z_0,z_1,z_2\rangle$ acts freely inside $Z$ and is
normalized by $W$. Use its orbits as blocks and the same
coordinates as above. Formula (6) makes $W$ commute with this
group since the group acts by right translations. Hence
$z_1=z_0$, as claimed.

## The stabilizer hypothesis matters

On names $0,1,2,3$ put $C=(1\,2\,3)$ and $D=(0\,2\,1)$.
They generate $A_4$ and $c(C)+c(D)+c(CD)=6$. The point
stabilizer is a subgroup of order three, maximal and nonnormal.
All three permutations
$$
            (0\,1)(2\,3),\qquad (0\,1\,3),\qquad (0\,2\,3)
$$
solve (1). The verifier checks that these exhaust the solutions
of the permutation equation and eliminates letters in the three
presentations to give a single generator of order three each time.
Thus uniqueness can already fail within the cycle equality at
degree four.

[Examples and checks of the transport equations and lift counts](verify_positive_cube_fibres.py).
