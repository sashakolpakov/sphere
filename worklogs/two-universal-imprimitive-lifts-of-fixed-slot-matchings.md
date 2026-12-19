# Two universal imprimitive lifts of fixed slot matchings

In the [twelve-slot mother](the-twelve-slot-action-of-the-free-product-a4-c2.md)
one can fix the matching on the twelve **slot names** once and for
all. Even the six transports on the packet indices can be words in
two permutations. Two such constructions give the following free
mother tests, with different return lists on $P,R$.

$$
\begin{array}{c|c|c}
 &\text{first returns}&\text{degree}\\ \hline
 I&PR^{-1},\ P^2R,\ PR^2 & 3m\\
 II&PR^{-1},\ P^3R^3 & 6m
\end{array}
$$

Words, including products of transports, run **left to right**.
As usual a pass requires transitivity and normal generation of the
point stabilizer by all the indicated first returns, with access paths.
Write $I_n,II_n$ for counts of passing pairs up to simultaneous
renaming. Let $T_m$ count passing four-matching tables $1,u,v,w$
on $m$ names up to common renaming, with returns of the three
generators and their three pairwise differences. With $L$ as in
the twelve-slot note,
$$
                  T_m\le 3 I_{3m}\le 3L_{3m},
       \qquad T_m\le 6 II_{6m}\le 288 L_{24m}.                  \tag{1}
$$
The two rightmost bounds use only the respective fixed matching
lifts below. The flag table gives $S_N\le T_{12N}$ and the slot
bound gives $L_n\le48 S_{24n}$. Thus unbounded log count per name
in either pair test, or in either restricted lift construction, is
equivalent to unbounded log count per tetrahedron.

## Lifting a slot matching

Use the regular packet in [the slot checker](verify_twelve_slot_action.py),
with permutations displayed by images starting at zero.
$$
 E=(1,3,5,0,6,9,10,8,11,2,4,7),\qquad
 F=(2,4,6,7,8,3,0,5,1,11,9,10).
$$
Across each ordered slot pair use a permutation $t_j$ of the packets
going from the lower name to the higher, and its inverse returning.
These are imprimitive actions with blocks indexed by slot name.

Contract the regular packet arrows and use each matched edge just
once, with its reverse labelled by the inverse. For $E$ and $F$
separately, step across a matched pair and then take the indicated
rotation. Read $j$ for $t_j$ and $-j$ for its inverse. A slot cycle
gives one word whose first returns on the packets are exactly the
original first returns, since a slot must come back before the full
site can come back.

We use three elementary operations throughout. A word with identity
transport gives a single traversal at every starting packet. When it
contains one occurrence of a generator, solve for that generator's
arrows by those traversals. Every arrow of that generator occurs
exactly once across those equations. Tree contraction identifies
indices along the contracted arrows. Inverting or cyclically shifting
a return word preserves the normal closure with all access paths.
All operations preserve the full based group and the component
correspondence.

## Seed I

Use the pairs
$$
 (0,1),\ (2,6),\ (3,9),\ (4,7),\ (5,11),\ (8,10)
$$
with transports
$$
             1,\ R^{-1}P,\ R^{-1},\ P^{-1},\ R^{-1},\ P .
$$
The slot cycles read

```
E   (1 3 2 -6 -5 -3)   (-1)   (4 6)   (5 -4 -2)
F   (1 4 5 -6 -1 2)    (3 -5) (-2)    (-4 6 -3)
```

The last three $E$ words and the second $F$ word eliminate
$t_1,t_4,t_2,t_3$ in this order, leaving $t_6=P,t_5=R^{-1}$.
The first $E$ word cancels. The three remaining $F$ words give
$PR^2, PR^{-1},P^2R$ up to the allowed changes.

Each packet has a unique site where the matching agrees with $E$,
namely slot zero. This determines the regular names on every
packet, so the two transports are recovered up to simultaneous
renaming. Hence $I_n\le L_n$.

## Seed II

Use the pairs
$$
 (0,1),\ (2,3),\ (4,8),\ (5,9),\ (6,7),\ (10,11)
$$
and write
$$
 [s,t]=sts^{-1}t^{-1},\quad k=[b,a],\quad h=k^{-1}a^{-1}k.
$$
The transports are $h,k,b,a,b,b$. The slot cycles read

```
E   (1 -2 4 2)   (-1)   (3 -6)   (5 -3)   (-5 6)   (-4)
F   (1 3 -1 2 -5)   (-2 5 4 -6 -4)   (-3)   (6)
```

Eliminate $t_3,t_5,t_2,t_1$ by the third and fourth $E$ words,
second $F$ word and first $E$ word respectively. This leaves pure
$a,b$ and the first $F$ word. For $D=bab^{-1}$ that word is
$$
 h b h^{-1} k b^{-1}=h[b,C]h^{-1},\qquad
 C=h^{-1}D=aD^{-1}aDa^{-1}D.                                  \tag{2}
$$
Indeed $k b^{-1}=D b^{-1}D^{-1}$.

Use two layers exchanged by the involution $b$ and preserved by
$a$, whose transports are $A,B$ on the respective layers. After
the pure $b$ returns contract its matching. The two readings of
$C$ are
$$
 C_0=AB^{-1}ABA^{-1}B,\qquad C_1=BA^{-1}BAB^{-1}A.
$$
The commutator gives both orientations of $C_0 C_1^{-1}$.
Take $B$ a perfect matching. Its pure returns allow $B^{-1}=B$
on paths. Now
$$
 C_0 C_1^{-1}=(AB)^2(A^{-1}B)^3AB
            \sim (AB)^3(A^{-1}B)^3.
$$
Change generator to $J=AB$. The remaining words are
$JB,B,J^3 B J^{-3} B$ since $A=JB$ and $A^{-1}B=BJ^{-1}B$.

Use two banks exchanged by $B$, with $J$ acting by $P$ and $R^{-1}$
respectively. Contracting the matching $B$ gives $PR^{-1}$ from
$JB$, and $P^3R^3$ and its inverse from the last word. This is
test II on one bank. It uses four times as many packets as names.

The map from a transitive lifted action to the twelve-name seed is
determined by the image of one site. Thus there are at most twelve
readings of the slot names. With these names the transports recover
$a,b$. A choice of one layer at one packet propagates since $b$
exchanges layers and $a$ preserves them. Likewise one choice of bank
propagates under $B,J$. Hence $II_n\le48 L_{4n}$.

## The forced clocks and the table injection

In either test let $q$ be three or six respectively. The homomorphism
sending $P,R$ both to $1$ modulo $q$ kills every return. A passing
stabilizer lies in its kernel. Summing along paths therefore gives
a well-defined clock on the names, unique up to the starting value.
Each generator advances it, so all layers have equal size.

For the injection use $q$ layers of $m$ names. Give the two
generators the transports
$$
 P=(1,\ldots,1,p),\qquad R=(x,y,1,\ldots,1,p)
$$
where for $q=3$ the second list is $(x,y,p)$. The $PR^{-1}$
returns identify the two arrows at every shared position. Contract
the $P$ arrows away from the last layer. This leaves $x,y,p$ with
pure returns of $x,y$. In I the $P^2R$ words on the three layers
give $xp,yp,p$ in some order. The $PR^2$ words give $xyp,yp,xp$.
In II the three consecutive $R$ positions in $P^3R^3$ can meet
both of the first two positions, either one, or neither. They
give $xyp,xp,yp,p$ up to rotations and repetitions. Thus in both
cases the exact remaining list is
$$
                       x,\ y,\ p,\ xp,\ yp,\ xyp .
$$
These are the six table words for
$u=x,\ v=p^{-1},\ w=(yp)^{-1}$. This is an invertible change
of generators, so it works for every table. Conversely, with a
choice of clock origin, identification by the first $q-1$ steps of
$P$ recovers the three transports up to common renaming. This gives
at most $q$ readings and proves (1).

## Exact fibres for I and the nine squares

Write $C(m)$ for the count over the [named $K_{3,3}$](the-nine-square-return-test-in-covers-of-k33.md).
Index its rows and columns by $i\bmod 3$. Let $F(m)$ count those
passing covers whose isomorphism class over the named graph is
fixed by adding one to **both** indices. Then
$$
           I_{3m}=\frac{C(m)+2F(m)}3,\qquad C(m)\le144 S_{72m}.
$$

Indeed choose a clock origin for I. At index $i$ make two copies
of its layer, one over row $i$ and one over column $i$. Join the
copies of each name along the diagonal. Use the transport $P_i$
from row $i$ to column $i+1$, and $R_i$ from column $i$ to row
$i+1$. These are all nine base edges. The three squares with two
diagonals read $PR^{-1}$ after collapsing diagonals. The others
advance three times, with two row departures or two column
departures, giving the three possible starts of each of $P^2R,PR^2$.
Thus the graph and first-return tests agree in both directions.

Conversely contracting the diagonals of any cover recovers this
pair with its clock. Isomorphisms over the fixed graph are exactly
simultaneous conjugacies preserving the clock. By transitivity any
two clocks differ by one constant, so forgetting it amounts precisely
to taking orbits of the simultaneous index shift. In particular the
fibre has size one or three. The shift homomorphism from the pair's
automorphism group has kernel the automorphisms over the named
graph and image the stabilizer of the cover class under the three
shifts. Counting orbits gives the formula, and $C(m)\le3L_{3m}$
gives the bound.

[Signed word, permutation, readback and rank checks](verify_universal_slot_lifts.py)
