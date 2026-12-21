# Independent shifts and pins at arbitrary nonterminal positions

Use the [consecutive blocks](two-matchings-with-one-conjugator-and-a-positive-cycle-test.md#consecutive-blocks)
and the [simultaneous pins](simultaneous-pins-in-a-layer-of-the-positive-sequence.md).
Products of permutations act from right to left. Work on $n$ labels,
with a prescribed full order $g$. Each label $i$ has a block of
$k_i\ge1$ slots numbered $0,\ldots,k_i-1$. Let $T$ concatenate
the blocks in $g^{-1}$ order and $\sigma$ rotate each block by one.
Write $O_i,S_i$ for the first and last slots. Put $q=\sum_i k_i$.

Choose any width-preserving permutation $P$ of the labels. Call
its cycles packets. Choose a shift $b_i$ modulo $k_i$ independently
on each label and set
$$
  A_0(i,t)=(Pi,t+b_i),\qquad A=\widehat{g^{-1}}A_0,
$$
where the hat acts on the first slots only. Then $U=A\sigma A^{-1}$
has consecutive blocks. Require every cycle of $A$ to meet the last
slots and the first return there to be $g$. In particular $A$ is full.
Let $W_i$ read the labels on the path from $S_i$ up to but excluding
$S_{g i}$, with multiplicity. These are the cycles of
$\sigma^{-1}TA$.

In each block take any set $J_i$ of marked positions excluding the
last. Insert one new singleton of $\sigma$ after each marked slot
in both $T$ and $A$. Require the changed conjugate still to be a
prefix of the changed full order. We require only that the system over
$\mathbb F_2$
$$
       \sum_{j\in W_i} z_j=0\quad(\text{all }i),\qquad
       z_i=0\quad(J_i\ne\varnothing)                           \tag{1}
$$
have trivial kernel. This is necessary in particular for the changed
positive test to pass. Indeed, as in the simultaneous insertion
calculation, the modified paths replace each marked slot by its new
singleton, and the marked slots become singleton paths. Any solution
of (1), extended by zero on all new letters, kills all those words
and the full product.

**Bound.** All such inputs, including the widths and marks, have at
most $\exp(O(q))$ possibilities in the prescribed names. No involution
hypothesis on $g^{-1}P$ or bound on the packet lengths is needed.

## Reading the marked arrows

Set $V=TU^{-1}$. Its only possibly nonsingleton cycle is the central
cycle on $T O_i$, in $g^{-1}$ order. In fact, with $j=Pi$, the old
$U$ interval corresponding to block $i$ is
$$
      (j,1),\ldots,(j,k_j-1),O_{g^{-1}j}.
$$
Index the slots of this interval by $1,\ldots,k_j-1,0$ respectively.
Its unique central slot is $T O_j$, also for width one.

Index insertions by their marked source slots $b$. Let $s_b$ be the
new site and $c_b=A b$. As in the simultaneous pin proof put
$$
   M=\prod_b(s_b,c_b),\qquad N=\prod_b(s_b,Tb),\qquad
   D=\left(\prod_b(s_b,T c_b)\right)V .
$$
Extend old permutations by fixing the new sites. The changed
prefix requires $N\le(DM)^{-1}$. To verify this even for multiple
marks per block, the changed difference is $NDM$, and $D$ just
inserts the new sites in the old $V$ cycles. Regard the $V$ cycles
as vertices. Each old $U$ interval gives a circuit of edges
$r\to r+1$ modulo its width, with central vertex at index 1,
and otherwise private vertices. The edge for mark $b$ joins the
vertices at $c_b$ and $T c_b$, since the latter is on the cycle of
$U c_b$. It is the edge indexed by the position of $c_b$. At least
one edge per circuit is absent, since the last source is never
marked. Thus the selected edges form a forest. Multiplying $D$ by
$M$ joins the cycles exactly along this forest. The prefix condition
requires all the transpositions of $N$ to split cycles, proving the
assertion.

Encode the source set and image set of the marked arrows by bitmaps.
Temporary names for new sites indexed by their images $c_b$ now
determine $D M$. The matching $N$ is noncrossing within its cycles.
Thus $O(q)$ bits encode it and recover every marked arrow. In particular
$Pi$ is known for each marked label $i$, by reading the $U$ interval
of its image. All local widths and shifts can also be sent in
prescribed label order in $O(q)$ bits.

Suppose $Pi\ne i$. Both the selected edge of every mark of $i$ and
the vertex at $Tb$ must belong to the central component. Indeed they
belong to different $U$ intervals, those indexed by $Pi$ and $i$,
and the matching $N$ requires them in one component. Those two
intervals can communicate only through the central vertex.

## Compressing the two markers

For a width-one packet formally separate the first and last markers,
inserting a dummy $O_i$ of weight zero just before $S_i$. In the
local lift arrange $O_i\to S_i\to O_{Pi}$, and still apply the
first-slot permutation to incoming arrows to $O$. Suppressing the
dummies recovers the original paths.

Let $\alpha$ be the first return of $A_0$ on the two tracks $S,O$.
It preserves packets. First return of $\alpha$ on $S$ alone and on
$O$ alone gives the same permutation on labels. Indeed the unit
shift in the local blocks commutes with $A_0$ and sends $S$ to $O$.
The formula on a width-one packet verifies the same statement.
Write
$$
             E=(g^{-1}\oplus g^{-1})\alpha
$$
on the two tracks. Its cycles have exactly one $S$ each, by the
required first return for $A$.

If $\alpha S_i=S_j$, necessarily $j=g i$. The common return gives
a path from $O_i$ to $O_j$ through some chain of $S$ markers. If
nonempty, say from $S_a$ through $S_b$, its consecutive $S$ steps
follow $g$. But $E$ takes $S_b$ to $O_i$ and then to
$S_{g^{-1}a}$, so $gb=a$. This would be a whole $g$ cycle excluding
$i$, since $S_i$ maps directly to $S_j$. Hence $\alpha O_i=O_j$.
But this makes $O_i$ a fixed point of $E$, impossible. Therefore
$\alpha$ interchanges tracks. Write
$$
    \alpha S_i=O_{x i},\qquad \alpha O_i=S_{y i}.              \tag{2}
$$
The common return gives $xy=yx$. Each $E$ cycle has one marker of
each kind, so
$$
          R=g^{-1}x,\qquad R^{-1}=g^{-1}y .
$$
Commutation of $x,y$ says that $R^2$ commutes with $g$. It is
therefore a power of this full order, specified by one offset.

## The shifts along a run of marks

We show that every marked arrow in a packet with some unmarked label
has shift one. A run of marked arrows starts after an
unmarked label of the packet. Assume the packet length is greater
than one. Use a common integer coordinate modulo its width $k$
transported unchanged by $A_0$. Thus slot $t$ at label $i$ has
coordinate $h_i+t$, where $h_{Pi}=h_i-b_i$ modulo $k$.
Consider the run in linear order and put $B_i=h_i+J_i$.

By the central component condition, all selected edges $B_i$ in
the output interval are attached to its central vertex $h_{Pi}+1$,
possibly through other selected edges of this interval. In particular
$$
                 h_{Pi}\in B_i\cup(B_i-1).                   \tag{3}
$$
The vertices $B_i+1$ of the input interval must also be attached
to its central vertex $h_i+1$. At the first marked label this
forces $B_i=\{h_i\}$. At every subsequent label the preceding
selected edges already touch this vertex. Consequently
$$
            B_i\subset B_{P^{-1}i}\cup(B_{P^{-1}i}-1).        \tag{4}
$$
The last slot being unmarked says $h_i-1\notin B_i$.

Start with an integer height $H$ at the first marked label.
Inductively the heights decrease by one, and
$B_i$ admits representatives in $[h_i,\min(H,h_i+k-2)]$.
The assertion on $B_i$ follows from (4) and exclusion of $h_i-1$,
given the preceding height step. By (3) the next height has a
representative in $[h_i-1,\min(H,h_i+k-2)]$. If it were $h_i+s$
for $0\le s\le k-2$, take the last previous visit to that integer
height. All intervening heights are strictly smaller by at most
$k-2$. Thus none equals that height or its upper neighbour even
modulo $k$. The $O$ marker at the earlier visit therefore returns
to the $O$ marker at the later visit, contradicting (2). This
proves the induction.

For each such marked label $i$, the shift one gives
$\alpha S_i=O_{Pi}$. Thus we know $x i=Pi$ in the prescribed names.
Packets in which every label was marked are known in full from the
marked arrows, so we also know $x$ on every such packet.

## A matching on the quotient clock

Pass to the orbits of $R^2$. Use bars for
the induced permutations. In particular $\bar g$ is full,
$\bar R$ is an involution and
$\bar x=\bar g\bar R$. Each orbit is in one packet since
$R^2=y^{-1}x$. For a known value of $x$ from the preceding
section, mark the corresponding pair of $\bar R$ if nontrivial.
All such pairs are known.

Take binary potentials $t$ on the quotient, also regarded on every
original label by pullback. Put
$$
         z_i=t_i+t_{Pi},\qquad \omega_i=t_i+t_{g i}.
$$
The weight of a path starting at $S_i$ is
$\omega_i+\sum_{O_j\text{ on path}}\omega_j$.
Indeed every local step telescopes, and the entry into $O_j$
changed its target from $O_{gj}$. A dummy step also has the
required zero difference. Since $E$ pairs $S_i$ with $O_{Ri}$,
the rows are just $\omega_i+\omega_{Ri}$. Thus if $\omega$ is
constant on $\bar R$ pairs, all original rows vanish.

Every $t$ constant on $\bar x$ cycles has this property, since
then $t_{\bar g i}=t_{\bar R i}$. If in addition $t$ vanishes on
all fully marked packets, all pins
vanish as well. By (1) the potentials must be constant on each
packet. Thus on every packet with an unmarked label, $\bar x$
has just one cycle.

Form the multigraph on the $\bar x$ cycles having an edge for each
nontrivial pair of $\bar R$, with ends at its two indices.
The graph is connected since $\bar x\bar R=\bar g$ is full.
The unmarked edges form a forest. Suppose otherwise, and assign
binary values to the edges giving a nonzero circulation supported
on the unmarked edges. Write $d_j$ for the value at the edge end
$j$, zero at a fixed point of $\bar R$. Zero sums at vertices
let us integrate
$$
                       d_j=t_j+t_{\bar x j}
$$
on each $\bar x$ cycle. On the fully marked packets take all
potentials zero, possible because every incident edge is marked.
Since $d_j=d_{\bar Rj}$, we have
$t_j+t_{\bar gj}=t_{\bar Rj}+t_{\bar g\bar Rj}$.
Thus the original rows vanish. A shift-one pin vanishes because
the corresponding $d_j$ vanishes. Pins on fully marked packets
vanish by the choice of potentials. This solves (1), so $t$ is constant on every
packet, contradicting a nonzero $d$.

Finally write $\bar R=R_m R_f$ using the known marked pairs and
the remaining forest pairs. We know
$$
                        \bar g R_m=\bar x R_f.
$$
The forest property gives $|\bar x R_f|=|\bar x|+|R_f|$,
by joining cycles successively along forest edges. Hence $R_f$
is a prefix of the known permutation $\bar g R_m$, specified in
linear bits by noncrossing partitions on its cycles.
Lift $\bar R$ by an offset on each orbit of $R^2$, since $R$
commutes with $R^2$. The offsets cost linear bits in total.
Now $x=gR$ and $y=gR^{-1}$ are known.

## Recovering the local orders

Fully marked packets are known. The rest correspond to single
$\bar x$ cycles, whose orbits lift to exactly their named sets of
indices. In each such packet, give its cyclic list of shifts and
its width from an anonymous origin. These compute $x,y$ locally
by (2). Since $R^2=y^{-1}x$ and the quotient has one $\bar x$
cycle, the two maps act transitively on the packet. Identifying
the origin with one of the known indices therefore identifies the
others by following words in $x,y$. This recovers $P$ completely.
All cyclic lists and origins cost $O(q)$ bits in total.

[Checks](verify_all_phase_pins.py) exercise the two markers, nonterminal
insertion criterion, shifts on partial runs and the forest property.
