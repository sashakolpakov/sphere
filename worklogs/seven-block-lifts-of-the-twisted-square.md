# Seven blocks over a fixed twisted-square quotient

In the [three-block action of the flag mother's colour kernel](a-twisted-square-in-the-three-block-mother-action.md)
one can insert a further system of seven blocks. This yields a family
with **one unknown permutation** $H\in S_m$. Write $|a|=m-c(a)$,
where $c$ counts cycles, and compose from right to left.

Fix any transitive tuple $P,h,w,k$ on $m$ names satisfying
$$
 |P|+|h|+|k|+|h^{-1}wP^{-1}|+|w^{-1}k|=2m-2.                 \tag{1}
$$
For each solution of
$$
                H w H^{-1} h H^2=P H k                        \tag{2}
$$
put $J=H^{-1}hH^2$. The filled stabilizer in the flag mother
$\Gamma=A_4*_{C_3}S_3$ is exactly
$$
  \left\langle x_i\ \middle|\
    x_i x_{Hi} x_{Ji}^{-1} x_{wJi}=x_{ki}\quad(0\le i<m)
  \right\rangle .                                             \tag{3}
$$
If $R$ solutions to (2) for the fixed tuple have trivial (3), then
$$
                        S_{42m}\ \ge\ R/(336m).
$$
In particular there is no factorial division for the names of the
fibre. Condition (1) itself is on five permutations with product one,
in the order $h^{-1}wP^{-1},P,w^{-1}k,k^{-1},h$.

## The block action and its first returns

On seven indices take the following images in order starting at zero.
$$
 y=(1,2,0,4,3,6,5),\quad z=(1,0,3,2,5,6,4),\quad
 d=(3,5,1,6,0,4,2).
$$
In this display the lists are arrays. Then $d^2=y d z$. Both $y,z$
are fixed-point-free and $di\ne zi$ everywhere. Thus no relation
of the base presentation $x_i x_{di}=x_{zi}$ kills a letter
by an immediate cancellation. Its triviality will follow from
the elimination at $m=1$.

For the lifts $Y,Z,D$ let $Y_i,Z_i,X_i$ act from block $i$ into
blocks $yi,zi,di$ respectively. All transports for $Y,Z$ are
identity except possibly
$$
               Y_2=P,\quad Z_3=h^{-1},\quad Z_5=w^{-1}k,
               \quad Z_6=w.
$$
The identity arrows of $Y$ at $0,1,3,5$ and of $Z$ at $2,4$
give a spanning tree on the seven blocks. Hence $\langle Y,Z\rangle$
is transitive precisely under the assumed tuple transitivity.

Each base cycle of a word contributes as many lifted cycles as the
cycle count of its return in one fibre. The three $y$-cycles
contribute $3m-|P|$ altogether. The three $z$-cycles contribute
$3m-|h|-|k|$. The $y^{-1}z$-cycles are the singletons 0 and 5
and the cycle $(1\,2\,4\,6\,3)$. Their transports are
$1,w^{-1}k,h^{-1}wP^{-1}$, respectively. This gives
$$
 c(Y)+c(Z)+c(Y^{-1}Z)=7m+2
$$
exactly at (1).

For completeness this last equality gives a common full cycle
above $Y,Z$ in transposition length. Start with $Y$ and whenever
it has several cycles, right multiply by a transposition joining
two of them and splitting a cycle of $Y^{-1}Z$. Such two names
exist by transitivity, which persists because no old cycles were
separated in the first permutation. At a full cycle $L$ one has
$|L|=|Y|+|Y^{-1}L|$ for the original $Y$, and the preserved
cycle sum gives $|L|=|Z|+|Z^{-1}L|$. Fix any such $L$ once
for all $H$.

## Eliminating the unknowns

Over each block the equation $D^2=YDZ$ says
$X_{di}X_i=Y_{dzi}X_{zi}Z_i$. These are the following seven
equations, valid in any group.
$$
 \begin{array}{lll}
 X_3 X_0=X_1, & X_5 X_1=X_0, & X_1 X_2=X_3,\\
 X_6 X_3=X_2 h^{-1}, & X_0 X_4=X_5, &
 X_4 X_5=P X_6 w^{-1}k,\\
 X_2 X_6=X_4 w .
 \end{array}
$$
Put $H=X_5$, $A=X_0^{-1}$. The first five equations give
$$
     (X_0,\ldots,X_6)=
 (A^{-1},H^{-1}A^{-1},A,H^{-1},AH,H,A h^{-1}H).
$$
The last equation now gives $A=H w H^{-1} h$, so $X_6=Hw$.
The penultimate equation is precisely (2). This proves a bijection,
also for solutions over a noncommutative coefficient group.

Now perform the same substitutions with transports in
$K^m\rtimes S_m$ for an arbitrary group $K$, using right
multiplication of the second coordinate for labels. Keep all
coefficient permutations unlabelled. The transport above $H$ takes
$(i,a)$ to $(Hi,a x_i)$. Reading (2) from right to left on both
sides, the four labels on the left are exactly those in (3),
since the inverse crossing reads the inverse label at $Ji$.
The right side reads only $x_{ki}$. The seven substitutions
and their inverse therefore give Tietze eliminations on the
label groups. Concretely one may take $K$ to be either of the
two presented groups, using the universal labels to get mutually
inverse homomorphisms. By the twisted-square calculation this
is the full quotient by the based first returns. In particular
at $m=1$ the only relation is $x^2=x$.

The named three-block table on $3(7m)$ sites recovers $Y,Z,D$
by the cyclic transports. Its induced index in $\Gamma$ is
$24\cdot21m$, giving native size $42m$. An isomorphism between
two named tables must centralize the two fixed anchor permutations.
It acts by one common rotation on the three blocks and hence
induces a simultaneous conjugacy of $Y,Z,D$. For the fixed lifts
$Y,Z$ such a conjugator is determined by one site image by
transitivity. This costs at most $7m$ choices, including any change
of seven-block coordinates. In the recovered names $X_5=H$.
The usual factor of 48 for colours and shore proves the count.

[Checks of the block identities and the word substitutions](verify_seven_block_lifts.py)

## Containing the original equation

Every transitive twisted square $D_0^2=Y_0 D_0 Z_0$ with
$c(Y_0)+c(Z_0)+c(Y_0^{-1}Z_0)=m+2$ occurs among these lifts.
Take $P=w=Y_0$, $h=1$, $k=P Z_0 P^{-1}$. Then (1) is the
given cycle equality, and (2) reads $H P H=P H k$. Multiplying
on the right by $P$ gives the original equation for $D_0=H P$.
This argument still works on lifting the unknown to any group of
labels. In particular, the [two choices on each eight indices](independent-solutions-of-one-connected-twisted-square.md)
give at least $2^r$ rigid solutions to one fixed instance of (2)
at $m=8r$. Here rigidity means that every group labelling satisfying
the lifted equation with fixed coefficients has all labels trivial.
