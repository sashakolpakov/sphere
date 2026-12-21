# Higher permutation roots and the two mixed returns in the commuting mother

Use permutations $X,Y$ on $n$ sites, composed rightmost first. For
each cycle $C$ of $X$ choose a positive divisor $d_C$ of its length.
Powers involving $d$ use this choice independently on every cycle.
Put
$$
 W=X^d,\qquad R=X^{d-1},\qquad P=RY^{-1},\qquad Q=YX,\qquad PQ=W.
$$
Require $P,Q$ jointly transitive and
$c(P)+c(Q)+c(W)=n+2$. Write $x,y,w,p,q$ for cycle counts in
the corresponding capitals. No maximum for $d_C$ is needed.

## The rule and its size

Take one letter $h_i$ per site. Put
$$
 r_i=h_i h_{X^{-1}i}\cdots h_{X^{1-d}i},\qquad
 \Theta_i=h_i h_{Yi}\cdots h_{Y^{|J|-1}i}\quad(i\in J,\ J\text{ a }Y\text{ cycle}).
$$
On every $Y$ cycle require the transports and choose either line of
the following test, independently.
$$
 \begin{aligned}
       r_{Yi}&=h_i^{-1}r_i h_i ,\\
       r_i&=1 &&\text{on an inactive cycle},\\
       \Theta_i&=r_i^{t_J} &&\text{on an active cycle}.
 \end{aligned}                                                     \tag{1}
$$
The second or third line only needs one start in its cycle. The
$t_J$ are arbitrary integers, including zero. A pass requires the
trivial group. Count simultaneous conjugacy classes of $X,Y$ and the
divisors for which some selection with $\sum_J |t_J|\le z$ passes.
For an absolute constant $C_0$ this count is at most
$$
                  C_0^{n+z}\sum_{j\le19n+2z} S_{4j}.                \tag{2}
$$

To prove the statement, in the
[independent lattice transfer](independent-lattice-words-on-the-two-commuting-pairs.md)
use $a=R,A=X,b=Y,B=Y^{-1}$ numerically. On an $X$ cycle choose
the primitive vector $(1,1-d_C)$, forcing the same power relation
between the labelled arrows. Indeed the labelled pair commutes,
so this relation at one site transports to every site. On a $Y$
cycle the labelled transformation $bB$ fixes every numerical site.
Force it to be trivial on an inactive cycle using $(1,1)$.
On an active cycle of length $l$ take $(l-t_J,-t_J)$.
It is primitive in the stabilizer, since $(l,0),(1,1)$ form a
basis there, also for $l=1$. These vectors cost at most $n$ on
the first bank and $2n+2z$ on the other. With the old $16n$
steps $19n+2z$ suffices.

The mixed words are $b(Ba)b^{-1}, bA$ and their product.
These are $P,Q,W$ numerically, so the plane test allows the
[unique based normalization](signed-permutations-of-three-consecutive-letters-in-the-mother.md#the-change-of-presentation-on-arbitrary-sites)
making all $P,Q$ labels trivial. Write $h_i$ for the label of
$b$ at $i$. Trivial $Q$ labels give $h_{Xi}^{-1}$ for $A$
at $i$. The label of $P$ at $Yi$ is the product of
$h_i^{-1}$, the labels of $X^{d-1}$ from $i$, and the label of
$bB$ at $Ri$, in that order. Thus the label of $bB$ at $Ri$
must be $r_{Ri}$. Commutation with $b$ gives the transport in
(1). Conversely define $B$ uniquely from $b$ and this label of
$bB$. Equations (1) then give all commuting and lattice relations
and the mixed labels are trivial. This proves the exact presentation.

Use the signed walk count, marking the four old generator types and
their orientations to recover the permutations. The divisor on a
cycle of length $l$ is determined by $R$ on that cycle, since its
exponent $d_C-1$ is in $[0,l-1]$. This proves (2) without having to
record the slope choices. If retaining them, the active masks and
integer lists with bounded sum of absolute values also cost only
$\exp(O(n+z))$.

## The shorter quotient

On setting all $r_i=1$, consecutive equations give $h_i=h_{W i}$.
Write one letter per $W$ cycle. On an $X$ cycle the induced action
on its $W$ cycles is a $d_C$ cycle. Use one word listing these
letters once in **reverse** induced order, even if the original
$X$ cycle is much longer. The remaining words are the forward
products of these same letters on the active $Y$ cycles.
Call this group $G_0$. It is exactly the indicated quotient.

Here is a direct sufficient rule for (1), valid at any $p,q$.
Initially call the inactive $Y$ cycles known. In an $X$ cycle
find a $W$ cycle all of whose sites lie on known $Y$ cycles and
another $W$ cycle with only one occurrence outside the known
cycles. Declare the $Y$ cycle through this occurrence known. This
kills all its $r$ letters. Indeed, putting $D=W^{-1}$,
$$
                   r_i h_{D i}=h_i r_{X^{-1}i}.                    \tag{3}
$$
Multiplying around a $D$ cycle gives conjugate $r$ products on
two successive $W$ cycles in the same $X$ orbit. Thus one trivial
product kills the one with a single remaining letter as claimed.
If this reaches every $Y$ cycle, the presentation equals $G_0$.
The rule for proving $G_0=1$ can use the same steps in reverse
when the number of active cycles is $w-x$. Indeed the $w-x$
steps, one per newly known cycle, use at most $d_C-1$ steps in
each $X$ cycle, as each takes a new $W$ cycle after the first
fully known one. At equality exactly one $W$ cycle per $X$ cycle
was never taken.

For each $X$ cycle designate one fully known
$W$ cycle at its first step, and call it the spare. At equality
every other $W$ cycle has a distinct step taking it. In the
one-letter case $d_C=1$ its reverse product kills the letter
immediately. For other $X$ cycles, in reverse chronological order,
before reading the active $Y$ word of a step, kill each spare whose
other letters have all been killed, using the reverse product.
A spare with an occurrence of this word could not have been
known when its orbit first took a step unless that first step
came strictly later. In that case all the other letters there
are already dead, so this spare is dead too. No earlier taken
letter can occur, and the current chosen letter occurs once.
Hence this word kills the chosen letter. Kill the remaining
spares at the end. This proves (1) trivial, for arbitrary $t_J$.

## Integration and the one-cycle case

If $P$ is full, $G_0=1$ is necessary and sufficient for some
$t_J$ of total cost at most $n+1$ with the same active cycles.
When some cycle is inactive, use all $t_J=0$. If all are active,
use
$$
                      \sum_J t_J=1+\sum_C |C|/d_C .               \tag{4}
$$

To prove this put $v_i=r_{Yi}$ and $F=Y^{-1}Q^{-1}Y=XQ^{-1}X^{-1}$.
Equation (3) and transport give
$$
                  h_i^{-1}h_{D i}=v_i^{-1}v_{F i}.                \tag{5}
$$
The pair $D,F$ is transitive and plane in difference convention.
Indeed it is obtained by conjugating $W^{-1},Q^{-1}$ by $X$,
and $FD^{-1}$ is conjugate to $P$.

For general $p$ the common differences in (5) are
$\ell_i^{-1}\ell_{D i}$ with $\ell$ constant on $FD^{-1}$
cycles. For completeness use vertices the cycles of $FD^{-1}$
and direct an edge from $[i]$ to $[D i]=[F i]$. Each of the
$D,F$ product lists on the differences is trivial. The graph
is connected by joint transitivity. Make a spanning tree trivial
by vertex coordinates. On the remaining edges, join the $D$ and
$F$ cycles containing that edge. This second graph is connected
since any cut in the full incidence graph is a binary sum of
the indicated walks, hence cannot be nonempty and supported
on the first spanning tree. It has $n-p+1=c(D)+c(F)-1$ edges
by planarity, so is a tree. Removing its leaves kills every
remaining difference label, proving the claim. This is the
[integration of two lists](local-pair-slopes-in-the-cubic-mother.md)
applied without restricting $d$.

**A simultaneous test using the inactive sites.** Form the bipartite
incidence graph with one vertex per $P$ or $Q$ cycle and just the
edges indexed by the inactive $Y$ sites, joining the two cycles
containing each such site. If all $P$ vertices are in one component,
then the same assertion as for full $P$ applies. The other components
can be isolated $Q$ vertices. No order of the active $Y$ rows needs
to be supplied or to pass a peeling test.

Indeed (5) now gives
$$
            h_i=c_i\ell_i,\qquad v_i=e_i\ell_i
$$
with $c$ constant on $D$ and $e$ constant on $F$. Each inactive
site $i$ has $v_i=1$ so it identifies $e_i^{-1}$ and $\ell_i$.
These identifications give the stated incidence graph.
Conjugate the site indices first by $X^{-1}$ and then by $Q$.
The permutation of indices is $QX^{-1}=Y$, preserving the inactive
set. Under this conjugation $F$ becomes $Q^{-1}$, and $FD^{-1}$
becomes $P$. Thus all $\ell$ values coincide.

In this case, including $p=1$, the right side of (5) is one, so $h$ is constant on
$W$ cycles. The definition now gives $r$ constant on $W$ too.
Equation (3) and transport show $r_{Yi}=r_{X^{-1}i}$, hence
$r$ constant on $Q$ cycles. There is a single value $r$ and
it is central. One inactive cycle kills it immediately. Otherwise
triviality of $G_0$ forces the whole group cyclic generated by $r$.
Multiplying all $Y$ products in this abelian group yields
$r^{\sum_J t_J}=r^{\sum_C|C|/d_C}$. Equation (4) kills $r$.

## Integral test at the exact number of active rows

For $l$ active $Y$ cycles let $H$ be their $n$ by $l$ matrix of
indicator columns. Let $B$ have one column per nonspare $W$
cycle, the indicator of this cycle minus that of an arbitrary
spare $W$ cycle in the same $X$ cycle. Put $A=H^\top B$.
If (1) passes, $A$ has full column rank modulo every prime,
already by $G_0$. In particular $l\ge w-x$. For $l=w-x$
the absolute determinant of (1) on abelianization, after
omitting one redundant transport per active cycle and using
$r_i=0$ additively on all inactive slots, is exactly
$$
                                  \det(A)^2.                     \tag{6}
$$

In additive coordinates set $(Mh)_i=\sum_{j=0}^{d_i-1}h_{X^{-j}i}$.
Writing $u_J$ for the common $r$ on each active cycle and zero
on inactive ones gives
$$
                   Mh=Hu,\qquad H^\top h=\operatorname{diag}(t_J)u .
$$
These are integer unit-pivot operations by introducing $u_J$
at one start and expressing all the other $r$ in its cycle
through successive differences. The integer kernel of $M$ has
basis $B$ since the consecutive differences make $h$ constant
on $W$ cycles and the sum on each $X$ orbit of those values
is zero. The image of $M$ is exactly $\ker B^\top$ over the
integers. Indeed, for $B^\top v=0$ solve
$h_i-h_{D i}=v_i-v_{X^{-1}i}$ around each $D$ cycle, possible
because its right side sums to zero by the equal totals on
$W$ cycles. The difference $v-Mh$ is then constant on each
$X$ cycle. Adding that constant to $h$ on one $W$ cycle of
each such orbit solves $Mh=v$. Since the map $B^\top$ is
integrally onto, split off these coordinates in the target
of $M$ and split off its kernel in the source. Eliminate the
unimodular map on the remaining summands. This leaves a block
matrix with upper row of blocks $0,A^\top$ and lower row $A,*$,
up to signs. This proves (6) including the singular case.

## A count for the higher roots

Write $o$ for the number of joint orbits of $R,Y$, and set
$k=x+y-w$. On every pass
$$
                    o\le k\le p ,\qquad k-o\le q-1 .
$$
For given counts the number of classes of $X,Y$ with divisors
as above, allowing arbitrary slope choices witnessing a pass,
is at most
$$
             C_1^n n^{\min\{w-x,\ p-k,\ q-1-(k-o)\}}.            \tag{7}
$$
In particular **either $P$ or $Q$ full** gives an exponential
bound even with varying or growing divisors. With a common divisor
$d$ the exponent of $n$ in (7) is at most
$(d-1)n/(3d-2)$, including $d=1$.

For $k\ge o$ use the quotient $G_0$ and add every missing $Y$
word. Its abelianization on $w$ generators still vanishes.
There are $x+y$ rows and at least $o$ independent dependencies.
In fact one $R$ cycle within an $X$ cycle $C$ meets every $W$
cycle there equally often, because $d_C-1$ is prime to $d_C$.
Thus summing the $Y$ rows on one joint orbit of $R,Y$ gives
a linear combination of the $X$ rows. The sets of $Y$ rows
in these dependencies are nonempty and disjoint.

We give the elementary counting detail used twice below.
A connected pair of rotations $A,B$ on $s$ names with
$2g=s+2-c(A)-c(B)-c(AB)$ has at most
$C^s s^{2g}$ unlabelled choices. Make a bipartite graph with
vertices the two lists of cycles, edges the names and the
prescribed rotations. Its face circuits are the cycles of $AB$.
Take a spanning tree and a disjoint spanning tree on the face
circuits, using the two sides of every edge. Such a second tree
exists since a cut in the face graph is a binary sum of
closed face walks, hence cannot be nonempty and supported on
the first tree. The full face graph is connected by transitivity.
Delete the second tree, each deletion merging two distinct
face circuits. What remains is the first tree and $2g$ further
edges with one face. Encode the first tree as an ordered rooted
tree, distribute $4g$ further ends among its corners in order
and pair them arbitrarily, at cost at most $(4g)^{2g}$ for
the pairing (one choice for $g=0$). This recovers the single
face order. The deleted ends can be placed in its corners in
order with a noncrossing pairing, since each restored edge
must split a circuit. Two alternating pairs would already
prevent the maximum number of circuits, by restoring those
two first. All ordered tree codes, end distributions, and
noncrossing pairings cost $\exp(O(s))$ together. This proves
the claimed bound. For an ordered list of components multiply
the estimates, using a composition of the total size.

First, the plane pair $P,Q$ costs only exponentially many
choices. The permutation induced by $X$ on the $w$ cycles of
$W$ has $x$ cycles, costing at most $2^w w^{w-x}$ choices.
For example, add successive numbered objects to a cycle list,
either as new cycles or immediately after an earlier object.
Each $W$ cycle also needs one cyclic offset to the next, at
total cost $\exp(O(n))$. This gives the first term in (7).

Second, $X,Y$ are jointly transitive with
$$
                       n+2-x-y-q=p-k.
$$
The pair estimate with divisor marks gives the second term.
The marks cost at most $\prod_C |C|\le 2^n$ choices.

Third, put $b=c(R)$ and $\delta=b-x$. The pairs $R,Y^{-1}$
on their $o$ components have total deficit in the rotation inequalities
$$
                 n+2o-b-y-p=q+2o-2-k-\delta .                     \tag{8}
$$
To reconstruct $X$ from these pairs, form the incidence graph
on these components and the $x$ cycles of $X$, with one edge
per $R$ cycle. It is connected by transitivity of $X,Y$,
and has excess $b-o-x+1=\delta-o+1$ over a spanning tree.
Each $X$ vertex has a cyclic order of these incident edges
given by the action of $X$ on its $R$ cycles. To count the
assemblies choose a spanning tree and root it on a component.
Use the order of ports given by its decoded component record
at each component vertex and the cyclic order just specified
at each $X$ vertex, starting at its parent. Send the ordered
tree and the list of component records in traversal order.
Mark the ports used by tree edges at both kinds of vertices,
including which port goes to the parent, and the degrees.
The marks and tree cost only $\exp(O(n))$. This specifies all
tree edges. Pair the remaining ports across the two shores
arbitrarily for a factor at most $n^{\delta-o+1}$. On each
$R$ cycle one cyclic offset specifies $X$ to the next cycle,
since $X$ commutes with $R$. Again the offsets and divisor
marks cost at most exponentially many choices. Combining
(8) with the excess gives the third term of (7).

For common $d$, $w=dx$ and $p+q=n+2-w$. The last two entries
of the minimum sum to at most $n-w$ since $k\ge o\ge1$.
Taking the smaller of $(d-1)w/d$ and $(n-w)/2$ gives the
stated coefficient.


## Exponential count for the simultaneous inactivity test

Assume the inactive set $I$ is nonempty and puts all $P$ cycles
into one component of the incidence graph with $Q$ cycles.
Write $A$ here for its complement, the active sites, $a=|A|$,
and $t$ for the number of $Q$ cycles contained entirely in $A$.
The number of simultaneous classes with $G_0=1$ is at most
$C_2^n$, including the masks. Full additive rank of $G_0$ over
one field suffices. There is no restriction on the $d_C$ beyond
divisibility. The case with no inactive site in this test has
$p=1$, already covered by (7).

Make a directed graph $\Delta$ on the $W$ cycles. Its edge $i\in A$
starts at the slot $Q^{-1}i$ and ends at the slot $i$, using the
$W$ cycles of these slots as vertices. Keep all slots, including
those on isolated vertices. For its component count $c$ we have
$$
                           a=w-c+t.                               \tag{9}
$$
Indeed, on all $n$ edges the binary cycle space is exactly the
cut space of the $P,Q$ incidence graph. Every $Q$ star is a
closed walk by construction, and every $P$ star is one in
reverse order since $[Q^{-1}i]_W=[Pi]_W$. These stars span the
cuts. Both graphs are connected on including all edges, and
$n-w+1=p+q-1$. To restrict to $A$, a cut must have a potential
constant across all inactive edges. There is one component
containing all the $P$ vertices and the only others are the $t$
isolated $Q$ vertices. This proves (9), allowing loops and
parallel edges in $\Delta$.

Next let $T$ be first return of $X$ on $A$, and let $Y_A$ be
the restriction of $Y$ to $A$. Each $X$ cycle missing $A$ has
$d_C=1$, since otherwise $G_0$ has several letters occurring
only in that one $X$ row. Count these empty cycles by $x_0$.
Then $c(T)=x-x_0$ and $c(Y_A)=l$. Collapsing each group of
$W$ cycles in one $X$ cycle gives a graph with
$b=o(T,Y_A)+x_0\le c$ components. Indeed edge $i$ then joins
the $X$ cycles of $Y_A^{-1}i$ and $i$, since
$Q^{-1}i=X^{-1}Y_A^{-1}i$. The nonempty components are exactly
the orbits of $T,Y_A$, and an empty $X$ cycle is isolated.

Every fully active $Q$ cycle is a cycle of $Y_A T$, since on
its sites $Xi=Y^{-1}Qi\in A$. Each nonempty component has at
least one other cycle of $Y_A T$. Otherwise it is closed under
$Q$ as well as $Y$, hence also under $X$, contradicting joint
transitivity and $I\ne\varnothing$. Applying the rotation
inequality on each nonempty component gives
$$
            a+2(b-x_0)\ \ge\ (x-x_0)+l+t+(b-x_0).
$$
Consequently (9) implies $b\ge c+x+l-w\ge c$, by full span of the relation rows
on the $w$ letters of $G_0$. Thus $b=c$, $l=w-x$, all the
nonempty pairs $T,Y_A$ are plane, and no $X$ cycle joins
different components of $\Delta$.

To recover the data, first send $P,Q$ and the mask up to
renaming, at exponential cost. This specifies $W$ and $\Delta$.
Choose an order of its components using this representative.
Send the anonymous plane pair $T,Y_A$ for each nonempty component
in that order, with the positive gaps in $X$ between successive
$T$ slots. Their sum is at most $n$. Record $d_C$ for each
restored $X$ cycle. For an empty component use its single $W$
cycle as $X$. These data cost only $\exp(O(n))$ choices by the
plane encoding above, compositions and the bound on divisor marks.

In these anonymous records, $X$ and $W$ are known on all slots.
Even the full directed graph $\Delta$ is known there, since edge
$i\in A$ joins slot $X^{-1}Y_A^{-1}i$ to slot $i$. To align it
with the first record, send a slot image for one designated slot
in each component. Propagate by $W$ and the directed edges, using
either direction. Each slot has at most one outgoing and at most
one incoming edge, so this is deterministic, even for loops.
It reaches every slot by the definition of components. The product
of the numbers of origin choices is at most $2^n$. Finally
$Y=Q X^{-1}$, completing recovery.

For an example where the sequential rule has no first step take
$d=4$ and the image lists
$$
         X=(6,5,0,1,3,7,4,2),\qquad Y=(0,4,6,3,1,7,2,5).
$$
Use the active cycles $(0),(2\,6),(5\,7)$. All four $W$ cycles
meet the active set. Name them $a,b,c,d'$ in the order
$(0\,1),(2\,3),(4\,7),(5\,6)$. The quotient relations are
$a=bd'=d'c=abcd'=1$, which force all four letters trivial.
The two $P$ cycles meet the $Q$ cycle $(3\,4)$ on its inactive
slots. Thus (1) passes without using any sequential rule.

## A lower family with unbounded divisor sizes

Take $W=1$ and $Q$ a fixed full cycle. Every shortest prefix $X$
of $Q$ works with $d_C=|C|$, $Y=QX^{-1}$. Here $P=Q^{-1}$ and
the incidence graph of $X,Y$ is a tree, since it is connected
and $c(X)+c(Y)=n+1$. Activate all $Y$ cycles except one. A leaf
elimination toward the omitted row kills all letters of $G_0$.
The one-cycle result gives a pass at $t_J=0$. Noncrossing
partitions in the $Q$ order give at least
$\binom{2n}{n}/(n(n+1))$ simultaneous classes, allowing all
$n$ choices of cyclic origin. For completeness, a noncrossing
partition gives a prefix by rotating each block in forward
order. One can split off a consecutive block in the induced
order by one transposition and continue, reaching the specified
cycles in exactly one fewer steps than the number of blocks.
The generating series for the partitions satisfies
$F=1+\sum_{j\ge1}(zF)^j$, by the block of the first site and
its intervening intervals, so $F=1+zF^2$ and the binomial
formula follows. This is an exponential family, with the
whole $p=1$ sector bounded exponentially by (7).

[Checks of the mixed labels, integral matrix and cycle counts](verify_higher_roots.py)
