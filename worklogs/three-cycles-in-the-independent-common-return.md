# Three-cycles in the independent common return

Use the [cube and binary rank argument](cubes-and-binary-rank-on-independent-return-cycles.md)
for the index-six subgroup of the cubic mother. We use rightmost-first
composition. Fix $Y,Z$ with $Y^2=1$, all cycles of $Z$ of length two
or three, and write
$$
 W=Y^{-1}Z,\qquad A=Z^{-1}YZ,\qquad J=K^{-1}Z .
$$
The numerical equation $K^2=YKZ$ gives
$$
 A^2=J^2=1,\quad Z=WA,\quad K=ZJ,\quad
 WJ=KZK^{-1},\quad JZJ=AJZ,\quad K^2=WJZ.
$$
Consider a family of solutions with invertible binary matrix
$(T_K\xi)_i=\xi_i+\xi_{Ki}+\xi_{Zi}$. This is necessary for the
native group to be trivial.

Take any union $U$ of **three-cycles** of $W$, independent in
both actions, so $AU\cap U=JU\cap U=\varnothing$. Fix the pairs
of $J$ wholly outside $U$, including fixed points there.

**Result.** First partition the family by the set of names on
$K$ cycles contained in $U$ of length prime to three. Within each
part let $L\subseteq U$ be the sites on which $J$ varies in that
part. For the particular solution $K$, let $D$ be the union of
its $K$ cycles contained in $L$. Call a $W$ cycle in $L$ empty
if it misses $D$. If the number of empty cycles is always at most
$e$, the number of solutions is at most
$$
                            6^{n/2}\,e! .                         \tag{1}
$$
In fact one may count just the components below containing empty
cycles. With no empty cycles the number is at most $2^{|U|}$.
Even one solution with no empty cycles forces its whole part to
be a singleton.

This condition concerns the support of variation **after** the
partition. A cycle in $U$ that has become constant is discarded
before the test. The estimate is conditional on the fixed outside
pairs. It supplies no bound on the number of empty cycles in
general.

## Variation and full rows

We recall the facts needed from the cube argument. Put $C=JU$.
On $C$ the permutation $g=JWJ$ is known. In fact the $WJ$ orbit
runs from $g^{-1}v$ through $Jv$ to $Wv$. Thus
$$
     g^{-1}v=\begin{cases}Wv& Wv\in C,\\ WJWv& Wv\notin C.\end{cases}
$$
In the second case the middle $J$ step is prescribed. One known
pair therefore supplies a whole $W$ cycle by $JW=gJ$ on $U$.
On an internal $K$ cycle, $K^3 i=WAgWAi$ is prescribed. Indeed
$WAi=Zi=JW^{-1}K^2 i$. Hence the initial partition fixes all
arrows there when the cycle length is prime to three, by inverting
three modulo that length.

Work henceforth within one part. Then $L$ is a union of $W$
cycles, $V=JL$ is common, and $S=L\sqcup V$ is exactly the set
of variable sites. We can use the displayed formula also for
$C$ replaced by $V$, with $g$ restricted to $V$ and $U$ replaced
by $L$. No row $(i,Ki,Zi)$ has just one occurrence in $S$,
because two fixed arrows force the third by $JZJi=AJZi$.
A full row has three occurrences in $S$.

For a binary function $h$ supported in $L$ and constant along
$W$, put $\xi_i=h_i+h_{Ji}$. The values $T_K\xi$ agree on
$J$ pairs and sum to zero around every $Z$ cycle. The second
claim uses $\xi_{Ki}=h_{Ki}+h_{KZi}$ by $WJK=KZ$.
Taking $h=\mathbf1_L$ shows that the full rows in $L$ are
exactly $D$. Indeed a full $i\in L$ has $Zi\in V$ and
$JKi=AJZi$ outside $U$, so $Ki\in L$. The $Z$ cycle through
$Ji$ has at most one name in $L$, since $ZL\cap L$ is empty.
A full name in $V$ must precede a name in $L$, hence $Ji$ is
the only full name there in $V$. Even parity forces $Ki$ full.
Conversely $K^2=WJZ$ gives fullness on every $K$ orbit in $L$.

Make a graph on the $W$ cycles in $L$. Each row with exactly
two occurrences in $S$ joins the cycles of their representatives
in $L$, replacing a site $v\in V$ by $Jv$. Call these the binary
edges. The two rows at a $J$ pair give the same edge when
applicable. Knowing a single $J$ pair in one component recovers
all its pairs by the two-known-arrow rule and $g$.

Write $q=K^3$ on $D$. Every $q$ orbit lies in one component.
To see this take $h$ constant on components. Then $T_K\xi$
vanishes off the full rows and, by the $Z$ parity calculation,
agrees at $i$ and $Ki$ for $i\in D$. Its value there is
$$
                        h_i+h_{Ki}+h_{K^2i}.                     \tag{2}
$$
Thus $h_i=h_{qi}$ for every such function. Every full $K$ orbit
has length divisible by three after partitioning, so contributes
three $q$ orbits. The matrix with one row per full $K$ orbit and
one column per component counting its $q$ orbits there modulo
two has full column rank. Indeed (2) gives precisely this matrix
on functions constant on components, and $\xi|_L=h|_L$.

## Local restrictions at the ends of runs

We prove that **every component without empty cycles meets at most
two $q$ orbits**. Fix one such component. For $x\in D$ write
$$
        y_x=Wx,\qquad z_x=W^{-1}x,\qquad b_x=A x .
$$
Call $x$ an end if $y_x\notin D$.

The $WJ$ orbit through $Zx=JW^{-1}K^2x$ goes on to $K^2x$
and then to $WJK^2x$. If it closes in two steps, $b_x=JK^2x$,
so $y_x=qx$. Otherwise
$$
                       J b_x=WJK^2x=W A z_{qx}=Z z_{qx}.
$$
Here $J b_x$ lies outside $U$, so $b_x\notin S$. In particular
if $y_x\in D$ we must have the first case since then
$b_x=Z^{-1}y_x\in V$. Thus $y_x\in D$ exactly when $y_x=qx$.
Two different full sites on one three-cycle are consecutive
in some order, so every nonempty three-cycle meets just one
$q$ orbit.

For an end $x$ we have $z_{qx}\notin D$, since otherwise
$W z_{qx}=qx$ would force $z_{qx}=x$. We have
$$
    J z_{qx}=ZKx,\qquad K z_{qx}=Jx,\qquad Z z_{qx}=J b_x
                   \notin S .                                   \tag{3}
$$
For the middle identity, the $Z$ cycle through $Kx$ contains
$Jx$ just before $Kx$ and $J z_{qx}$ just after it, distinct
since $z_{qx}\ne x$. It has length three.

Write $\mathcal H=L\setminus D$. Each $u\in\mathcal H$ has
exactly one of three types, according to the positions of its
other active occurrence.
$$
\begin{array}{c|ccc}
  &\mathrm{I}&\mathrm{II}&\mathrm{III}\\ \hline
  \text{condition}&Ku\in L& Zu\in V&Ku\in V
\end{array}
$$
Indeed $Zu$ lies outside $U$, and the row has exactly two
occurrences in $S$. Every site of $\mathcal H$ in our component
is $y_x$ or $z_{qx}$ for some end $x$ there. This follows from
the three-cycle length, the presence of a full site, and the
fact that $q$ preserves the component. To express the position
immediately before a full $t$ as $z_{qx}$ take $x=q^{-1}t$.
It is an end since otherwise $W x=t$. By (3) such a position
always has type III and its binary edge stays within one $q$ orbit.

Consider $y=y_x$ at an end and put $z=z_{qx}$. We distinguish
the two possibilities for the $Z$ cycle of $z$.

* **Length three.** Then $ZJ b_x=Z^2 z=A y_{qx}$. The row
  at $b_x$ has $Z b_x=y\in L$ and $b_x$ outside $S$, so
  $ZJ b_x\in V$. Put $p=J A y_{qx}\in L$. The paired equation
  at $b_x$ gives
  $$
                       Jy=A p,\qquad Jp=A y_{qx}.                 \tag{4}
  $$
  Consequently $Ky=W p\in L$ and $Kp=z\in\mathcal H$. Thus
  $y,p$ both have type I. Their cycles are joined by the row
  at $y$.
* **Length two.** We have $J b_x=Z^{-1} z=A y_{qx}$.
  The paired equation at $b_x$ gives $Jy=A Jz$, so $Ky=WJz$
  lies outside $U$. If it belongs to $V$, the formula for
  $g^{-1}$ applied to $Jz$ gives $Ky=J y_{qx}$. This is type III
  and its binary edge stays within one $q$ orbit.
  Otherwise $y$ has type II. Put $p=J Z y\in L$. This time
  $J y_{qx}=g^{-1}Jz=W J Ky$. Substituting $JKy=A JZy$ gives
  $$
                       Jp=Z y,\qquad J y_{qx}=Z p .               \tag{5}
  $$
  Also $Kp=Z^2 y$ is either $y$ or $A x$, neither in $D$,
  so $p\notin D$. Thus $p$ also has type II and the row at
  $y$ joins their cycles.

In either (4) or (5), the partner $p$ belongs to our component.
It cannot be a position of the form $z_{qt}$ for any end $t$,
by its type. Hence $p=y_{F x}$ for a unique end $F x$ of the
same type, where the type of an end means that of $y_x$.
Applying the same formula at $F x$ gives
$$
                            F^2x=qx.                             \tag{6}
$$
In detail, in (4) the next partner is $AJp=y_{qx}$, and in
(5) it is $JZp=y_{qx}$. Thus $F$ on the ends of each of types
I and II is a permutation, commuting with $q$ by (6). In
particular these two domains are disjoint unions of whole
$q$ orbits. The induced permutation of the $q$ orbits squares
to one. These are the only possible connections between
different $q$ orbits from rows at variable sites.

For completeness take a row with centre outside $S$ and two
active occurrences. At least one successor is in $L$, since
$Zi,ZJi\in V$ would give $JZJi=AJZi$ simultaneously in $L$
and $A L$. By exchanging $i,Ji$ take $Zi=u\in L$. Its fixed
predecessor rules out $u\in D$, as $Z^{-1}u=J K^{-1}u$ would
be variable there. If $u=y_x$, its predecessor is $b_x$.
In (4) the other successor is $Jp$, already accounted for.
In the length-two case it is $z_{qx}$, within the same $q$
orbit. If $u=z_{qx}$, its predecessor $A y_{qx}$ is fixed.
This excludes (4), leaving the same pair $b_x,A y_{qx}$ from
the length-two case. Hence these rows make no further
connections. Connectivity now proves the claim about two
$q$ orbits.

## Reading the remaining components

Supply one pair for each component containing an empty cycle,
and recover those components. On the remaining columns of
the full-rank matrix (2) there are at most two occurrences per
column. Two in the same row would cancel and give a zero
column, which is impossible. In any nonempty subset of the
remaining columns there is a row meeting them exactly once.
Indeed if there are $k$ columns, at least $k$ rows are nonzero
on them by rank. If all those rows met at least two columns,
every nonzero row would meet exactly two by the bound of $2k$
occurrences. The sum of the columns would then be zero.

A row meeting the unknown components once gives a full triangle
with two known arrows. Its three represented components are
those of $i,Ki,K^2i$ since $JZi=W^{-1}K^2 i$. Recover the
missing pair by $JZJi=AJZi$ and propagate through its component.
Repeat to completion. No list of components needs to be known
to the decoder, which just applies all available rules. As in
the cube bound, the initial marks and supplied sources are
disjoint subsets of $U$, and targets are marked in $C$.
Thus at most $3^{|U|}2^{|C|}\le6^{n/2}$ choices precede a
bijection on at most $e$ supplied pairs, proving (1). Without
any such pairs the initial marks suffice.

If a solution has no empty cycles and $L\ne\varnothing$, the
first rank step would give a row with just one occurrence
in $S$, a contradiction. This also follows since three $q$
orbits per full $K$ orbit cannot fit into the available number
of components at two per component. The argument leaves open
the effect of components containing cycles disjoint from $D$.

## A uniform factorial for the universal lengths

Suppose every $K$ cycle has length at least twelve, as in the
[universal reduction](an-involution-and-short-cycles-in-the-universal-twisted-square.md).
If $U$ contains $u$ three-cycles, the conditional bound improves to
$$
                     6^{n/2}\lfloor u/13\rfloor! .              \tag{7}
$$
There is no hypothesis on the number of empty cycles in (7).

Here are the details. Call the sites in $D$ marked. The $q$ orbits
on $D$ all have length at least four. A three-cycle of $W$ cannot
have three marks since $W$ then acts as $q$ on it. Suppose it has
two, and let $x$ be the end. Then $W^2 x=q^{-1}x$ is the other
mark. Consequently $y_x=z_{qt}$ for $t=q^{-2}x$, which is
itself an end. By (3), $K y_x=Jt$. In particular $y_x$ has type
III. The local calculation above for type III gives
$K y_x=J y_{qx}$, so $y_{qx}=t$ is marked. This implies
$y_{qx}=q^2 x$. Hence $q^4 x=x$, and the entire $q$ orbit lies
on two three-cycles, each with two marks.

These two three-cycles form a component by themselves, even in
the presence of empty cycles elsewhere. To check this without
assuming anything about incoming edges, count raw occurrences
in **all** rows $(i,Ki,Zi)$, retaining both rows of every pair.
The six names on the two cycles and their six $J$ partners
occupy $36$ positions. Full rows use $24$ of them. Indeed full
rows in $L$ read the cycles of $i,Ki,K^2i$ and each of the four
marks is read in each role, with the same multiplicities in the
partner rows. The two unmarked sites $y_x,y_{q^2 x}$ and their
partners give four binary rows with eight positions in the
component by (3). Finally $J b_x=A y_{qx}=b_{q^2 x}$, and
the rows at these two fixed sites each use both unmarked
positions as successors. This accounts for the last four
occurrences. Thus no binary edge can leave, and the four marks
already belong to one component because they form a $q$ orbit.

Write $a$ for the number of full $K$ cycles, $r$ for the number
of these isolated $q$ orbits and $s$ for the number of components
containing empty cycles. Full column rank gives $s+r\le a$.
Each remaining $q$ orbit needs at least four distinct three-cycles
with one mark each. Different $q$ orbits use disjoint sets of
three-cycles. Counting also the empty cycles gives
$$
             u\ \ge\ 2r+4(3a-r)+s
                 \ \ge\ 10a+3s\ \ge\ 13s .
$$
Use $s$ supplied pairs in the preceding decoder to obtain (7).

[Checks on the three local types and two-mark periods](verify_independent_return_three_cycles.py)
