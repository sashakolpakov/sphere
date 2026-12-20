# Independent letter choices in the paired activation equations

Take the [square presentation](paired-activations-in-the-free-mother.md#realizing-arbitrary-mixed-square-systems)
on $d$ sites with permutation pair $R,P$. As there, take the
connected plane coefficient test
$$
    R,PRP^{-1}\text{ transitive together},\qquad
    2c(R)+c(RPRP^{-1})=d+2.
$$
The squares on the site labels are
$$
                  x_i x_{RPi}=x_{Ri}x_{Pi}.                       \tag{1}
$$
Write $W_i=x_{Ri}x_i^{-1}$. On each $P$-cycle $J$ of length $l$
choose a starting site $i$ and **any integer** $k_J$. Use one
extra word
$$
           W_i^{k_J} x_i x_{Pi}\cdots x_{P^{l-1}i}=1.             \tag{2}
$$
The choices of $i$ do not affect the presentation. More concretely,
for $0\le k_J\le l$ choose any $k_J$ occurrences in the cyclic
product and replace $x_j$ there by $x_{Rj}$. This gives precisely
the same relation.

Indeed (1) is the identity
$$
                  W_{Pi}=x_i^{-1}W_i x_i.
$$
Every chosen replacement inserts $W_j$ just before $x_j$.
Move it left, using the identity repeatedly, until it reaches
the beginning of the product. Shifting the base from $i$ to $Pi$
conjugates (2) by $x_i$ in the same way.

**Transfer.** Write $w=\sum_J |k_J|$. The number of rooted inputs
passing the coefficient test and with trivial group (1)–(2), up to
renaming, is at most
$$
                  C^{d+w}\sum_{j\le150(d+3w)} S_{4j}.             \tag{3}
$$
One may include the individual letter choices in the count for
$0\le k_J\le l$, with $w\le d$.

## Inserting a signed power

Begin with type $T$ on every old cycle, so the imposed product uses
only the unshifted letters. The following modifications apply to
any arrow ending at an old site $i$.

* To add $+1$, insert $a,b$ in that order immediately before $i$ on
  the $P$-cycle. Add a new $P$-fixed point $s$ of type $H$ and a
  new $R$-cycle $(s\ a\ b)$. Its type $H$ equation is $x_a=1$.
  The two inserted squares then give
  $W_a=W_b=W_i$, $x_b=W_i$, $x_s=W_i^2$. Indeed $W_a=x_b$ so
  conjugating $W_b=W_a$ by $x_b$ leaves it unchanged. The square
  at $s$ is automatic. The two inserted letters contribute $W_i$.
* To add $-1$, insert just $a$ before $i$, add a $P$-fixed $s$ of
  type $T$, and use the $R$-cycle $(a\ s)$. Now $x_s=1$ and
  $W_a=x_a^{-1}=W_i$, with the square at $s$ again automatic.
  The inserted letter contributes $W_i^{-1}$.

In both operations the square at the predecessor has exactly its
old meaning since the first inserted $W$ equals $W_i$. This also
works for a singleton old cycle. All added letters are uniquely
determined in every group. Repeat at the chosen site to realize
(2), or distribute the positive insertions over the selected
positions of the original cycle.

View the comparison graph as having one edge from the second copy
of the row containing $j$ to the first copy of the row containing
$Pj$. At the two copies read the $R$ orders of tails and heads
respectively. The negative insertion replaces an edge by a path
of three edges. For the positive insertion the edge entering $i$
is replaced by a path of three edges with the middle one doubled.
At the first new vertex the order on heads is $(s\ a\ b)$, and at
the second it is $(s\ b\ i)$. The two middle edges at heads $s,b$
have an empty two-step circuit. Deleting one of them and suppressing
the bivalent vertices recovers the original rotation. Thus both
operations preserve the connected plane test.

There are at most $d+3w$ resulting sites. Mark old sites and the
roles of all insertions. First return on the old sites recovers
$P$, and $R$ there is unchanged. The marked runs before old sites
recover the integers, or the selected occurrences if those were
used. These marks cost $O(d+w)$ bits. The transfer (6) in the
paired activation calculation now gives (3).

## A reversible assignment on alternating cycles

Suppose a $P$-cycle alternates between two banks with $l$ sites
each. For its sites $i$ in the first bank and $j$ in the second put
$$
         u_i=x_i,\quad a_i=x_{Ri},\qquad
         v_j=x_{Rj},\quad b_j=x_j .
$$
Equation (1) preserves both kinds of adjacent products,
$$
     u_i v_{Pi}=a_i b_{Pi},\qquad
     v_j u_{Pj}=b_j a_{Pj}.
$$
Write $C_i$ for the product of the $l$ pairs $u_{i'}v_{Pi'}$ in
$P^2$ order beginning at $i$. The same product can be read on
$a,b$. Choosing all second-bank occurrences gives $C_i$, hence
the integer $l$ in (2). The two integers $l+e$, $e=\pm1$, give
$W_i=C_i^{-e}$. The equations are exactly the reversible assignment
$$
             a_i=C_i^{-e}u_i,\qquad
             b_{Pi}=u_i^{-1}C_i^e u_i v_{Pi}.                    \tag{4}
$$
Indeed the first kind of adjacent product is preserved immediately.
Using
$C_{P^2i}=(u_i v_{Pi})^{-1}C_i (u_i v_{Pi})$
in the second kind gives the other equality. Thus the assigned
values solve all the squares and (2), and the reverse map uses
$-e$ because the $C_i$ are preserved. This describes the local
equations even when the global action identifies some positions.

## Allowing both orders of paired contacts

In the [paired activation rule](paired-activations-in-the-free-mother.md#contact-rule),
either adjacency order works at **every** matched index, including
in the longer-surplus reduction there. In its notation, suppose
$T_v$ is followed by $H_u$ with common product $A$. Across this
adjacent pair one has $z_u=A z_v$ and
$z_{Uu}=A^{-1}z_u=z_v$. This is exactly the equality of the
conjugating letters used to continue. For inverse insertion into a
gap of value $w_j$ this time the outside value is already the common
letter. Set $A_j=w_j A_{j+1}w_j^{-1}$ and insert inside value
$A_jw_j$. The last-pair bypass and the decoder use adjacency only.

[Checks of powers, plane rotations and reversible updates](verify_letter_choices.py)
