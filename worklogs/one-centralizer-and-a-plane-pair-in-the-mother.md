# One centralizer and a plane pair in the mother

Use rightmost-first permutations and products of group labels in
traversal order. Take the mother
$$
 \Lambda=\langle T,H,V\mid [T,H]=1\rangle
              \simeq \mathbb Z^2*\mathbb Z ,
 \qquad U=HVT .
$$
Use the four returns $T,V,U,UV$. For a transitive action on $d$
sites, let $G$ be the point stabilizer modulo the normal closure
of the first returns, with every starting site and every access
path allowed. Then
$$
  \#\{\text{conjugacy classes of index-}d\text{ stabilizers}:G=1\}
                           \le48S_{52d}.                         \tag{1}
$$
There is no restriction on the cycles of $T$. One may permute
equal-length cycles arbitrarily by $H$, with arbitrary rotation
shifts. In particular when $T$ is full the cost is the same for
every exponent in $H=T^s$.

## Direct transfer and recovery

Take the graph on the sites with all $T,H,V$ arrows, using distinct
edges even when endpoints agree. Use the returns on their cycles
and the commutation square at each site. More explicitly the
five lists in **path order**, before lifting, are
$$
 (T),\quad(V),\quad(T,H,T^{-1},H^{-1}),\quad
 (T,V,H),\quad(V,T,V,H).
$$
Concatenate copies of each list along the cycles of its permutation.
The square has identity permutation. Each occurrence of a letter
in the five lists supplies one occurrence of each corresponding
arrow because every prefix acts bijectively. This remains true for
an inverse letter, where one uses the endpoint of the inverse step
as the origin of the arrow. Thus the total length is $13d$.
After pinning a tree this is exactly the presentation of $G$.
Indeed the squares impose the defining relation at every starting
site and the remaining products impose the indicated first
returns. The tree paths give access to every site.

Number each letter's occurrences separately from zero in the
displayed order, including inverse letters. Give each outgoing
arrow end the cyclic order below and the incoming end its reverse.

| Letter | Outgoing order |
| --- | --- |
| $T$ | $0,1,4,3,2$ |
| $H$ | $0,3,2,1$ |
| $V$ | $0,3,1,2$ |

The local graph at each site is identical. Write $+$ for an
outgoing end, $-$ for an incoming end. The square gives all four
edges between the $T$ and $H$ ends. The singleton lists give
$T^-T^+,V^-V^+$. The other lists give the edges
$$
 (T^-V^+,V^-H^+,H^-T^+),\qquad
 (V^-T^+,T^-V^+,V^-H^+,H^-V^+).
$$
Thus it is connected. Number the steps in the five lists
consecutively from 0 through 12. Step $j$ has initial and final
slots $2j,2j+1$ respectively, interchanging the roles of the
arrow ends for an inverse step. Pair the final slot of each
step with the initial slot of the next in its list by $J$.
With $R$ the displayed end rotations, $RJ$ has cycles
$$
 \begin{gathered}
 (0,8,10),\ (1,4,6),\ (2,19,12,25),\ (3,22,5,24),\
 (7,13,18),\\
 (9,17),\ (11,20,15),\ (14,21),\ (16,23).
 \end{gathered}
$$
The cycle count is $6-13+9=2$.

The [signed walk transfer](a-single-walk-group-in-the-three-layer-action.md#arbitrary-words-and-triangles)
now gives the cost in (1). It recovers the graph and turns in at
most 48 readings. No further marks are needed. The degree-five
vertices of each local graph are the two $T$ ends. Of these only
$T^+$ has a doubled edge to a common neighbour of the two ends.
The doubled neighbours of $T^+,T^-$ are $H^-,V^+$ respectively.
The other common neighbour is $H^+$ and the remaining end is $V^-$.
This recovers the three directed permutations, proving (1).

## Three-edge arms in the two-bank calculation

Here is the incidence tree yielding the full-$T$ version.
In the [independent centralizer transfer](independent-centralizers-on-two-banks-of-the-mother.md)
use three copies $0,1,2$ of the $d$ sites. The actions of $a,b$
are
$$
 a:(0,i)\leftrightarrow(1,i),\qquad
 b:(1,i)\leftrightarrow(2,i),\quad (0,i)\mapsto(0,Ti),
$$
with $a$ fixing copy 2. The $b$ hub on 0 has $d$ arms
of three edges each. Put $\tau=T^{-1}VT$ and use the commuting
partners
$$
              A=(T^{-1},T^{-1},T),\qquad B=(HT,\tau,\tau).
$$
On this tree all the incidence letters are pinned. Write $D$ for
the common hub letter, $D_i$ for the other $b$ letters, and
$C_i,C'_i$ for the two types of $a$ letters. The $bA$ returns
at 0 kill $C_i$ and those at 1 and 2 then kill $C'_i$.

The $Ba$ returns within 2 have permutation $\tau$ and letters
$D_i$. From 0 back to 0 they have permutation $HT\tau=U$ and
products $D_iD$. The $bBaA$ returns cycle through copies
$0,2,1$. Starting at $(0,i)$ the successive indices are
$T^{-1}Vi,\tau Vi,UVi$, and the product for one lap is
$D_{T^{-1}i} D_{Vi}D$. To compare with $\Lambda$, put all $T$
arrow labels at one by their full return. Commutation makes the
$H$ label a constant $D$. Give the $V$ arrow at $i$ the label
$f_i=D_{T^{-1}i}$. Its $V$ products are the $\tau$ products just
computed. The $U,UV$ factors are $f_{Ti}D$ and $f_i f_{TVi}D$,
exactly the other two readings. This proves the group identity.
The direct transfer above avoids the full-$T$ restriction of
the incidence tree.

## The equation over a fixed plane pair

One can instead specify $U,V$ and choose $T$. The equation is
$$
              U^{-1}TU=T^{-1}V^{-1}TVT,\qquad
              H=UT^{-1}V^{-1}.                                  \tag{2}
$$
It is precisely commutation of $T,H$. In the case $U,V$ act
transitively, a pass requires
$$
                    c(U)+c(V)+c(UV)=d+2.                         \tag{3}
$$
Indeed, after setting $T$ labels to one there is one $H$ letter
per $T$ cycle and one $V$ letter per site. The remaining coordinate
changes are common on each $T$ cycle. Over a field, these remove
$c(T)-1$ dimensions since the whole action is transitive. This
leaves $d+1$ unknowns. The sums of the $U$ and $V$ cycle rows
together equal the sum of the $UV$ rows. Thus at least $d+2$
rows are needed. The plane inequality gives the opposite bound.

For a transitive pair satisfying (3), the remaining group $G$
is exactly
$$
 \left\langle x_i\ \middle|    \prod_{i\ \mathrm{along}\ C} x_i=1\ (C\text{ a }T\text{-cycle}),
    \qquad x_i x_{VTi}=x_{Ui} x_{U^{-1}TUi}\ \ (1\le i\le d)
 \right\rangle .                                                \tag{4}
$$
To see this, [plane pair elimination](a-single-walk-group-in-the-three-layer-action.md#elimination-on-two-rotation-pairs)
on $U,V$ allows their arrow labels to be set to one. Write $x_i,y_i$
for the $T,H$ labels. Trivial $U$ gives $y_{VTi}=x_i^{-1}$.
Use commutation at $VTi$ to obtain
$$
            x_{VTi} y_{TVTi}=y_{VTi}x_{Ui}.
$$
Equation (2) makes $y_{TVTi}=x_{U^{-1}TUi}^{-1}$.
Substitution gives the second relations of (4). Conversely these
equations restore both commutation and the trivial $U$ labels,
and the first relations kill the $T$ returns. All substitutions
are reversible.

For a fixed transitive pair each distinct $T$ passing (2)–(4)
gives an action, with at most $d$ identifications by simultaneous
conjugacy because a centralizer of a transitive action is determined
by the image of one site. Thus an unbounded logarithm per site of
the number of these solutions suffices.

[Permutation, rotation and group checks](verify_one_centralizer.py)

## The full-cycle limitation

Let $g$ be the gcd of the lengths of the $T$ cycles. The character
$$
       T\mapsto1,\qquad H\mapsto-1,\qquad V\mapsto0
                           \quad\text{in }\mathbb Z/g
$$
kills every return and the commutation relation. On a pass this
must be a site gradient, by defining the value at a site along any
access path. In particular when $T$ is full, $g=d$ and the site
values are all distinct. Thus $V=1,H=T^{-1}$. Conversely these
choices pass for a full $T$, by setting the $T$ labels to one and
using the fixed $V$ and $U$ returns. For $d>1$ this example has
intransitive $U,V$. The incidence tree alone therefore gives no
multiplicity. The direct model allows unrestricted $T$ with
nonuniform or repeated cycle lengths.

## An unrestricted signed path with a different end

For $T,V$ both involutions put $W=VT$. We have $U=HW$ and
$$
           UV=HVTV,\qquad U^{-1}TU=W^{-2}T=TW^2.
$$
The $T$ returns set $x_{Tj}=x_j^{-1}$ and give $x_j=1$ on
fixed sites. The second relation of (4) now reads
$$
                  x_{Hj}=x_{W^{-1}j}x_j x_{Wj}.                  \tag{5}
$$
This works on arbitrary paths and alternating cycles of the two
involutions. The two equations indexed by $j,Tj$ are inverse,
and at a fixed site of $T$ the right side cancels.

In fact, for a transitive action we may test the triviality of
(4) **before** requiring transitivity of $U,V$. Assign arbitrary
values $f_i$ constant on the joint orbits of $U,V$. Giving every
arrow $i\to j$ the label $f_i^{-1}f_j$ satisfies all relations
with trivial $U,V$ labels. Thus $x_i=f_i^{-1} f_{Ti}$ solves (4).
If (4) is trivial, $T$ preserves the orbits of $U,V$ and hence
so does $H=UT^{-1}V^{-1}$. There can be only one orbit.
Consequently the weak lower inequality in (3) suffices after
this group test.

In particular on $2m+1$ sites modulo $2m+1$, use
$Tj=-j,Vj=1-j$. Then $W$ advances by one and $H$ acts on the
$m$ pairs as **any** signed permutation, fixing zero. Write
$Hj=\epsilon_j\pi(j)$ on $1,\ldots,m$. This gives the test
$$
 \begin{aligned}
  x_{\pi(j)}^{\epsilon_j}
    &= x_{j-1}x_j x_{j+1} \quad (1\le j\le m),
    &x_0&=1,\quad x_{m+1}=x_m^{-1},\\
       c(HW)+c(HVTV)&\ge m+2 .
 \end{aligned}
$$
The last equation on the letters has right side $x_{m-1}$.
In contrast to the [two-bank path](signed-permutations-of-three-consecutive-letters-in-the-mother.md),
there is no parity restriction on $\pi$. The unique fixed site
of $T$ and the $W$ order recover all site names. Thus the count
of these passes is at most $48 S_{52(2m+1)}$ with no further loss.
For $H=1$ the pair $U=W,V$ satisfies (3). In (4), $x_i$ is
conjugate to $x_{TW^2 i}$. Propagation from $x_0=1$ along
$T,TW^2$ kills all labels since their product advances by two.

## Independent primitive words in place of the pure return

Keep the $V,U,UV$ returns. On each orbit of $T,H$ use one
primitive vector $(p,q)$ of the stabilizer lattice
$\{(p,q)\in\mathbb Z^2:T^pH^q i=i\}$, as in the
[two commuting pairs](independent-lattice-words-on-the-two-commuting-pairs.md).
The corresponding loop is read with every access path. Put
$L=\sum(|p|+|q|)$ over the orbits. The number of actions up to
simultaneous conjugacy admitting such words at cost $L$ with
trivial quotient is at most
$$
                     48\cdot 2^{7d} S_{48d+4L}.                    \tag{6}
$$

Omit the first list $(T)$ from the direct construction and
renumber from zero. Now the outgoing orders are $0,3,2,1$ at both
$T,H$ and $0,3,1,2$ at $V$. There are eight local circuits, one
of which is $(4,6,8,2)$ with types $H^+,T^-,H^-,T^+$.
The gaps before these slots are the reversed gaps at the opposite
ends, each between occurrences zero and one. This is precisely the
cyclic pattern needed for the [primitive vector construction](independent-lattice-words-on-the-two-commuting-pairs.md#a-word-for-any-primitive-vector)
with $H,T$ as the two directions. It inserts one walk at the
stated cost on each orbit. The commuting squares transport its label
to any starting site of that orbit by conjugation.

In a reading of the signed walk system, mark the added walks among
at most $5d$ walks. After their removal, the simple edges of the
local graph, omitting all doubled edges, form the cycle
$T^+,H^+,T^-,H^-,V^+,V^-$. The only doubled edge joining opposite
positions is $T^+H^-$. Choosing its $T^+$ end and a cycle direction
therefore recovers all names in at most four ways per site.
This proves (6).

For a transitive plane pair $U,V$ the same elimination as in (4)
works. Retain the second equations there. Replace the pure products
by the selected lattice words evaluated with $T$ labels $x_i$ and
$H$ labels $y_{VTi}=x_i^{-1}$. Conversely triviality of this
presentation before testing transitivity of the pair still forces
that transitivity by the site-gradient argument above.

### Variable powers and the cubic specialization

One may choose a signed integer $s$ independently on each $T$ cycle
and put $H=T^s$ on that cycle. Use $(-s,1)$ as the primitive vector.
Write $W=VT$ and use $x[i,s]$ for the word on the $T$ path from $i$
for $s$ steps, using inverse labels on backward steps. In particular
$x[i,0]=1$. With the plane equality the whole test becomes
$$
            U=T^s W,\qquad V=WT^{-1},\qquad
            x_i\, x[Wi,s_{Wi}]=1\quad\text{for every }i .         \tag{7}
$$
Indeed on each cycle the lattice equation requires that the
$H$ arrow and the $T^s$ path have the same label. This then gives
the commuting squares automatically. Reading $U$ gives (7).
The additional cost $1+|s|$ is paid once per cycle.

For $s=-2$ this recovers the [cubic
mother](counting-cubic-extensions-with-several-coefficient-orbits.md)
on a transitive coefficient pair. Set $K=T$, $Y=V$, $Z=U^{-1}$.
Then $T^2=VTU^{-1}$, and (7) at $i=Zj$ reads
$x_j x_{Kj}=x_{Zj}$. This change really allows full $T$ beyond
the pure-return restriction. For example take $T$ full on $d>1$
sites, $V=T$, $H=T^{-2}$, so $U=1$. The pair is plane and every
$x_{Tj}$ dies by the displayed cubic equations.

A way to parametrize a further case of (7) is to require $W^2=1$.
Put $A=UV$ and $P=VAV^{-1}$. Then
$$
              A=T^{s-1},\qquad WAW=P .
$$
Conversely fix $A,V$, choose an involution $W$ exchanging $A,P$
by conjugation, put $T=V^{-1}W$, and check that $A$ is a power of
$T$ on each cycle of $T$. The corresponding choices of $s$ give
back the specified $U=AV^{-1}$. These are exactly the possibilities.
For example if $A$ is a fixed-point-free involution, $T$ must send
every name halfway around its own even cycle after the indicated
$s-1$ steps. The candidate $W$ pairs components of two known
matchings and interchanges their edge types. Equation (7) remains
a separate condition on these registrations.
