# Fresh support and relays in the two-gap decoder

Use the [single-use shuffle](two-gap-products-at-a-shuffle-in-the-free-mother.md)
on an ordered full binary tree of $n$ leaves. A leaf supplies two
consecutive values. At node $v$ choose $k_v$ previously uncut leaves
in each child and split their pairs to form the order
$L_0H_0\cdots L_k H_k$, where $k=k_v$. Write $H$ for the maximum
number of internal ancestors of a leaf, setting $H=1$ for $n=1$.

The two words of each cut, in any common measuring basis, are
$$
 (D_{2j},C_{2j})=(d_j,g_j),\qquad
 (D_{2j+1},C_{2j+1})=(h_j,c_j)\quad(0\le j<k).
$$
Here $d_j$ is the ordered product of input $D$ gaps inside $H_j$,
and $c_j$ is the ordered product of input $C$ gaps inside $L_{j+1}$.
Within runs the gaps pass unchanged. The root has trivial input.
In particular each $d_j$ uses only $h$ from strict ancestors and each
$c_j$ uses only $g$ from strict ancestors. Put
$$
 B=\sum_{v,s}(|D_s|+|C_s|).
$$
This omits the prefix and uncut-leaf costs of the two-gap price.

## A support bound

At $v$ take the binary parity rows of its $k$ words $h_j$, deleting
all columns for letters occurring with **either sign** in any $h$
word of a strict ancestor. Let $r^D_v$ be their rank. Take $r^C_v$
in the same way using $g$. Define
$$
 \Delta=\sum_v(2k_v-r^D_v-r^C_v).
$$
For an absolute $K$, the number of orders admitting $B\le b$,
$H\le a$ and $\Delta\le e$ is at most
$$
                    K^{n+b}\min(a^e,e!).                         \tag{1}
$$
The tree, cuts and basis may all vary. In particular full fresh ranks
give an exponential bound without any bound on the individual word
lengths. Below we allow **earlier** occurrences of the same letter to
help in finding a cut, and in some cases remove the whole deficit.

## Lists and registrations

Use the [two global lists](cancelling-two-gap-lists-in-an-arbitrary-free-basis.md#two-global-lists).
Each cut has two occurrences of a slot, one at its leaf and one at
the boundary of its owner $v$. Read the tree in order left subtree,
boundary, right subtree. At a cut leaf read its two words in their
respective lists. Uncut leaves supply nothing. At the boundary read
the literal inverse words in reverse slot order, giving
$$
       (d_0h_0\cdots d_{k-1}h_{k-1})^{-1},\qquad
       (g_0c_0\cdots g_{k-1}c_{k-1})^{-1}.
$$
Keep every slot, including empty words. A registration identifies
the two occurrences and pairs corresponding token positions in
**reverse** order within each word.

Both lists represent one. Indeed each subtree gives the product of
its input gaps in time order. In $D$ the boundary cancels the start
of the right child's product up to the final run $H_k$, and the left
child already interleaves its runs with the $d_j$. In $C$ it cancels
the end of the left product after $L_0$, and the right child
interleaves its runs with the $c_j$. The input switch gaps are trivial.
This proves the assertion by induction from the leaves.

In each list take a noncrossing perfect matching of inverse letters
by free cancellation. Save these matchings as parentheses, with the
tree, $k$ values, leaf cut flags and slot lengths at both occurrences.
This takes $O(n+B)$ bits by unary lengths since $2\sum k_v\le n$.
The registration and the letters are still unknown.

## A more general rank test

Fix preorder, with parents first. Give each token a colour, constant
along both the list matchings and the true registrations. Thus the
alternating circuits of these two matchings can be coloured separately.
Allow a blank colour that will be ignored. Assign each other colour
a home node. At each occurrence of a slot of $u$ do the following.

* Mark tokens whose colour has home $u$.
* Pair off tokens whose colour has home strictly later than $u$,
  each with another of the same colour. Call these pairs relays.
* Skip all other tokens.

For now require relays inside each slot occurrence. To describe them,
one may choose either direction on each of the two words and any
interleaving respecting those directions. At a closing token let $i$
be the rank of its mate among the open tokens, newest first. Put
$J=\sum\lfloor\log_2 i\rfloor$ over closings at both occurrences.
Noncrossing relays give $J=0$. Directions, interleaving, token types
and ranks cost $O(n+B+J)$ bits, using the binary expansion of $i$
with a unary length. No colours, homes or signs are sent.

For each $v$ take one binary row per slot $s$ of $v$. Count colours
of home $v$ modulo two across **both** words of the slot, using one
occurrence. Let $r_v$ be the rank and set
$\Delta=\sum_v(2k_v-r_v)$. Then (1) holds with $B+J$ in place of $B$.

### Reading a node

Work in reverse preorder. Keep a live matching on the tokens of
all remaining owners, initially the two list matchings. Every live
link preserves colour. To find the slots of $v$, start from its known
boundary slots. From any marked token follow its live link. If it
ends at a relay follow the relay and take another live link, repeating
until reaching a mark. The colour has home $v$. Every live occurrence
of this colour is at $v$ or an earlier owner, so the path can only end
at another mark of $v$. The paths pair all marks of $v$ since the two
matchings give degree two at internal tokens and degree one at the
ends. These relays are temporary.

Regard each slot occurrence of $v$ as a vertex, joining the two
vertices of each path. From a reached vertex explore all its marks.
This recovers every component meeting the boundary, using only the
record. A component missing the boundary consists of leaf slots only,
possibly a single isolate. The sum of its binary rows is zero since
every mark is paired inside the component with the same colour. Such
components use disjoint nonempty sets of row indices, giving linearly
independent kernel vectors. Thus at most $2k_v-r_v$ additional starting leaves suffice.

Flag one seed leaf for each missing component. Give its owner by the
index among its internal ancestors. Alternatively give the seed counts
at all owners in unary, then the permutation of the flagged leaves in
owner order. Flags and counts cost $O(n)$ bits and the remaining
choice has at most $\min(a^e,e!)$ possibilities using the cheaper
rule. The decoder starts from the boundary and the indicated seeds.

The resulting **set** of leaf slots suffices. The child orders have
already been recovered. In each child the selected pairs are still
adjacent. Read them in that child's order to obtain the even or odd
boundary indices in increasing order. This recovers the registration
and the interleaving, also for $k=0$. Remove the slots of $v$ by
superimposing their registration links on the live matching. Discard
closed circuits and join the two surviving ends of each path. These
links preserve colour, as required for the next stage. This proves
the general bound.

### Specialization to fresh support

For the proof one can rename each unsigned measuring letter separately
in $D$ and $C$. Along a branch in $D$ name it by its first node of
use in $h$, retaining the original letter as a second coordinate.
Do the same in $C$ with $g$. Incomparable first uses now have disjoint
names. Every $d_j$ uses names already assigned on its branch, since
the old gap words use only ancestor $h$. The renaming is consistent
on the whole ancestor chain and preserves all the product identities
and lengths. The same holds for $c_j$. Thus the renamed lists still
cancel and one can choose the list matchings **after** renaming.

Use the new names as colours with home the first node of use. No
relays are needed. At each owner the parity matrix is the direct
sum of the two fresh matrices in (1), proving that bound.

## Using older slots

For each unsigned letter one may instead take as home the first
node with an odd count in some slot, leaving letters with no such
node blank. Every earlier slot has an even number, so the relays
exist. Whenever the subword of later colours reduces to the empty
word by deleting adjacent equal pairs, they can be noncrossing.
This test ignores signs and may combine the two lists.

For example, start with $r$ leaves concatenated in numerical order.
Attach $r$ more leaves successively as right children along a chain.
At each attachment cut the right pair and one of the initial pairs.
Read the chain from the root down, with indices $1,\ldots,r$, cutting
the initial pairs in increasing numerical order in this direction.
Then $d_i=c_i=1$. Indeed $H_0$ is a singleton and all inherited
nontrivial low gaps precede the currently selected pair, outside
$L_1$. In fresh independent letters take
$$
 h_i=t_{i+1}t_i t_{i+1}^{-1}\ (i<r),\qquad
 h_r=t_r,\qquad g_i=y_i .
$$
This is a basis by solving backwards, and the full price is linear
using independent unit $p_0$ at each node. The strict support deficit
is $r-1$, since for $i>1$ the letter $t_i$ already occurred above.
With home $i$ for $t_i$ its two occurrences one node earlier relay
to each other. Now $J=\Delta=0$.

## Relays across slots

One can even pair tokens in **different** slots whenever both owners
are strictly earlier than their common home. Give the relay ranks in
a single traversal of the slot occurrences, with their chosen local
orders as before. The same bound holds with the resulting $J$.
For each colour with home $v$, all its relay pairs are intact at
the stage of $v$. Broken pairs of other colours cannot be reached
from a mark of $v$. The permanent removal still uses only the true
registration links.

In this version full rank is always possible at some relay cost.
Take the matrix of all slot rows on the alternating circuits, one
column per circuit. Mapping each circuit to its unsigned letter
takes these rows to $[D_s]+[C_s]$ over $\mathbb F_2$. These latter
rows are independent by the triangular introduction of $g_j,h_j$
and independence is preserved by a free basis change. Pick a
nonsingular square minor on all rows. Expanding its determinant by
the row blocks of owners gives a partition of the chosen columns
into blocks of sizes $2k_v$ with every corresponding diagonal minor
nonsingular. Give those circuits home $v$ and leave the rest blank.
Every earlier token can at least relay to its registration mate.
Thus the orders with $B\le b$ admitting such a full-rank witness
with $J=O(n+b)$ have count at most exponential in $n+b$. The
argument gives no uniform linear estimate on this relay cost.

[Checks of fresh ranks, temporary relays and decoding without names](verify_fresh_support_relays.py)
