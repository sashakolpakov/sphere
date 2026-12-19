# Cubic splitting on a fixed free-hexagon rotation

In the [fixed free-hexagon problem](fixed-rotation-and-an-exact-free-hexagon-lower-test.md)
assume $r=t\ge 1$. Keep the two named permutations $\rho,V$ and the
head and tail marks fixed. Write $B_t$ for the maximum count on
such an input and $B^{(3)}_t$ for the same maximum when every
$\rho$-cycle has size three.

**Theorem.** For an absolute $C$,
$$
              B_t\ \le\ C^t\max_{0\le a<2t} B^{(3)}_{t+3a}.       \tag{1}
$$
By the fixed-rotation comparison this gives
$$
 \frac{B^{(3)}_t}{288t}\le S_{12t},\qquad
 S_N\le \exp(O(N))\max_{\sum_j u_j\le 7(N+1)}
                    \prod_j \max(1,B^{(3)}_{u_j}).
$$
The operation preserves the group. It also preserves the number of
components and the permutation genus of the given rotation with its
link involution. It needs only a perfect matching on occurrences
between letters and triangular words. Repeated occurrences, links
on one star, and letters of degree one are allowed.

The size bound parallels
[the transfer for cubic letters and variable word lengths](three-occurrences-on-both-sides-in-at-most-seven-times-the-size.md).
Here the **input rotation with its link involution** for the cubic
problem can be specified by $O(t)$ bits over the old fixed input,
before supplying the new unknown pairing. The old ports survive
individually and the new pairing restricts to the old one on them.
This gives an inequality of fixed-input maxima. The reduction does
not establish the exponential estimate for the cubic maximum itself.

## Ports and a balanced set of links

Use rightmost-first permutations. The $6t$ ports of the old input have
a rotation $\rho$ and a link involution $V$ exchanging tails and heads.
The stars are the cycles of $\rho$. The unknown involution $T$ pairs
different stars, reverses their rotations, and exchanges heads and
tails. Traversing $T$ from a head to a tail is an occurrence of the
letter on that pair of stars. Following $V$ then reaches the next
head. Three such steps make each word. The degree $k$ of a letter
is the length of either star, counting occurrences with multiplicity.

For each letter call one star shore 1 and its mate shore 0. A positive
occurrence enters at 0 and exits at 1. Use the order at 1 as the
reference order on occurrences, so the order at 0 is its reverse.

Normal generation gives a nonsingular signed exponent matrix, since
the number of words and letters is the same. Select one actual
occurrence per letter and per word by any nonzero determinant term.
Mark **both ports** of every selected occurrence. Each word has two
links from an unselected occurrence to the selected one, using the
two different ports of the latter. Direct these two links toward the
selected occurrence for the following calculation, ignoring their
head and tail marks. Each unselected occurrence supplies exactly one
such link.

On the letters these $2t$ arcs give outdegree $k-1$ and indegree two
at a letter of degree $k$. Erase directed cycles, including loops,
until the remaining arcs are acyclic. There is at least one cycle
initially since every vertex has positive indegree. If $a$ arcs
remain, $a<2t$. At a letter with $d$ remaining incoming arcs, the
number of outgoing arcs is
$$
                              k+d-3 .                             \tag{2}
$$
Only this equality will be needed. In particular one may also keep
the original $2t$ arcs if the strict saving is unnecessary. If all
letters are already cubic, cycle deletion removes every arc.

## Splitting one letter

Around a letter take a polygon with one side per occurrence in
reference order. For every remaining incoming arc insert one extra
side called a slot next to the selected occurrence. It is active on
the shore at which the arc arrives and inactive on the other shore.
Use the following precise rule for the insertion.

* At the outgoing end of a retained arc take the gap immediately
  **before** its occurrence in reference order. In the local rotation
  this is before the port on shore 1 and after it on shore 0.
* At the receiving end of that link use the opposite local choice,
  after for before and before for after. Thus in the receiver's
  reference order put the slot after the selected occurrence if
  the two ends of the link have the same shore bit, and before it
  otherwise.

Two slots on the same side of the selected occurrence can be inserted
consecutively in either order. On a given shore at most one slot is
active. With a single old port the two ends of its gap are still
distinguished by the rule.

The enlarged polygon has $m=k+d\ge3$ sides. In this polygon demand
the corner immediately before each **outgoing** occurrence in reference
order, so if a slot has been inserted in the gap, take the corner
next to the old occurrence. There are exactly $m-3$ distinct demanded
corners by (2).

**Polygon lemma.** There is a triangulation with a bijection between
the demanded corners and the diagonals such that each diagonal meets
its assigned corner.

If there is any demand, find a non-demanded corner immediately after
a demanded one. Cut off the triangle at the non-demanded corner and
assign its new diagonal to the preceding demanded corner. Remove the
cut corner and clear that demand. The smaller polygon again has
exactly three non-demanded corners. Continue to a triangle.

Use one copy of the letter per triangle. At both stars use the same
subdivision with opposite cyclic orders. Each side of a triangle is
one position of the corresponding copy. An old side keeps its old
occurrence with its sign. A slot will receive one occurrence in a
new word. A diagonal gives one position on each of its two incident
copies. The graph of the copies and diagonals is a tree, so one
equality per diagonal would identify all copies of the old letter.
We implement these equalities together with the slots.

## Three new triangular words per retained link

Take a retained arc. Its source gives a diagonal with assigned corner
$u$ and its target gives a slot on a copy $y$. Write $X,Z$ for the
copies on the two sides of the diagonal, ordered so that in the
reference boundary orders of the triangles the diagonal starts at
$u$ on $X$ and ends at $u$ on $Z$. The active shore of the diagonal
is the shore of the outgoing port. Choose $\epsilon$ so that
$X^\epsilon$ exits there and choose $\delta$ so that $y^\delta$
exits on the active shore of the slot.

For fresh letters $A,B$ add the three cyclic words
$$
              X^\epsilon A Z^{-\epsilon},\qquad
              y^\delta A B,\qquad A B B^{-1}.                    \tag{3}
$$
Use the two diagonal positions for $X,Z$ and the slot for $y$.
The third word forces $A=1$, the second then gives $B=y^{-\delta}$
and the first identifies $X=Z$. These are reversible eliminations.
After all such eliminations, contracting the trees of copies gives
exactly the original presentation. The old words have remained
triangular throughout.

Every copy occurs three times since its triangle has three sides.
$A$ and $B$ each occur three times, including both occurrences of
$B$ in the last word. There are $t+a$ copies and $2a$ other letters,
and $t+3a$ words. Mark all ports as heads or tails from the words.

## Verification of the rotation

Subscripts on $A,B$ denote shores. Without (3) a diagonal would
give a direct link between the corresponding copies on each shore.
On the inactive shore that direct link remains. On the active shore
(3) replaces the direct link by the path
$$
               X\;-\;A_0\;-\;B_0\;-\;A_1\;-\;Z
$$
with a second parallel link between $B_0,A_1$. It also links the
active slot at $y$ to $A_0$ and links the inactive slot to $B_1$,
which has a loop. This list follows by joining each exit in (3) to
the next entry, including the last to the first.

Here are the cyclic orders. At $A_0$ expose the edge for the active
slot into the assigned polygon corner. More explicitly call the three
occurrences of $A$ in (3) $\alpha,\beta,\gamma$ in word order. On
$A_0$ use $(\alpha,\beta,\gamma)$ for active shore 1 and its reverse
for active shore 0. This places $\beta$ between the branch from $X$
and the branch to $Z$ in reference order. Use the opposite order at
$A_1$. At $B_0$ give the two parallel links opposite orders relative
to their third branches at $B_0$ and $A_1$, so they bound a two-step
face. Give $B_1$ the reverse order to $B_0$. Its loop bounds a
one-step face in either order.

To check the face cycles, first omit slot attachments, keeping their
insertion positions. The trees of copies contract back to the old
stars in the old rotations. Subdividing a tree link preserves the
permutation genus, as does duplicating a link to bound a two-step
face. An inactive slot attachment adds a leaf with a loop and also
preserves the genus. Equivalently insert all inactive attachments
last.

It remains to check that the active attachments split faces, even
when several lie on one old face. A corner of a polygon lists the
triangle sides and intervening diagonals encountered around that
corner. In the expanded rotation this is exactly the face interval
between the two consecutive boundary sides at the corner, as is
seen by contracting the intervening tree links. Starting from the
insertion position at $A_0$, follow the assigned corner toward the
source port, then the retained old link, then the receiving corner to
the active slot. This is one continuous face interval. Indeed the
successor in $\rho V$ across a link uses the gap before its first
end and the gap after its second, or the reverse choices on its
other side. This is precisely the slot rule above.

These intervals use distinct old links. At the sending stars each
interval uses only its assigned corner, ending at the corresponding
old port. Different demanded corners are distinct, even before
restricting to one shore. At a receiving star the interval from the
selected port to its active slot passes no other active slot. It
also passes no assigned diagonal attachment. The intervening
corners end at a slot or the selected port in reference order,
whereas a demanded corner ends at an unselected old port. Inactive
slots can be ignored for this check. Hence the intervals have no
interlacing attachment positions and every added link splits a
face. The argument uses port occurrences, including when an old
link is a loop or a face visits one star several times.

Thus the component count and
$$
 o+\tfrac12\big(|\Omega|/2-c(\rho)-c(\rho V)\big)
$$
are unchanged, with $o$ the joint orbit count and $\Omega$ the port
set at the respective stage. Connectivity follows also by contracting
the subdivided trees and removing the pendant additions. In particular
the enlarged input satisfies the required plane equality.

## Constructing the visible input before knowing the pairing

The following data take $O(t)$ bits on the old named input.

1. Mark the selected ports, one reference shore per star pair, and
   the retained directed links. Each star now reads its own reference
   order starting at the marked port, reversing its local order on
   shore 0. Give its slot positions with active bits and mark the
   outgoing occurrences on **both** stars. These latter marks supply
   the demanded corners on the shore where the outgoing link itself
   is absent. There are at most two slots on each star.
2. Apply the polygon lemma separately on each star, with ties fixed
   by the reference order starting at the old selected port. This
   gives the same choices on corresponding stars. The record does
   not name those correspondences. A diagonal is active on a star
   exactly when the assigned occurrence has a retained outgoing
   link at that star.
3. Draw the direct links on inactive diagonals. On an active diagonal
   introduce its three local stars $A_0,B_0,A_1$ and the subdivided
   path with parallel links described above. The retained outgoing
   link itself locates the receiving star. Its one active slot
   supplies the other end of the link at $A_0$. Put a new leaf with
   a loop at every inactive slot. These are precisely the stars
   $B_1$. There is no need to know which $B_0$ goes with such a leaf.
   Retain the old links on the corresponding old ports.
4. Specify the cyclic orders and the head and tail bits locally on
   the new stars. Their degrees are three and their number is $O(t)$.
   All new names can be given in a deterministic order over old
   star names, subdivisions and local roles.

The pairing of the enlarged action is now the only remaining datum.
It pairs corresponding copy stars and matches the occurrences from
(3) across $A$ and $B$ as usual. Its restriction to the named old
ports gives $T$ exactly. In particular no assignment of leaf stars
to the other fresh stars has been charged to the visible input.
Grouping by the record above and applying the cubic maximum proves
(1).

[Executable checks](verify_cubic_rotation_split.py) construct the
turns from (3), reconstruct the visible link involution separately
using only the markings, and compare the face charges, components,
old ports and word substitutions. They test both the full set of
arcs and the version after removing cycles.
