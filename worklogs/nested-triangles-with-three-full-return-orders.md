# Nested triangles with three full return orders

The [six-column system](triangle-returns-in-the-six-column-walk-system.md)
admits factorially many $Y$ satisfying both full-order conditions,
even with $Y^{-1}T^{-3}$ full and one symmetric noncrossing chord
per triangle in $YT$. This count precedes the group test. For these
particular inputs the binary quotient of that group gives a short
recovery of any passing pair $(Y,\rho)$, including those on which
the list test stalls.

## Orders

Use rightmost-first products. For $k\ge6$ set $m=6k+1$. Put
$C$ equal to the cyclic order formed by the following half, a centre
$o$, and the reversed starred copy of the half.
$$
 A_0\ldots A_{k-1}\quad U_0 U_1\quad B_{k-1}\ldots B_0\quad
       U_{p_1}\ldots U_{p_{k-2}} .
$$
Here $p$ is any ordering of $2,\ldots,k-1$ starting with $2$ and
ending at $k-1$. Let $R$ exchange the halves by starring and fix $o$.
Let $Y$ act by $(A_i\,B_i\,U_i)$, by the inverse cycles on the
starred copy, and fix $o$. Put
$$
          T=Y^{-1}C,\qquad r=Y^{-1}R,\qquad d=T^{-1}r=C^{-1}R.
$$
Then $r$ reverses both $Y$ and $T$. The chosen chords
$A_i B_i$ and $B_i^* A_i^*$ are edges oriented by $Y$ and
are noncrossing in $C$. The innermost ones enclose $U_0,U_1$ or
their starred images.

Both $T$ and $YC$ are full. For $T$ the path from entry to exit of
the first half reads
$$
 U_0,B_1,A_0,U_1,A_{k-1},B_0,\quad
                   (B_i,A_{i-1},U_i)_{i\text{ in }p}.
$$
For $YC$ it reads
$$
 B_0,\quad (A_i,B_{i+1},U_i)_{i\text{ in }p,\ i\ne k-1},
 \quad A_{k-1},A_0,B_1,U_0,A_1,B_2,U_1,U_{k-1}.
$$
These follow by substitution. The two permutations are reversed by
$Y^{-1}R$ and $YR$ respectively, both exchanging halves. Thus each
half is a single path in each case, and the crossings between halves
and through $o$ give a full order. Now $YT=C$ and
$(YT^{-1})^{-1}=Y^{-1}CY^{-1}$ is conjugate to $YC$. Name the
positions along $T$ so $o$ has number $(m-1)/2$. This gives
$ri=-1-i$ as required. The normalized $Y$ recovers $C=YT$ and $o$,
and hence the full half and $p$ using the triangle containing each
$A_i$. In particular there are $(k-4)!$ distinct normalized inputs.

## The extra order

For $k=12h+3$, $h\ge1$, use the increasing order $p$ with this
modification. Write the indices $2$ through $k-2$ as
$2+12j+s$, $0\le j<h$, $0\le s<12$. At offsets $s=4,5,6$
replace $j$ by $\pi j$ for an arbitrary permutation $\pi$ of the $h$
packets. These $h!$ inputs also make $Y^{-1}T^{-3}$ full. Its inverse
$T^3Y$ is conjugate to $W=CT^2=CY^{-1}CY^{-1}C$, reversed by $R$.

Write $l=k-1$ and $f(i)$ for the successor in $p$, defined for
$2\le i<l$. The interior arrows of $W$ in the first half are
$$
\begin{array}{lll}
 A_i\to B_{f(i+1)-1} & 1\le i\le l-2,\\
 B_i\to U_{f(i)},\quad U_i\to A_{f(i)} & 2\le i\le l-1 .
\end{array}
$$
The remaining arrows from the half are
$$
 A_0\to U_0\to A_1,\qquad
 A_{l-1}\to U_l^*,\qquad A_l\to B_1\to B_l\to o,\qquad
 B_0\to A_2,\qquad U_1\to U_2,\qquad U_l\to A_{l-1}^*.
$$
Also $A_0^*\to B_0$ and $U_1^*\to U_1$.

With $\pi=1$ the first half has the three paths
$A_0\leadsto A_{l-1}$, $U_1\leadsto U_l$, $B_0\leadsto B_l$.
Indeed the interior arrows advance the index by one and cycle the
types $A,B,U$ in that order, with $l\equiv2\pmod3$. Denote the
three paths by $L,M,N$ and their reversed starred copies by
$L',M',N'$. The full order reads $L,M',M,L',N,o,N'$ cyclically.

In the modified list $f$ still advances the offset by one. Compared
to the increasing list it changes the packet by $\pi$ on leaving
offset 3 and $\pi^{-1}$ on leaving offset 6. Hence $W$ changes
packets on departures from offsets 2 and 5 for type $A$, or 3 and
6 for types $B,U$, with exponents $+1,-1$ in each case. Three steps
apart the type repeats. Thus for each strand crossing offsets 2
through 7 the packet changes cancel. All interior positions are used
since each step between consecutive offsets bijects the sheets. This
keeps the three path connections and proves the assertion.

## What the binary quotient recovers

For **arbitrary** $p$ as in the first section, the number of normalized
pairs $(Y,\rho)$ satisfying both noncrossing conditions with trivial
binary quotient (4) of the six-column note is at most $\exp(O(k))$.
For each $2\le i\le k-1$ consider the four positions
$$
                 A_{i-1}, B_i, A_i^*, B_{i-1}^* .             \tag{1}
$$
They are closed under $d$ by $d=C^{-1}R$. Give all four a common
value $g_i$ and set every position outside these quadruples to one.
Then $x_s=x_{ds}$, so $w_s=x_s^{-1}x_{rs}=x_s^{-1}x_{T^{-1}s}$.
The displayed $T$ path gives
$$
       w_{A_i}=1,\qquad w_{B_i}=g_i^{-1},\qquad w_{U_i}=g_i
                   \qquad(2\le i\le k-1).
$$
The factors for indices 0 and 1 are one, as is the centre factor.
The other half follows by $w_{rs}=w_s^{-1}$ and triangle reversal.
Thus all triangle equations already hold. Multiplying every $x_s$
on the left by the same element normalizes the imposed pin without
changing any $w_s$.

Identify the positions of each quadruple and join $s$ to $\rho s$.
Every component must meet the outside of the quadruples. Otherwise
give that component a nonzero bit and all others zero. Normalizing
the pin leaves a nonconstant solution, contradicting triviality.

To recover the input record the two noncrossing matchings on the
expanded orders of $C$ and $T^3$ independently. Each costs $O(k)$
bits by parentheses. In the $C$ chart use the given display with
anonymous slots for the final list of $U$ letters. In the $T$ chart
use the displayed $T$ path with anonymous triples numbered by their
order of occurrence. The second half of the $T$ order follows by
reversing with $r$, and $T^3$ is obtained by taking steps of three.
Both charts have the same canonically matched outside positions.
Indeed $U_{p_j}$ has slot $j$ in either chart. For starred positions
use $d$, which reverses both orders, satisfies $d(A_{i-1})=A_i^*$
and $d(B_i)=B_{i-1}^*$ for the quadruples, and maps the outside to
the outside. Its fixed point is $A_0^*$, since $d=C^{-1}R$. This
position is also known in the $T$ chart as $r U_0$.

Each chart therefore knows its quadruples with their four roles and
the correspondence of all outside slots. Propagate from those slots
along the two copies of $\rho$ and their inverses, extending a known
role to all four whenever a quadruple is reached. The component
condition recovers every slot, hence $p$ and the normalized pair.
This argument applies to the quotient itself and does not need any
particular elimination of the walk group.

[The checker](verify_nested_triangle_orders.py) verifies the orders,
the quadruple solutions and the matching of outside slots.
