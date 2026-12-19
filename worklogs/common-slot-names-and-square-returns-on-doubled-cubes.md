# Common slot names and square returns on doubled cubes

Use the [paired projection](paired-returns-of-involutions-on-doubled-cubes.md)
of an involution $\sigma$ on $k$ packets. The projection $S$ has
one edge per transposition. Only alternating cycles of the auxiliary
graphs give words in its group $\Gamma$. Call their lengths the
paired lengths. They are even, with length two allowed.

**Common names.** In the fixed-slot case every pass can be named
in each packet so that matched moving slots have identical names.
This works for arbitrary paired lengths. With no fixed slots it
always works in the two-sheet graph before projection.

**Square bound.** Take four parallel edges $I$ of the twelve-name
cube. These are the edges between two opposite squares $P,Q$ of
the cube, whose own four-edge sets are disjoint. Suppose just the
paired words using a name in $I$ all have length four. Then the
number of passing doubled actions up to renaming is $\exp(O(k))$.
This includes the case of all paired lengths four. The other
paired lengths can be arbitrary. There are no fixed-free passes
under this hypothesis.

Everything below uses permutations, labelled graphs and groups of
closed words. A group of a graph with specified closed words always
means the presentation after pinning a spanning tree and imposing
the words, with one generator per remaining edge. The same convention
is used separately on each connected component.

## Transport along a projected edge

Use copies of a common twelve-name set for the packets, with the
same regular $E,F$ in each. Given the two ends $i,j$ of an oriented
edge of $S$, take the unique bijection of their packets sending
$i$ to $j$ and commuting with both rotations. Existence and
uniqueness hold by regularity of the $A_4$ action. Reverse edges
carry inverse bijections. Around a paired word of type $R=E$ or
$F$, the changes of slot inside packets alternate $R$ and $R^{-1}$.
Indeed after a red step the next blue step leaves from the $R$
successor of the arrival slot. After a blue step the next red
step leaves from its $R^{-1}$ predecessor.

Thus the composite transport along the entire word fixes its
initial slot, since it commutes with all the intervening rotations
and their product is one. It is the identity. In particular the
transports around closed walks factor through $\Gamma$.

If a fixed slot exists, a pass has $\Gamma=1$. Pick names at one
packet and propagate them along the graph. Path independence gives
the claimed names. Without fixed slots a pass has $\Gamma=C_2$,
detected by edge parity. Thus the only possible nonidentity
transport downstairs is an involution common to all odd closed
walks based at the same packet. On the two-sheet graph of parity
the transport is trivial. Propagate there, always using the
underlying rotations $E,F$ in the transport rule, even where the
doubled action uses their inverses.

## The resulting partial involutions

Define a graph $G$ as follows. With fixed slots take $S$ in the
common names, and without them take its two-sheet graph in those
names. In either case $G$ is connected and bipartite, by the
[projection criterion](paired-returns-of-involutions-on-doubled-cubes.md#projection-criterion).
Each of the twelve colours is a partial matching on the vertices
of $G$, omitting the vertices with that slot fixed. In the two-sheet
case the matchings are total.

Two colours are adjacent if their cube edges meet, equivalently if
they belong to a common $E$ or $F$ cycle. The words to impose are
**every alternating cycle of two adjacent colours**. To see this
in the fixed-slot case, put $d=Rc$. On the sites named $c$ the
two auxiliary matchings are exactly the $c$ edges and the $d$
edges. As $c$ varies, the three ordered choices at an $R$ vertex
give each unordered adjacent pair once. Without fixed slots the
same argument uses the lifts of these alternating walks. More
explicitly a step of the auxiliary graph upstairs crosses sheets,
and its site name is unchanged after the transport across the edge
and reversal of the intervening $R$ step in a blue move. Every
downstairs alternating cycle has even length and lifts twice.
These are all the upstairs alternating cycles.

The group of $G$ with these words must therefore be trivial. For
fixed slots the complete converse is as follows. Start with any
connected bipartite graph with the twelve partial matchings, at
least one omission and trivial group for these words. Match equal
names on its edges and fix all omitted slots. This recovers a
passing $\sigma$ exactly if the endpoint graph $D$ of the
projection is connected. For the fixed-free test on original
inputs one uses the two-sheet graph and requires just trivial
group there, assuming transitivity and the common names. Failure
of the transport test rules out a pass.

For an upper bound it suffices to count these coloured graphs up
to isomorphism. In the fixed-slot case they recover $\sigma$ up
to packet names and origins. In the fixed-free case the graph is
already on the doubled packets. Its bipartition gives the signs
up to interchange. Use the prescribed or inverse rotations on
each sign and the equal-name matching on the edges to recover the
action.

## Cutting four directions

Hereafter assume the square hypothesis for $I$. Delete the edges
of $I$ and write $G_0$ for the resulting graph. In each component
keep all the words on the remaining colours. Each such word uses
only $P$ or only $Q$, since no edge of $P$ meets one of $Q$ in
the cube. No two edges of $I$ are adjacent in the cube.

Make a graph on the deleted edges. Join two whenever they are
opposite edges of an imposed square. Call its connected components
$H$, including isolated vertices. Each $H$ uses a single deleted
colour $i$. Mark each link in it with the other colour of its
square. At a vertex of $H$ there is at most one link of any given
colour, since the corresponding alternating cycle is unique.
Furthermore the possible link colours in $P$ are the two edges
of $P$ meeting $i$ at its first end, and those in $Q$ are the
two meeting it at its other end.

Form a graph $B$ on the components of $G_0$ with one edge per
$H$. The unordered pair of endpoint components is constant along
$H$, by the two other edges of every square. The group of $G$
surjects onto the free group of $B$, by sending the surviving
graph to its components and all the deleted edges of one $H$ to
its one edge. For a loop edge of $B$ there could initially be an
orientation ambiguity. To rule out loops first, the indicator of
any one $H$ on the deleted edges sums to zero in every word
modulo two. If $H$ joined a component to itself this indicator
would be nonzero on a closed walk, impossible. With loops excluded
the two endpoint components give a consistent orientation, and
the surjection follows by lifting walks between components.
Thus $B$ is a tree on a pass.

Each $H$ now has maps to both endpoint components. Its vertices
are sent to the corresponding ends of the deleted edges and its
links to the transverse edges of the squares. Each map is
injective on vertices since the colour $i$ is a matching.

## Why the groups on both sides inject

On $H$ impose all cycles of its $P$ links and of its $Q$ links.
These single-family subgraphs have degree at most two and every
cycle maps to an imposed alternating cycle on each side. This is
where longer paired lengths away from $I$ are allowed.

The group of this $H$ injects into the group of either endpoint
component $K$ of $G_0$. To verify it, use the incidence graph on
the connected $P$ and $Q$ parts of $K$, with one edge per vertex
of $K$ between its two parts, including isolated parts. A walk
in $K$ can be read there by going through the appropriate part
between the edges representing the endpoints of each step.
Equivalently put a midpoint on each incidence edge and map vertices
to midpoints. All imposed words of $K$ map to trivial walks.

For a closed walk in $H$, delete any closed stretch using just one
family, since it is already trivial by the words of $H$. Work
cyclically, combining consecutive stretches in the same family.
If something remains, the stretches alternate and each has
distinct endpoints. Their images in $K$ still have distinct
endpoints by vertex injectivity. Therefore the incidence walk has
no backtracking at a part and has no backtracking at a midpoint
either. It is nontrivial. This proves the asserted injections.

Here are the presentation details to conclude that $K$ itself
has trivial group. In each $H$ choose a tree and a representative
deleted edge. The tree squares express every other deleted edge
as a path to the representative on one side, the representative
edge, and a path back on the other side. Pin all the representative
edges together with trees in the components of $G_0$, using that
$B$ is a tree. The remaining squares of $H$ now identify the
images of the corresponding loops in $H$ on the two sides. These
loops generate the group of $H$ and the single-family words
already hold on both sides.

Thus the group of $G$ is obtained from the free product of the
component groups by identifying the two embedded copies of each
link group along the tree $B$. Each component group injects.
For a direct proof, represent each component group by countably
many disjoint copies of its regular permutation action on a common
countably infinite set. The restrictions on either side of a link
are free actions of the same group with countably many orbits.
They are conjugate by matching the orbits and one point in each.
Starting at a root, conjugate each child's action to agree with
its parent's on their link. This gives a representation of the
whole presentation faithful on every component group.

Consequently on a pass every $K$ has trivial group. Conversely,
when $B$ is a tree and all the $K$ groups are trivial, the same
tree substitutions kill the group of $G$.

## The remaining groups and their records

The incidence graph of the $P,Q$ parts of each $K$ is a tree.
Indeed every closed walk of that graph can be lifted to $K$ by
paths within the parts, and all words stay inside one part.
The group of $K$ is then the free product of the groups of its
parts, by taking the union of their spanning trees. In particular
each part has trivial group. This step also gives a converse.

For a single connected part use the four colours in cyclic order
around its cube square. At each vertex take that order restricted
to its existing edges, reversing on the opposite bipartition.
Every alternating cycle of two adjacent colours is a face of
this rotation. In fact the two colours are consecutive in the full
order and the choice of successor alternates with the bipartition.
Different cycles give different faces. If the part has $v$
vertices and $e>0$ edges, triviality requires at least $e-v+1$
of these faces by binary rank. The number $f$ of all faces is at
most $e-v+2$ and differs from that bound by an even number, by
the permutation cycle inequality and parity applied to the
vertex rotation and edge involution. Thus the rotation is plane
and at most one face is missing from the imposed list.

Conversely these last conditions suffice. Pin any spanning tree.
The remaining edges connect the faces as a tree in the dual
incidence graph. Indeed deleting the tree edges cannot disconnect
that graph since a cut supported there would make a nonempty even
subgraph of the original tree. There are exactly $f-1$ remaining
edges. Leaf elimination rooted at the omitted face, or at any
face if none is omitted, kills all of them. A singleton part
needs no test.

Connected plane maps with bounded colour marks have exponential
records in their total size. For instance store a rooted ordered
spanning tree, its gaps containing the other incidences, and their
noncrossing pairing after merging the tree vertices. Tree traversal,
unary gap counts and parentheses all have linear bit cost. In each
$K$, root its incidence tree and distinguish the attachment vertex
in each nonroot part. Traverse the children in the order of the
other vertices of the part's record. This recovers the gluings at
vertices at linear cost.

Finally root $B$. At every vertex of $G_0$ mark which deleted
colours are present, and for each such port mark the link colours
of its squares. Record also whether that port looks towards the
parent in $B$. These are bounded alphabets. In each known $K$ the
components of the resulting local port graph are exactly the sides
of its incident $H$'s. Indeed each marked link colour designates
a unique existing edge and hence the neighbouring port of the
same deleted colour.

Read the children of a component in the order of their first
local ports. On the child side mark the mate of that first port.
One bit per port suffices. Propagate along links of each colour,
which are unique and have the same colour on both sides. This
recovers the entire correspondence by connectivity of $H$, with
no list of arbitrary pairings. The total bit cost is linear in
the number of packets. This proves the bound.

With no fixed slots every vertex has all twelve colours. Every
$P,Q$ part then has at least two vertices, impossible in a finite
incidence tree with one edge per vertex of $K$. This proves the
fixed-free exclusion.

[Checks of transport, projection and the tree tests](verify_common_cube_colours.py)
