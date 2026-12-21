# A free group automorphism from the four-block action

Use the [two squares in the flag mother](two-squares-on-four-blocks-in-the-flag-mother.md).
Keep the permutations $a,D,H,K,T$ and write
$$
 E=a K a^{-1},\qquad F=H E^{-1},\qquad L=D^{-1}T .
$$
Thus $a(0)=0$, $K H=T^{-1}$, $a H a^{-1}=D$,
$E\le H$, $D\le T$. Set $q=d+1-c(H)-c(K)$ as before.

**Theorem.** Before testing the group, the $q$ equations in the
cycle-rank reduction already have the form
$$
   z_s=\phi(z_s)
$$
on a free basis of $F_q$, with $\phi\in\operatorname{Aut}(F_q)$.
Thus to obtain a pass it suffices and is necessary that the words
$z_s^{-1}\phi(z_s)$ normally generate $F_q$. In particular the
test is invariant under conjugating the automorphism by any change
of free basis. In abelianization its matrix $A$ must satisfy
$\det(I-A)=\pm1$ at a pass, and always satisfies $\det A=\pm1$.

## A second full cycle

We have
$$
           L K F=D^{-1} E^{-1}=a T a^{-1},\qquad
           |L|+|K|+|F|=d-1.                                    \tag{1}
$$
Indeed $K F E=T^{-1}$, and the three lengths are
$c(H)-1,d-c(K),c(K)-c(H)$ respectively.
Form a graph with one vertex per $K$ cycle and one per cycle
of $F$ and of $L$, including fixed points. For each $j$ join
its $K$ vertex once to its $F$ vertex and once to its $L$ vertex.
It is connected by (1), with $2d+1$ vertices and $2d$ edges.
Hence it is a tree.

## The forward substitution

In any group take tuples $z$ satisfying the two product conditions
of the reduction. More precisely, write
$$
             z_i=u_i u_{H i}^{-1},\qquad
             \prod_{j\in C}^{\rm reverse} z_{H^{-1}j}=1
                   \quad(C\text{ a }K\text{ cycle avoiding }0). \tag{2}
$$
The first formula is equivalent to product one in forward order on
every $H$ cycle, by successive substitution. The tuple $u$ is
defined up to right factors constant on $H$ cycles. These $z$
tuples are freely parametrized by the $q$ off-tree letters.

With $x_0=1$ solve
$$
       x_{Kj}=x_{H^{-1}j}u_{a j}u_{a K j}^{-1}\qquad(K j\ne0).
                                                                    \tag{3}
$$
This runs along $K H$, with the step back to 0 omitted. The
right factors in $u$ cancel since $a K a^{-1}=E\le H$.
The substitution sends $z$ to $z'_i=x_i x_{H i}^{-1}$.
Indeed the last two factors of (3) give exactly the interval
product of the reduction. The output satisfies (2) since
$$
 z'_{H^{-1}j}=(x_{K j}u_{a K j})(x_j u_{a j})^{-1}
                                                     \quad(Kj\ne0).
$$
It remains to show that this substitution has a word inverse.

## Solving backwards

Given $z'$ satisfying (2), abbreviate
$$
                   Z_i=z'_{H^{-1}a^{-1}i}.
$$
Choose arrays $X,Y$ with
$$
          X_{D^{-1}i}X_i^{-1}=Z_i,\qquad
          Y_{E i}Y_i^{-1}=Z_i\quad(E i\ne0).
$$
The first equation is for all $i$. They are solvable because
$Z_i$ is the difference at the $D$ step ending at $i$, with
product one in forward order, and has product one in reverse
order along every $E$ cycle avoiding 0. The cycle through 0
has one step omitted. Take $X_0=1$. All possible choices are
$X_i b_i,Y_i v_i$ for $b$ constant on $D$ cycles with $b_0=1$
and $v$ constant on $E$ cycles.

Write $p_i=X_i^{-1}Y_i$. To invert (3) we must take
$$
        x_{a^{-1}i}=X_i b_i,\qquad u_i=b_i^{-1}p_i v_i.
$$
Indeed the equations for $X,Y$ are exactly the prescribed output
and (3) in these names. The only remaining task is to enforce
the reverse products of (2) on $u_i u_{H i}^{-1}$.

Define
$$
            B_j=b_j b_{L j}^{-1},\qquad
            V_j=v_{F^{-1}j}v_j^{-1}.
$$
Since $H^{-1}=T K=E^{-1}F^{-1}$, the factor for the reverse
product at $j$ is
$$
         b_{L K j}^{-1}\ p_{H^{-1}j}\, V_j\, p_j^{-1}\ b_j .
$$
Thus after a cyclic shift, the reverse product condition at any
$K$ cycle avoiding 0 is precisely
$$
      \prod_{j\text{ on cycle}}^{\rm reverse}
                    B_{K j}\,p_{H^{-1}j}\,V_j\,p_j^{-1}=1 .       \tag{4}
$$
The $B$ labels have forward product one on every $L$ cycle.
This is their only restriction. Indeed integrating around those
cycles with $b$ constant on $D$ cycles uses the incidence tree
of $D,L$ (their product is full with additive lengths). Starting
at $b_0=1$ gives unique $b$. Similarly the $V$ labels must have
forward product one on each $F$ cycle. This suffices for integration
to $v$ constant on $E$ cycles, unique up to a right factor per
$H$ cycle. The incidence graph of $F,E$ is a tree in each $H$
cycle since $F E=H$ with additive lengths.

These conditions and (4) use each $B_j$ once at its $L$ vertex
and once at its $K$ vertex, with the latter occurrence omitted at
the root. The same holds for $V_j$ with $F$ in place of $L$.
By the tree in (1), rooted at the $K$ cycle of 0, solve all the
unknowns uniquely by processing leaves first. The remaining right
factors of $v$ have no effect on the recovered $z$. Thus every
output has a unique input, computed by multiplication and inversion
alone. Applying this in the free group on the off-tree letters
proves the automorphism assertion.

[Checks](verify_four_block_automorphism.py) run the substitutions
in both orders on independent free letters, including mixed prefixes
and nonzero cycle ranks.
