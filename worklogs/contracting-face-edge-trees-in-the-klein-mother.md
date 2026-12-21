# Contracting face-edge trees in the Klein mother

Use $A,D,C$ on $n$ names, with $C$ a perfect matching, rightmost
composition. Assume transitivity jointly and the permutation cycle
equality for each pair on its orbits, with the third permutation
the product of one with the inverse of the other. Use the
[triangle presentation before the three joins](a-universal-order-three-conjugator-with-one-fixed-site.md#connecting-the-three-pairs-with-no-new-sites).
Each orbit of $AD$ here means an orbit of $\langle A,D\rangle$,
and likewise for $AC,DC$. Call the $AD$ orbits packets, numbering
$r$ in total. Use the following assumptions.

* The graph on the $AC,DC$ orbits with one edge per $C$ pair is
  connected. Choose a spanning tree $F$ in this graph and put
  $f=|F|$.
* The $C$ pairs **outside** $F$, taken as links between the
  packets of their two ends, still connect all packets.
* The triangle presentation with a spanning tree set to 1 has
  zero abelianization over the chosen field. Binary rank suffices.

These assumptions apply in particular to the original flag ranks
below. Unlike the [single origin splice](three-equivalent-square-presentations-in-the-flag-mother.md),
we use the $C$ pairs in a tree of the triangle presentation.

Take the [Klein square](parallel-classes-and-partial-duals-of-the-four-crossing-equations.md)
on two copies of the names with
$$
          P=A\sqcup D^{-1},\qquad R=C\sqcup C,\qquad
          B(0,i)=(1,i),\quad B^2=1 .
$$
There is one square per $C$ pair. The blue graph of $B$ on
$P$ cycles has one component per packet. **Contract** the blue
edges belonging to the $f$ selected squares, then delete loops
and replace parallel edges by single edges. Let $e$ denote the
sum of the cycle ranks of these simple packet graphs.

The number of original triples up to renaming for which such a
tree exists with $e\le t$ is at most
$$
                           \exp(O(n))\,t!.                       \tag{1}
$$
The tree and the contractions need not be specified in advance.

## Keeping the slots and the group

In the triangle presentation set the $C$ letters of $F$ to 1,
and set one incident $A$ or $D$ letter per packet to 1. This
is a spanning tree since the other two families link each packet
to the tree on the $AC,DC$ orbits. Use $h_{0,i}=a_i$ and
$h_{1,i}=d_i^{-1}$ for the $A,D$ cycle generators. At a selected
square both blue edges enforce equality at their ends. At a
remaining square eliminate its $C$ letter from the two triangles,
giving
$$
                  h_s^{-1}h_{Rs}=h_{Bs}^{-1}h_{RBs}.             \tag{2}
$$
This uses $a_i d_i=a_{Ci}d_{Ci}$. The unpinned linear system
therefore has kernel exactly the packet constants. Indeed one
may subtract these to normalize at the specified origins.

Let $L$ be a maximal forest of the $2f$ selected blue edges on
the old vertices and put $m=2f-|L|$. Denote by $B_L$ their
forest swaps, and use a subscript $F$ or $\bar F$ for the
restriction of a matching to the indicated squares with all
other slots fixed. Put
$$
                  P'=P B_L,\qquad R'=R_{\bar F},\qquad
                  B'=B_{\bar F}.
$$
The $P'$ cycles are precisely the contracted vertices, because
each forest transposition merges two cycles. The unused selected
edges have both ends at the same contracted vertex. Keep all
$2n$ slots, so the selected squares are now fixed by $R',B'$.
The blue graph still has $r$ components and is plane on each.
Contracting a forest edge on a rotation merges its two vertices
and retains the old product cycles when the two slots become
fixed. Deleting a remaining selected loop preserves the plane
equality, by the usual
[deletion rule](transporting-internal-arrows-after-the-first-six-crossing-joins.md#short-walks-in-one-bank).
Fixed slots simply subdivide a product cycle. The group with one
origin per packet is now exactly (2) on the live squares with
$h$ constant on $P'$ cycles.

## Recovering the omitted square pairs

The new red graph is connected. In fact the joint action is
transitive by the retained links between packets. Every potential
constant on the red components solves (2) additively. It must
then be constant on the blue components as well, hence constant
everywhere.

Write $v=c(P)$ and $Q=P'R'$. Since the old red pair is plane
on $f+1$ components,
$$
                       c(PR)=n+2(f+1)-v.
$$
We have $c(P')=v-2f+m$, $c(R')=n+2f$. The connected red cycle
inequality gives
$$
                        c(Q)\le c(PR)-2f-m.
$$
On the other hand
$$
                     Q=P R K,\qquad K=R_F B_L .
$$
On a selected square, $K$ has transposition length two if $L$
uses both its blue edges or neither, and length three if it
uses just one. Thus $|K|\le 2f+m$ in this length, and
$c(Q)\ge c(PR)-|K|$. All inequalities are equalities.
In particular the new red pair is plane, and every selected
square has **at least one** blue edge in $L$. Omitting both
would give strict inequality in the length bound.

The two records needed to undo the surgery cost only linear
space in the new red names.

* $B_L$ is a noncrossing matching with fixed points on the
  $P'$ cycles since every swap merged two cycles of $P$.
* $K$ is a noncrossing permutation on the $Q$ cycles, with
  their induced cyclic orders, since $|PR|+|K|=|Q|$.
  Indeed undoing a shortest factorization of $PR$ on the left
  of $Q$ splits cycles at every step, leaving $K$.

Mark the selected slots and the two copies. Recover $P=P'B_L$,
then $R_F=K B_L$. On each selected square the recorded blue
edge and its image under $R_F$ give both blue edges. Hence
$B_F$ is known. This also covers nonzero $m$.

## Counting the live edges

The new red pair has only exponentially many types by the
[connected permutation-pair count](two-permutation-pairs-and-the-six-crossing-equations.md#the-second-transitive-pair).
With this bank fixed, apply the
[parallel class decoder](parallel-classes-and-partial-duals-of-the-four-crossing-equations.md#recovering-a-hidden-matching)
to the hidden blue matching on the live slots. Skip the marked
fixed slots locally. Each packet has its own plane cyclic orders
and noncrossing bundle data. The known red matching on bundles
gives the same component pairing problem as there. For every
exchanged pair of unanchored components, put opposite values on
its two components. These are antisymmetric values on the simple
blue edges, invariant along red steps. If their sums vanish on
a cycle basis of every simple packet graph, they are vertex
differences satisfying (2) additively. The packet kernel forces
all these differences zero. Thus the number of such pairs is
at most $e$. This reasoning allows packets with no live slots.
The resulting $e!$ factor and the preceding recovery prove (1).
The original $B$ identifies the two copies, so the triple is
recovered up to renaming.

## The subdivided $K_4$ in the flag action

Take the [four-colour flag action](pure-triple-origamis-encode-sphere-triangulations.md#a-four-colour-construction-with-no-fixed-sheets)
on $n=12N$ black flags. The reference rank is zero and $A,D,C$
use ranks $1,2,3$ respectively. The packets are tetrahedron
labels, the $AC$ orbits are face labels, the $DC$ orbits edge
labels. The tree is on faces and edges, with one available link
per face-side incidence. This incidence graph is connected:
the three edges of each face meet it, all faces within a packet
are connected through shared edges, and the packets are connected.
The undeleted packet links also suffice. Otherwise a nonempty
packet cut uses only deleted $C$ pairs. In the face-edge graph
each cut face contributes all three incidences. At each edge
label the number of cut incidences is even, since $D$ stays in
its packet and a circuit alternating $D,C$ returns to its
starting packet. The nonempty cut subgraph would have minimum
degree at least two inside a forest. Multiplicities, including
two appearances of the same edge in one face, count here.

Assume one rank-zero label and full binary rank. Then $v=10N$,
$r=N$, $f=3N$. Before tree contractions there are $v-r=9N$
variables after the packet pins, with $2f$ equality rows and
$n/2-f$ other rows. These $9N$ rows are independent. Thus every
selected blue edge can be used in the forest, since a circuit
of equalities is dependent.

Inside each packet the blue graph consists of a $K_4$ on the
four local faces with every link subdivided once by its local
edge. This follows directly from the $A$ triples and $D$ pairs.
For maximum global edge degree $D_{\max}$, counting incident
$C$ pairs, **every** choice of $F$ has
$$
                         e\ge N/(D_{\max}-1).                    \tag{3}
$$
This concerns the parameter of (1), without giving a lower bound
on the actual inventory.

In one packet let $k$ be the number of classes of faces joined
by doubly selected links, $s$ the number of singly selected links
and $e_0$ the residual simple cycle rank. The local forest uses
$2(4-k)+s$ halves. We have
$$
                           k-1\le s/3+e_0 .
$$
Indeed between every two different classes there is a path
from each original link between them. All singly selected links
between the two classes become one direct edge, whereas each
unselected link keeps its private midpoint. Links inside a class
leave at most a pendant edge after simplification.

* For $k=2$, rank zero needs all crossing links singly selected,
  of which there are at least three.
* For $k=3$ the rank is at least one. Equality requires all
  four links from the doubleton class to the singleton classes
  singly selected, since either doubled connection otherwise
  adds a cycle.
* For $k=4$ the rank is at least three. For $k=1$ the bound is
  immediate.

Summing the local half counts gives $6N$, so
$2\sum(k-1)=\sum s$ and $e\ge\sum s/6$. At every global edge
with some omitted incidence, there is also a selected incidence
since $F$ spans. Its alternating $D,C$ circuit has at least two
changes of selection status. Each change gives a singly selected
local link. The $3N$ omitted incidences are distributed at most
$D_{\max}-1$ per such edge, proving (3).

[Rotation, recovery and local inequality checks](verify_face_edge_contractions.py)
