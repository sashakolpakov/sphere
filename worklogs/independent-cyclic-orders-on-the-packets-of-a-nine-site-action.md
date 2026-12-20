# Independent cyclic orders on the packets of a nine-site action

In the flag mother $\Gamma=A_4*_{C_3}S_3$ we can prescribe a partition
of the visits to a full cycle and a separate cyclic order inside
each part. Before the last permutation is installed, the stabilizer
quotient is free, with **one free generator for each visit except
one per part**. A single permutation then makes two kinds of
identifications, between visits and between consecutive differences.
Both kinds are recoverable after forgetting the marking.

Use rightmost composition, $c$ for cycle count and $|p|=n-c(p)$
on $n$ sites. Write $a\le b$ if $|a|+|a^{-1}b|=|b|$.

## The test on visits

Fix $C=(0,\ldots,m-1)$, with $m\ge2$. Take an arbitrary permutation
$S$ of the visits. Its cycles are the ordered packets. Distinguish
one visit in each packet. Take a permutation $B$ on $L_i,R_i$
whose cycles each contain at most one $R$ site, and a permutation
$V$ on the visits. Set
$$
     a_t=1\quad(t\text{ distinguished}),\qquad
     d_i=a_i a_{Ci}^{-1}.
$$
Identify the values on each $B$ cycle, using value $a_i$ at both
$L_i$ and $R_i$. Require $d_i=d_{Vi}$ for every $i$. The group on
the $a_i$ with exactly these equations must be trivial.

Here is the entire additional permutation test. Write $E=B\sqcup V$
with the $V$ sites named $d_i$. Give each site two copies $+,-$.
Take the following permutation $\Omega$ by its cyclic orders.

* One cycle reads $L_i^+,R_i^+$ in **reverse** $C$ order.
* One per packet reads $L_i^-,d_i^+,d_{C^{-1}i}^-,R_i^-$ in $S$ order.

Require
$$
                         E\sqcup E^{-1}\le\Omega.                   \tag{1}
$$
In the left side $E$ acts on the plus copies. In particular all the
choices on the same list must be noncrossing together.

If $M_m$ counts all passing data, including the distinguished visits,
then for an absolute $K$
$$
                         M_m\le K^m S_{324m}.                     \tag{2}
$$
The test spends a constant number of sites per visit, independent
of the number of packets or the distances between consecutive visits
to a packet. Its cost in choices is the restriction (1).

## The square before the comparisons

Use the [nine-site square](a-nine-sheet-cube-and-square-lift-in-the-ternary-action.md).
On $6m$ names write six sites starting at $h_i$ for each visit.
Let $k$ advance within each six, sending the last site to $h_{Si}$.
Let $T$ cycle the $h_i$ in $C$ order and fix the other sites. Set
$$
 P=\prod_{i\text{ undistinguished}}(k^{-3}h_i\ \ k^{-2}h_i),
 \qquad Q=k^3 P k^{-2}.
$$
Use the four coefficients $P,Q,T,1$ in that order. Thus the first
equation is $k^3=Qk^2P$. The remaining transport is determined,
including on group-labelled lifts, by $v^{-1}=k^3 T k^{-2}$.

The $Q$ cycles are the undistinguished $h_i$ as singletons and
one cycle on the rest of each packet in $k$ order. Indeed $Q$ skips
each of these $h_i$ from its predecessor. In $QP^{-1}$ also skip
$k^{-2}h_i$ as a singleton for each such $i$. Thus for $g=c(S)$,
$$
 |P|=m-g,\quad |Q|=5m,\quad |QP^{-1}|=4m+g,\quad |PT|=|P|+m-1 .
$$
Their required sum $|Q|+|PT|+|QP^{-1}|+|T|$ is $12m-2$.
The coefficients are jointly transitive since the distinguished
sites lie on the long $Q$ cycles. Hence the square coefficients
$Y,Z$ are transitive together with
$c(Y)+c(Z)+c(Y^{-1}Z)=54m+2$.

Give the $k$ arrows outgoing labels $x_j$ multiplying in traversal
order, with coefficients unlabelled. A $P$-fixed origin $j$ kills
$x_{k^2j}$. Only the letters at $k^{-1}h_i,h_i$ for undistinguished
$i$ remain. At $k^{-3}h_i$ the equation then holds identically.
At $k^{-2}h_i$ it gives $x_{k^{-1}h_i} x_{h_i}=1$. Thus
$a_i=x_{h_i}^{-1}$ are free except at the distinguished sites,
where $a_i=1$. This proves the free group assertion by the
reversible nine-site substitutions.

Write $D$ for the square solution on $54m$ names, so $D^2=YDZ$.
Use the following square sites, with $d_i$ denoting both a site
and its label.
$$
     L_i=(0,h_i),\qquad R_i=(8,h_i),\qquad d_i=(2,k^2h_i).
$$
The outgoing transports are $k^2,k^3,k^3 T k^{-2}$ respectively.
The first two labels are $x_{h_i}=a_i^{-1}$, and the last reads
$x_{h_i}^{-1} x_{h_{Ci}}=d_i$. Thus the comparisons within the
first two types and separately within the third type give exactly
the stated relations.

## Two copies of the comparison sites

Extend $E$ by the identity. Use $A=E^{-1}$ in the
[cube identification rule](identifying-letters-by-the-cube-of-a-mother-generator.md).
Put
$$
 K_0=Y^{-1}D,\quad F=Y^{-1}Z,\quad J=Z^{-1}D,\quad
 Z'=ZA,\qquad Y'=YK_0 A K_0^{-1}.
$$
First check $Z\le Z'$ and $Y\le Y'$. For $Z$, the $L_i$ lie on
private cycles with roles $0,6$. All $R_i$ lie on one cycle through
roles $8,2,5$, since $P$ fixes the $h_i$. The $d_i$ lie on separate
cycles of the latter roles outside that cycle since $P,T$ both fix
$k^2h_i$. Each nonsingleton $B$ cycle joins private cycles with
at most one use of the common cycle, and $V$ acts only on private
cycles. Every join contributes its full length.
For $Y$ use the cycles through $D L_i,D R_i,D d_i$, since
$K_0=Y^{-1}D$. These types are in distinct role cycles through
$8,4,7$ respectively. The first and last have no coefficient
change on those cycles so all their sites are private. The
middle type may repeat a cycle, which is harmless by the one-$R$
condition. This proves both length equalities and gives transitivity
of $Y',Z'$ since their cycles coarsen the old ones.

A common full extension exists exactly when
$c(Y'^{-1}Z')=c(F)+2|A|$, by the
[common cycle construction](seven-block-lifts-of-the-twisted-square.md#the-block-action-and-its-first-returns).
Now
$$
                 Y'^{-1}Z'= F (J A^{-1}J^{-1}) A .                \tag{3}
$$
In every $F$ cycle double each entry $j$ into two consecutive
slots. Put $i^+$ first at $i$ and $i^-$ second at $Ji$. Acting
by $A$ on plus and $A^{-1}$ on minus, then advancing one slot,
has (3) as first return on the first slots. Maximum cycle gain
is equivalent to the inverse permutation $E\sqcup E^{-1}$ being
a prefix of the doubled rotation. Deleting unused slots where
the comparison is the identity leaves all joins and splits
unchanged.

To read the retained slots, $F$ advances from role 0 to 8 and
back by $T^{-1}$, giving the first list of $\Omega$. Its other
relevant role cycle is $(1,5,2,4)$ with transports
$1,P^{-1},Q,1$. On the selected sites
$$
    J L_i=(5,k^2h_i),\qquad J R_i=(1,k^3h_i),\qquad
    J d_i=(4,k^3h_{Ci}).
$$
Starting at $J L_i$ therefore visits $d_i,Jd_{C^{-1}i},J R_i$
in order. First return on the chosen role-5 sites is $S$ by
the description of $QP^{-1}$ above. This proves (1) with
the specified signs. The cube rule now gives the entire group.

For counting, the three-block action recovers $Y,Z,D,A$ up to
simultaneous renaming with at most 48 colour and shore choices.
Mark each site by its role and its position within the six,
and flag distinguished starts. The nine roles are identified
over a common fibre by their unchanged $Y,Z$ arrows, which
connect all roles in the nine-site base. Thus $D$ gives $k^2,k^3$
on that fibre and hence $k$. Read $T$ on the role-8 arrow of $Z$
and mark one start $h_0$. This recovers all $h_i$ in order, then
$S$ by $k^6$ and $B,V$ by $A^{-1}$. The markings have at most
exponential inventory. The size is $6\cdot54m$, proving (2).

## Consecutive runs and a commutator

Take $u$ on the visits. Cut one outgoing arrow of each $u$ cycle.
Suppose $S i=u i$ at every uncut origin. For $B$ take exactly
the transpositions $(R_i,L_{u i})$ at those origins. Equivalently
the $a$ values must be constant on $u$ cycles. Then (1) is
equivalent to
$$
     u\le C^{-1},\qquad H=V C V^{-1} C^{-1}\le S,\qquad
                            |H|=2|V|.                             \tag{4}
$$

On the list in reverse clock order the arcs read $R_i,L_{u i}$.
A noncrossing directed path on a subset of visits follows their
cyclic order. Indeed at a step $i\to j$, a later visit on the
path cannot lie strictly between them, since the suffix starts
at $R_j$ outside that interval. An earlier visit there is also
impossible since the prefix ends at $L_i$ outside. The path
therefore traverses consecutive visits in the restricted cyclic
order. Two paths cannot alternate, since in that case an uncut
step of one separates visits of the other. This gives the
noncrossing cycles of $u$ and proves the converse as well.

On the packet lists the two ends of each such arc are adjacent
across a packet step. Removing them leaves alternating slots
$d_i^+,d_{C^{-1}i}^-$. Here the rotations to be tested are
$V$ on first slots and $W=C V^{-1} C^{-1}$ on second slots.
Applying their inverses then advancing one slot has first return
$S W^{-1} V^{-1}$ on first slots. The required gain is $2|V|$,
equivalent to (4) since $|V W|\le 2|V|$.

**Sharp rank constraint.** On every pass of (4) with full binary
rank of the label equations, putting $D_*=u C$ gives
$$
             |u|+|V|=m-g,\qquad D_*\le C,\quad D_*\le V C V^{-1}.
                                                                  \tag{5}
$$
Indeed $|D_*|=m-1-|u|$. Write $S=u\beta$. The cut tips are
permuted by $\beta$, with $g$ cycles there, so
$|\beta|=m-|u|-g$. By (4),
$$
 \begin{aligned}
 |u| &\le |D_*^{-1} V C V^{-1}|=|u^{-1}H|\\
     &\le |\beta|+|S^{-1}H|=2(m-g)-|u|-2|V|.
 \end{aligned}
$$
The first inequality uses the full length of $VCV^{-1}$.
Conversely rank needs $|u|+|V|+g\ge m$. Equality throughout
proves (5).

For example, with five visits starting at zero take
$S=(0\,3\,1\,2\,4)$, $u=(0\,4)(1\,2)$,
$V=(1\,2)(3\,4)$. Cut at $0,2,3$ and distinguish $0$.
Then $H=S$, and $a_4=a_0=1$, $a_1=a_2$.
The equation $d_1=d_2$ gives $a_2=a_3$, and $d_3=d_4$
gives $a_3=1$. Both sets of comparisons are necessary here.

[Checks of the lifted permutations, comparisons, rank and group](verify_packet_clock_and_steps.py)
