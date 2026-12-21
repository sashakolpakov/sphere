# Three-step products with arbitrarily distributed pins

We use the notation of [positive products of length three in the flag mother](positive-products-of-length-three-in-the-flag-mother.md).

## Arbitrarily distributed pins at length three

Drop $\pi(0)=0$ and use the
[distributed insertion rule](simultaneous-pins-in-a-layer-of-the-positive-sequence.md)
instead. Thus $I_1,I_2$ are disjoint sets of labels, pinning
$z_i=1$ at the occurrences $(1,i)$ or $(2,i)$ respectively.
They lie on distinct product paths and meet the noncrossing condition
of the insertion rule. Drop each product with such a pin and keep
all other original products. The exponential count still holds
using only rational rank. In particular this allows nontrivial and
unbounded $\delta$ together with arbitrarily many pins of both kinds.

Use the same $U,W,V,D,e,o$ as in the original test. Write $[i]$ for the
$\langle U,\pi^3\rangle$ component at $i$. Let $H$ denote the
same connected incidence graph, now including even the fixed
points of $D$ as leaves. Each split cycle of $\pi$ has three
distinguished incidences in $H$, one for each of its $\pi^3$ cycles,
including when some attach at the same component. Its cycle rank is
$$
                   \beta=1+2e+\delta-o .
$$
Let $2h=2o-1-\delta-c(\pi^3)\ge0$ be the sum of cycle deficits
for $U,\pi^{-3}$. Thus
$$
                     o-c(\pi)=2h+\beta.                        \tag{7}
$$

### Reading the pins on cycles

Let $Z$ consist of rational labels constant on the $o$ components
and satisfying all the three-term conditions $z_i+z_{\pi i}+z_{\pi^2 i}=0$.
In particular $z_i=0$ on any nonsplit $\pi$ cycle. Every $z\in Z$
annihilates all original rows. Consequently
$$
  2h+\beta\le\dim Z
     =\operatorname{rank}\big(Z\longrightarrow\mathbb Q^{I_1\cup I_2}\big)
                                                                 \tag{8}
$$
by the pass assumption, using the coordinate map at the pins.

Give each oriented incidence of $H$ a rational weight, negated on
reversal. Give every $D$ incidence weight zero. At each split
triple choose weights so that the walk from $[i]$ through that
triple to $[\pi i]$ using the two specified incidences has weight
$z_i$. This is possible because the three values add to zero.
For a nonsplit cycle use the empty walk from $[i]$ to $[\pi i]$,
also of the required weight zero. We will show that each pin
coordinate is, up to sign, the sum of weights along a fixed closed
walk. This will bound (8) by $\beta$.

To avoid conflicting notation with the insertion rule, call the
old slot permutation $F=T(A\sigma A^{-1})^{-1}$ and write $B$
for the set of disjoint swaps inserting the new singletons in
the cycles of $F$, so the contour in the rule is $BFM$.
Write
$$
 u_i=U\pi i,\qquad w_i=W\pi i=D u_i.
$$
Name the three layers by $a_i=(2,i)$, $b_i=(3,i)$ and
$c_i=(1,g^{-1}w_i)$. On them $F$ acts respectively by
$U^{-1},D^{-1},V^{-1}$, the last using
$g=W\pi V\pi^{-1}$. The swaps are as follows. Each table entry
lists the partner of the new singleton $s_i$ in that permutation.
$$
\begin{array}{c|ccc}
            & B & M & N \\ \hline
 i\in I_1 & b_{u_i}&a_{u_i}&a_i\\
 i\in I_2 & c_i&b_{u_i}&b_i
\end{array}                                                       \tag{9}
$$
In the graph on $BF$ cycles, the edges of $M$ are a forest and
each $N$ edge has ends in one of its components, by the insertion
rule. Send the vertices at $a_i,c_i$ to $[i]$ and those at $b_i$
to their $D$ vertex in $H$. This is well defined since all $U,V$
cycles stay within components. Map each edge of $M,N$ starting
at $s_i$ to a walk in $H$ by (9). In the first row, $M$ uses the
$D$ incidence at $u_i$ to reach $[u_i]=[\pi i]$, and $N$ follows
that same incidence and then goes back from $[\pi i]$ to $[i]$.
In the second row, $M$ goes from $[i]$ to $[\pi i]=[u_i]$ and
uses the $D$ incidence at $u_i$ in reverse. The $N$ edge uses
just the reverse $D$ incidence at $i$.

The resulting weights on $(M,N)$ are $(0,-z_i)$ in the first
row and $(z_i,0)$ in the second. Add the final minus the initial
value of the potential $z_i$ at the $BF$ vertex of $c_i$, zero
on both other layers. Now every $M$ edge has weight zero and
every $N$ edge has weight $-z_i$. Closing each $N$ edge by its
forest path proves the claim, since the potential change cancels.

Thus (8) is at most $\beta$ by the dimension of the cycle space
of $H$. We have equality throughout. In particular $h=0$, and
the subgraph of $H$ on the components and $D$ vertices is a
forest. Indeed all the weight systems above vanish on every
cycle of this subgraph, so a cycle there would prevent rank
$\beta$ on the full cycle space.

### Recovering the indicated arrows

Call the connected parts of this last forest clusters. Each
carries the plane pairs $U,\pi^{-3}$ on its components, joined
by the cycles of $D$. These are encoded in linear bits by the
tree procedure for the original pin, before reading any of the split triples.
The cycles of $\pi^3$ used in split triples can be marked by bits.

Use the names $a_i,b_i,c_i$ of (9), working separately within
each cluster and without knowing $\pi$ on split cycles.
Mark $I_1,I_2,u(I_1),u(I_2)$ by bits. Temporarily name $s_i$
for $i\in I_1$ by $u_i$, and for $i\in I_2$ by $i$. Thus
$F,B,M_1,N_2$ are all known, with subscripts restricting
the swaps to the corresponding row of (9).

On $BF$ cycles the known edges $M_1,N_2$ form a forest. Indeed
their images use single $D$ incidences at $u(I_1)$ and $I_2$.
All these incidences are distinct since the marked occurrences
belong to distinct paths. In fact $(1,i)$ is followed by $(3,w_i)$
after two steps, with $(2,u_i)$ immediately between. No closed
trail of distinct edges is possible in the forest of $D$
incidences. Therefore
$$
      F_0=N_2 B F M_1
$$
has $|I_1|+|I_2|$ fewer cycles than $BF$. The insertion criterion
requires $c(N B F M)=c(BF)$. Equivalently,
$$
                         M_2 N_1\le F_0^{-1}.                    \tag{10}
$$
Indeed $M_2,N_1$ are disjoint and cyclically moving $M_2$
to the front must give one split per swap. The partial matching
in (10) costs only linear bits, separately within each cluster.
By (9) it recovers the selected arrows $i\mapsto u_i$, hence
$i\mapsto\pi i$. In particular each such arrow lies inside a single
cluster.

### The remaining tree

Contract each cluster in $H$. At each split vertex consider its
three incidence positions, with the forward action of $\pi$ taking
them cyclically to one another. A recovered arrow records one of
the three steps. Group together incidence positions joined by any
such steps at that vertex. Each group is attached to just one
cluster. Let $m$ count the redundant incidences within the groups,
namely the sum of group sizes minus one per group. Replacing each
group by one incidence preserves connectivity, so $m\le\beta$.

Conversely the recovered arrows on a group of $d$ incidence
positions read at most $d-1$ independent pin coordinates on $Z$.
Indeed they read differences of $d$ incidence weights at the split
vertex. Pins on nonsplit cycles contribute zero. Hence
$\beta\le m$ by (8). The contracted graph with one incidence per
group is therefore a tree.

Within each cluster the recovered arrows already identify its
groups of marked $\pi^3$ cycles, without requiring any knowledge of
the remaining triple assignments. Root the tree and order children
as for the original pin, now using groups instead of individual
incidences. Each split vertex still has just three original cycles.
Grouping and ordering costs a bounded factor there, and the same
two offsets suffice to recover the action on those cycles.
This reconstructs all the data up to simultaneous naming, with
the full $g$ again costing at most $n$ choices.

[Checks](verify_cubic_pins.py) verify the projected walks and recover the mixed matching and the tree using rank modulo five.
