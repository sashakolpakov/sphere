# One unknown matching against a tree of crossing chords

Use the mother and its subgroup
$$
   \mathcal M=\langle a,b,c,x\mid a^2=b^2=c^2=x^2=1\rangle,
   \qquad \mathcal L=\langle a,b,c\rangle.
$$
Work on a numbered circle of $2m$ names, $m\ge 2$. The four
generators act by fixed-point-free involutions $A,B,C,M$.
Take $A=(0\,1)(2\,3)\cdots$ and $B=(1\,2)(3\,4)\cdots$ cyclically.
For the third coefficient take **any** matching $C$ whose crossing
graph is a tree. Its vertices are the $m$ chords, adjacent when
their ends alternate on the circle.

Each pair of the known matchings forms a Hamiltonian cycle, as proved
below. Write $\epsilon_{AB},\epsilon_{AC},\epsilon_{BC}$ for their
alternating bits. Each is determined up to a global flip. Put
$\sigma=\epsilon_{AB}+\epsilon_{AC}+\epsilon_{BC}$ modulo two.

Here is a test on the **one unknown matching** $M$.

1. $M$ reverses $\sigma$.
2. With $H$ a point stabilizer of $\mathcal M$, normally generate
   $H$ by $H\cap\mathcal L$ and all based first returns of
   $ax,bx,cx$, using every access path. Products act rightmost first.

The second test has a short noncommuting presentation. Orient every
$M$ pair once and give it one free letter. For each of $A,B,C$,
take each alternating circuit with $M$ once. Read the $M$ letters,
with inverse for a backwards passage. Impose the resulting words.
The test says that this group is trivial. Indeed $\mathcal L$ acts
transitively. Pin a tree in the graph of its three generators.
The subgroup $H\cap\mathcal L$ kills all its remaining edges.
Only the $M$ letters survive and the two readings of each alternating
circuit are inverse up to cyclic shift.

Let $J_m$ be the **maximum** number of successful $M$ for a single
$C$. One may optionally require the total number of alternating
circuits with $M$ to be $m+3$, giving a maximum $J_m^*$.
For an absolute $K$,
$$
 \begin{aligned}
 J_m^*&\le K^m S_{m-1},\qquad J_m\le K^m S_{24(m-1)},\\
 S_N&\le K^N\sum_{d=1}^{12N} J^*_{2d+1}.
 \end{aligned}                                                       \tag{1}
$$
Thus a superexponential family in either version suffices, and
a uniform exponential estimate for the smaller version suffices
for an exponential upper bound. Both counts vanish for even $m$.

## Why the coefficient is exactly a tree

In the [one-involution mother](commutator-returns-after-deleting-the-half-turn-forest.md#a-version-with-every-return-at-smaller-index)
collapse the involution pairs to $q=m-1$ vertices, with the
[three turn matchings](binary-rotation-test-for-commutator-returns-with-omissions.md#three-matchings-at-every-pair)
called $A,B,C$ in the order $V,W,D$. Pin a spanning tree in this
graph. Shortening through its edges leaves $2m$ free ends. The
turns on these ends are the three known matchings. The edges outside
the tree give $M$.

Start with one vertex. The turns are the three distinct matchings
on four ends. Growing the tree at a free end replaces that end by
a triangle of three new ends. Each old matching continues to its own
new end and pairs the other two. Consequently the union of any two
matchings stays a Hamiltonian cycle, with one name replaced by
three consecutive names. In the $A,B$ order the old $C$ chord now
ends at the middle name. Its two neighbours are joined by a new
$C$ chord. This adds a leaf to the crossing graph, starting from
two crossing chords.

Conversely in a chord diagram with crossing graph a tree, choose
a leaf chord and a side of it with the fewest intervening names,
minimizing over all leaves and both sides. Its unique neighbour
has one end in this interval. Any other names there must be parts
of whole chords internal to the interval. Such chords can connect
to the outside crossing graph only through that neighbour.
Rooting the tree at the neighbour, an internal chord of greatest
depth would therefore be a leaf with a strictly shorter interval.
Thus there is just one intervening name. Undo this triangle,
removing the leaf chord and preserving the middle name. The
alternating boundary colours on the shortened circle give precisely
the old $A,B$ pairings after identifying the three names. Repeating
down to two chords proves the converse, including the Hamiltonian
claim. Every such $C$ can therefore be expanded to a tree on $q$
four-ended vertices.

The number of these numbered diagrams is at most exponential in
$m$. Start from the four initial ends and record a rooted ordered
ternary tree of expansions on each. Each expansion has only
bounded local choices. The starting name and direction of the
circle have at most $4m$ choices.

## The imprimitive constraint

Each alternating bit on two matchings extends back over the expanded
tree so as to flip along both local matchings and across every tree
edge. At a triangle expansion the two-colour path replacing a name
has values opposite, equal, opposite relative to that old name.
This is exactly the assignment from flipping across the new tree
edge and along the two matchings at the new vertex. At a vertex
the four ends have distinct triples of bits, with their sum
$\sigma$ constant there. Indeed a local matching flips the two
bits in whose indices it occurs, preserving the third. Hence
$\sigma$ is the vertex bipartition of the tree up to a flip.
Reversal of $\sigma$ across $M$ makes the entire expanded graph
bipartite. Being four-regular it has equally many vertices in
both parts, so $q$ is even.

On a pass, $M$ must reverse **all three bits separately**. This
already follows from binary spanning by the displayed words. For
each bit $\epsilon$ assign to a pair $ij$ of $M$ the discrepancy
$$
                         1+\epsilon(i)+\epsilon(j).
$$
For $\epsilon_{AB}$ the discrepancies sum to zero along each $AM$
or $BM$ circuit, by alternation on $A,B$. The analogous statements
hold for the other bits. The three discrepancy vectors sum to zero
by reversal of $\sigma$, so each sums to zero on the third system
of circuits too. Full binary column rank now kills them all.

In particular group the eight bit patterns into four complementary
pairs. If the two counts in a pair differ there is no pass.
Otherwise let $m_i$ be the common count in each pair of patterns.
The whole search before the word test reduces to independent
bijections in these four pairs, with exactly $\prod_{i=1}^4 m_i!$
candidates. A fixed choice of bijections identifies this set with
a product of four symmetric groups. This is an enumeration of
candidates only.

Equivalently orient an $M$ edge from an even to an odd name.
On the $m$ even names write $\pi=AM,\ S=BA$. Then $S$ is one
fixed full cycle, and $M$ is uniquely determined by $\pi$.
The first two lists of relations are the **positive** words on
the cycles of $\pi,S\pi$, using one letter per even name. The
last list uses signs from the $CM$ circuits. There is no additional
factor for conjugating the four bijections. More explicitly let
$u_i=\epsilon_{AC}(2i)$ and $v_i=\epsilon_{BC}(2i)$ on the $m$
positions, so $S$ is numerical successor there. The four-bijection
rule becomes just
$$
              u_{\pi i}=u_i,\qquad v_{S\pi i}=v_i .
$$
Indeed $M(2i)=A(2\pi i)=B(2S\pi i)$. Thus $\pi$ sends a position
with pair $(u_i,v_i)$ to one whose pair $(u_j,v_{Sj})$ is the same.
The $CM$ words can all be oriented so their signs at letter $i$
are $(-1)^{u_i}$, by starting each $M$ step on the zero side
of $\epsilon_{AC}$.

## Counting both ways

For $E_q$ in the one-involution comparison the collapsed graph
is bipartite by its two-bit description. Its vertex bit agrees up
to flip with the tree bipartition just obtained. Thus the shortened
action gives reversal of $\sigma$. Each of the original three
families shortens to the corresponding family on $M$ without
losing any circuits, since a tree cannot contain a closed trail.
Its group is exactly the one on the $M$ letters, and the total
circuit count is $q+4=m+3$. There are at most exponentially many
choices of tree, slots, numbering and directions before specifying
$M$. This proves $E_q\le K_0^q J^*_{q+1}$, giving the last
inequality in (1).

Conversely expand $C$ as above, using the bit $\epsilon_{AB}$ to
orient edges from value zero to value one. At a vertex the two
outgoing ends are the names of one involution pair. The permutation
sends the name of each arrow to the outgoing name paired to its
arrival by turn $A$. The other directed turn is $B$ and the
remaining one is $C$. This constructs the transitive action of
$\Lambda=C_2*\mathbb Z$ with the claimed turns. The bipartition
makes the two directed cycle lists even, and the tree substitution
proves normal generation. In the version with the circuit count
we therefore have an $E_q$ action. Otherwise apply the
[binary rotation transfer](binary-rotation-test-for-commutator-returns-with-omissions.md#checking-the-rotations)
with all returns present. Each vertex already has the connected
four-end turn graph and opposite orders are obtained by bipartition.
The [walk transfer](a-single-walk-group-in-the-three-layer-action.md#arbitrary-words-and-triangles)
then costs four per occurrence, with $6q$ occurrences.

The recovery cost is at most exponential. From an action mark
the expanded tree among the $2q$ arrows. Shortening gives back
the matchings, and at most $4m$ starting choices and directions
restore the numbered circle. From the walk transfer the local
positions and family identifications at four ends per vertex
cost bounded data per vertex. These estimates and $E_q\le48 S_q$
prove the two other bounds in (1).

[Checks of the chord recursion, forced bits and noncommuting returns](verify_tree_chord_mother.py)
