# Zero shifts in the free three-step square

In the [pole reversal](reversing-the-poles-in-the-free-three-step-square.md)
one may use the triple of shifts $(0,0,0)$ at any old letter, at cost
five letters. The old four-letter option has shifts $(-1,1,1)$ up
to rotation. Thus a zero-power triangle can share a zero-shift
letter with other zero-power triangles. We give the full nonabelian
replacement and then a necessary inequality for local replacements
of this kind.

## A five-letter replacement

Use the notation of (3) and (5) of the pole reversal with rightmost
permutation composition. Number positive slots from 1 through 15,
taking inverse slots at the opposite poles. The positive rotation,
also used at the opposite poles, is
$$
          (1,3,2)(4,5,6)(7,9,8)(10,11,12)(13,15,14).
$$
Retain the external slots $(1,4,7)$ and add four signed rows
$$
               (5,-2,10),\quad(8,-3,11),\quad
               (12,13,-14),\quad(6,-9,15).                  \tag{1}
$$
For ordinary letter values $A,B,C,Y,Z$ the third row kills $Y$,
the first two give $A=B=C$, and the last kills $Z$.

Write $C_*$ for the local rotation and $Y'$ for the matching of
internal turns, fixing the external slots. Adding 15 for an inverse,
the cycles of $C_*Y'$ are
$$
\begin{split}
  &(1\ 3\ 12\ 13\ 25\ 6\ 29\ 30\ 4\ 5\ 26\ 7\ 9\ 14\ 10),
       \qquad (2\ 11),\quad (8\ 27\ 15),\\
  &(16\ 18\ 22\ 24\ 19\ 20),\quad(17\ 21\ 23),\quad(28).
\end{split}
$$
There are two local components, one at each external pole, and
the induced orders are $(1,4,7)$ and $(16,22,19)$. Reconnecting
the external turns thus preserves connectedness. It adds four
faces with eight extra vertices and twelve extra edges, preserving
plane equality. As in the pole reversal, the pairs of orders now
coincide across opposite poles and the signed rows give only
alternating hexagons.

## Exact elimination

Write the positive slot values in numerical order as
$$
     (O_0,Q_0,U_0,\ O_1,U_1,Q_1,\ O_2,Q_2,U_2,
       \ y_0,y_1,y_2,\ z_0,z_1,z_2).
$$
The $Q_j$ are the predecessor values at the external slots.
For a signed row the predecessor value at each entry is the
inverse of the product of the next two entries in cyclic order.
Thus the four rows yield
$$
\begin{array}{lll}
 O_1=y_0^{-1}Q_0, & U_0=y_0 U_1, & y_2=Q_0 U_1^{-1},\\
 U_2=y_1^{-1}U_0, & O_0=y_1 Q_2, & y_0=U_0 Q_2^{-1},\\
 y_1=z_1 z_0^{-1},& z_1=y_2^{-1} z_1, & z_2=y_2 z_0,\\
 U_1=z_2^{-1}U_2, & O_2=z_2 Q_1, & z_0=U_2 Q_1^{-1}.
\end{array}
$$
In particular $y_2=1$, $z_2=z_0$ and $U_1=Q_0=Q_2=Q_1=Q$.
Setting $h_j=O_j Q_j^{-1}$ gives exactly
$$
          Q_0=Q_1=Q_2,\qquad h_2h_1h_0=1.                    \tag{2}
$$
Indeed $h_0=y_1$, $h_1=y_0^{-1}$ and $h_2=y_1^{-1}y_0$.
Conversely these equations determine $y_0,y_1$ and hence
$U_0,U_2,z_0,z_1,z_2$ uniquely and satisfy all twelve equations.

At the inverse pole the ratios are $Q^{-1}h_j^{-1}Q$, so (2)
also gives the required reverse product there. Integrate as in the
pole reversal, using $h_i=f_i f_{C^{-1}i}^{-1}$ and
$h_{Bi}=O_i^{-1}Q_i$ for the old rotation $C$ and pole exchange
$B$ with $BC=C^{-1}B$. Put $x_i=f_i^{-1}O_i f_{Bi}$. Then
$$
   x_{C^{-1}i}
    = f_i^{-1} h_i O_{C^{-1}i}h_{BC^{-1}i} f_{Bi}
    = f_i^{-1} O_i Q_i^{-1} Q_{C^{-1}i} f_{Bi}.
$$
Consequently (2) gives exactly pole constancy of $x$, with
$x_{Bi}=x_i^{-1}$. This is the zero-shift formula
$O_i=f_i x_i f_{Bi}^{-1}$. Conversely, given the transports and
pole conditions in (3) of the pole reversal with these shifts,
the same identities give (2), so the internal solution exists
and is unique. All other steps of the reduction are unchanged.

## Zero-power rows with shared letters

For a set $T$ of old rows choose two distinct marked letters
on each row, used as marked letters only once in $T$. The third
letters may be shared freely among rows of $T$, but must be
disjoint from the set of marked letters. Give the marked letters
the four-letter replacement with shift $-1$ at the marked
occurrence. Give the shared letters the five-letter replacement.
Then $\ell=2-1-1+0=0$ on all of $T$, at cost $4m+b$ new
letters for $m$ old letters and $b$ distinct shared letters
if all others use the four-letter option. The earlier unit
increments remain available. A constant number of marks per
new slot identifies replacement types and external slots,
so the inverse has at most exponential loss as before.

The [free substitution test](free-substitutions-and-a-repaired-cubic-power-test.md#selecting-disjoint-triangles)
still suffices. Each row has a private marked letter to eliminate,
so even with the shared letters the resulting quotient is free.
Both copies kill $T$, so agreement on the projected closed walks
implies agreement everywhere if those walks generate this free
quotient. The potentials then vanish, and $H=1$ implies $W=1$.
This is conditional on generation. The new assignments alone
do not establish it for general $H=1$.

## A bound for any local shifts

Assume a replacement by triples with coinciding rotations across
mates. Require opposite external orders on the two old poles in
the partial turn return, and an exact boundary description (5)
of the pole reversal with integer shifts $k_0,k_1,k_2$.
Specifically require that each additive triple $h$ with
$h_0+h_1+h_2=0$ can be used locally in (5), with internal
equations satisfied. Then
$$
                            k_i+k_j\ge 0\quad(i\ne j).        \tag{3}
$$
Thus no such local construction can set all powers to zero,
since the sum of the powers is at least $2m$. The five-letter
replacement attains this minimum.

Work over the reals. At each positive slot $t$ write $O_t$
for the value and $h_t$ for its difference from the predecessor.
For every internal row $r$ let $u_r$ be the sum of its three
signed entries. Each of its three signed differences is $u_r$
by the row equations. Summing around all positive poles gives
$2\sum_t h_t O_t=\sum_t h_t^2$ by telescoping squares. Each
internal row contributes $2u_r^2$ on the left and $3u_r^2$
on the right. Therefore on the external slots
$$
                    2\sum_i h_i O_i=\sum_i h_i^2+\sum_r u_r^2.
$$
At an external positive slot take the indicated signed value
if necessary, which preserves both products. With
$O_i=f_i-f_{Bi}+k_i h_i+x$ the old positive and inverse
poles contribute $\sum_i h_i(f_i-f_{Bi})=\sum_i h_i^2$ by
the same telescoping identity on differences $h_i,-h_i$.
Hence
$$
                        \sum_i(2k_i+1)h_i^2=\sum_r u_r^2.
$$
The three external slots of the positive old pole must use
distinct new signed poles. Otherwise two of them are consecutive
there in one order and the same two mates are consecutive in
the same order, contradicting the opposite external returns
on three slots. Set $h_i=1$, $h_j=-1$, with the remaining
difference zero. On the new signed pole of $i$, the only
external slots besides $i$ can be inverse slots of the other
two, with differences $+1$ or zero. The sum of differences
on that pole vanishes, so some $u_r$ is nonzero. It follows
that $1+k_i+k_j>0$,
which gives (3) by integrality.

[Independent checks of the rotation, elimination, norm and boundary](verify_zero_shifts.py)
