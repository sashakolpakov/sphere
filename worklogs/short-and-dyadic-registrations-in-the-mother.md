# Short cycles or a registration of order dividing eight

In the [two-registration reduction](two-registrations-for-the-unrestricted-mother.md),
write $d_0=9n$ for the universal positive input size. There are two
useful simultaneous restrictions on the cycle lengths. Each row below
is a separate choice retaining the entire unrestricted comparison.
$$
\begin{array}{c|rrrr|r}
     &P&\Pi&B&S&\text{output degree at most}\\ \hline
 \text{short cycles}&12&6&3&6&300(47n+2)\\
 \Pi^8=1&12&8&3&6&355(65n+4)
\end{array}
$$
The entries are upper bounds on individual cycle lengths. In the second
row all lengths of $\Pi$ belong to $\{1,2,4,8\}$. In the equivalent
[two full cycle equation](two-full-cycles-and-one-commutator-equation-in-the-mother.md)
these four permutations in order are $Z,Y^{-1}X,Z^{-1}H,Y$ after
registering the two trees. Thus the restrictions can all be imposed on
the input trees.

## Subdivision before parity

Use right actions and the insertion notation $I,J$ of the
[four-registration proof](four-registrations-for-the-unrestricted-mother.md).
Put $F=p^{-1}\pi p\pi^{-1}$ on the original slots. Start with the
fivefold subdivision, which preserves every face parity. For any set
of faces, its new deficiencies satisfy
$$
               b_l^{\rm new}\le b_l-4B_l\le-3B_l,\qquad l=p,\pi ,
$$
with boundaries measured on the original pair. Write $[i]$ for the
face of the original slot $i$. In the subdivision, $i_0,i_4$ are on the
face of $i$ and $i_3$ on the face of $ip$. For $x=i\pi$ the slots
$x_1,x_2$ also lie respectively on the faces of $i,ip$. In particular
the new $p$ doublets $(x_1,x_2)$ and $(i_4,i_3)$ each supply both
directions of the old edge $[i],[ip]$.

An insertion $I$ at a subdivided slot adds one occurrence to its face
and one to its $p$ successor's face. Its change in $b_p$ is nonpositive.
Its change in $b_\pi$ on any set is exactly the signed cut contribution
from that slot to its $p$ successor. These statements iterate at the
original subdivided slots because their $p$ arrows never change. Thus
it suffices to orient the insertions with total divergence $\delta$
odd exactly at even faces, and with $|\delta(S)|\le2B_\pi(S)$ for
every face set $S$. This makes all faces odd while meeting both tree
quotas.

### Short cycles

Use the original graphs on the faces with edges
$[i],[il]$ for $l=p,\pi$. Pair the even faces by edge-disjoint
paths in a spanning tree on each side. Choose opposite signs on
the ends of every pair in either pairing by following alternating
cycles. Orient the corresponding paths with the same divergence
$\delta$ on the two sides. In particular the $\pi$ paths give the
required cut bound, as at most $2B_\pi(S)$ edges cross the cut.

On each used edge $[i],[ip]$ of the $p$ tree put $x=i\pi$. Insert $I$
once at $x_1$ for the forward direction or $x_2$ for the reverse.
Different edges use different $x$. Thus each of the new $\pi$
doublets $(x_0,x_1),(x_2,x_3)$ gains at most one site, and the old
$\pi$ cycles on fourth positions stay unchanged. The maximum lengths
of $p,\pi$ are both three. The size is at most $45n+2(n+1)$, since
there are $n+2$ faces.

Continue with the [three-factor construction](three-registrations-for-the-unrestricted-mother.md)
using the [bounded ordinary pair](two-registrations-for-the-unrestricted-mother.md#uniform-cycle-lengths).
Only the markers double the existing $\pi$ lengths, and all other
new $\pi$ classes have size at most four. This gives the first row
after the five-slot lift with the same size multipliers $60$ and $5$.

### Forcing $\Pi^8=1$

We select a subset of original $p$ arrows by bits $x_i$. Require the
following over the binary field.

1. For each face $C$ the degree at $C$ in the selected edges
   $[i],[ip]$ equals $1+\#C$ modulo two, counting loops twice.
2. For each $\pi$ cycle the sum of its selection bits equals its
   length modulo two.
3. Set $x_{g_{u_j}}=0$ in every original triple
   $(a_j,b_j,g_{u_j})$ of $\pi$.

To prove existence, remove the forbidden variables first. A linear
dependence of the remaining equations is given by values $r_i$
constant on $F$ cycles and $v_i$ constant on $\pi$ cycles satisfying
$$
                         r_i+r_{ip}=v_i
$$
at every permitted position. This equality holds at the forbidden
positions too. Indeed write $u=u_j$, $g=g_u$. Applying it on the
$\pi$-pair $X_u,Z_u$ gives
$$
             r_{X_u}+r_{a_j}=r_{Z_u}+r_{g_{\rho^{-1}u}}.
$$
In the universal pair $F$ sends $g_{\rho^{-1}u}$ to $g_u$ and
$Z_{\rho u}$ to $Z_u$. Thus the right side equals $r_g+r_{gp}$.
The left side equals $v_{a_j}=v_g$ by the permitted position $a_j$.

Summing around each $p$ cycle now gives zero for the sums of $v$.
Invertibility of the cycle incidence matrix forces $v=0$. Hence $r$
is constant by transitivity of $p,F$. This one dependence is compatible
with the prescribed parities since the number of even faces is even.
There are $4n$ cycles of $\pi$ and $n+2$ of $F$. A solution supported
on at most $5n+1$ arrows follows by taking a column basis.

Pair off incidences of the selected edges at each face, leaving one
unpaired end at each even face. This decomposes the edges into closed
trails and trails pairing the even faces. Pair the same faces by
edge-disjoint paths in a spanning tree of the original $\pi$ graph.
Orient both pairings to have the same divergence $\delta$ by the
alternating sign argument of the four-registration proof. Orient
closed trails arbitrarily. Thus $|\delta(S)|\le 2B_\pi(S)$ for every
set of faces $S$. Reverse all orientations together if necessary so at
most half the selected edges are reversed relative to their $p$ arrows.

For each selected $i$ apply $I$ once at $i_4$. If its edge is reversed,
also apply $I$ twice at $i_3$. The former contribution to $b_\pi$
is the signed cut contribution of $[i]\to[ip]$. The latter two
reverse this sign in total. This is because the $p$ arrows of the
old subdivided slots are unchanged by any insertion. Consequently
all face lengths are now odd, $b_\pi$ increases by just $\delta$
and $b_p$ cannot increase. Both tree quotas follow. The size $d_1$
at this stage is at most
$$
                   45n+4(5n+1)=65n+4 .
$$

Each old $\pi$ doublet on fourth positions gained zero or two slots.
Each old triple gained exactly one, by the ban on one position.
The new doublets on second and third positions gain zero or two,
and the other doublets are unchanged. The singleton rows of the
insertions complete the list. Thus $\pi$ has only cycles of lengths
$1,2,4$. The $p$ lengths are still at most three.

## Keeping the power restriction through the interval construction

Use the bounded ordinary pair again. Change only the reversed pair
in the gap $0,1$ with $1p=0$. Its physical insertions are
$$
 I(1)=(2,3),\quad I(2)=(4,5),\quad I(5)=(6,7),\quad
 J(3)=(8,9),\quad J(9)=(10,11).
$$
The new positions in face order and their classes are
$$
\begin{array}{c|r|rrrrrrrrr}
 &9&10&3&11&8&6&5&4&7&2\\ \hline
 p&X&X&T&Y&T&U&V&V&U&T\\
 \pi&D&E&K&E&D&L&L&H&M&H
\end{array}
$$
where $H$ is the inherited class at $1$. The other displayed classes
in each row are fresh. Children fit between $9,10$, since $10p=9$.
The last inserted site is $2$, with $1\pi=2$ as required for siblings.

Number the **last nine positions** from zero and use
$$
    b=(0\ 5\ 8)(1\ 4)(2\ 3),\qquad s=(0\ 7)(1\ 2)(3\ 6\ 5).
$$
The commutator advances this segment. Its survivor is the first
position, physically slot $10$. The $p$ joins collapse all five
classes while the other joins give $E=K=M$ and $D=H=L$. Thus in the
active pair $9,10$ the opening copies the inherited label and the
closing carries a fresh class used for the children. Both survivors
are fixed by $sbs^{-1}$. This is precisely the property needed in
the combined suffix operation and in condition (2) of the five-slot
lift. For the positive test the fixed positions $4,8$ of $s$ kill
their $b$-cycle letters. The doublets then kill the singleton at $7$
and the pair through $2$. The triple kills the remaining letter.

The markers double all old $\pi$ lengths. Both pair gadgets add
exactly two sites to the $\pi$ class of their gap end. Each child gap
has a fresh doublet at its end before use. The same is true of the top
gap and every next sibling gap. Thus these doublets remain of length
two or grow to length four. All other new $\pi$ classes have length
one or two. This proves that all $\pi$ cycles have lengths in
$\{1,2,4,8\}$. The new $p$ classes have at most three sites before
sibling insertion, and only the class containing $2$ can gain one
further site.

The first update has cycle lengths at most three in both permutations.
Only doublets at a root can gain a suffix site in the registration.
Both permutations of the second update are involutions. Thus before
the lift the lengths in order $(p,\pi,b_1,s_1,b_2,s_2)$ are bounded
by $(4,8,3,3,2,2)$. The stated final bounds follow from the five-slot
transports, since $\Pi$ retains $\pi$ and adds only doublets.

A pair costs at most ten inserted sites plus two for its sibling
connection. The number of pairs is at most $11d_1/2$. Including the
markers, the degree before the last lift is at most
$5d_1+66d_1=71d_1$. This gives the second size bound. In both
versions undo the parity insertions by first return before reading
the fivefold subdivision. The same number of masks suffices.

[Checks of both modified transfers](verify_short_and_dyadic_registrations.py)
