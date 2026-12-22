# Three banks of the twisted square from one positive conjugator

Use rightmost-first composition. Write $|D|=n-c(D)$ for transposition
length and $D\le H$ for $|D|+|D^{-1}H|=|H|$. Let $A$ be the numerical
full cycle on $n$ names. Fix **any** $P,Q\le A$ and vary $E$ with
$$
   c(E)=c(P)+c(Q)-1,\qquad
   K=P E Q^{-1}\ \text{full},\qquad E\le K.                      \tag{1}
$$
Put one group letter $z$ on each $E$ cycle. Impose the positive
products in forward order on every $P$ and $Q$ cycle. Require that
these words force all letters to one, over arbitrary groups.

Let $B_n$ be the maximum number of successful $E$ at one fixed
$P,Q$. Let $L_n$ count the
[noncrossing conjugators](two-noncrossing-orders-and-a-conjugator-in-the-free-mother.md),
also maximized over the two fixed permutations. Then
$$
                  L_n\le 4^n B_n,\qquad
                  B_n\le 16^{3n}\,432n\,S_{18n}.                 \tag{2}
$$
In the first inequality one can restrict $B_n$ to $P,Q$ of equal
cycle type. By the cited comparison with $L_n$, **unbounded**
$\log(1+B_n)/n$ **is necessary and sufficient** for the
superexponential lower bound on unmarked inputs. In particular one
can seek the lower bound by imposing just the following two
permutation conditions on an unknown $E$ of length $n+1-c(P)-c(Q)$,
in addition to the two positive word lists.

* $E$ joins the cycles of $Q^{-1}P$ in a tree.
* $P$ and $E Q E^{-1}$ are plane in the difference convention.

Indeed for any input with $K$ full, set
$$
                 R=A^{-1}P,\qquad T=Q^{-1}A .
$$
Then $R\le A^{-1}$ and $T\le A$. The factorization
$A^{-1}K A=R E T$ is shortest since the three lengths sum to
$n-1$. Thus minimal transposition lists for $R,T,E$ together
give a tree, and the $R,T$ components are exactly the cycles of
$T R=Q^{-1}P$. Conversely a tree of joins on these cycles gives
$K$ full. The remaining prefix in (1) is exactly
$$
             c(P)+c(E Q E^{-1})+c(P E Q^{-1} E^{-1})=n+2.
$$
Transitivity of $P,E Q E^{-1}$ at a group pass follows by rank.
Indeed their two word lists in $E$-constant letters are the given
lists, and every joint orbit supplies a separate additive row
dependency by summing on the two sides. There is room for only
one. The same argument applies to $P,Q$.

## Splitting a conjugator by two simultaneous trees

Start with a pass counted by $L_n$. Thus $P=V Q V^{-1}$,
$c(P)=c(Q)=c(V)=g$, and the positive $Q$ words on $V$-constant
letters force all letters to one. In particular the $g$ by $g$
intersection matrix on $Q$ and $V$ cycles is invertible over
the reals. We claim there is a prefix
$$
     C\le V,\qquad |C|=g-1,
     \qquad C Q,\ C Q^{-1}VQ\ \text{both full}.                  \tag{3}
$$
This selection needs only the matrix condition and transitivity
of $Q,V$.

Partition the cycles of $V$ arbitrarily into $I,J$. Consider
two spaces of real functions on the names,

* $a$ constant on $Q$ cycles and on each member of $I$,
* $b$ constant on $V$ cycles with $b\circ Q$ constant on each
  member of $J$.

If chords within $I$ have rank $r_1$ on the $Q$ cycles and
chords within $J$ have rank $r_2$ on the $Q^{-1} V Q$ cycles,
these spaces have dimensions $g-r_1$ and $g-r_2$. For the second
use the bijection $b\mapsto b\circ Q$. Put $d=b\circ Q-b$ and
let $\bar d$ be its orthogonal projection to the $V$-constant
functions, obtained by taking means. Then
$$
              \langle a,\bar d\rangle=\langle a,d\rangle=0.
$$
The first equality uses constancy of $a$ on $I$ and of $d$ on
$J$. The second uses invariance of $a$ under $Q$. Moreover
$$
                \langle b,\bar d\rangle=\langle b,d\rangle
                                 =-\tfrac12\|d\|^2 .
$$
So the only kernel of $b\mapsto\bar d$ in the second space is the
constants by transitivity. The pairing of the $Q$-constant with the
$V$-constant functions is nonsingular by the intersection matrix.
Consequently
$$
                  (g-r_1)+(g-r_2-1)\le g .
$$
This proves $r_1+r_2\ge g-1$ for every split. Apply the
[simultaneous tree criterion](stabilizing-positive-cycle-words-in-the-middle-coefficient.md#a-simultaneous-tree-split)
on the $V$ cycles with projections to the two indicated sets of
$g$ cycles. Rotating the noncrossing components of the chosen
chords in $V$ order gives exactly (3).

Set $E=V C^{-1}$. This has $2g-1$ cycles and
$K=V Q C^{-1} Q^{-1}$ is full by the second tree. Here one can
invert a tree of joins without changing the join property.
Furthermore
$$
           E^{-1}K=C Q C^{-1}Q^{-1},\qquad
           |E^{-1}K|\le 2g-2=c(E)-1.
$$
Fullness gives equality. Thus $E\le K$ and also $C\le E^{-1}K$.
The latter prefix gives at most $4^n$ possible $C$ for fixed
$E,P,Q$, by noncrossing on each cycle. It recovers $V=E C$.

For $E$-constant letters we have $z_{V i}=z_{C i}$. The $P$ words
read along the corresponding $Q$ cycles therefore replace every
$z_i$ by $z_{C i}$. Together with the $Q$ words this forces
$z_i=z_{C i}$ at every site. Indeed the incidence graph of $C,Q$
cycles is a tree by (3). At a $Q$ vertex a last missing equality
follows by cancellation between the two products. At a $C$ vertex
it follows by transitivity of equality around the cycle. Leaf
deletion proves the assertion. This gives $V$ invariance, and
the old group test applies. Conversely $V$-constant assignments
satisfying the old words give the new ones since $E\le V$.
This proves the first inequality of (2).

## The bank permutations

For arbitrary (1) use $R,T$ above and put
$$
       d=E T,\qquad \pi=E A d,\qquad H=A^{-1}E^{-1}A R d .
$$
Then $E\le d$, $c(d)=c(P)$, and $R d=A^{-1}K A$ is full.
Also $H=A^{-1}E^{-1}K A$ has length $c(E)-1$.

On $3n$ names in banks $r,s,l$ define two permutations by
$$
 \begin{array}{c|ccc}
       &r_i&s_i&l_i\\ \hline
   S&s_i&l_i&r_{\pi i}\\
   Z&r_{E i}&l_{d^{-1}i}&s_{d i}
 \end{array}
$$
Set $X=S Z S^{-1}$ and $Y=S X^{-1}$, so $S^2=Y S Z$.
The other permutations needed are
$$
 \begin{array}{c|ccc}
       &r_i&s_i&l_i\\ \hline
   X&l_{d\pi^{-1}i}&s_{E i}&r_{E A i}\\
   Y&r_{\pi d\pi^{-1}i}&l_{E^{-1}i}&s_{E A i}\\
   U_0&r_{(E A) H (E A)^{-1}i}&s_{d E^{-1}i}&l_{T^{-1} A i}.
 \end{array}
$$
Let $W_0=U_0 X$, $\tau=(l_0,W_0 l_0)$,
$U=\tau U_0$, $L=Z U$ and $W=U X$. In particular
$$
             W_0 l_i=r_{E A H i},\qquad
             W_0 r_{E A i}=l_{T^{-1}A i},\qquad
             W_0 s_i=s_{d i}.                                   \tag{4}
$$
The sites of the transposition lie on opposite banks $l,r$.

We verify that $L$ is full and $Y,Z\le L$. On $r$, $Z U_0$
is conjugate to $R d$ by $E A$. On the $s,l$ banks it agrees
with $Y$, with square $A$ on $l$. Hence $Z\tau Z^{-1}$ joins
its two cycles, giving $L$ full. The lengths are
$$
 \begin{aligned}
       |U_0| &= c(E)-1+|T|+|T^{-1}A|=c(Z)-2,\\
       |U_0 Y^{-1}Z|&=|R|=c(Y)-2 .
 \end{aligned}
$$
In fact the latter permutation is identity off $r$, and on
$r$ is conjugate to $(A^{-1}E^{-1}A)R(A^{-1}EA)$ by $E A$.
Here $c(Z)=n+c(E)$ and $c(Y)=1+c(d)$. Left multiplication by
$\tau$ increases each displayed length by one. Since
$|Y^{-1}L|=|U Y^{-1}Z|$, these are both required prefixes.

## Exact group calculation

Use the [square with the extra words](one-alternating-identity-in-three-imprimitive-blocks.md#keeping-the-extra-words)
$$
             x_i x_{S i}=x_{Z i},\qquad
             \prod_{i\text{ on }I}x_i=1\quad (I\text{ a forward cycle of }W).
                                                                    \tag{5}
$$
Indeed $W=Z^{-1}L Y^{-1}S$. Write $h_i=x_{l_i}$ and $t_i=x_{s_i}$.
The $s,l$ square equations are
$$
               t_i h_i=h_{d^{-1}i},\qquad h_i x_{r_{\pi i}}=t_{d i}.
$$
These give $x_{r_{E A i}}=h_i^{-1}$. The remaining equations
are exactly
$$
           t_i=h_{d^{-1}i}h_i^{-1}
                   =h_{A^{-1}E^{-1}i}h_{A^{-1}i}^{-1}.           \tag{6}
$$
Thus the $t$ products on $d$ cycles telescope, disposing of the
$s$ words in (4). Their products on $E$ cycles telescope as well.
Since $E\le d$, the sites strictly between $i$ and $E i$ in
$d$ order form whole noncrossing $E$ blocks. Their total
$t$ product is one by successively erasing consecutive blocks.
The first formula in (6) then gives $h_i=h_{d^{-1}E i}$,
or $T$ invariance. This also holds when $E i=i$, taking the
other sites of that $d$ cycle. With $T$ invariance, (6) becomes
$$
             h_i^{-1}h_{A^{-1}i}
                   =h_{E^{-1}i}^{-1}h_{A^{-1}E^{-1}i}.           \tag{7}
$$

The transposition $\tau$ splits $l_0$ off its $W_0$ cycle. The
remaining $W$ equations thus impose $h_0=1$ and the original
alternating $W_0$ words. In (4) the return to $l$ is
$T^{-1}A H=d^{-1}A R d$. Starting at $l_{d^{-1}j}$, the two
factors through one return read
$$
       h_{d^{-1}j}h_{H d^{-1}j}^{-1}
          = t_j \big(h_j h_{Rj}^{-1}\big)t_{A R j}^{-1}.
$$
Consequently the words are exactly the products of $h_j h_{Rj}^{-1}$
around $A R$ cycles. The products around $R$ cycles telescope.
Since $R,A R$ have tree incidence by $R\le A^{-1}$, successive
leaf equations give $R$ invariance. All steps are reversible.

Finally $z_i=h_{A^{-1} i}^{-1}h_i$ is $E$-constant by (7).
Its products on $P$ and $Q$ cycles telescope since
$A^{-1}P=R$ and $A^{-1}Q=T^{-1}$. Conversely given the positive
products, use the forward rule
$h_{P i}=h_i z_{P i}$, with $h$ constant on $R$ cycles.
It has a unique solution with $h_0=1$, by solving around $P$
cycles and propagating across the $P,R$ incidence tree.
In particular $h_{A^{-1}j}=h_{P^{-1}j}$ and so
$h_j=h_{A^{-1}j}z_j$. The identical argument on $Q,T$ gives
the same solution by fullness of $A$. This recovers (7), both
invariances and the pin, proving equivalence over every group.

## Numbering and the rank before the extra words

Name $L$ numerically from $l_0$. The banks are recovered from
that one site. The action of $S$ rotates the banks, that of
$Z$ fixes $r$ and exchanges $s,l$, and $S,Z$ act transitively
since $Y^2$ is full on $l$. Use $S$ to match the three copies
of every name. Read $E,d$ from $Z$ and $\pi$ from $S^3$ on
$l$. The full cycle $A=E^{-1}\pi d^{-1}$ gives the old
numbering from $l_0$. Thus (1) at fixed $P,Q$ injects into
the successful numerical quadruples. There are at most
$16^{3n}$ choices for $Y,Z\le L$. The
[three-block transfer](one-alternating-identity-in-three-imprimitive-blocks.md#keeping-the-extra-words)
at $3n$ sheets gives at most $432n S_{18n}$ choices of $S$
per pair, proving (2).

In the [extra-word rank formula](the-exact-rank-of-extra-words-in-the-twisted-square.md)
we have $j=1$ and $k=1+c(P)$. Indeed $D=Z^{-1}S$ acts by
$d$ on $s$ while $X$ acts there by $E\le d$. The other banks
form one component because $D$ exchanges them and $D^2$ is $A$
on $r$. Thus before the extra words the square has additive
nullity exactly $c(P)$ at every pass. Also
$h=1+o(d,A^{-1}E A)$ by the restriction of $Y,Z$ to $r$.
All of this holds even when $P,Q$ have different cycle counts.

[Checks of the trees, permutations and noncommuting word substitutions](verify_three_bank_positive_conjugator.py).
