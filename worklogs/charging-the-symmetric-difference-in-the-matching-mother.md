# Charging a symmetric difference in the matching mother

Let $P$ be the numerical full cycle on $n=2m$ sites, $m>0$.
Choose a perfect matching $D$ of the sites with $PD$ full.
A subset of the chords also denotes the product of its transpositions.
Choose two orders of the chords. Use stages $S$ running from
$\varnothing$ to $D$ by the first order, then back by reversing
the second. Endpoints occur just once.

Use one letter per chord with inverse readings $z_i,z_{Di}=z_i^{-1}$
at the two sites. On a cycle $C$ of $PS$ read in forward order
the $z_i$ at the endpoints of $S$ only. Retain the endpoint cycles
and any other cycles. Require these words to give the trivial group.
This is the [relative test](registering-one-face-chord-matchings-by-two-cyclic-layers.md).
A cycle selected for its word always refers to all its actual sites.

Choose **any** subset $A$ of the chords with $Z=PA$ full. It need
not be visited on either order. The new charge is
$$
           W_A=\sum_{(S,C)\ \mathrm{retained}}
                   \#\{i\in C:\text{the chord at }i\in S\triangle A\}.
                                                                    \tag{1}
$$
In particular the two endpoint cycles together cost $n$. Equivalently
charge visits *before* activation on the two arms for chords in $A$,
and *after* activation on both arms for all other chords, counting
the activation step itself as after.

Let $L(n,w)$ count **distinct** $D$ admitting such choices with
$W_A\le w$. Then for an absolute $K$,
$$
                L(n,w)\le K^{n+w}\sum_{1\le l\le 4n+4+w} S_{4l}.   \tag{2}
$$
The order, the selection and $A$ may depend on $D$. This does not
require an extra tree of pin excursions. In particular a subfamily of
logarithmic size $\omega(n+w)$ would suffice for superexponential
growth.

## The action and its group

Use vertices $I_i,O_i$ and two coefficient arrows from $I_i$,
one to $O_i$ and one to $O_{Di}$. These form a graph $H$ of
disjoint squares, one per chord. Add the moving arrows
$h_j:O_j\to I_{Pj}$. Take the two directed face words per
square, using inverse labels on backwards traversals. For a
selected cycle of $PS$ use the alternating word which at $i$
follows the arrow to $O_{Si}$ and then $h_{Si}$.

This graph is connected because $P$ is full. The face words
allow all coefficient arrows to be set to one, leaving one vertex
per chord. This follows by pinning three sides per square. The
remaining arrows go from the chord at $i$ to the chord at $Pi$.
The initial full word on them allows their labels to be written
$p_i^{-1}p_{Pi}$ with one $p$ fixed to one. The remaining vertex
changes correspond to common left factors of the two $p$ values
per chord, with the factor at the root fixed. Thus after basing
the independent values are exactly $z_i=p_i p_{Di}^{-1}$ up to
the inverse convention. Indeed choose one $p$ per chord to be
one, using the rooted site at its chord. Each alternating word,
after cyclic shift, reads precisely the product of $p_i p_{Si}^{-1}$
in cycle order. This proves the group assertion before any choice
of $A$.

Use the local occurrence orders of the
[coefficient construction](charging-only-traversals-outside-a-tree-in-a-minimal-positive-tour.md#the-words-and-local-rotations)
with no protected layer. At each $I_i$ the two coefficient ends
have the circular time order, at $O_i$ the opposite. Each end is
used in one cyclic interval since the chord changes state twice.
Within this interval put the alternating occurrences in local
time order between departing and arriving face occurrences.
At the moving end reverse the order of the alternating turns
on the coefficient circuit. Opposite ends agree after reversal.
The turn graph at each vertex is a digon with a third vertex
joined to its ends by ordered parallel edges. Both states are
used by the two endpoint words, so this rotation is connected
plane.

## Contraction and connectivity

Call $I_i\to O_{Ai}$ the chosen arrow at $i$, and the other one
$u_i$. All chosen arrows and all moving arrows together form one
cycle because $Z=PA$ is full. Leave out one chosen arrow $s$ at
a distinguished site $o$. The rest are a spanning tree. Delete
their traversals from all words by tree contraction, keeping
the inherited orders at surviving ends. This preserves the group
and the plane condition on each component by the
[splicing rule](charging-only-traversals-outside-a-tree-in-a-minimal-positive-tour.md#contracting-the-tree).

Here is the connectivity check at the resulting single vertex.
First contract just the chosen arrows other than $s$. Give
the identification $I_i=O_{Ai}$ the name $i$, splitting the
name $o$ into its two ends. In this graph $u_i$ goes from $i$
to $Di$, using the appropriate sides of the split. At every
name, or half of the split name, the two face words connect all
incident coefficient ends there. This holds also when the square
has become a pair of parallel edges.

For this paragraph temporarily ignore $s$ in the alternating words
and combine the halves of $o$. Let $X$ be the set of sites of $A$,
and $Y$ its complement. The initial word reads the $u_i$ at $X$ in
$P$ order and the final one the $u_i$ at $Y$ in $PD$ order. The
first returns of these orders to the indicated sets are
$$
                     (Z|_X)D|_X,\qquad (Z|_Y)D|_Y ,
$$
where $|_X,|_Y$ mean first return. Indeed $P=ZA$ and $PD=Z(AD)$.
Thus after joining the coefficient ends at each name, the turns
of these two words connect names around $Z|_X$ and $Z|_Y$
respectively. For instance a turn after $u_i$ in the first word
connects $Di$ to $(Z|_X)Di$.

Restore the split. The circle containing $o$ opens into a path
connecting its two halves, because the incoming and outgoing
$u$ ends at $o$ lie on different halves. The other circle acquires
$s$ as an extra letter. This opens one turn into two turns, one
to each half. If that set was empty there is just the word $s$.
This proves connectivity using only the faces and endpoint words.

Each surviving coefficient edge contributes two face occurrences.
The other occurrences of $u_i$ are exactly the visits charged
in (1). A repeated cycle on the same sites in the same cyclic order
needs to be selected only once, since its successors determine $S$
on those sites. The two endpoint cycles differ. There are at most
$1+4m$ different cycles, since a transposition creates at most two
and there are $2m$ switches. Each cycle uses $s$ at most once.
Thus the final total length is at most $2(n+1)+w+1+4m$.
Apply the [signed walk transfer in the free mother](a-single-walk-group-in-the-three-layer-action.md#arbitrary-words-and-triangles)
with returns $t,p,q,pt,qt,qp^{-1}$.

## Reading the matching

After choosing a reading, mark $s$, the two endpoint words and
their directions, and the face words. The marks cost linearly
many bits in the retained length. Erase $s$ in these records.
The face bigons identify the pairs $u_i,u_{Di}$. Each $u_i$
occurs in exactly one endpoint word. These two orders therefore
give the two first returns of $Z$ by the displayed formulas.
They can be interleaved to recover $Z$ with at most
$(n+1)^2 2^n$ choices, including origins. The matching and $A$
are known in these coordinates. Now $P=ZA$ gives the numerical
names up to a cyclic origin. This proves (2).

## Independent choices at the two ends of every chord

There is a stronger charge that removes the condition $PA$ full.
Take any spanning tree containing every moving arrow. After those
arrows are contracted, the possible tree edges are just
$$
               i\to Pi,\qquad i\to PDi .
$$
Use any $n-1$ of these that form an undirected tree. At a selected
visit to $i$ charge one if its transition is outside the tree and
zero otherwise. In particular a tree can use both options at one
site and neither at another. For a fixed selection the minimizing
tree is a maximum weight spanning tree, with weights given by counts
of uses. Write $W$ for the resulting charge **including endpoints**.

The number of different numerical matchings admitting $W\le w$
is at most
$$
                   K^{n+w}\sum_{l\le 2(n+1)+w} S_{4l},           \tag{3}
$$
summing over positive lengths. The contractions above still give
the exact group. The $n+1$ surviving arrows each occur in two
face words, so $l=2(n+1)+W$. Here are the connectivity and inverse
arguments for the more general tree.

Let $L$ be the sites with first transition surviving, $R$ those
with second transition surviving. These sets can overlap and
$|L|+|R|=n+1$. The shortened endpoints give the first returns
$U=P|_L$, $V=(PD)|_R$, each extended by the identity. Define
$$
                  F=PU^{-1},\qquad G=PDV^{-1}.
$$
We have $c(F)\ge|L|,\ c(G)\ge|R|$. In fact on any cycle meeting
the selected set, the product with the inverse first return
closes each interval between successive selected sites separately.
For $i\notin L$ we have $Fi=Pi$, and for $i\notin R$ we have
$Gi=PDi$. These are exactly the contracted transitions. Thus
$F,G$ act transitively together.


Consequently $c(F)+c(G)+c(F^{-1}G)\le n+2$. To see this, concatenate
minimal transposition words for $F^{-1},G,(F^{-1}G)^{-1}$. Their
graph is connected, giving at least $n-1$ joins as components first
connect, and as many splits since the product is one. Hence
$$
               C=F^{-1}G=UDV^{-1}
$$
is full and $|F|+|G|=n-1$, where $|\cdot|=n-c(\cdot)$.
Thus $F^{-1}$ is a shortest prefix of $C$. Its cycles are noncrossing
blocks read in $C$ order, since undoing the remaining transpositions
splits cycles at every step. There are at most $4^n$ possibilities,
by the Catalan count of noncrossing partitions.

For the turns, contract the coefficient part of the tree first.
The face turns at each resulting vertex join all its remaining
coefficient ends in a circuit. There is at least one such end there,
since a tree cannot contain a whole square. Contracting moving edges
leaves these turns in place. The first endpoint words join $O_i$
to $I_{Ui}$ for $i\in L$ and the second join $O_{Di}$ to $I_{Vi}$
for $i\in R$. For the respective omitted sites these pairs are
already identified. On the original $I,O$ vertices the two matchings
so obtained have connected union since $UDV^{-1}$ is full. Hence
the surviving turn graph is connected.

Mark the directed faces and endpoint words, distinguishing first
and second. The two shortened faces of each square have the same
nonempty edge set, disjoint from that of every other square.
For each such set, mark the surviving sides in a model square and
their identifications, a bounded number of choices. This restores
the abstract sites, $D,L,R$. The two endpoint words give $U,V$.
Record a noncrossing prefix of $C$ as above to recover $P=FU$.
One cyclic origin now gives the numerical names. This proves (3).

[Checks of rotations, charges, Smith factors and the inverse](verify_matching_difference.py)

## Arbitrary endpoint permutations

The same proof works with the following input. Take any plane
bipartite rotation graph $H$ on $I_i,O_i$ with $e$ edges, with
two edge-disjoint distinguished perfect matchings $1,D$ from
$I$ to $O$. Parallel edges and separate components are allowed.
Add $h_i:O_i\to I_{Pi}$, for any permutation $P$ with
$\langle P,D\rangle$ transitive. Use all face words of $H$ and all
cycles of $P,PD$ as alternating endpoint words. Allow additional
alternating words satisfying the
[local incidence rule](charging-only-traversals-outside-a-tree-in-a-minimal-positive-tour.md#local-orders-without-a-clock)
together with the endpoints. Require triviality after pinning a tree
in the connected graph and imposing all words.

With all $h$ pinned, choose any tree among the transitions of $P,PD$.
Charge the alternating words including endpoints once for each
coefficient traversal outside that tree. The number of isomorphism
classes of $(H,1,D,h)$ with charge at most $w$ is at most
$$
                    K^{e+w}\sum_{1\le l\le 2(e-n+1)+w} S_{4l}.
$$
Indeed every endpoint cycle has a surviving transition since it
is a cycle. Hence the shortened words still give exactly $U,V$,
even for endpoints with many cycles. The calculation with $F,G$
is unchanged. Every original vertex is on a cycle in the union
of the two distinguished matchings, so the face-turn argument
still works. The face words recover the rotation of the contracted
coefficient graph by composing their successor with end reversal.
To undo its contractions, expand each vertex into a plane tree,
recording the surviving ends in the corners in their given cyclic
order. This costs $O(e)$ bits in total by the parenthesis codes
for rooted trees, unary corner counts, a choice of first end at
each vertex and finite marks for bipartition and matchings. Thus
$D$ and the surviving sides are again known up to names. The
noncrossing prefix recovers $P$ in these same coordinates. This
version requires no common time ordering of the additional words.
