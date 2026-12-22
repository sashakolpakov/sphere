# A commutator cube on four blocks of the twisted square

Use rightmost-first permutations. On $m$ names take a transitive
tuple $R,K,H$ with $R^2=1$, put $P=H^{-1}K$, and require
$$
             |P|+|R|+|K|+|HR|=2m-2,\qquad |B|=m-c(B).             \tag{1}
$$
A single unknown involution $V$ must satisfy
$$
             (VK)^2 V (VK)^{-2}=H^{-1}V R V H.                   \tag{2}
$$
Put a letter on one end of each $V$ pair, its inverse on the
other end, and the identity at fixed points. Require (2) with
these labels, reading labels in traversal order. The coefficients
are unlabelled. A pass means these word equations present the
trivial group. If there are $r$ passes for this fixed tuple, then
$$
                           r\le 192m\,S_{24m}.                    \tag{3}
$$

When $H=R$, condition (1) becomes the connected plane condition
for $R,K$ and (2) reads
$$
                (RV)^3=[V K V,K],\qquad
                       [a,b]=aba^{-1}b^{-1}.                      \tag{4}
$$
For involutive $K$ the number of passes in (4) is at most
$C^m$ for an absolute constant. This holds even with only the
binary test of the word equations.

## The two coefficient transports and the four unknown transports

Use four blocks of $m$ names with quotient permutations
$$
          y=(0\ 3\ 2),\qquad z=(0\ 1)(2\ 3),\qquad d=(1\ 2\ 3).
$$
Lift these to $Y,Z,D$. The transports for $Y,Z$ are identity
except for $Y_2=P,\ Y_1=R,\ Z_2=K$. Here a subscript gives the
source block. Identity transports connect all four blocks, so
the coefficient action is transitive. The returns on the cycles
of $y,z,y^{-1}z$ are respectively
$$
                    (P,R),\qquad (1,K),\qquad (KP^{-1}R,1).
$$
In the last list start the triple at block zero. Thus (1) says
$c(Y)+c(Z)+c(Y^{-1}Z)=4m+2$ as required in the
[twisted square](universality-of-the-pure-twisted-square-in-the-flag-mother.md).
A common full cycle extending both coefficients can be chosen
as in the [seven-block construction](seven-block-lifts-of-the-twisted-square.md).

Writing the four unknown transports as $A,B,C,E$, the equation
$D^2=YDZ$ gives
$$
          A^2=P B,\qquad C B=A,\qquad E C=R E K,\qquad B E=C .
$$
Set $V=C K^{-1}$. The first, second and fourth equations give
$$
          A=P C^{-1},\qquad B=P^{-1} A^2,\qquad
          E=C P^{-1} C^2=V H(VK)^2 .
$$
The remaining equation says $V=E^{-1} R E$, implying $V^2=1$.
After substituting for $E$ it becomes exactly (2). Conversely
these formulas give all solutions. The permutation $D$ recovers
$V$.

All steps hold verbatim for transports with group labels,
acting on a second coordinate by right multiplication. In
particular $V=E^{-1} R E$ forces the label at a fixed point
of $V$ to equal the identity, since $R$ has no labels. The
substitutions identify the group of (2) with the full
presentation $x_i x_{Di}=x_{Zi}$ of the
[three-block reading](a-twisted-square-in-the-three-block-mother-action.md).
Indeed the forward and backward substitutions hold in each
presented group with its universal labels, giving inverse
homomorphisms. With the coefficients fixed and transitive,
the [fixed coefficient count](universality-of-the-pure-twisted-square-in-the-flag-mother.md)
gives (3), using $4m$ names. Its lower-bound direction needs
no imposed orders on the square root or coefficients.

Taking $H=R$ in (2) and multiplying by $V$ on the right gives
(4), with the same labels. At the other extreme, setting $H=1$
gives $K^{-1}R K=V K V K^{-1} V$, precisely the
[universal matching equation](an-involution-and-short-cycles-in-the-universal-twisted-square.md)
with known coefficients $K^{-1}R K$ and $K$.

## Involutive $K$ in the commutator cube

Now $H=R$ and $K^2=1$, so (4) is
$$
                    (RV)^3=(VK)^4=:C_0 .                          \tag{5}
$$
The common power commutes with $RV,VK$, hence with $RK$.
The graph of $R,K$ is a connected alternating path or cycle
or a singleton, so $RK$ has at most two cycles. Thus there are
at most $2m^2$ choices for $C_0$. Each of $R,V,K$ inverts
$C_0$ by conjugation, so the $C_0$ cycles all have a common
length $s$ by transitivity. On their set take the three
induced involutions. Both powers now equal the identity.

Any binary labels on the quotient involution, zero at its
fixed points, that give the identity on each power separately
would lift to labels constant on the $C_0$ cycles satisfying
(5). The lift preserves nonzero assignments. Thus in counting
the quotient involutions we may use full column rank of the
two separate sets of zero-power equations.

For either coefficient $W=R,K$ on the quotient, look at its
alternating graph with the unknown involution, still denoted $V$.
Use $l=3$ for $R$ and $l=4$ for $K$. A path gives no equation
since its product permutation is a single cycle, visiting both
ends of each $V$ pair. A cycle of length $2j$, including a
doubled edge, gives two product cycles of length $j$ with
$j\mid l$. Each visits one end of every $V$ pair there. Its
one possible binary equation is the sum of the $j$ variables
multiplied by $l/j$. Keep one copy only if this multiplier is
odd. The retained tests therefore have $j=1,3$ on the first
side and $j=4$ on the second.

Each variable occurs in at most two retained rows. Their full
column rank implies that the variables can all be eliminated
by rows with just one remaining variable. Indeed on any nonempty
remaining set, if each nonempty row has at least two entries
then there are at most as many nonempty rows as columns.
Equality requires every remaining column to have two entries,
making the sum of the rows zero. Both alternatives contradict
full column rank.

At one end of each unknown pair mark the test type used to
eliminate it. Also mark the fixed sites. The decoder knows
the quotient coefficients. From a mark follow the other
$2j-1$ steps of that alternating cycle, starting and ending
with $W$, as soon as all required intermediate $V$ steps
are known. This determines the missing partner. Every step
thus taken is correct by induction, and the elimination order
guarantees completion without having to record that order.
There are only exponentially many mark lists.

Finally each projected value of $V$ lifts with at most $s$
choices of one image on its source cycle, since $V$ inverts
$C_0$. The extra cost $s^{m/s}$ is exponential. This proves
the bound including the common-power choices.

[Checks of the block and label equations, common-power quotient and decoding](verify_commutator_cube.py)
