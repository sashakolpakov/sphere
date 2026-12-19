# Any word length on one fixed rotation

Fix a rotation $\rho$ and a fixed-point-free link involution $V$ on
$2m$ named ports, where $m\ge1$. Assume
$$
   \langle \rho,V\rangle\text{ is transitive},\qquad
   c(\rho)=2r,\qquad c(\rho)+m+c(V\rho)=2m+2.
$$
The rotation cycles are called stars. Choose an involution $T$ pairing
distinct stars in reverse cyclic order. Use one generator per star pair,
with opposite directions on the two stars. The alternating circuits of
$T,V$ read words by recording the directed $T$ steps.

Let $A(\rho,V)$ count the choices of $T$ for which **the words normally
generate the free group**. There are no prescribed head and tail marks,
lengths, or number of words. A pair common to $V,T$ gives a one-letter
word. All occurrences are retained in reading a word.

Let $B_t$ be the [balanced free-hexagon maximum](fixed-rotation-and-an-exact-free-hexagon-lower-test.md)
on $6t$ ports. Write $I_t$ for the
[strict Hall maximum](indecomposable-return-words-in-the-two-mothers.md).

**Theorem.** For an absolute $C$,
$$
 A(\rho,V)\le C^m
       \max_{\sum_i t_i\le \max(0,m-2r)}
                   \prod_i \max(1,I_{t_i}).                       \tag{1}
$$
The empty product is one. In particular it suffices for a
superexponential lower bound to have unbounded
$\log\max(1,A(\rho,V))/m$ along fixed inputs. Indeed (1) then gives
unbounded $\log\max(1,I_t)/t$ and $I_t\le 288t S_{12t}$. Conversely
$B_t$ is bounded by the maximum of $A(\rho,V)$ for $m=3t,r=t$, so
the existing upper comparison for spheres gives the converse
implication too.

This allows a search directly over pairings of stars, testing one
group. The proof also bounds how many triangles are needed in terms
of $m-2r=c(V\rho)-2$, even with a large number of redundant words.

## Redundant words detected by the second action

Orient the alternating circuits arbitrarily. Mark a port as a head
if the chosen traversal leaves it along $T$, and as a tail otherwise.
Both involutions exchange types. One bit per port is sufficient.
Write products rightmost first and put
$$
              \theta=VT,\qquad R=T\rho,\qquad f=V\rho=\theta R .
$$
The permutation $R$ is a fixed-point-free involution, since $T$
reverses the rotation and exchanges distinct stars. Each word
contributes two cycles of $\theta$, paired by $T$. Let $w=c(\theta)/2$
and let $o$ count the orbits of $\langle\theta,R\rangle$.

The binary incidence matrix $M$ of words against letters has rank $r$
by normal generation. For a binary function $q$ constant on the $o$
orbits, put $z(x)=q(x)+q(Tx)$. This is constant on both cycles of
each word, with equal values on them, since $T\theta T=\theta^{-1}$.
Also $q(Tx)=q(\rho^{-1}x)$, so $z$ sums to zero on every star. Each
occurrence of a letter has one port on each of its stars. Thus the word
values of $z$ belong to $\ker M^{\mathsf T}$. The kernel of $q\mapsto z$
consists of global constants, by transitivity of $\rho,V$. Consequently
$w-r\ge o-1$. The cycle inequality
$$
         2w+m+(m+2-2r)=c(\theta)+c(R)+c(\theta R)\le 2m+2o
$$
gives equality. Every component of the second rotation system $(f,R)$
is plane.

On the $o$ components draw an edge for each word, between the components
containing its two cycles. This multigraph is connected because adjoining
$T$ to $\theta,R$ recovers $\rho,V$ as well. Remove the $o-1$ words
on any spanning tree. The remaining $r$ words have exactly the same
normal closure.

For the last assertion label the directed step $x\to Rx$ by the letter
for crossing from the star of $x$ to its mate. The reverse label is
its inverse. The walks around $fR=\theta$ therefore give the two
directions of the words, with concatenation in traversal order. On a
connected plane rotation with group labels on edges, triviality around
all faces but one implies triviality around the last. To see this,
change labels by vertex potentials so a chosen spanning tree has
identity labels. This only conjugates each face word. The complementary
edges form a tree on the faces. Indeed the boundary of a proper
nonempty subset of faces is nonempty by connectivity and has even
degree at every vertex, so it cannot be contained in the primal tree.
The complementary edge count is the number of faces minus one by the
plane equality. Peel leaves toward the omitted face to force identity
on every complementary edge. Apply this in the group modulo the
retained words, peeling the tree of components toward a root. At each
leaf just one face is unverified and verifying it supplies both
directions of its word. This proves the assertion over arbitrary
groups.

## Removing singletons

Mark the links of the deleted words and delete them from the rotations.
Every star survives because each letter must occur in the retained
words. The cyclic reversal restricts on the remaining ports. The
binary matrix is now square invertible. Work with all components
of the visible rotation and links together.

For a singleton word set its letter to one and erase the entire pair
of stars, splicing links at their paired ports. This is an exact
elimination. The binary matrix stays square invertible by expansion
along the singleton row. In particular no other word disappears and
no remaining letter is absent. The rotations stay plane by the
[singleton splice lemma](fixed-rotation-and-an-exact-free-hexagon-lower-test.md#cost-of-splicing-two-matched-stars).
In the current system each letter pair lies in a single visible
component. Indeed assigning arbitrary bits to components and taking
differences across the paired stars gives a binary character, by
telescoping around the words. Full column rank forces all such
differences to be zero.

A bitmap suffices for the whole sequence. In the system just after
the tree deletion, mark both ports of the turn that will survive
in each designated singleton word. No original word receives more
than one marked turn, since a word disappears when used. Starting
at an unresolved mark follow the link, then alternate installed turns
and links until the first uninstalled turn. If its port is marked,
it must be the other end of that same designated turn. This follows
by staying on one original alternating circuit. Install the entire
cyclic reversal determined by that one correspondence. Choose the
first successful scan in a deterministic order and repeat. The
earliest uninstalled letter in the intended order always gives a
successful scan. Thus the decoder needs no addresses or deletion
order. Splicing the installed turns yields the same remaining links
regardless of the order.

Track $m'-2r'+b$ on the current system, where $m'$ counts links,
$r'$ counts letters and $b$ counts nonempty visible components.
Initially this is $m-2r+1$. The tree deletion cannot increase it,
since each link deletion increases $b$ by at most one and no star
disappears. At a singleton letter of degree $k$, the link count
drops by $k$ and the letter count by one. The affected component
leaves at most $k-1$ components. In fact every remaining piece of
it meets a spliced link, by its former connectivity, and at most
$k-1$ links pass through the other $k-1$ erased turns. This includes
$k=1$, which removes an entire component. The tracked quantity
does not increase.

## Contracting binary words and splitting longer words

After the singleton erasures there are only words of length at least
two. The two-letter rows form a forest on letters by binary independence.
Their two links per word form two trees of stars over each such tree
of letters, with the two trees exchanged by $T$. This follows by
growing a tree one new letter at a time. Mark the links of the binary
words and contract them all on stars by splicing their rotations.
This gives the [paired contraction](fixed-rotation-and-an-exact-free-hexagon-lower-test.md#erasing-and-merging-classes),
identifying the letters up to inversion. Each tree has at least one
remaining occurrence, by full rank. Contracting both links costs
two links and one letter, preserving $m'-2r'$ and preserving each
plane component. The contractions need only the link bitmap.
A surviving paired port on a merged star determines the old reversal
there, and the crossed copies of each contracted link propagate it
throughout the two trees.

Every remaining word has length $d\ge3$. Triangulate its cyclic list
as a polygon. For each diagonal introduce one new letter, reading it
with opposite signs in the two triangles. Each new letter occurs twice.
Eliminating along the tree of triangles recovers the original word.
At the level of the visible rotation, each of the two stars of a new
letter has degree two. They subdivide the old links at the two polygon
corners of the diagonal. More explicitly, at a corner the successive
triangles there join the two old sides by a path through the intervening
diagonal ends. Traversing from one triangle to the next passes from
the exit of a diagonal to the entry of its inverse, at the same star.
These paths are the old links with two-port stars inserted. They keep
the plane equality and the components unchanged.

Consequently the receiver only needs the number of inserted stars
on each current link and the local head and tail bits. The total number
of insertions is $2\sum(d-3)$, at most $2m$, so unary lists and bitmaps
cost $O(m)$ bits. Old ports retain their names. Pairing the new stars
is part of the triangular problem.

At the stage just before triangulation the number of letters equals
the number of words. The number of triangles is therefore
$$
                  \sum(d-2)=m'-2r'\le m-2r+1-b.
$$
If any are needed, $b\ge1$. If there are none, the record already
recovers the full pairing. In the triangular system, the binary
matrix is again square invertible. Letter pairs lie in single visible
components by the component-bit argument above. Every component thus
has equally many letters and words, by full rank of the whole block
matrix. Its words normally generate, since its presentation is a
quotient of the full presentation. Apply $B_t$ on the individual
named components.

Restrict each triangular answer to old ports. Undo the binary
contractions by propagation, and add the known singleton pairings.
Finally one known corresponding port per original star recovers
the entire reversal before tree deletion. All bitmaps and unary
lists, including the head and tail choices, have linear total cost.
This proves (1) first with $B_t$ in place of $I_t$. Applying the
strict Hall comparison on each factor gives (1) as written.

## An exact lower multiplier for inserting two-port stars

Subdivide each old link $e$ with a prescribed number $s_e\ge0$ of
new two-port stars. Assume for this count that the pairing respects
old and new stars separately. This is automatic if no old star has
degree two. For each old alternating circuit $W$ let $b_W$ be the
sum of $s_e$ along that circuit. With
$$
       D(2j)=\frac{1}{j+1}\binom{2j}{j},\qquad D(2j+1)=0,
$$
the number of passing pairings over a given old pairing $T$ is
$$
       \mathbf 1_{\text{old words normally generate}}\;
                  \prod_W D(b_W).                                \tag{2}
$$
In particular, adding $2j$ stars on one fixed link gives a factor
of at least $D(2j)$ for the full count. Choices can also pair slots
on different links of the same hidden word. Every even insertion
preserves $m-2r$. For example, with one new pair of slots on each of
$k$ links belonging to a single word, (2) gives $D(2k)$ choices
across the whole circuit.

To prove (2), start with the old circuits with the extra stars still
serving as subdivisions. In each circuit pair its slots by any
noncrossing matching. For each pair cut the circuit at the two
slots and reconnect by the two turns of that new letter so as to
obtain two circuits. This specifies one of the two possible
bijections on the paired two-port stars. Noncrossing ensures every
subsequent pair still lies on one circuit. The two new words contain
the fresh letter once each. Orienting them along the old traversal
gives opposite signs. Eliminating the new letter gives the old word
up to cyclic shift, even if one of the two intervening paths has no
old turn. Hence all choices preserve the group. The number of
noncrossing matchings of $2j$ cyclic positions is $D(2j)$ by the
recursion at the first position.

Conversely take a passing enlarged pairing. On its words draw one
edge for each inserted letter between the two words in which its
turns occur. The corresponding binary columns must be independent,
so this graph is a forest without loops. Suppress both two-port
stars of any one new letter by joining the two link segments at
each star. Its two distinct words merge and the forest contracts
that edge. This eliminates the letter exactly, since its two
occurrences were in distinct words and one can invert either word
before substitution. No alternating component disappears under
these suppressions. The intervening links through suppressed sites
are subpaths of the original subdivided links and cannot close up
without a remaining turn. Repeating until the old words are reached
shows that the reverse process was a sequence of splits. Every
new letter therefore belonged to a single original circuit and
the matching there was noncrossing, since the first split separates
the two complementary intervals. This proves (2).

The same formula counts **all** pairings when every two-port star is
first suppressed. In a connected input with at least one other star the
two-port stars then form paths on the remaining links. Sum (2) over
all pairings of the remaining stars, as an old star cannot be paired
with a new one. If every star has degree two, the graph is one cycle
of $2r$ stars, including the double edge case. In that case the count
is $D(2r)$. Start with the one circular list of slots and no letters.
The same split proof works, allowing the last merged word to be the
empty word. For the converse the graph on final words joined by
letters is connected in this case, since consecutive link segments on the original
circle belong to the two words containing the two turns of the
letter at their common slot. It is again a forest, hence merges back to one
empty word.

[Permutation and word checks](verify_any_word_length.py)
