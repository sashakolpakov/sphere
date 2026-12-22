# A unique tree transversal gives an exponential bound in the free mother

Use the [tree and complement system](one-bijection-between-a-tree-and-its-complement-in-the-free-mother.md)
on $2m$ names. Keep the connected plane pair $P,R$, put $D=RP^{-1}$,
and assume
$$
                    c(D)=m,\qquad c(P)+c(R)=m+2 .
$$
Vary a perfect matching $Q$ for which $P,Q$ and $R,Q$ are connected
plane pairs. Suppose some pair $\{a,b\}\in Q$ can be set aside so
that there is **exactly one** spanning tree on the $D$ cycles
taking one edge $i:[i]_D\to[Pi]_D$ from every other pair.

The number of such triples up to simultaneous conjugacy is at most
$C^m$ for an absolute $C$. The same estimate holds for the number
of $Q$ at any fixed $P,R$. Equivalently the acyclic case of the
tree and complement test has exponential count, even allowing all
choices of the fixed data. For that test, acyclicity gives triviality
of the group by substitution, and its cycle inequality then gives both
plane conditions by the cited reduction.

## Three plane graphs on the same slots

Use distinct vertices for the $P$ and $R$ cycles. At each name $i$
make two slots $p_i,r_i$, one on its vertex of each type. Use the
following graphs with their given rotations.

* $S$ has edges $p_i r_i$ and rotations $P$ and $R^{-1}$.
* $G_P$ has edges $p_i p_j$ for $\{i,j\}\in Q$ and rotation $P$.
* $G_R$ has edges $r_i r_j$ for $\{i,j\}\in Q$ and rotation $R$.

The first graph is plane by the pair test for $P,R$. Its complementary
tree correspondence is the one in the
[tree substitution](one-bijection-between-a-tree-and-its-complement-in-the-free-mother.md#a-group-substitution-and-one-missing-equation).
In particular the complement $K$ of the unique tree is the unique
spanning tree in $S$ containing $a,b$ and one edge from every
other pair. For the converse tree correspondence, the same binary
argument applies in the other direction. Each cut in the graph on
$D$ cycles is an even set in $S$, since consecutive $P$ steps and
consecutive $R$ steps are closed walks on the $D$ cycles using the
given edges. Hence a spanning tree in $S$ cannot contain a nonempty
cut there. The other two graphs are plane by hypothesis.

Every nonspecial pair is a square of four slots. Call its edge outside
$K$ the edge $e$, and its edge in $K$ the edge $f$. There is an order
starting with the special pair $a,b$ in which, at every subsequent
step, the path in $K$ joining the ends of $e$ uses only earlier
edges. Indeed make a dependency from the current pair to each
nonspecial pair whose $f$ lies on this path. A shortest directed
cycle, including a loop, would give another such tree. In binary
incidence coordinates in the tree basis the incoming $e$ columns
on the outgoing $f$ rows of the cycle form a permutation matrix,
since any additional dependency between these pairs shortens the
cycle. Exchanging those edges thus preserves a basis, contradicting
uniqueness. Read the acyclic dependencies first.

In each plane graph, at any stage call an edge joining two components
a merge and an edge internal to a component a split. Isolated vertices
are always included. These names apply literally to the permutation
on slots obtained by multiplying the given rotation on the right by
all processed transpositions. Every merge joins cycles. Every split
cuts a cycle, since the total number of merges already accounts for
all cycle losses by the plane equality. This holds in any processing
order. In $S$ every $e$ splits and every $f$ merges in the order
just obtained.

## The prefixes have both projections connected

For a prefix of $t\ge1$ pairs use only vertices touched so far.
Write $r_S,r_P,r_R$ for the graphic ranks on the respective graphs,
and $r_H$ for the rank of their union $H$. We have $r_S=t+1$.
Over the binary field the sum of the two $S$ incidences of a
square equals the sum of its two projection incidences, since
both sums count the same four slots with multiplicity.

For every nonspecial square the sum of its two $S$ incidences is
independent of all earlier $S$ columns because its $f$ merges
and its $e$ is internal. For the first square, $a,b$ are distinct
edges of a tree, so their sum is nonzero. These $t$ independent
vectors also belong to the direct sum of the two other edge spans.
It follows that
$$
                   r_H\le r_S+r_P+r_R-t=1+r_P+r_R .
$$
Each component of $H$ contains at least one component of each
projection, since every touched vertex has an $S$ edge. Thus
$r_H-r_P-r_R=c(G_P)+c(G_R)-c(H)\ge c(H)$, where here $c$ counts
components on the touched vertices. All three component counts
are one.

In particular the two ends of $e$ are previously touched, by their
nonempty path. The $G_P$ edge of the square either splits or attaches
a fresh $P$ vertex to an old one, and likewise for $G_R$. In that
square the split edges, viewed on the four separate slots, form
one connected path containing $e$ and possibly either or both
projection edges. The other slots are exactly the fresh ends of $f$.

## Recognizing this class by ranks

More generally assume the full binary rank of the $m$ pair sums
in $S$, as follows from the group test by abelianization after
eliminating one name per pair. For every nonempty set $J$ of
squares,
$$
                        r_S(J)\ge |J|+1 .
$$
Indeed the sum of coordinates on $P$ vertices is one on every
edge column and zero on every pair sum. At equality the pair sums
therefore span the whole even part of the edge span.

An ordering with equality on all nonempty prefixes is equivalent
to the unique tree hypothesis for its first pair. The forward
implication needs care when two edges become parallel after
contracting earlier edges. At every step after the first the rank
rises by one. If both edge columns are outside the previous span,
their sum lies in the previous span and is even, contradicting
independence. Thus one edge is internal to a previous component
and the other joins components. The first two edges and the
successive joining edges form a spanning tree in $S$, and the
dependencies on its earlier paths are acyclic. The same exchange
minor criterion gives uniqueness. The other implication was
proved above.

## Layers and a code with no vertex names

In each graph keep the merge forest in the chosen order. Use layer
zero for $a,b$. For every later square and **each** of its splits
take the unique path in the appropriate merge forest between the
ends. The path consists of earlier edges. Set the layer of the
square to one plus the greatest layer used by any of these paths,
using maximum zero for an empty collection. The path for $e$ is
always nonempty.

Process squares by layer. Within a layer perform all the splits
in each graph before the merges. Every split is still internal
because its path is earlier, and every merge joins components
because the merge edges form a forest. Thus the splits in each
graph are noncrossing chords on the cycles at the start of the
layer. Otherwise two interlacing ones, taken first, would split
and rejoin. The prefix argument above holds for every prefix of
whole squares in the reordered list too, since it used only the
$S$ paths and the $K$ forest. In particular, at the start of
each positive layer the following are true.

1. Every $e$ of the layer joins two old vertices. Its earlier
   $S$ path has positive length.
2. In each projection, the old touched vertices form a single
   component. Every projection split of this layer has two old
   ends. Every projection merge of this layer has exactly one
   fresh end, at $f$, and these fresh vertices in that projection
   are distinct throughout the layer. Indeed two merges to the
   same fresh vertex from that component would form a cycle
   after contraction, contradicting the forest.

Supply the vertices of $a,b$, including coincidences, their full
cyclic slot lists and the four distinguished positions. At every
new vertex a full list of length $d$ is supplied just once.
It suffices to give $d$ in unary and mark its attaching position
or start the cyclic list there. The order in $S$ on an $R$ vertex
is the reverse of the one in $G_R$. Give each slot its type
(special, $e$ or $f$) and the split or merge status of its
projection edge. This costs $O(m)$ bits. Unused slots, even when
their other ends are completely unknown, are ordinary positions
in these lists. The current permutations on old slots are known
exactly, since at unused slots the partial matching fixes the
slot. Cycles entirely on unseen vertices can be ignored, since
no split of this layer meets them.

At layer one mark all old slots. Later mark the slots used in
the immediately preceding layer, in all relevant graphs. Each
current square has some split chord with a mark on both closed
arcs of its current cycle. At layer one this is immediate.
Otherwise choose a split whose path uses a merge of the preceding
layer. Its ends were in distinct components before that layer
by the forest property, hence on distinct cycles. Both arcs
now contain a mark since the only changed arrows leave marked
slots.

Read one such chord per square using the
[marked noncrossing code](tight-chains-of-prefixes-in-the-free-mother.md#coding-noncrossing-splits-using-the-marks),
separately in the three graphs. The encoder makes the choice
of starting chords. To read the other splits mark the reached
slots of that layer in all relevant graphs. In a second round
read all as yet unread splits of these squares incident to a
reached slot, and repeat for one more round. The reached endpoints
for the next round are known from the slot types and split flags
even before their partners have been identified. A marked endpoint
belongs to both closed arcs, so these rounds use the same code
on the updated cycles. A chord already read in the layer cannot
disrupt this rule, since the transpositions within a graph are
disjoint and the remaining splits still split. The connected
split paths have at most three edges. Hence the components of
the decoded chords on slots are precisely the current squares
with their fresh slots omitted.

Order these components deterministically, for example by least
known slot in the creation order of the lists. For each missing
projection end introduce one new vertex with its attaching slot.
The two $f$ slots are now known in every square. Join them in $S$
and apply the remaining merges in the projections. This completes
the layer and fixes its new marks. There is no registration to
specify among the fresh vertices. One stop flag per layer suffices
since every noninitial layer has a predecessor at distance one.

## Cost

For a cycle of length $L$ with $M$ marks the cited code for $j$
chords costs
$$
                 O\left(M+1+j+\sum_i\log s_i-\log L\right),
$$
where $s_i$ are the resulting cycle sizes. Only cycles with marks
are queried, with an empty flag allowed. There are linearly many
marks counting all rounds, graphs and layers. For each graph the
logarithmic term is the change in the sum of logarithms of cycle
sizes. One may include the unused vertices from the outset for
this accounting.

A merge of cycles of lengths $p,q$ in distinct graph components
of total slot sizes $P',Q'$ costs a potential loss at most
$$
  \log p+\log q-\log(p+q)
       \le \log P'+\log Q'-\log(P'+Q').
$$
The right side telescopes for the analogous component potential,
since only merges change those components. Thus the total split
changes are bounded above by the final cycle potential plus the
initial component potential, both $O(m)$ on all three graphs.
The initial square costs $O(m)$ even if supplied separately.
Its bounded number of operations also changes the potentials by
at most $O(1+\log m)$.
The entire list therefore costs $O(m)$ bits.

The $S$ edges recover the names, their cyclic lists recover $P,R$
and the projections recover $Q$. This counts up to simultaneous
renaming. For fixed $P,R$ at most $2m$ labelings of a decoded
object are possible since the pair is transitive and one image
forces all others.

[Layer reconstruction checks](verify_acyclic_tree_bijections.py)
