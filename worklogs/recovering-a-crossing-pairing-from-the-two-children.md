# Recovering a crossing pairing from the two children

Use the [fixed coefficient problem](fixed-rotation-and-an-exact-free-hexagon-lower-test.md)
in $\Lambda=S_3*C_2$ with $t$ triangular relators on $t$ letters.
The [cubic reduction](cubic-splitting-on-a-fixed-free-hexagon-rotation.md)
allows us to work in $S_3*_{C_2}S_3$ if desired. Fix the link
involution $V$, the star rotation $\rho$ and the head and tail
marks on $6t$ ports. Count the unknown pairing $T$. We only
need invertibility of the binary word matrix $M$. The same
argument permits words of lengths one through three.

## One cut

Divide the $2t$ stars into two sets. Let $b$ links of $V$ run
between the sets. Suppose all pairings of stars within each set
are given, including their shifts. Then the remaining possibilities
for $T$ number at most
$$
                              (3t)^{2b}.                         \tag{1}
$$
This counts all compatible completions on the named input.

Indeed all remaining pairs cross. Erase the known letters by
splicing at their turns. Each surviving word has at most three
links. The number of surviving links changing sides is at most
$b$, since they are disjoint paths through old links and the
bypassed turns preserve sides. Every remaining turn changes sides.
Thus a word of odd length uses a link changing sides.

Specify the image under $T$ of **both ends** of each surviving
link changing sides, at most $3t$ choices per end. A reversal
between paired stars is determined by a single port image. From
a marked link we now see the preceding and following links.
If they both equal the marked link this is a one-turn word.
If they agree with each other but differ from the marked link
this is a two-turn word. Otherwise the only remaining turn
of the three-turn word is determined by closure. Hence every
word using a changing link is fully known.

All other words have length two. On the remaining letters
join the two occurrences in each of those words. Every component
has a letter in a known word since otherwise its indicator
would be a nonzero binary kernel vector. Here we use that
restricting $M$ to the columns of the crossing letters leaves
full column rank. A known turn at one end of a two-step link
forces the turn at the other end, since the other link must run
between their mates in reverse order. Thus the pairing propagates
throughout, proving (1) without giving the two-step words separately.

## A hierarchy of cuts

Fix a full binary tree whose leaves are the stars. A node $U$
denotes its set of leaves. For each internal node use the following
quantities.

* Let $s_U=|U|$. Let $b_U$ count the original $V$ links between
  its two children.
* Let $I_U$ consist of the letters whose two stars lie in $U$.
  Write $W_U\subseteq I_U$ for the letters with one star in each
  child. Each letter belongs to just one $W_U$.
* Let $J_U$ be the words using only $I_U$. Put
  $d_U=|I_U|-|J_U|$ and
  $e_U=\dim\ker M[J_U,W_U]$.

The kernel in the last formula is on the **column** side.
The rows in $J_U$ are independent, supported on $I_U$. Thus
$$
         0\le e_U\le\min(|W_U|,d_U),\qquad d_{\rm root}=0.         \tag{2}
$$
In particular this matrix is determined by the incidence data
even if one discards every sign. The two defects are for the
analysis, and need never be sent to the receiver.

**Theorem.** The logarithm in bits of the number of pairings
satisfying the rank condition and
$$
      \sum_U (b_U+e_U)\log_2(2s_U)\le L
$$
is at most $O(t+L)$. The same holds if the tree is chosen per
pairing from a list of size $2^{O(t)}$ on the named input.

To see the local bound, temporarily keep only the words in $J_U$
and erase all turns of $I_U\setminus W_U$. Form the multigraph
$D_U$ with vertex set $W_U$ and one edge for each word now having
two turns. Include isolated vertices. Give a bit to each component
and put its value on all letters in the component. This subspace
has dimension $c_U$, the number of components. In the image under
$M[J_U,W_U]$ only the words with one or three turns can have a
nonzero coordinate. In such a word an odd number of turns changed
child, so at least one original $V$ link did too. The words use
disjoint links, hence there are at most $b_U$ such coordinates.
It follows that
$$
                           c_U\le b_U+e_U .                       \tag{3}
$$
This is where using the column kernel can improve on the total
deficit. Earlier cuts may make $d_U$ large even when there is no
kernel supported on $W_U$.

### Decoding

Process the tree from the leaves up. For each component of
$D_U$ choose a representative letter. Give its two stars by
ordinals within the children, and flag one corresponding port
on each in a global bitmap. With the number of representatives
in unary, the cost is $O(1+c_U\log(2s_U))$ per node, besides the
bitmap. This requires no partition of the other stars according
to the nodes where they will be decoded.

Select a spanning forest of each $D_U$. Mark the original links
of its two-turn words, designating ends at the two surviving turns
local and all other ends through. A word selected at $U$ has a
turn in $W_U$ and all its turns in $I_U$, so $U$ is the least
node containing all its stars. It cannot be selected at any
other node. Thus all these marks together are linear in $t$.

Start propagation at the representative letters. Whenever a
star is reached, use its local ends on marked links. Follow
the original link and bypass through turns until reaching a
local end at the other star. Every bypass is already known
from a child. The reversed mate link starts at the image of
the known end and can be followed in the same way. The two
new ends specify the missing turn and so the whole reversed
pairing. Each local mark at a reached star belongs to the
forest of this very node because its letter lies in only one
$W_U$. Propagation therefore supplies precisely the intended
component. Repeating on all representatives finishes $W_U$.
Induction proves recovery on the named input and (3) proves
the count.

## A criterion for the unrestricted count

In the cubic mother take a balanced hierarchy for the fixed
graph on stars joined by $V$. The graph has degree three and the
permutation cycle equality, so the planar separator theorem gives
a hierarchy with $b_U=O(\sqrt{s_U})$ and both children of size
at most $\alpha s_U$ for a fixed $\alpha<1$. For instance apply
the [separator construction](binary-cut-expansion-in-the-cubic-mother.md#simultaneous-control-of-size-and-boundary)
to the induced graph at each step. Here only the links between
the two children count. One may directly group the components
after removing a separator, treating its vertices as singletons.
All links crossing the split are incident with that separator.
Choose any such tree deterministically on the fixed input.
Charging each of its $s_U$ stars equally gives
$$
                     \sum_U b_U\log_2(2s_U)=O(t),
$$
since $\log_2(2s_U)/\sqrt{s_U}$ is summable along a geometrically
decreasing branch.

Thus a uniform $O(t)$ bound on
$$
                         \sum_U e_U\log_2(2s_U)                   \tag{4}
$$
for passing pairings gives an exponential upper bound for all
$S_N$. Indeed apply the hierarchy theorem, the cubic splitting
inequality and then the fixed-rotation comparison. In particular
$e_U=O(s_U/(\log(2s_U))^{2+\epsilon})$ at all nodes suffices, by
the same charge. This tests only vectors supported on letters
crossing the two children that vanish on all internal words.

There is a restriction on how (4) can be large. Give a word
the least node $A$ containing all its stars. Give a letter
the unique node $U$ for which it belongs to $W_U$. Call a word
exceptional if one of its links crosses the two children of its
own node $A$. The total weight $\log_2(2s_A)$ of exceptional
words is $O(t)$. Every other word has exactly two occurrences
with letter node $A$. Indeed it must pass between the children
and all such changes must be at turns. There are at most three
turns. Call the remaining occurrence, if any, the third one.

For each $U$ extend a kernel basis defining $e_U$ by zeros on
the other columns. All these vectors are independent because
their supports belong to disjoint $W_U$. Their images under $M$
are still independent. Take a nonsingular minor of these image
columns. Expand its determinant by the groups of columns indexed
by $U$. A nonzero summand allocates $e_U$ distinct rows to each
$U$ with every group square nonsingular. Each allocated word
contains a letter from $W_U$ but lies outside $J_U$, so its node
is a **strict ancestor** of $U$. Exceptional words therefore
account for only $O(t)$ of (4). Each other allocated word has its
third occurrence at a letter with node exactly $U$. Within the
group at $U$ two such rows with the same third letter would be
identical on the chosen columns. Across groups the letter sets
are disjoint, so all the allocated third letters are distinct.

In particular if one charges each distinct third letter just once
by the logarithm of twice the number of stars at its own node,
the resulting sum plus $O(t)$ bounds (4). An unbounded sphere
rate requires this latter sum divided by $t$ to be unbounded
even after the fixed links have been given balanced separators.
The argument does not bound (4) uniformly.

[Checks of the cut ranks and the recovery from marked ports](verify_return_cut_forest.py)
