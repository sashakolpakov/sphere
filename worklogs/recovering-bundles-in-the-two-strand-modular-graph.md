# Recovering the two-strand registrations in the modular mother

Use the [three-phase edges of the modular mother](three-phase-edges-in-the-modular-mother.md).
Count the connected trivalent multigraphs with their vertex rotations
and local link permutations up to isomorphism. Let $k$ of a link be
the number of through traversals **in each direction**.

**Bound.** Suppose there is a spanning tree with all cotree links
of $k\le2$ and at most $b$ tree links of $k\ge2$. For $n$ vertices
the number passing even the binary rank test is at most
$$
                         C^n b! .
$$
In particular the two-strand chords over a tree of one-strand links
have an exponential bound, for arbitrary interleaving. The same
holds for $b=O(n/\log(2n))$. Large trees of three-strand links
are outside this conclusion. A second bound below also covers
all links with $k\le2$ when either of two local triangle types
has few connected components.

The proof uses a sharper parameter. In either of two plane graphs
on the slot set, collapse parallel edges and drop loops. The
smaller cycle rank $s$ of the resulting simple graphs can replace
$b$ in the bound.

## The three permutations of slots

Fix the tree and retain the cotree ends as separate blocks. The
tree, its rotations, the tree links, and the local bounces on
all cotree ends have an exponential description by a rooted
ordered tree with bounded local data. A cotree link with $k=0$
already gives a zero column. Its absence leaves one or two slots
per block. At each block use the cyclic order
$$
               \mathrm{in}_1,\mathrm{out}_0,\mathrm{in}_2,
               \mathrm{out}_2,\mathrm{in}_0,\mathrm{out}_1
$$
after removing bounces. Name a remaining incoming terminal by
the next outgoing terminal in this order. These two terminals
are a slot. Use rightmost composition throughout.

Let $\delta$ rotate slots in their block. It is an involution.
Let $\pi$ send an incoming slot through all the turns, bounces
and tree traversals to the next outgoing slot. It is fixed before
the cotree matching is given. The through traversal from an
outgoing slot to an incoming one gives a free involution $\alpha$
exchanging equal-sized blocks. Indeed the link reverses cyclic
order, swapping incoming and outgoing. It commutes with $\delta$.
Put
$$
            \beta=\delta\alpha,\qquad \psi=\pi\delta,\qquad
            \phi=\pi\alpha=\psi\beta .
$$
The group words are the $\phi$-cycles, with one signed letter
per cotree pair of blocks, each end contributing its own sign.
Over $\mathbb F_2$ the rank condition says that every vector
constant under both $\delta,\beta$ which sums to zero around
every $\phi$-cycle vanishes.

Here are details of the plane identities. In the six-terminal
order the trivalent turn matches the first triple at each port
to the last triple at the next port in reverse order. A bare
link incrementing the phases by $0,1,2$ reverses this order
with images $5,1,3$, respectively, at position zero. The five
leaf returns are the five noncrossing matchings of the
alternating terminals. Thus the reduced bounces pair consecutive
terminals successively and the through links reverse order.
Apply the rotation rule separately at each trivalent vertex.
Suppress the bounced pairs, and join along the tree links by
splicing the remaining ends in reverse order. Each splice
joins distinct pieces or, with no through slots, leaves them
separate. This preserves plane rotations. More explicitly,
insert a temporary bridge between the two rotations at
corresponding gaps and contract it. The two blocks in the new
rotation then have their through terminals paired in reverse
order. Smooth the adjacent pairs successively, retaining the
plane rotation and discarding any closed strand with no slots. The final vertices are
the blocks and the links are the $\pi$ steps. The rotation
sends the incoming terminal to its outgoing slot, and the
outgoing terminal to the next incoming slot. Its two classes of
face cycles are counted by $c(\pi)$ and $c(\psi)$ respectively.
Here $c$ denotes the number of cycles.

In a pass each component of $\langle\pi,\delta\rangle$ is
$\alpha$-invariant. For a component indicator $u$ the vector
$x_i=u_i+u_{\alpha i}$ satisfies all binary rows by telescoping
since $u_{\alpha i}=u_{\phi i}$. We may work separately on each
such component. In one of them write $m_1,m_2$ for the respective
counts of cotree pairs of sizes one and two. On its
$N=2m_1+4m_2$ slots the plane identity is
$$
                    c(\pi)+c(\psi)=2m_2+2 .
$$
Let $o_\alpha,o_\beta$ count components of
$(\pi,\alpha),(\psi,\beta)$. The row dependencies contain the
two spaces of vectors constant on these respective components.
Each counts a given letter an even number of times because
each $\alpha$-pair and each $\beta$-pair has the same letter.
The two spaces intersect in the constants since
$\delta=\alpha\beta$. Hence
$$
                 c(\phi)\ge m_1+m_2+o_\alpha+o_\beta-1.
$$
The rotation inequalities
$c(\pi)+c(\phi)\le N/2+2o_\alpha$ and
$c(\psi)+c(\phi)\le N/2+2o_\beta$ force equality throughout.
In particular $(\psi,\beta)$ is plane.

## Recovering a second involution across plane components

Use the graph $G$ with one vertex per $\psi$-cycle and one edge
per $\delta$-transposition. The $\delta$-fixed sites are flags
at their vertex, omitted from the edge set. This rotation is
plane since $c(\psi)+c(\delta)+c(\psi\delta)=N+2$ on the component.
Equivalently add one leaf for every fixed site. A bundle means
the set of all edges joining the same two **distinct** vertices.
Let $s$ be the cycle rank after keeping just one edge per bundle
and dropping loops.

Supply the plane components of $(\psi,\beta)$ without their
original slot names. Use an ordered list of rooted maps, in an
order to be specified below. This costs exponentially many
choices. Indeed a spanning tree with the remaining ends marked
is an ordered tree with buds. After contraction the remaining
pairs are noncrossing. Both the tree and the pairs have a
linear-bit record, including delimiters between components.

At each vertex of $G$ mark the fixed sites of $\delta$, its
loop pairs and the groups of ends belonging to individual
bundles. This local information also costs exponentially many
choices. The loop pairs are noncrossing and the groups form
a noncrossing partition of the other ends. To see the latter,
two interlacing pairs going to distinct neighbours would restrict
to two interlacing loops after contracting one edge to each
neighbour, contradicting planarity. Moreover, the cyclic orders
at opposite ends of a bundle are reversed, by restricting to
the two vertices and that bundle. Thus **one matched pair of
slots identifies every edge of its bundle**.

Propagate the known $\delta$-values from the fixed sites and
the loops. For each known $\delta i$ recover
$\delta(\beta i)=\beta(\delta i)$, and whenever an edge
becomes known recover its entire bundle. The uninstalled sites
are therefore whole bundle ends closed under $\beta$.

On these sites make a graph $D$ whose vertices are the bundle
ends, with one edge per $\beta$-pair and the induced cyclic
order at each vertex. This graph is known. The true $\delta$
is an automorphism of $D$ reversing each cyclic order and
sending each end to its opposite end. The following is the key
consequence of binary rank.

Consider the graph $\Gamma$ with one vertex per component of
$(\psi,\beta)$ and one edge per orbit of $\delta$ on the
components of $D$. Every component of $D$ lies in one vertex
of $\Gamma$, so an exchanged pair gives the two endpoints
of the edge. A component mapped to itself gives a loop.
Every installed $\delta$-link stays in one vertex of $\Gamma$.
Indeed this holds for the initial sites, is preserved by
$\beta$, and propagating across a bundle adds only parallel
edges. Thus $\Gamma$ is connected by connectedness of $G$.

**The cycle rank of $\Gamma$ is at most $s$.** To see this,
take arbitrary bits on its edges and pull them back to a vector
$t$ on sites, zero at installed sites. It is $\beta$-invariant
and constant on both ends of each bundle. The existence of a
potential $v$ on the $\psi$ vertices with
$$
                         v_i+v_{\delta i}=t_i
$$
imposes at most $s$ independent linear conditions on the bits.
Indeed integrate along a spanning tree of the simplified graph
and check each extra bundle once. The loops and fixed sites
already have $t_i=0$. For every such potential put
$$
                         x_i=v_i+v_{\beta i}.
$$
Then $x_{\beta i}=x_i$ and $x_{\delta i}+x_i=t_i+t_{\beta i}=0$
by commutation. Also $v_{\beta i}=v_{\phi i}$, so $x$ sums to
zero around each $\phi$-cycle. Binary rank forces $x=0$.
Consequently $v$ is constant on the vertices of $\Gamma$ and
the original edge bits are differences on $\Gamma$. These
differences have codimension the cycle rank, proving the claim.

## Counting the gluings

Root a spanning tree of $\Gamma$. For a tree edge the two
opposite components of $D$ are distinct. An isomorphism between
them reversing rotations is determined by one image of a slot
since the slots are connected under rotation and $\beta$.
This remains true for an automorphism of a self-paired component.

On every component of $D$ mark its role as going to the parent,
going to a child, or outside the tree. At a nonroot vertex root
its supplied plane map at the image of the first slot of the
incoming component on the parent side. The order at the parent
is determined by the rooted map, for example by a deterministic
traversal of its slots. Read the list of maps in depth-first order
with the children in order of their first slots. This costs only
the map data and role marks. The local propagation needed to
construct $D$ is independent of every neighbouring map. Thus
the reader knows the next attachment and its first matched pair,
which determines that whole attachment.

For each of the $r\le s$ remaining edges of $\Gamma$, mark just
one matched pair of slots on its component or components of $D$.
These are distinct marks since $\delta$ is free on the uninstalled
sites. Their bitmaps cost linear space and the pairing uses at most
$(2r-1)!!\le 2^r r!$ choices, including one choice at $r=0$.
This reconstructs $\delta$ everywhere. It also gives
$\pi=\psi\delta$ and $\alpha=\delta\beta$.

The original tree record already knows the labelled $\pi,\delta$.
For each of its components give a corresponding rooted decoded
component in the prescribed order and one slot image. The
isomorphism is determined by that image by transitivity, at
most exponential in total cost. Different components need no
permutation fee since they are given in their original order.
Their factorials multiply to at most the factorial of the sum
of their $s$ values. The sum may use the better choice of
$\psi$ or $\pi$ independently on each component, by exchanging
$(\psi,\beta)$ with $(\pi,\alpha)$. The reconstructed through
steps and the original bounces recover the full cotree links.

## Computing the excess from the tree

Before joining the tree, retain slots of both tree and cotree
ends after absorbing bounces. Every tree edge with $k=1$
joins two slots $u,v$ fixed by $\delta$. Joining it changes
$\pi$ to the first return of $\pi(u\,v)$ off these slots,
since a strand reaching one is continued at the other. Likewise
$\psi$ becomes the first return of $\psi(u\,v)$ since
$\delta$ fixes both. The same formulas hold with the factors
reversed inside the first return. When the slots are in
distinct pieces, the two affected $\psi$ vertices are thus
identified and the two fixed flags removed. An empty vertex
can be discarded. The simplified graph gains no cycle rank
under this operation. A tree edge with $k=0$ has no remaining
slots to join.

Join all $b$ higher-through tree edges first. Any resulting
tree piece on $a$ original trivalent vertices has $a+2$
boundary ports since $a-1$ internal links each used two ports.
All boundary blocks have $k\le2$. In the graph on $\psi$
vertices each such block contributes at most one edge.
For $a=1$ there are at most two such edges, since a tree on
the original graph with at least two vertices uses at least
one port here and has no internal link in this piece.
A trivalent graph with loops counted twice has an even number
of vertices. Thus this case has simple cycle rank zero.
For $a\ge2$ a simple graph with at most $a+2$ edges has cycle
rank at most $a-1$. Indeed a cycle takes at least three
vertices, and if the spanning forest has fewer than three edges
the whole graph has rank at most one. Summing $a-1$ gives $b$.
All remaining joins are along the tree between distinct pieces,
as required.

For tree links of $k\le1$ this proof only needs that each local
simplified graph is a forest. It does not require an outer face
touching all surviving blocks after the joins.

## Stopping at a forest

The same bound $C^n s!$ applies after contracting **any forest**
containing every zero-strand and three-strand edge. The remaining
edges then have $k=1,2$. Compute $s$ from the simplified graphs
of the remaining slots, summed over components, using either chart.
A zero-strand edge on a cycle would already violate binary rank
by omitting that edge from a spanning tree.

Here are the changes needed to handle the free vertex potentials.
Call a contracted forest tree, including a single vertex, a piece.
There are $v$ pieces. Every piece has a remaining slot since all
zero-strand edges were contracted and the remaining graph on the
pieces is connected with positive cycle rank. Call the
$(\pi,\delta)$ components atoms. Each is contained in one
piece. Let $a$ count atoms and $l$ count joint components of
$\pi,\delta,\alpha$. Write $m$ for the number of remaining edges.
The binary edge solutions now consist exactly of differences of
potentials on pieces. Indeed these telescope, and subtracting one
such solution to vanish on any remaining spanning tree reduces
to the original test. Their dimension is $v-1$.

Differences of arbitrary potentials on atoms also telescope, of
dimension $a-l$, and include the piece differences. Hence
$a-l=v-1$. The bipartite incidence graph with one vertex per piece
and one per joint component, and one edge per atom, is connected
by the original connectivity. It is therefore a tree. In particular
the atom differences exhaust all binary solutions, and the tests
separate over joint components.

Work inside one joint component, using local counts for $m,a,N$
and $o_\alpha,o_\beta$. Now the binary rank is $m-a+1$.
The same row-dependence proof gives
$c(\phi)\ge m-a+o_\alpha+o_\beta$ since the two spaces still
intersect in the constants. The plane identity is
$c(\pi)+c(\psi)=N-2m+2a$, so both rotation inequalities
are again equalities.

The graph $\Gamma$ is connected on this joint component by
connectivity under $\psi,\delta,\beta$. The cycle-rank argument
for $\Gamma$ works on the possibly disconnected graph $G$, by
integrating along a spanning forest. The only change is that the
solution $x_i=v_i+v_{\beta i}$ is now an atom difference
$q_i+q_{\beta i}$. Replace the potential $v$ by $v+q$.
This preserves $t$, since $q$ is constant on atoms, and gives a
potential constant on the vertices of $\Gamma$. The same bound
by $s$ follows.

Finally glue the decoded joint components back to the recorded
pieces by their atoms, following the incidence tree. A piece has
an exponential description by its original rotated tree, tables
and remaining bounces. Both sides know their own atoms. Root at
one piece. On each child mark the incoming atom and the image
of a canonical slot in the parent atom. The rest of their
identification follows by transitivity under $\pi,\delta$.
Store children in order of the other atoms in a fixed traversal
of the parent. This ordered record costs linear bits including
all root marks, and avoids a separate factorial for matching
equal atoms.

## Where the two-strand obstruction leaves room

Suppose **every** edge has $k\le2$. Before joining any ports,
use $\pi,\psi,\delta$ separately at each trivalent vertex.
Call it type $P$ if the three edges of the graph on $\pi$
vertices form a simple triangle, and type $Q$ if this holds
on the $\psi$ side. All other vertices contribute zero excess
in both graphs, since at most three edges are present. For a
triangle all three ports have $k=2$ and the opposite graph
has three parallel edges. Indeed the triangle has two opposite
boundary cycles, each meeting all three edges once.
Both types occur. On ports numbered $0,1,2$ let each outgoing
phase two bounce to incoming phase two at the same port, keeping
the other two phases. In departure order $0,1$ within each
port, the local $\pi$ is $(0\,3)(1\,4)(2\,5)$, giving type
$P$. With phase one bouncing to phase one and departure order
$0,2$, this same permutation is $\psi$ instead, giving type $Q$.
Let $t_P,t_Q$ count the connected components of the subgraphs
induced by these two types, counting isolated vertices.

The bound is
$$
                          C^n \min(t_P,t_Q)! .
$$
For example, on the $\psi$ side contract a spanning forest
of the $Q$ subgraph, as well as all zero-strand edges. No
zero-strand edge meets a triangle. Each tree of triangles
reduces to one polygon. To check the join, at an edge with
two slots the $\psi$ cycles at the two slots are different on
each side. The two matched slots on one side splice to the two
on the other by the involution $\beta$. This follows by viewing
the join as first return of $\psi$ composed with this $\beta$
exchange on the four slots, fixing the others. Thus in the
two polygons one deletes the two joining edges and identifies
their endpoints in pairs. The resulting two paths form a
single polygon. This leaves one unit of simple cycle rank per
tree. The other vertices contribute zero. Exchange the charts
for the $P$ version.

Consequently any divergent rate in the two-strand graph must
use many separate components of **both** local types. In
particular one homogeneous type, even at every vertex of a
large cubic graph, cannot supply that rate.

[Checks of the graph recovery and tree bounds](verify_modular_bundle_recovery.py)
