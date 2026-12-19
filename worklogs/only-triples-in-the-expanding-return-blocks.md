# Only triples in the expanding return blocks

In the [expansion reduction in the flag mother](expanding-blocks-of-first-return-pairings.md)
the two-step circuits can be removed entirely. Keep the normal
generation condition, including after every cut.

## A fixed permutation problem

Number $3t$ directed links. Partition their $6t$ head and tail
ports into $2r$ nonempty cyclic lists called stars. Fix all this
data, including the cyclic orders. The unknown involution $j$
pairs stars of equal size by reversed cyclic order, exchanging
heads and tails. Write $l$ for the bijection from tails to heads
along the links. Require

1. $jl$ on the tails has only cycles of length **three**.
2. Give each pair of stars a letter. A turn by $j$ reads the
   letter in one direction across the pair and its inverse in
   the other. The $t$ triangular words normally generate the free
   group on the $r$ letters.
3. On the $r$ letters join distinct letters occurring in a
   common word. This simple graph is connected and for each set
   of $s$ letters, $1\le s\le r/2$, at least
   $$
        \frac{s}{\log_2(2r)(\log_2(2s))^{1+\epsilon}}              \tag{1}
   $$
   letters outside the set are adjacent to it.

Here $\epsilon>0$ is fixed. Let $T_\epsilon(t,r)$ be the
maximum number of such involutions on any one fixed input.
Normal generation gives $r\le t$ by abelianization. One can
require the bijection between any two stars to identify two
marked starting ports, one on each star, at only an exponential
factor in the count. Indeed a bitmap can mark one pair of
corresponding ports for every matched pair of stars.

**Theorem.** With $g=N+1$ the unrestricted count satisfies
$$
  \log S_N\ \le\ O_\epsilon(N)+
  \max_{\sum_i t_i\le g}\sum_i
       \log\max\{1,T_\epsilon(t_i,r_i)\}.                        \tag{2}
$$
Take $1\le r_i\le t_i$. In particular a superexponential
sphere family would force unbounded log count per triangle
on individual fixed inputs with $r\to\infty$ and
$t=o(r\log(2r))$, since $T_\epsilon(t,r)\le 2^{O(t)}r!$.
Proving a uniform exponential bound here would give one for
the sphere count. A lower bound on arbitrary fixed inputs
would still require a lift to the mother group.

## The two-step circuits

Start from the [two trees in the mother group](expanding-blocks-of-first-return-pairings.md#reading-a-normal-presentation-from-any-two-trees).
After the initial tree pairings there are $g$ raw pairs of stars
and at most $g$ circuits of at most three turns. Retain the
original directed arrows as distinct ports even when splicing
known turns. Every erasure sets letters equal to one in the
presentation, so every remaining presentation is trivial.
By the component lemma in that proof, the graph of the visible
links has exactly the components of the graph on the remaining
raw pairs joined by co-occurrence. One can work on each visible
component separately. No star of a remaining pair is empty.

At any stage first consider the true circuits, known to the
encoder. Form a graph $D$ on stars, including isolated vertices,
using the links in circuits of length two. For a link from tail
$x$ to head $y$, the other link goes from $j y$ to $j x$.
Thus $j$ sends $D$ to itself reversing the directed links and
the local cyclic orders, and exchanging head and tail types.
One paired port therefore forces the action of $j$ on a whole
component and its image. Indeed on a star it determines the
whole reversal. Across any link of $D$ the other port image is
then forced by the reversed link.

Quotient the vertices by their star pairs, and call the
components of the quotient graph classes. A class lifts either
to one component preserved by $j$ or two components exchanged
by $j$. To see this, the image of a component and its mate
already contains all the endpoints of any quotient edge meeting
it. In the first case call the class self-paired. In the second,
each raw pair has one star on each side.

Suppose for now there is no singleton circuit and no self-paired
class. Orient each class by distinguishing its two sides. Give
each of its raw pairs the direction from the first to the second.
The two turns of every two-step circuit cross between the sides
in opposite directions, since each link stays on one side.
Its equation therefore identifies the two letters, also when
they coincide. These equations simply identify all raw letters
in each class. The remaining triple words normally generate the
free group on the classes, by taking this quotient. In
particular each class occurs in some triple. Each of its two
components has a port of that triple.

### Merging the lists on a terminal component

When the encoder elects to count the component at this stage,
mark the links of $D$. In each component of $D$ mark a root
port on a triple link, with the roots in exchanged components
corresponding under $j$. Give one bit per component for its side.
Order all its ports by the following exploration. Start at the
root, list its whole star from this port, and queue the opposite
ends of the incident $D$ links in the order encountered.
Process the queue in order, skipping previously visited stars.
At every new star start from the queued port. Use the given
cyclic order on the first side and its reverse on the second.
The procedure ignores link directions when exploring.
By induction $j$ carries the entire first enumeration to the
second in order.

Keep only triple ports in each enumeration and reverse the
resulting list on the second side. Regard these lists as cyclic,
one merged star per component of $D$. The actual identification
is now a cyclic reversal. Its triple permutation and its words
are precisely the ones required above. From it, the original
identification is recovered throughout $D$ by propagation.
In particular the many positions inside one merged star do not
require a permutation to be given.

## Scheduling the deletions

We give the schedule first on the true data. The next section
shows that the schedule itself can be read at the stated cost.
An erasure of a set of pairs is performed simultaneously, with
all their turns spliced. Always work first on the visible
component with smallest remaining port in a fixed order.

A free deletion can use any nonempty set of raw pairs certified
by some current one- or two-step circuits as follows. Use only
circuits internal to the set, and require their links to connect
**all the individual stars** of that set in one graph. A
singleton circuit certifies its own pair. A self-paired class
is certified by the links of its two-step circuits. Use a free
deletion whenever possible, choosing one with smallest possible
minimum star. Ties may be decided arbitrarily by the encoder.

Otherwise take the $r$ classes of the current component, with
$R$ raw pairs in total. There is no singleton or self-paired
class. The graph on classes joined by triple words is connected
by the component lemma and the definition of classes.

* If $R>r^2$, give one representative raw pair for every
  class and finish this component.
* Otherwise, if (1) fails, choose a witnessing set of $s$
  classes, give one representative for each of the $z$ classes
  in its external boundary, and erase all those boundary classes.
* In the remaining case use the merged lists and the count
  $T_\epsilon(t,r)$ on this component, where $t$ is its number
  of triple words. This finishes the component.

After a boundary erasure, the two-step links within every
surviving class remain. Classes may coalesce as other words
shorten. They cannot split. Moreover classes on the chosen side
cannot coalesce with ones in the exterior. All new adjacencies
and identifications arise inside the old words after dropping
erased letters. Hence every descendant of the chosen side has
at most $s$ classes. Free deletions do not invalidate this
assertion. Indeed the free rule could remove a proper subset
of a class. In that event it is convenient to **always extend
a free deletion to its whole class**. This is a free certificate
as well, since along any two-step link in the quotient both
stars of the next pair attach to the two already reached.
A connected certificate using only one- and two-step words
cannot involve two different classes. We use this whole-class
convention throughout.

## How the receiver knows when a deletion is available

A naive schedule could charge for the address of each free
deletion. Instead use the following bitmaps on the original
arrows. A current link is a directed path of original arrows
joined by turns at already erased pairs.

For a free class mark the original arrows of its certifying
circuits. Include enough two-step circuits to reach the whole
class. On each of these original walks mark ends next to a
surviving turn as local and all bypassed ends as external.
A marked walk has one or two local turns. All of them disappear
in this deletion, so the same walk is never marked again.
Mark one representative pair of stars in the class and one
corresponding port on each. These markings require boundedly
many bits per original port.

On these marked walks use the graph of the
[local-pairing decoder](local-pairings-from-the-first-return-matrix.md#a-graph-that-can-be-read-before-the-pairing).
Retain each arrow, join local ends on the same star, and
bypass external ends only using installed turns. Keep head and
tail ports distinct. Flag which marked walks certify singletons.
A component is closed when it has no waiting external end.
Every intended free class gives one connected component in the
completed marked graph, by its certificate. No two certificates
can meet, since the local stars are disjoint and an external
bypass stays in one original walk. Thus a closed component is
already an entire intended certificate. Its representative
marks give the first paired turn. Propagation on its two-step
links now recovers all its pairs.

More explicitly, ignore certificates already used. At any
intermediate state of the intended schedule, all local stars
of any unused free certificate are still present. If the
certificate is closed, it is a feasible connected free deletion
now. Its stars are a whole current class. Every current two-step
circuit meeting them would persist until their scheduled
deletion if its other pair survived, in which case that pair
would belong to their scheduled class. If the other pair were
erased earlier, that earlier whole-class operation would have
taken them too. Thus no such link goes outside their set.
In the selected visible component take the closed certificate
with least minimum star. Whenever the encoder chooses a free
deletion, its certificate is closed and this rule makes exactly
the same choice. Ties between different certificates are
impossible by disjointness. Conversely a closed certificate
requires a free deletion at this stage. This proves the
scheduling assertion by induction.

For each class to be supplied by a representative in either
of the first two paid cases, mark instead the two-step walks
of a spanning tree of its quotient graph, with the same
local and external convention. This is a different bitmap
from the free certificates. Again the marked walks disappear
at the operation using them. Given the representative
pair with its turn, traverse these marked links from its two
stars, splicing the indicated external steps already available.
Reversed-link propagation recovers the entire class. This
also works for a singleton class requiring no tree links.
A future use of an erased star in a different marked walk
always treats it as external.

## Cost of the record

In addition to the linear bitmaps, give the type of each paid
operation and the number of supplied representatives in unary.
Representatives are pairs of visible stars. Send their two
local ordinals among the $2R$ stars, with a single corresponding
turn per pair marked in advance on original ports. Thus the
first paid case costs $O(r\log(2R))=O(R)$, charged to the raw
pairs removed. In the cut case it costs
$$
       O(z\log(2R))=O(z\log(2r))
          = O_\epsilon\left(\frac{s}{(\log_2(2s))^{1+\epsilon}}\right).
$$
Charge it evenly to one raw pair per class on the chosen side.
At a subsequent charge of any one raw pair the new charging set
has size at most half the previous $s$, since it lies in a
component with at most $s$ classes. The sum of the dyadic costs
per raw pair is bounded.

For a terminal count, mark the two-step links, the roots and
the sides as in the merging procedure. This takes linear total
cost over terminal components since their surviving ports are
disjoint. The receiver knows the merged list, its number $2r$
of stars and the number $3t$ of surviving triple links. Give the
matching by its ordinal on that fixed input using at most
$\lceil\log_2 T_\epsilon(t,r)\rceil$ bits. This finite-set count
does not require an efficient word-group recognition algorithm.
Terminal components use disjoint original circuits. In
particular $\sum t_i\le g$. There are at most $g$ deletions or
terminal counts since each removes at least one raw pair.
These costs give (2).

[Checks of the two-step components, list orders and recovery](verify_trivalent_return_blocks.py)
