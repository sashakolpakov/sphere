# Reversing a bundle and inserting a common product in the cubic mother

Use the [arbitrary square root transfer](cycle-incidence-for-square-roots-in-the-cubic-mother.md#all-square-roots-without-a-numerical-triple-constraint)
with $W=T^2$, $D=Z^{-1}$, $Y=W^{-1}Z$ and $K=DT$. Compose
permutations rightmost first and read labels in traversal order.
Here is an operation on any parallel bundle of $r$ directed wires,
with arbitrary groups as labels. Given incoming values
$u_0,\ldots,u_{r-1}$, let $G=u_0\cdots u_{r-1}$. One can restore
the numerical wire order and put the **same transport $G$, $G^{-1}$
or $1$ on every wire**, at cost $O(r)$ including all slope weights.
In particular the output values are conjugated simultaneously by
that transport. We give the actual group equations, including the
conditions on closed routes.

## Inputs and the labels on a route

Start with a connected plane rotation system of directed wires
from outgoing to incoming slots. The vertex types are as follows.

* On active sites specify $W_E$ and a square root $T_E$. At each
  cycle of $W_E$ the slots run $o_i,a_i,o_{W_Ei},a_{W_Ei},\ldots$,
  with $o$ outgoing and $a$ incoming. Choose a primitive slope
  $(a_C,b_C)$ for every $T_E$ cycle.
* A power vertex has one incoming and one outgoing slot and
  an integer $p$.
* A reversal has $r\ge1$ incoming slots in a row followed by $r$
  outgoing slots, cyclically. It pairs opposite slots. In the
  linear order across a bundle its outputs are reversed. Give
  it a bit $\epsilon$.

Here plane means vertices minus edges plus cycles of the rotation
after the wire involution equals two. For a local insertion the
wires must be parallel in this rotation. Abstractly only the
specified plane test on the whole system is needed.

Put an incoming value $U$ and a transport $x$ at every incoming
slot. Route $a_i$ to $o_{T_Ei}$ at active sites and straight
through the other vertices. The value at the next incoming slot
is $x^{-1}Ux$. On **each** resulting cyclic route require $U$
at one start to be the cyclic product of the $x$ transports in
order starting there. This includes any route disjoint from the
active vertices. Propagation gives the product at every start.
At active sites use further letters $d_i$ and impose
$$
 U_i=d_i^{-1}x_i x_{T_Ei},\qquad
 d_{T_Ei}=x_i^{-1}d_i x_i,\qquad
 d_i^{a_C}\left(\prod_{j\in C}x_j\right)^{b_C}=1
$$
with the last product starting at one $i$ per cycle $C$.
At a power vertex set $x=U^p$. At a reversal with input values
$u_0,\ldots,u_{r-1}$ in its indicated cyclic order use
$$
 A_i=u_0\cdots u_{i-1},\qquad
                   x_i=A_i^{-1}G^\epsilon .                     \tag{1}
$$
The test is triviality of this presentation over arbitrary groups.

## The directed rotation including the spare slots

For every wire add a parallel wire backwards, putting the new
incoming slot just after the old outgoing one and the new outgoing
slot just before the old incoming one. These pairs have opposite
orders across an edge. At every active or power vertex bypass the
two consecutive new slots between $o_i$ and $a_i$, joining their
two edges directly in the indicated direction. If these two slots
are paired together, just erase that edge. Thus a wire of the
original system is never bypassed. The operation preserves the
plane rotation equality. A parallel edge adds a digon. A bypass
of distinct edges drops one edge and transposes two face
successors after skipping the removed slots, so the face count
changes by one. It cannot increase, by the Euler inequality
since the original wires keep every vertex connected. If the two
new slots already belong to one edge, deleting the consecutive
loop drops one face instead.

At a reversal insert one extra pair of slots $o_r,a_r$ linked
directly to one another between the two blocks. In the expanded
rotation the $W$ cycle is $0,\ldots,2r$ with all slot pairs in
order $o_j,a_j$. Its original incoming slots are $a_0,\ldots,a_{r-1}$
and its original outgoing ones are $o_{r+1},\ldots,o_{2r}$.
Use $T=W^{r+1}$ there. It sends each original incoming slot to
the correct original outgoing one. The remaining $r+1$ incoming
slots go to the remaining outgoing slots. All new wires therefore
run in separate passive circuits. Put **one** extra singleton on
each such circuit by subdividing one edge. This does not require
knowing $T_E$, since no passive circuit uses an active site.

All vertices now have alternating slots with the prescribed $W$
rotation. The outgoing-to-incoming links are a permutation $D$.
The face cycles on the two kinds of slots have permutations $WD$
and $D^{-1}$. Thus connectivity and the plane equality give the
hypotheses on $Y,Z$ in the transfer.

## Exact elimination at auxiliary sites

At a singleton $U=d^{-1}x^2$ and $d$ commutes with $x$.
For the slope $(p,1-2p)$ this is equivalent to $x=U^p$,
$d=U^{2p-1}$. For the passive singleton use $(-1,2)$ instead.
It forces $U=1$ and $d=x^2$, leaving $x$ free locally. Hence
all values on the passive circuit are one by propagation.
After computing gate transports, the product condition on the
passive circuit uniquely defines its one remaining singleton
letter. There is no constraint left on the active values.

At a gate of size $2r+1$ give the whole cycle the primitive
slope $(-r-\epsilon,1)$. In $W$ order write $U_j$ for all
its incoming values. The two exact substitutions are
$$
\begin{array}{c|l}
 \epsilon & x_j\\ \hline
 0 &(U_{j-r}\cdots U_{j-1})^{-1}\\
 1 & U_j\cdots U_{j+r}.
\end{array}                                                     \tag{2}
$$
Indices are cyclic. To derive them let $h_s$ be the length $s$
product of the $x$'s in $T$ order from $j$. Then
$h_{s+2}=d_jh_s U_{T^sj}$. With $\epsilon=0$ iterate from
$h_1=x_j$ to $h_{2r+1}=d_j^r$. With $\epsilon=1$ iterate
from $h_0=1$ to $h_{2r+2}=d_j^{r+1}x_j$. Since $T^2=W$ the
two answers are exactly (2).

Conversely let $B_j=U_j\cdots U_{j+2r}$ and take $d_j=B_j^{-1}$
for bit zero and $d_j=B_j$ for bit one. Then $x_j x_{Tj}=d_j U_j$.
For bit one, $x_j$ is the prefix of $B_j$ ending just before
$Tj$ and for bit zero it is the inverse of the complementary
suffix. Either conjugation $x_j^{-1}d_j x_j$ gives $d_{Tj}$.
In $T$ order the strings in (2) concatenate in reverse $W$
order with inverse letters for bit zero and forward $W$ order for
bit one, giving $d_j^{r+\epsilon}$ in both cases. Thus all gate
equations hold. With $U_r,\ldots,U_{2r}=1$ these substitutions
reduce at the original slots to (1). The passive transports may
be nonidentity, which is why their singleton letters are retained
until the circuit products are evaluated.

This proves the claimed group test by inverse substitutions.
In particular a solution of the reduced equations extends uniquely
after the chosen passive subdivisions. No meridian or cyclic
product has been assumed trivial on an original route.

## Two reversals

Label the wires by their original input indices. After one reversal
their values are
$$
 v_i=G^{-\epsilon}A_i u_i A_i^{-1}G^\epsilon,\qquad
                     v_{r-1}\cdots v_0=G .
$$
Connect the output block to the next input block by parallel
wires. Thus label $i$ enters in position $r-1-i$. Its prefix in
this second reversal is
$$
   v_{r-1}\cdots v_{i+1}
     =G^{-\epsilon}G(A_i u_i)^{-1}G^\epsilon .
$$
By (1) the combined transport for bits $\epsilon,\eta$ is
$$
                          u_i G^{\epsilon+\eta-1}.               \tag{3}
$$
Insert one power $p=-1$ before the pair on every wire. It leaves
the value $u_i$ unchanged and cancels the first factor in (3).
Equal bits now give the common product or its inverse and opposite
bits give the identity transport as well as the identity wire
order. In particular an inverse for one reversal is the opposite
bit on the reversed list together with a power $-1$ on each
wire. It is two-sided since that power commutes through any
transport by $U^p x=x(x^{-1}Ux)^p$. For a sequence on overlapping
consecutive bundles undo the reversals in reverse order with
these inverses. This costs at most the sum of the original widths
in extra power vertices, besides the inversely ordered gates.

## Size and recovery

Let $n$ be the number of active sites, $c$ the number of power
vertices, $h$ the number of reversals and $R$ the sum of their
widths. Write $w_E$ for the original slope weight
$\sum_C(|a_C|+|C||b_C|)$. For $s$ passive circuits the expanded
size and weight are
$$
 \begin{aligned}
 m&=n+c+2R+h+s,\\
 w&=w_E+\sum_p(|p|+|1-2p|)+\sum_{\rm gates}(3r+1+\epsilon)+3s .
 \end{aligned}
$$
Here $s\le R+h$ since every retained passive circuit uses a passive
gate slot. In particular $m\le n+c+5R$ and
$w\le w_E+c+3\sum_p|p|+11R$. For an otherwise empty common-product
insertion the increment is at most $7r+4$ sites and $16r+10$
weight, using two reversals and $r$ power vertices.

The arbitrary cycle expansion gives at most $3m$ triple sites
and weight at most $w+2m$. The new unmarked transpositions each
cost one and the padding singletons each cost one. The
[return replacement count](independent-return-replacements-in-the-cubic-mother.md#a-return-on-each-cycle)
therefore bounds passing input classes at given $m,w$ by
$$
                         C^{m+w}\sum_{j\le44m+w} S_{4j}.
$$
Mark active sites, power sites, passive singletons and the gate
sites with a fixed finite alphabet, distinguishing the start of
each gate's input block. The expanded data give the old active
square root and slopes on restriction. The power parameters and
gate bits are read off from their slopes. Retaining the original
incoming and outgoing slots specified above and their links
recovers the directed rotation and the prescribed routing. Thus
the count concerns the wired systems up to renaming, without an
extra chronology of independent operations. If the directed system
and its active $W_E$ are fixed, fix the passive marker positions
independently of $T_E$. The expanded $D,W$ are then fixed and
transitive, so each simultaneous class costs at most $m$ named
choices by the image of one site.

[Checks of rotations, complete labelled circuits and inverses](verify_odd_bundle.py)

## Signed bundles at linear cost

Read an ordered bundle from top to bottom, with the top slots in
cyclic order. On a down wire take the actual value and transport.
On an up wire take the inverse of the value at the top, where it
**exits** the operation, and use the inverse of the actual transport.
Call these signed values and downward transports. In both cases a
transport $z$ sends $u$ to $z^{-1}uz$ at the bottom. A power $p$
acts by $u^p$ in either orientation. An exact downward rule means
the internal labels are uniquely determined by the signed top
values and conversely satisfy all physical rows. These rules
compose, including in larger systems with feedback.

**Claim.** One can perform (1) on any signed list in top order,
reversing its wires, in linear cost independent of how often
the direction changes. Consequently (3), the corrected common
product and the labelled inverse all work for arbitrary signs.
The actual physical transport on an up wire is the inverse of
its downward transport.

First we need two auxiliaries.

1. On two parallel wires of the same actual direction, measure
   in that direction. Append a third wire on the right. Perform
   the corrected common product of exponent $+1$ on the three
   and join the third output back to its own input through a
   power $0$. These extreme slots are adjacent on the outside,
   since the numerical order is restored. If the incoming
   values are $a,b,V$, the new cyclic product row reads
   $V=abV$, forcing $b=a^{-1}$. Conversely this suffices for
   both the row and propagation around the new return.
   The two old wires have common transport $V$, with no other
   local condition on this new letter. This uses the ordinary
   homogeneous construction only. It costs at most 26 sites
   and 59 weight, including the power $0$.
2. A physical gate can reverse $l$ wires even with arbitrary
   directions, though (1) on the signed list need not hold yet.
   Set $r'=2l$, take $4l+1$ sites and formula (2) with $r'$ in
   place of $r$. Pair opposite physical slots in the original
   rotation, with top slots numbered $j=0,\ldots,l-1$, then
   bottom slots in the same **cyclic** order. Use
   $a_{2j}\to o_{2l+1+2j}$ on a down wire and
   $a_{2l+2j}\to o_{2j}$ on an up wire. These are exactly the
   prescribed $T$ transitions. All used indices are distinct,
   and the bottom order follows from the disjoint increasing
   pairs of possible bottom indices. Use the passive companion
   at every used index and fill each unused index with its
   own consecutive passive loop $o_i\to a_i$. These are the
   same plane operations as above. After one marker per passive
   circuit this costs at most $6l+2$ sites and $12l+5$ weight,
   since only $2l+1$ incoming slots are passive.

Here is the construction. Replace each up wire by three adjacent
wires in top order, up $w$, up $p$, down $d$. Leave every down
wire alone. Perform the physical gate of auxiliary 2 on this
expanded list. At the top join the exiting $p$ to the entering
$d$ directly. At the bottom place auxiliary 1 on the two
upward wires $w,p$ before they enter the gate, and join the
downward output $d$ to the input of $p$ there. Thus $w$ has
the original up wire's exterior slots. All these joins are
consecutive, including in reversed bottom order $d,p,w$.
More precisely the last two joins use $p$ as the inner up
wire next to $d$ and the additional side return of auxiliary 1
can be on the side of $w$. The ordinary down wires and all
these local insertions are disjoint in the rotation.

Write $u_i$ for the signed top values of the original list.
At the physical gate in each up triple the two incoming values
of $w,p$ are $v,v^{-1}$ by auxiliary 1 and transport. Let $x_w,x_p$
be their physical gate transports. Formula (2) gives
$$
                           x_p=v^{-1}x_w.                          \tag{4}
$$
Indeed the shifted interval for bit one drops $v$ and one passive
slot and adds only passive slots. For bit zero the preceding
interval drops only passive slots and gains $v$ at its end.
Consequently the two physical outputs are inverse. The value
entering $d$ at the top is exactly $u_i$. The physical gate
therefore has one down input $u_i$ per old slot in order and
consecutive inverse pairs of up inputs, with only passive slots
interspersed. In either half interval for a down input, every
up pair included occurs in full. By (2) each down transport,
including on $d$, is
$$
                    z_i=A_i^{-1}G^\epsilon.                       \tag{5}
$$
For the two up inputs of a triple the first transport $x_w$
is independent of $v$. In bit one its interval includes both
of this pair and all earlier down inputs, giving $x_w=A_i$.
In bit zero the preceding interval includes neither of this
pair and includes the down suffix starting at $i$, giving
$x_w=(A_i^{-1}G)^{-1}$. All other up pairs in these intervals
are included together.

It remains to check the auxiliary return $p,d$. Let $a$ be the
bottom value of $w$ before auxiliary 1, and $V$ the transport
introduced there. Then $v=V^{-1}aV$. At the entrance of $p$
to auxiliary 1 the extra cyclic product row is
$$
                   a^{-1}= V x_p z_i= a^{-1} V x_w z_i.
$$
So $V x_w=z_i^{-1}$ as required for the old up wire.
Conversely (5) determines $z_i$, then $x_w$ is as computed
above, $V=(x_w z_i)^{-1}$ and $a=z_i^{-1}u_i^{-1}z_i$.
These give $v$ and all gate values, the $p,d$ row and the
physical bottom output of $d$ equal to $a^{-1}$. Thus both
propagation and all cyclic rows hold and the extension is
unique. Only the original external returns remain to be imposed.

With $h$ up wires among $r$ originals this uses $l=r+2h$ and
costs at most $6l+2+26h\le44r+2$ sites and
$12l+5+59h\le95r+5$ weight. Two signed reversals and the
correction powers $-1$ thus cost at most $89r+4$ sites and
$194r+10$ weight. This counts the expanded wired systems.
For recovering the original signed operations one may also
mark top starts, direction, role in a triple and side returns
in a fixed finite alphabet. Each local addition can then be
suppressed from its own gate by the displayed index rules.
This does not encode a chronology of independent insertions.

## A return closing on the side

Append a single down wire on the right of a signed list with ordered
product $G$. Put a common product of exponent $+1$ on the enlarged
list. Join the last output back to its own input on the right,
through a power $p$. This is a plane insertion, since the numerical
order is restored and the two extreme slots are adjacent on the
outside of the rectangle. This new route has its own cyclic product
condition. With $V$ its initial value, its exit value is
$V'=(GV)^{-1} V(GV)$, so the required condition is
$$
                V=(GV)(V')^p=V^p G V
                \quad\Longleftrightarrow\quad G=V^{-p}.           \tag{6}
$$
Conversely this relation makes $V'=V$ and satisfies both propagation
and the return product. Thus (6) is the sole extra relation and
the old wires all have downward transport $GV$. The cost is
$O(r+1+|p|)$.

* For $p=0$ this imposes **the signed relation $G=1$** and inserts
  one new letter $V$ with actual transport $V$ on each down wire
  and $V^{-1}$ on each up wire. There is no other local condition
  on $V$. The original return products still apply.
* For $p=1$ the insertion eliminates itself exactly. For $p=-1$
  it gives the common transport $G^2$.

For instance put $p=0$ links on parallel pairs of original routes,
one link per edge of a tree on the routes, with disjoint insertion
rectangles. If any one route is forced to have trivial value then
all are. Each link identifies its two signed values up to inversion,
and along a route an identity value propagates in either direction.
After those substitutions, each new $V$ occurs in the two original
cyclic product rows with signs given by the respective physical
directions. If no other row uses those letters, eliminate them in
leaf order. In rows $V^\alpha P=V^\beta Q=1$, $\alpha,\beta=\pm1$,
substitute $V=P^{-\alpha}$, leaving $P^{-\alpha\beta}Q=1$.
This gives a single ordered product per tree, incorporating all
orientation reversals. A marker at the root also introduces its
own free transport. If used solely to force the identity value,
it absorbs this last product, so it cannot simultaneously retain
a relator on the remaining letters.
