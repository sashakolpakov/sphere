# Simultaneous pins within a layer

Use [the positive sequence construction](positive-products-along-a-sequence-of-permutations.md)
with the original product and length requirements, dropping the condition
$P_0(0)=0$. Write $W_j=\prod_{i=0}^{k-1}z_{\rho_i j}$ in increasing
order. Choose a layer $1\le \ell<k$ and a set $I$ of labels.
There is a sufficient test using the presentation
$$
      z_i=1\quad(i\in I),\qquad W_j=1\quad(\rho_\ell j\notin I).
                                                                 \tag{1}
$$
The cost is $nk+|I|$ in the two-matching criterion. Each original
product containing the selected occurrence at that layer is entirely
dropped.

Use $T,A,\sigma,U$ before the extra singleton in the sequence
construction. Put $V=TU^{-1}$. Write $b_i=(\ell,i)$,
$r_i=(\ell+1,i)$, so $T b_i=r_i$ and $A b_i=r_{P_\ell i}$.
For each $i\in I$ add $s_i$ fixed by the old permutations. Set
$$
 M=\prod_i(s_i,r_{P_\ell i}),\qquad
 N=\prod_i(s_i,r_i),\qquad
 W=\prod_i(s_i,T r_{P_\ell i}),\qquad D=W V .
$$
Here and below extend permutations to fix the $s_i$ before applying
the given changes. Require
$$
                        N\le (D M)^{-1}.                         \tag{2}
$$
Equivalently each indicated pair of $N$ is in one $DM$ cycle and
the pairs in each cycle are noncrossing. This condition is automatic
when $P_\ell$ fixes $I$ pointwise. If (1) is trivial, the changed test
passes. With $\ell,I$ fixed, its permutations recover the sequence
on deleting the new sites.

## The changes

Insert $s_i$ immediately after $b_i$ in both $T$ and $A$. This gives
$T'=N T$, $A'=M A$ and $U'=M U M$. The unchanged $\sigma$ with
the extra fixed sites stays a prefix of $T'$. Now
$\tau'=\sigma^{-1}T'$ differs from $\tau=\sigma^{-1}T$ by swapping
the previously fixed $b_i,s_i$. Consequently $\tau' A'$ fixes
each $b_i$ and replaces it with $s_i$ in its old path. The cycle sum
$c(A')+c(\tau')+c(\tau'A')$ increases by $|I|$, preserving plane
equality. Both required transitivity conditions hold since $A'$
is full. The product on $A'$ concatenates the old path products with
each extra $s_i$ immediately after $b_i$. This product is redundant
once the $b_i$ letters are pinned and the altered path products hold.
Each $s_i$ has a new singleton letter which eliminates its altered
path product, giving exactly (1).

## The prefix condition

We have $T' U'^{-1}=N W V M=N D M$. Relative to $V$ on the old
sites $D$ has the same cycle count, since $W$ inserts all the new
sites. All $|I|$ transpositions of $M$ join distinct components
of the accumulated graph on the $D$ cycles. Indeed the original
incidence graph on cycles of $V,U$ with one edge per site is a tree,
since $V U=T$ is full and $cV+cU=nk+1$. A transposition corresponding
to $r=r_{P_\ell i}$ links the $V$ cycles at $r$ and $T r$, the
latter also the cycle at $U r$. This replaces the two edges at
$r,U r$ through their common $U$ vertex by one edge between their
other ends. The $U$ vertices used are distinct since all $r$ are
in one layer. Thus the resulting edges form a forest.

It follows that $c(D M)=c(V)-|I|$ using $V$ on the original sites.
The prefix $U'\le T'$ needs $c(N D M)=c(V)$ because $cU'$ rose
by $|I|$. This is exactly (2).

For a single insertion (2) is equivalent to $r_i,r_{P_\ell i}$
being in the same $V$ cycle. In general, once the sequence
increments $P_{i+1}P_i^{-1}$ and the sets $I,P_\ell I$ are known,
the assignment of the selected arrows has only exponentially many
choices. Indeed $V$ is determined by the increments. Name $s_i$
temporarily by $P_\ell i$ so $D M$ is known. Condition (2)
specifies a noncrossing partial matching, with the matching itself
recovering the selected arrows.

## A count with arbitrarily many pins and one repeated permutation

For the repeated permutation case put
$$
  P_0=\pi,\quad P_i=P\ (1\le i<k),\quad d=k-2,\quad
  J=P^d,\quad w=\min(|J|,|\pi^2|),\quad U_0=P\pi^{-1}.
$$
Thus $g=JP\pi$ and $U_0\le g$. We impose no fixed point on $\pi$.
At layer $\ell=1$, with any number of simultaneous pins satisfying
(2), the number of passing inputs with $w\le b$ is at most
$$
                         \exp(O(n))\, n^{O(b)} .                 \tag{3}
$$
This counts the pin sets too. In particular even linearly many
replacements of products by pins in this layer do not suffice for
superexponential growth when $b=O(n/\log n)$.

If $k=2$, every $\pi$ cycle must meet $I$. Otherwise setting the
whole cycle to one makes a nonzero binary character. Encode $U_0$ by
its prefix in $g$, then $\pi^2=U_0^{-1}g$ is known. The selected
arrows of $P$ cost linear bits by (2), so $\pi i$ is known for
each $i\in I$. One arrow per $\pi$ cycle recovers the permutation
from its square, proving the assertion in this case.

Let $k\ge3$. Choose one $i\in I$ per even cycle of $\pi$ meeting
$I$. Write $Z$ for the product of the resulting $z$ transpositions
$(i,\pi i)$. They are disjoint and
$$
                           Z\le U_0 .                            \tag{4}
$$
Indeed $V$ above acts on slot number two by $U_0^{-1}$, and fixes
slot number three. In $DM$ the step from $r_{Pi}$ goes via
$Tr_{Pi}$ and $s_i$ to $r_{\pi i}$. In particular $s_i$ is
immediately before $r_{\pi i}$ in that cycle. Condition (2)
allows the end at $s_i$ to be moved to this next slot after
forgetting the other chords. There is no collision since we
selected only one arrow per even cycle. The resulting transpositions
are noncrossing within the cycles of $U_0^{-1}$, proving (4).

Set $\pi'=Z\pi$ and $U'=P(\pi')^{-1}=U_0 Z$. Both cycle counts
rise by $z$. Let $l$ be the number of joint orbits of $P,\pi'$.
Joining these orbits by the $Z$ pairs gives a connected graph,
since $P,\pi$ generate the full cycle $g$. Put
$$
  2h=n+2l-c(P)-c(\pi')-c(U')\ge0,\qquad b_0=z+1-l\ge0.
$$
The first inequality is the cycle inequality, the second the
edge count for this graph. We claim
$$
                         2h+b_0\le 2w.                          \tag{5}
$$

First take $w=|J|$. Let $e$ count all even $\pi$ cycles. Take rational labels alternating
in sign on the $e-z$ even cycles disjoint from $I$, zero everywhere
else. Require the labels to be $J$-invariant at a cost of at most
$w$ dimensions. Also require the sum on each $P$ cycle to be zero.
This costs at most $c(P)-l$ dimensions, since the total on each
joint orbit of $P,\pi'$ is already zero. Indeed each selected
alternating sequence lies entirely in one such orbit.

These labels solve (1) additively. In each old product the first
two terms cancel. The remaining $d$ terms sum to zero since on
each $P$ cycle the labels have period dividing $d$ and mean zero.
The pins vanish too. Thus
$$
                      c(P)\ge e-z+l-w .
$$
Since $U_0^{-1}g=\pi J\pi$ and $U_0\le g$,
$$
        c(U_0)=n+1-c(\pi J\pi)\ \ge\ n+1-c(\pi)-e-w.
$$
Substitution proves $2h+b_0\le 2|J|$.

For the other estimate write $t=|\pi^2|$ and start with an
arbitrary rational function $f$ constant on $J$ cycles. Use the
label $x_i=f(P^{-1}i)-f(i)$. Require it to alternate on $\pi'$,
so $x_{\pi'i}=-x_i$. This is sufficient for (1). Each marked even
cycle has split into a fixed point and an odd cycle, so all its
labels are zero, and the same holds on odd cycles. Thus all pins
vanish and $x$ also alternates on the original $\pi$. The first
two terms of each old product cancel, and the next $d$ terms sum
to zero by telescoping and $J$ invariance.

The space of alternating vectors has dimension $e-z$. It lies in
the space of vectors of sum zero on each of the $l$ joint orbits,
a space of dimension $n-l$ that also contains all the gradients
$x$. Thus the condition costs at most $n-l-e+z$ dimensions.
At a pass all the resulting $f$ are $P$-constant, proving
$$
                        c(P)\ge c(J)-n+l+e-z .
$$
Now $c(U_0)\ge n+1-c(J)-t$, since $\pi J\pi$ is conjugate to
$J\pi^2$. As $n-c(\pi)-e=t$, substitution gives
$2h+b_0\le 2t$. This completes (5).

Encode the components of $P,\pi'$ by the
[rotation pair estimate](two-involutions-in-the-four-permutation-test.md#two-counts-for-the-unrestricted-number-of-cycles).
They cost $\exp(O(n))n^{O(h)}$ possibilities in a given listing
order with component sizes recorded. Use a rooted spanning tree of
the graph of $Z$ pairs and list components in depth-first order.
In each component mark each site as unused, parent, child or outside
the tree. Visit children in order of their slots in the decoded
component and join the marked parent slot on arrival. Only $b_0$
pairs outside the tree require explicit endpoints. This recovers
$P,\pi',Z$, hence $P,\pi$ up to simultaneous conjugacy. The full
cycle $g$ then fixes the names up to $n$ possibilities. Send $I$
by a bitmap. Now (5) proves (3).

[Checks](verify_sequence_pins.py) verify the inserted cycles, the
order criterion and the estimates after splitting the marked cycles.

## Pins distributed over arbitrary interior layers

In the simultaneous insertion rule one may choose a different
$1\le\ell_i<k$ at each $i\in I$. Write $b_i=(\ell_i,i)$ and
$r_i=T b_i$. Require that the selected occurrences lie in distinct
product paths, meaning that $\rho_{\ell_i}^{-1}i$ are distinct.
Drop those paths and impose $z_i=1$ for $i\in I$. Use the same
insertion criterion with
$$
       M=\prod_i(s_i,A b_i),\qquad
       N=\prod_i(s_i,T b_i),\qquad W=\prod_i(s_i,T A b_i).
$$
The proof is unchanged except for the forest argument. At a vertex
of the old $U,V$ incidence tree, the replaced pairs now need not
use different $U$ vertices. At each $U$ vertex they join neighbours
that are consecutive in the cyclic list around it. They take a proper
subset of this list of possible edges, since $A b_i$ is never a
first-layer slot. Thus each star is replaced by a forest on its
neighbours. This preserves acyclicity. For example complete each
such forest to a tree on those neighbours. The resulting graph on
the $V$ vertices is connected with one fewer edge than vertex.

For the repeated permutation case $P_0=\pi,\ P_i=P$ for $1\le i<k$,
the number of passing sequences with arbitrary such simultaneous pins,
including their layer choices, satisfies
$$
                \exp(O(n\log(2k)))\,n^{O(b)}
                 \quad\text{when } w=|P^{k-2}|\le b.              \tag{6}
$$
The factor counting layer choices can instead be billed by $O(kn)$
bits. The case $k=2$ was already covered, so take $k\ge3$. Use
$J=P^{k-2}$ and $U_0=P\pi^{-1}$ as above.

### What the contour permits

The old permutation $V=TU^{-1}$ acts by $g^{-1}U_0$ on layer
one, by $U_0^{-1}$ on layer two and by the identity on layers
three through $k$. At each pin, the two $V$ vertices joined by
$M$ are those at $A b_i$ and $T A b_i$, with target index $P i$
in both layers unless $T$ wraps around. These target indices are
all distinct. In particular each vertex in layers three through $k$
is used at most once even for pins in successive layers.
Consequently only first-layer pins meet a common vertex in layer
two, and only last-layer pins meet a common vertex in layer one.
The two kinds lie in separate components, including for $k=3$.

* For $2\le \ell_i\le k-2$ the two joined vertices are isolated
  from all other joins. Thus $N\le(D M)^{-1}$ requires $P i=i$,
  since $T b_i$ must lie in the component containing $s_i$.
* At $\ell_i=1$, the first-layer argument for (4) still applies.
* At $\ell_i=k-1$ the $V$ vertex of $A b_i$ is a singleton in
  layer $k$. It is joined to the vertex of layer one at
  $g^{-1}P i$. Thus for $T b_i=(k,i)$ to be in that component,
  $i$ and $P i$ must belong to the same cycle of
  $U_0g^{-1}=P(J\pi^2)^{-1}P^{-1}$. In fact every layer-$k$ slot
  in that component must have its own join to the same layer-one
  vertex. Equivalently $P^{-1}i,i$ belong to one $J\pi^2$ cycle.

### The two cuts

Discard from consideration the even $\pi$ cycles meeting the
support of $J$. This affects at most $2w$ cycles. Among the other
even cycles meeting $I$, select one pin per cycle. Separate out the
$f$ selections with $P i=i$. Every remaining selected pin is of one
of two kinds. For first-layer selections put $(i,\pi i)$ into a
product $Z_A$. For last-layer selections put $(P^{-1}i,i)$ into
$Z_B$. The two ends of every latter pair are in the same $\pi^2$
cycle, since the entire selected $\pi$ cycle is fixed pointwise
by $J$. In particular they have the same parity on the even
$\pi$ cycle. All selected pairs are disjoint and are on different
$\pi$ cycles. Write $z_A,z_B$ for their counts and $z=z_A+z_B$.

Take
$$
 P'=P Z_B,\qquad \pi'= Z_A\pi Z_B,\qquad
 U'=P'(\pi')^{-1}=U_0 Z_A.
$$
The increases in cycle counts are respectively $z_B,z,z_A$.
For $P$ each cut splits off a singleton $i$. For $U_0$ use (4).
If $l$ counts the joint orbits of $P',\pi'$, adjoining both sets
of pairs connects them. Define
$$
 2h=n+2l-c(P')-c(\pi')-c(U'),\qquad b_0=z+1-l .
$$
Both are nonnegative.

Take alternating rational labels supported on the even $\pi$
cycles disjoint from $I$ and the discarded cycles. This gives at
least $e-z-f-2w$ parameters. Requiring $J$ invariance costs at most
$w$ dimensions. Make all $P'$ cycle sums zero. Of these, the
$f+z_B$ singleton rows just identified vanish automatically.
Moreover on every joint orbit of $P',\pi'$ the total already
vanishes, by alternation on complete untouched cycles. Each such
orbit contains at least one row other than those singled out.
Indeed the $\pi'$ successor of a selected singleton is a different
point of the same old $\pi$ cycle, using the parity assertion for
$Z_B$, and there is only one selection on that cycle. Thus the sum
conditions cost at most
$$
          c(P')-f-z_B-l=c(P)-f-l
$$
dimensions. They imply all the original $P$ sums, since $P'$ only
split $P$ cycles. The same periodicity argument as before now gives
a solution of all the additive rows, including the pins. Hence
$c(P)\ge e-z+l-3w$. Together with
$c(U_0)\ge n+1-c(\pi)-e-w$ this proves
$$
                           2h+b_0\le4w.
$$
The same component code applies with one extra bit per pair to
distinguish $Z_A$ and $Z_B$. Finally record the selected layers or
absence of a pin at each label. This proves (6).

### When $t=|\pi^2|$ is smaller

There is a second choice of cuts giving $2h+b_0\le4t$, so in
(6) one may use $\min(w,t)$. Cut only by $Z_A$, selecting one
first-layer pin per even $\pi$ cycle meeting that layer, without
discarding any cycles. Thus $P'=P$, $\pi'=Z_A\pi$ and $U'=U_0 Z_A$.
Start with the $e-z$ alternating parameters on the even uncut
cycles, then require $J$ invariance and $P$ sums zero, costing
at most $w+c(P)-l$ dimensions.

These labels vanish at every first-layer pin. They also vanish
at every pin with $P i=i$, by the $P$ sums. At a last-layer
pin $i$, if $i,P^{-1}i$ are in the same $J$ cycle then the entire
$P$ cycle of $i$ is that $J$ cycle, since $J$ is a power of $P$.
Again its constant label vanishes. Otherwise these are distinct
$J$ cycles within one $J\pi^2$ cycle in the sense that the points
$i,P^{-1}i$ occur on that cycle. The $J$ cycle at $i$ must meet
the support of $\pi^2$, as a disjoint cycle would be preserved
unchanged. Kill the labels on all $J$ cycles meeting this support.
This costs at most $2t$ dimensions and covers every remaining
pin. Thus $c(P)\ge e-z+l-w-2t$. Substituting
$c(U_0)\ge n+1-c(J)-t$ and $n-c(\pi)-e=t$ gives the claimed
$2h+b_0\le4t$.

[Checks across all layers](verify_all_sequence_pins.py) verify the
contour restrictions and both estimates.
