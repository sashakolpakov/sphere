# Free substitutions and a repaired cubic power test

Use the [reversal construction](reversing-the-poles-in-the-free-three-step-square.md#the-remaining-group-on-the-old-slots)
and its notation on the old signed triples. A single added unit can
change the fate of a perfect residual group. We give a sufficient
criterion using words in a free group and a four-letter example where
it repairs the uniform coefficient. All permutations act rightmost first.

## Two copies of the old free group

Let $F$ have one generator per positive pole. On every signed slot
write $X_i$ for that pole's generator, inverted on the negative pole.
Make a labelled graph on $Z=YC$ cycles with arrows
$$
                   [i]\ \xrightarrow{X_i}\ [\sigma i],
                         \qquad \sigma=YB.
$$
Use one arrow per positive slot. The negative ones are their inverses,
since $[Yi]=[C^{-1}i]$ and $BCB=C^{-1}$. More precisely the reverse
of the arrow at $i$ is the arrow at $BCi$.

This graph is connected when the old group $H$ is trivial. Indeed
its components are the joint orbits of $Z,\sigma$ and the left kernel
argument in the [power test](reversing-the-poles-in-the-free-three-step-square.md#a-sufficient-power-test)
gives just one. Fix one vertex and let $K\le F$ be the words of all
closed walks there, allowing inverses.

In (3) of the reversal construction, remove just the last equations
$x_i x_{\sigma i}x_{\sigma^2i}=d_i^{-\ell_i}$. The resulting
group is $F*_{K}F$. In fact integrate $d_i=f_{Yi}^{-1}f_i$ on the
$Z$ cycles with $f$ pinned to one at the chosen vertex. The second
set of pole labels is
$$
       x'_i=f_i x_i f_{\sigma i}^{-1}=f_{Yi}x_i f_{Bi}^{-1}.       \tag{1}
$$
The equality is precisely $d_{Bi}=x_i^{-1}d_i^{-1}x_i$. Hence
$x'_{Bi}=(x'_i)^{-1}$ and $x'_{Ci}=x'_i$, using
$[YCi]=[i]$ and $[BCi]=[\sigma i]$. The two homomorphisms
$F\to G$ into any group $G$ agree on $K$ by telescoping (1).

Conversely given two such homomorphisms, evaluate any path $w$
from the base to a vertex with both, obtaining $x(w),x'(w)$.
Set $f=x'(w)^{-1}x(w)$ there. Agreement on $K$ gives path
independence. Equation (1) holds on every edge including reverses.
Thus $d_i=f_{Yi}^{-1} f_i$ satisfies the required transports and
pole products. This proves the amalgam claim by inverse substitutions.

The same calculation gives a sign symmetry after restoring the rows.
Replacing $x$ by $x'$ and putting $d'_i=f_i d_i^{-1} f_i^{-1}$
interchanges the two copies, with pinned potentials $f_i^{-1}$.
The triangle products are conjugated by $f_i$, so this simultaneously
negates every $\ell_i$.

## Selecting disjoint triangles

Take a set $T$ of old triangular rows in which no absolute generator
occurs twice, even across rows. In each row of $T$ give its three
occurrences $k$ values $-1,-1,0$. This uses one increment on a marked
slot and makes $\ell=0$. On all remaining letters choose the marked
slot arbitrarily. The total new letter count is $4m+3|T|$ for $m$
old letters.

**Sufficient condition for $W=1$.** Suppose $H=1$ and $K$ maps
onto $F/\langle\!\langle T\rangle\!\rangle$. Then both copies
annihilate $T$ and agree on $K$. Thus $x=x'$ everywhere. Path
independence now gives $f=1$, killing all $d$. What remains is $H$.

This condition uses ordinary free substitutions. In the quotient,
eliminate one letter of each row of $T$ by the other two. Expand the
affected edges into two steps, inverting the order and signs when
needed. Whenever two arrows with the same label leave one vertex,
identify their ends and merge the arrows. Use both directions.
The subgroup of closed words is unchanged, since one may pass
between identified vertices by a walk reading a freely trivial word.
The final folded graph gives the full group precisely when it has a
loop on every remaining generator at the base. Indeed a freely
cancelling backtrack in the label word now retraces the actual edge.
Connectedness then forces a single vertex.

## Failure of the uniform power and a repair

Number the slots on the four positive poles $a,b,c,t$ respectively
by $1$ through $12$, taking increasing triples. Use opposite orders
at the negative poles and these signed triples:
$$
              (-1,4,7),\quad(10,8,6),\quad(2,11,9),\quad(12,3,5).
$$
The six $Z$ cycles have lengths $3,7,7,3,2,2$ and the rotation
is connected and plane. The first two old relations give
$a=bc$ and $t=b^{-1}c^{-1}$. The third gives $bcb^{-1}=1$ and
the fourth then gives $b=1$. Thus $H=1$.

With $\ell_i=3$ everywhere the full group **surjects onto**
$\operatorname{PSL}_2(11)$. Use matrices modulo sign over
$\mathbb F_{11}$, written in row-major order. Take the four
$x$ values, then the $d$ values at the first signed slot of
each displayed row, as follows:
$$
\begin{array}{rrrr}
 (4,8,4,0)&(2,3,2,9)&(3,6,2,8)&(0,1,10,10)\\
 (0,5,2,5)&(4,5,8,2)&(3,4,4,2)&(4,5,5,1).
\end{array}
$$
Propagating $d$ by conjugation along the rows and inversion on $Y$
mates satisfies all of (3). Closing these eight matrices under
multiplication gives all 660 elements, as checked below. In fact
the four $d$ seeds have order six, so the same quotient works for
any $\ell_i\equiv3\pmod 6$.

Take instead $T$ consisting only of the second row $tcb$.
For example, assign $-1$ at slots $1,6,8$ and zero at slot 10.
Use $+1$ elsewhere. This gives $(3,0,5,5)$. To see the sufficient
condition label the $Z$ cycles by the following positive slots,
in the order of their first appearance:
$$
 0:\{1,6\},\quad 1:\{2,9,10\},\quad 2:\{3,4,7,11\},\quad
 3:\{5\},\quad4:\{8\},\quad5:\{12\}.
$$
In vertex names the arrows are
$$
\begin{array}{c|ccc}
 a&0\to1&1\to2&2\to3\\
 b&2\to2&3\to5&0\to1\\
 c&2\to3&4\to0&1\to1\\
 t&1\to4&2\to1&5\to2 .
\end{array}
$$
Substitute $t=b^{-1}c^{-1}$, naming the three intermediate vertices
$6,7,8$ from left to right. The $c$ arrows identify them with
$0,1,3$. The inverse $b$ arrows then merge 1 with 2. The $a$
arrows merge 3 into this class, the $b$ arrows merge 5, and
inverse $a,c$ merge 0 and 4. Thus the new group is trivial at
the cost of one increment. More generally the same argument works
with any other powers once $\ell_2=0$.

This proves that the abelian test and $H=1$ together do not force
the uniform power test. It leaves open how many systems admit
a sufficient set $T$.

[Exact quotient, transport and substitution checks](verify_repaired_cubic_power_test.py)
