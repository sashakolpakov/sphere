# Order-three registrations from noncrossing partitions of smoothing circles

Take \(L=1\) in the [two cube-root pins](comparing-two-dart-registrations-after-the-two-cube-root-pins.md).
Thus the unknown \(t\) consists of the triples
\((a_i,b_{\pi i},c_i)\), for \(i=1,\ldots,k\).
Let \(\psi_0\) be **any matching** on the four used ports at each copy
which preserves the \(a,c\) and \(b\) sets, has one coefficient
component on each and contains the fixed pairs
\((4_{c_i},3_{a_i}),(0_{a_i},2_{c_i})\).
Use one fixed exit switch between the two coefficient components.
Assume the resulting coefficient satisfies its two static tests in
the [four-port theorem](one-permutation-and-its-square-on-four-ordered-ports.md).

There are at most \(k\,\exp(O(k))\) passing \(\pi\). They have a
positive test as well: the old return group must be infinite cyclic,
which here is equivalent to splitting known cyclic orders by
noncrossing partitions as described below. The two chosen seam sites
must then belong to the same directed old return. In particular the
whole group is determined in this sector, including the last seam
equation.

## The rooted tree in the coefficient

In the \(a,c\) coefficient chart, the two fixed pairs join \(a_i\)
and \(c_i\) twice for each \(i\). The original charts on both sides
are planar: switching between components lowers both \(c(\psi_0)\)
and \(c(\psi_0^{-1}S)\) by one, so equality holds before the switch
on each component. Also the original marked dual edges form a forest
on each side. The switch merely identifies one old dual vertex on
each side.

The \(k\) disjoint bigons in the planar \(a,c\) rotation system have
\(k+1\) complementary regions, with incidence a tree: adding one
disjoint circle separates one of the previous regions into two.
The two free darts \(4_a,2_a\) on an indexed bigon belong to one
region and \(3_c,0_c\) to the other by the rotation \((0\,3\,2\,4)\).
In a region, contract the individual boundary circles to points. The
remaining paired darts form a graph of degree two on these points,
necessarily connected. Indeed the region-incidence tree has no other
route between its branches, and disconnected parts inside one region
would disconnect the original coefficient. Thus each region has one
cyclic list of its incident tree edges, with a loop for degree one
and a double edge for degree two. The complementary slots within
each bigon give the two ends of its tree edge.

At copy \(i\) the marked edge of the forest is dual to the primal
pairing edge at slot 2: the cycles of \(\psi_0^{-1}S\) at slots 3 and
2 are the two sides of that edge. No marked edge is repeated, since a
repetition gives parallel edges or a loop in the dual. Removing the
marked edges retains primal connectivity. For instance, any cut left
after this removal would give a nonempty even subgraph of the marked
dual forest by tracing the boundary walks. First delete the \(c\)
marks, which remove one edge from each bigon, and contract the
remaining bigon edges. The resulting graph on the \(k\) indices is a
union of the region cycles, with successive cycles intersecting as
prescribed by the tree. Each \(a\) mark deletes one edge of the region
cycle containing its \(a\)-pair. No region cycle can lose two edges
while keeping connectivity: the tree offers no route around it.
There are \(k\) deletions and \(k+1\) regions. Exactly one region has
no \(a\)-pair, and every other region has one. Root the tree at this
exceptional region. The \(a\)-pair of each edge belongs to its
child end and the \(c\)-pair to its parent end.

## The two matchings and their words

Apply the two fixed return equations. On the \(t\)-triple with index
\(i\), the three arrow labels are now \(g_i,g_i^{-1},1\).
Every remaining edge of the variable matching crosses from the \(a,c\)
bank to the \(b\) bank. Directed toward \(b_{\pi i}\) it reads
\(g_i\), and directed away it reads \(g_i^{-1}\), for both the single
and double \(t\)-steps. Transport the \(a,c\) pairing to the \(b\)
bank by these crossing edges, giving a matching \(J_A\) on \(4k\)
terminals; let \(J_B\) be the fixed \(b\)-side pairing.
Each alternating polygon of \(J_A,J_B\) gives one word, up to inverse
and cyclic shift, reading \(g_i\) or its inverse at each occurrence
of a \(b_{\pi i}\) terminal. In particular assigning all \(g_i\) one
common generator gives a surjection onto \(\mathbb Z\).

Introduce the fixed local pairing \(P_0=(0\,3)(2\,4)\) at each \(b\)
index. Build a signed bipartite ribbon graph \(M\) as follows.

* The first vertices are the alternating circles of \(J_A,P_0\).
  They are the regions of the rooted tree just proved. At \(b_{\pi i}\)
  the local pair \(0,3\) corresponds to the \(a\)-end of the tree edge,
  while \(2,4\) corresponds to its \(c\)-end.
* The second vertices are the alternating circles of \(J_B,P_0\).
  These circles, their terminal names and their orders are fixed before
  choosing \(\pi\).
* Each of the \(2k\) local pairs of \(P_0\) joins its first and second
  containing circles. Its two ends specify the two sides of that
  ribbon. The boundary walks are precisely the alternating polygons
  of \(J_A,J_B\).

The number of components and the cycle equality for this graph can
equivalently be computed from the three involutions on the terminals.

## Eliminating the leaves

A pass after the single seam requires the old binary rows on \(g\)
to have rank \(k-1\). An exit switch changes their rank by at most one
in the original presentation, and the common-generator quotient still
survives before the switch. The all-ones vector is in the binary kernel.
Consequently if \(k>1\) each individual column is nonzero.

Choose a nonroot leaf of the region tree. Its \(a\)-pair joins the
two terminals of its own label \(i\) in \(J_A\); the corresponding
successive occurrences of \(g_i\) in a polygon have opposite signs.
Shortcut this pair through \(J_B\), dropping a trivial polygon if the
two matchings coincide on it. There remain just two occurrences of
\(g_i\), one at each \(c\)-terminal. They lie on distinct polygons by
the nonzero column. Orient those polygons to use opposite signs of
the letter. Eliminating \(g_i\) now concatenates the two residual
walks. In matching notation this bypasses \(i\) in the parent's region
cycle, and joins the two old \(J_B\) partners of its \(c\)-terminals.
This is the smaller rooted tree with \(J_B\) smoothed through its two
local pairs at the removed index. The elimination is exact in the
free group, and the binary rank drops by one. Repeat until one tree
edge remains.

In \(M\) the first shortcut removes its pendant \(a\)-edge and its
leaf vertex. The second removes its \(c\)-edge, whose two boundary
walks were distinct. Such an edge is a nonbridge: the rest of either
boundary supplies a bypass. Its removal merges the boundary walks.
These deletions preserve connectivity among all second-side vertices
of each initial component. A component can disappear only when the
first shortcut removes an isolated pair of leaf and second-side
vertex. At one remaining index the first vertices both have degree
one, so each component has exactly one second-side vertex. It follows
that **each original component has exactly one second-side vertex**.
It also satisfies the planar cycle equality. Deleting a dangling edge
removes one edge and vertex, and deleting a nonbridge on distinct
boundaries removes one edge and one boundary. Thus each component's
Euler genus is preserved down to the single-index graph or an isolated
pair, both planar.

Conversely, suppose every component is planar with a single second-side
vertex. For \(k>1\) the \(c\)-edge of any nonroot leaf is at a parent
of degree at least two. All these incident edges go to the same
second-side vertex. Hence the \(c\)-edge has a parallel edge and is a
nonbridge; in a planar connected graph its two boundary walks are
distinct. The leaf elimination applies and preserves the hypotheses.
At one remaining index the balanced word in its one letter freely
reduces, giving group \(\mathbb Z\). All previous eliminations were
exact. The common-generator map is the identity on the surviving
generator, so *all* \(g_i\) equal that generator in the old group.

## Checking the seam and counting the registrations

If the two seam sites lie on different directed old returns, the
switch merges their rows and cannot kill the cyclic quotient. If they
lie on the same directed return, the switch splits it into two. The
word on the portion between the two sites is \(g\) or \(g^{-1}\) in
the old group: one site is on the \(a,c\) side and the other on the
\(b\) side, and every edge label is the copy potential difference
with potential 1 on \(a,c\) and \(g\) on \(b\). The fixed pin circuits
have no \(b\) site. The new rows imply the old row, so the new group
is trivial. The matching-map cycle equality is preserved: \(\psi_0\)
loses one cycle and \(B\psi_0\) gains one, and the two merged
\(\psi_0\) cycles were already in the same matching orbit. This
proves the stated exact test.

In any permitted component of \(M\), the incident edges at its known
second-side circle split by first-side vertex in a noncrossing
partition. Alternating interleaved blocks would require a crossing
between disjoint paths joining two points of each block on the circle's
outward disk. At each block its first-side order is the reverse circle
order up to orientation: parallel edges between the same two vertices
must have opposite orders in a planar rotation system. Record these
partitions, and if needed one orientation per block and terminal side
per ribbon. This costs \(\exp(O(k))\), as the total size of the circles
is \(2k\). It recovers the actual matching \(J_A\) on the named \(b\)
terminals. Two registrations giving this same matching differ by a
renaming of the original connected \(a,c\) coefficient commuting with
\(S\), the two fixed pins and the original \(a,c\) matching. One
initial site fixes that renaming, giving at most \(8k\) choices. This
proves the bound.

[Direct polygon, binary-rank and native-word checks](verify_order_three_smoothing_tree.py)
