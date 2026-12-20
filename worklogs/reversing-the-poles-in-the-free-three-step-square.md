# Reversing the poles in the free three-step square

Take the [order-three branch](three-step-incidences-in-the-involutive-square.md)
of the involutive square. Restrict to triples $(Y_*,B_*,C_*)$
where $Y_*,B_*$ are involutions forming only alternating hexagons,
$C_*$ consists entirely of triples, $B_*C_*=C_*B_*$ and
$\langle Y_*,C_*\rangle$ is transitive and plane. Use rightmost
composition, $Z_*=Y_*C_*$ and $K_*=B_*Z_*$.

**Integral result.** Write $A_h$ for the count on $6h$ sites up to
simultaneous renaming with $W_{\rm ab}=0$, where $W$ has the
matching equations of the square. Then for an absolute constant $D$
and $g=N+1$,
$$
            S_N^{(1)}\ \le\ D^g\sum_{a=0}^{2g} A_{4(g+3a)} .
                                                              \tag{1}
$$
This carries the one-vertex sphere inventory into the abelian test.
The full group $W$ can still be perfect and nontrivial as far as this
argument goes. Below we calculate the exact additional group test on
the original letters, with an adjustable integer on each row.

## The opposite orders and their replacement

Start with a [cubic signed system](three-occurrences-on-both-sides-in-at-most-seven-times-the-size.md)
on $m$ letters and $m$ triangular words. Each letter has three
occurrences. Let $C$ rotate the three slots at each pole, $B$ pair
corresponding slots at opposite poles, and $Y$ match the exit of
each signed occurrence to the entry of the next. Thus $BCB=C^{-1}$,
$\sigma=YB$ has two opposite triples per word, and $Y,C$ give a
connected plane rotation. Write $Z=YC$. One letter per pole, inverted
at the other pole, gives the old presentation $H$ with words around
the $\sigma$ triples, taking just one direction per word.

At each letter index the three occurrences by $0,1,2$ in positive
pole order, read cyclically. Give them three new letters
$v_0,v_1,v_2$ retaining signs, and introduce $t$ and three rows
$$
              v_j^{-1} v_{j+1} t^{\epsilon_j},\qquad
                    (\epsilon_0,\epsilon_1,\epsilon_2)=(1,1,-1).
                                                              \tag{2}
$$
At both poles of $v_j$ rotate the slots in the order
(external, row $j$, row $j-1$). At both poles of $t$ use row
order. Use the matching of turns as before. Thus at the new poles
the paired orders coincide, as required. At the level of ordinary
one-letter-per-pole words (2) gives $v_{j+1}=v_j t^{-\epsilon_j}$,
forcing $t=1$ and identifying the $v_j$. The presentation is still
$H$.

Here is a rotation check. Number the positive slots $0,\ldots,11$
by the four letters in the displayed orders and add 12 for their
partners. Fix the external slots in the partial turn matching $Y'$.
The cycles of $C_*Y'$ within this replacement are
$$
\begin{split}
  &(0\ 1\ 3\ 4\ 6\ 7),\quad(2\ 8\ 5),\\
  &(9\ 15\ 16\ 23\ 12\ 13\ 22\ 17\ 10\ 18\ 19),
       \quad(11\ 20),\quad(14\ 21).
\end{split}
$$
The external returns are $(0\ 3\ 6),(12\ 18\ 15)$, precisely the
old opposite orders. Each internal component meets an external slot.
After putting back the external turns the graph remains connected,
and each replacement gains three faces with six more vertices and
nine more edges. Thus plane equality persists.

The signed incidence $N$ in the
[determinant formula](three-step-incidences-in-the-involutive-square.md#signed-incidence-test)
is square, with rows the ordinary signed words after the replacement
and columns the new letters. There are no negative cycles or double
edges in that calculation. Hence the order of $W_{\rm ab}$ is
$|\det N|^2$, equal to $|H_{\rm ab}|^2$, with zero for infinite
order. For the inverse, marking each letter type and its first slot
costs $O(m)$ bits. The rows (2) link the three new letters to their
common $t$. Removing those rows and reassembling the old occurrences
recovers the signed system with its orders. Applying the cited
cubic construction and inverse with $m=g+3a$ proves (1).

## The remaining group on the old slots

Give each old occurrence an integer $k_i=k_{Bi}$. Initially the
three values in positive order are $(1,-1,1)$. The last section
allows increasing each by an arbitrary nonnegative integer, at cost
three new letters per unit. Introduce letters $x_i,d_i$ on old slots
with relations
$$
\begin{gathered}
 x_{Ci}=x_i,\quad x_{Bi}=x_i^{-1},\qquad
 d_{Yi}=d_i^{-1},\quad d_i d_{Ci}d_{C^2i}=1,\\
 d_{\sigma i}=x_i^{-1}d_i x_i,\qquad
 x_i x_{\sigma i} x_{\sigma^2 i}=d_i^{-\ell_i},
 \qquad \ell_i=2+k_i+k_{\sigma i}+k_{\sigma^2 i}.
\end{gathered}                                                  \tag{3}
$$
**The group (3) is isomorphic to $W$.** In particular, choosing
the $-1$ slot by an occurrence matching of letters and words gives
$\ell_i=3$ everywhere. Such a matching exists by regularity.
Setting all $d_i=1$ gives $H$. For each old system with $H=1$,
the missing step for a group pass is to force the $d_i$ to be
trivial in (3).

## Eliminating the three new rows

Use signed slot letters $a$ of $W$ with opposite values on
$B_*$ mates. The three-step equation on the new slots is
$$
        a_{C_*^{-1}j}=(a_{\sigma_*j}a_{\sigma_*^2j})^{-1},
                       \qquad \sigma_*=Y_*B_* .
$$
For each old signed slot $i$ let $O_i$ denote its new external value
and $Q_i=(O_{\sigma i}O_{\sigma^2 i})^{-1}$. Both invert under $B$.
The left side of the equation at this slot must equal $Q_i$.

For one replacement let the values in positive order at $v_j$ be
$O_j,P_j,Q_j$, and write $u_j$ for the positive $t$ values. Here
$j$ numbers local occurrences. Set $U_j=u_j^{\epsilon_j}$. The
three equations of row $j$ are
$$
       O_j=Q_{j+1} U_j,\quad P_{j+1}=P_j U_j^{-1},\quad
       u_{j-1}^{\epsilon_j}=Q_{j+1}^{-1} P_j .
$$
Substituting $U_j=P_{j+1}^{-1}P_j$ in the third shows
$Q_1=P_2,\ Q_2=P_1 P_0^{-1}P_1,\ Q_0=P_1$. Thus the internal
values are uniquely recovered and the exact boundary test, writing
$Q=(b,c,d)$, is
$$
                           O=(c d^{-1} b,\ d c^{-1} b,\ d b^{-1}c).
                                                              \tag{4}
$$

Put $h_i=O_i Q_i^{-1}$. From the external words,
$h_{Yi}=h_i^{-1}$ and $h_{\sigma i}=O_i^{-1}h_i O_i$.
On each old pole the product of $h$ in reverse order is one by
(4), using $h_{Bi}=O_i^{-1}Q_i$ at the negative pole. Thus there
are potentials $f$ constant on $Z$ cycles satisfying
$$
                 h_i=f_i f_{Yi}^{-1}=f_i f_{C^{-1}i}^{-1}.
$$
They are unique on pinning one value to one. This is the tree
integration in the [cycle presentation](three-step-incidences-in-the-involutive-square.md#a-group-test-on-the-cycles-of-c),
which uses only the plane pair $Y,C$ and these product conditions.

Define $d_i=f_i^{-1}h_i f_i=f_{C^{-1}i}^{-1} f_i$. Then $d$ has
unit product in forward pole order. The boundary test (4) is
equivalent, for these potentials, to
$$
                 O_i=f_i d_i^{k_i} x_i f_{Bi}^{-1}             \tag{5}
$$
for an $x$ constant on each pole and inverted on its mate.
For this local computation one can multiply the $f$ on either
pole independently on the right by a constant. This merely
conjugates its $d$ and changes $x_i$ by left and right factors
independent of the slot. Normalize $f_0=f_{B0}=1$. In (4) the
positive and negative triples of $f$, indexed by $0,1,2$, become
$$
         (1,d c^{-1} b c^{-1},d c^{-1}),\qquad
         (1,b^{-1} c d^{-1} b,c^{-1} b).
$$
Substitution gives (5) with $x=b$ at the positive pole.
Conversely $h_{Bi}=O_i^{-1}Q_i$ and (5) imply
$d_{Bi}=x_i^{-1}d_i^{-1} x_i$. In this normalization (5) gives
$Q=(x,d_2 x,d_0^{-1}d_2 x)$ and
$O=(d_0 x,d_0^{-1} x,d_0^{-1}d_2^2 x)$, exactly (4).

## Matching both directions of (3)

The transport of $h$ around a word gives
$d_{\sigma i}=x_i^{-1}d_i x_i$ by (5), since
$f_{Bi}^{-1}f_{\sigma i}=d_{Bi}^{-1}$ and
$d_{Bi}=x_i^{-1}d_i^{-1}x_i$. In particular
$$
                 O_i=f_i d_i^{k_i+1}x_i f_{\sigma i}^{-1}.
$$
Multiplying around the word gives
$$
       O_i O_{\sigma i} O_{\sigma^2 i}
         = f_i d_i^{\ell_i+1}
               (x_i x_{\sigma i} x_{\sigma^2 i}) f_i^{-1}.
$$
The left side is $h_i$, giving (3).

Conversely (3) makes $d_i^{-1}$ antisymmetric on $Y$ with unit
products in reverse pole order. Integrate these values by the
same tree argument, then invert the potentials, to get the pinned
$f$ with $d_i=f_{Yi}^{-1} f_i$. Put $h_i=f_i d_i f_i^{-1}$,
define $O$ by (5) and set $Q_i=h_i^{-1}O_i$. The transports in
(3) give $d_{Bi}=x_i^{-1}d_i^{-1}x_i$, so these $O,Q$ invert
on the mates. The product computation gives the external word
equations and the local converse gives the internal values.
These constructions are inverse in arbitrary groups.

## A sufficient power test

If $H=1$, it is enough to show $d_i^{\ell_i}=1$ everywhere.
Indeed the $x$ then satisfy $H$, so all are one. Now $d$ is
$\sigma$-constant and inverted by $B$. With the integrated $f$,
$$
             v_i=f_i f_{\sigma i}^{-1}=f_{Yi}f_{Bi}^{-1}.
$$
The equality follows from $d_i=d_{Bi}^{-1}$. Consequently
$v_{Bi}=v_i^{-1}$ and
$v_{Ci}=f_i f_{C^{-1}Bi}^{-1}=v_i$ by $BC=C^{-1}B$.
The words telescope on $\sigma$, so $v$ also solves $H$.
Thus $f$ is constant on the joint orbits of $\sigma,Z$.

There is just one such orbit. Otherwise take nonconstant integer
values $g_i$ constant on those orbits. The differences
$g_i-g_{Yi}$ are nonzero somewhere by transitivity of $Y,Z$.
They are constant on $\sigma$, inverted on $B$, and sum to zero
on each $C$ cycle since $g_{Yi}=g_{C^{-1}i}$. Taking one difference
per oriented word gives a nonzero left kernel of the old signed
incidence matrix, impossible for $H=1$. Thus $f$ is constant and
$d_i=1$ as claimed.

In particular for the uniform choice $\ell_i=3$, every surviving
nontrivial quotient would have a $d_i$ with nonidentity cube.
The power test is still a condition to prove. One cannot set all
$\ell_i=0$ by the displayed construction, since the sum over the
$m$ words is at least $3m$.

## Increasing one slot

At an external occurrence of a new letter $v$, use the positive
pole for the calculation. Replace that occurrence by a new $y$
retaining its sign, and add
$$
                     v^{-1} y z,\qquad z u u^{-1},\qquad y z u .
$$
Put the new $v$ occurrence in its vacated slot. At both poles
of $y$ take order (external, first, last), at $z$ use row order
and at $u$ order (second positive, second negative, last).
The ordinary words kill $z$, identify $v,y$ and determine $u$.
Number the positive slots of $v,y,z,u$ from 0 through 11 in
these orders, starting at the vacated slot of $v$. With the
three external slots and their partners fixed by the partial
turn matching, the face cycles are
$$
 (0\ 5\ 21\ 23\ 3\ 4\ 1\ 2),\quad
 (6\ 17),\quad(7\ 11\ 18\ 13\ 14\ 12\ 19\ 10\ 8\ 15\ 16),
 \quad(9\ 20),\quad(22).
$$
The external orders are unchanged and the three extra faces
give the same plane equality.

Write $X$ at the vacated slot, $V$ at its predecessor, and
$(A,B',C')$, $(P,Q',R)$, $(D,E,F)$ at $y,z,u$ respectively.
The internal equations are
$$
\begin{array}{lll}
 V=B'P,& A=XP^{-1},& R=(B')^{-1} X,\\
 P=E D^{-1},& F=(Q')^{-1} E,& D^{-1}=D^{-1}(Q')^{-1},\\
 B'=F^{-1}R^{-1},& Q'=(C')^{-1}F^{-1},& E=R^{-1}(C')^{-1}.
\end{array}
$$
They give $Q'=R=1$, $E=F=(C')^{-1}$, $X=B'=C'$,
$P=X^{-1}V$ and $D$ determined by $P=E D^{-1}$.
Thus where the previous boundary had value $X$ and predecessor
$V$, the new boundary has $XV^{-1}X$ and predecessor $X$.
The ratio $h=XV^{-1}$ is unchanged and the value is multiplied
on the left by $h$, exactly increasing $k_i$ by one in (5).
At the inverse slot the new values are the inverses, giving
the same increment there. The operation can be repeated.

[Checks of the rotations, group substitutions and determinant](verify_reversing_the_poles.py)
