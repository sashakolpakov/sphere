# Charging only traversals outside a tree in a minimal positive tour

Use the free mother $F(t,p,q)$ with first returns
$t,p,q,pt,qt,qp^{-1}$ and the
[signed walk transfer](a-single-walk-group-in-the-three-layer-action.md#arbitrary-words-and-triangles).
We take a [minimal positive tour](paired-shortest-flags-and-minimal-positive-tours.md)
on $n\ge1$ names. Write its fixed cyclic list of coefficients as
$R_0,\ldots,R_{r-1}$, with $r\ge1$. Assume the right differences
$D_j=R_j^{-1}R_{j+1}$ act transitively together and
$$
                       \sum_j (n-c(D_j))=2n-2.
$$
Products act rightmost first. Vary $g$ in the symmetric group.
At each time $j$ take any selection of cycles of $gR_j$. Read one
positive product per selected cycle in traversal order, with the
letter $x_i$ at $i$. Also take **all** cycles at time zero as a
separate registration. Require these products to present the trivial
group on the $n$ letters. The full lists can always be used on a
passing tour.

## Two types of edges

Use $2n$ vertices $I_i,O_i$. Form a directed rotation graph $H$.

* For each $i$, group the times $0,\ldots,r-1$ into maximal
  **linear** runs of constant $R_j i$. Give each run one arrow
  $a_{j,i}:I_i\to O_{R_j i}$ shared by all its times.
* Add a separate protected arrow $b_i:I_i\to O_{R_0 i}$,
  immediately before time zero. Never merge a run across it.
* At $I_i$ use chronological cyclic order, at $O_i$ reverse
  chronological order. The incoming runs at any $O_k$ are exactly
  runs of constant $R_j^{-1}k$, so this specifies every rotation.

Now add the moving arrows $h_k:O_k\to I_{g k}$ outside $H$. A cycle
of $gR_j$ uses the two arrows $a_{j,i},h_{R_j i}$ at each visited $i$.
Registration uses $b_i,h_{R_0 i}$. Choose a spanning tree $T$ of the
full graph avoiding every protected arrow. The charge $W$ is the total
number of arrow occurrences **outside** $T$ in the selected cycles,
excluding registration. Thus each visit costs zero, one or two.
One can maximize the saved weight by an ordinary maximum spanning
tree on the allowed edges.

Let $N_W$ count the distinct $g$ admitting these choices with charge
at most $W$. For an absolute constant $K$,
$$
                N_W\le K^{n+W}\sum_{1\le M\le11n-6+W} S_{4M}.       \tag{1}
$$
In particular growth with $\log N_W/(n+W)$ unbounded suffices.
The number of phases, their cut positions and the selected cycle
indices are not part of the charge or of the requested readout.

## Coefficient rotations

Before compression use one arrow per time and site, as well as the
protected time. The graph is connected since two successive steps
between $I$ vertices can implement each right difference or its
inverse. For incidence rotation $\rho$ and reversal of arrow ends
$\alpha$, read the face cycles of $\rho\alpha$. Between two successive
times $j,j+1$ there is one face per cycle of $D_j$, by following
the later arrow forwards and the earlier one backwards. Include
the extra difference equal to one at the protected copy. The face
count is $(r+1)n-2n+2$, giving the plane equality. Deleting successive
copies within one run removes one of two consecutive parallel
arrows with orders opposite at its ends and removes one two-step
face. Thus the compressed $H$ is connected plane. The graph without
protected arrows is still connected by the ordinary time-zero
arrows. Its addition of the moving arrows therefore admits $T$.
Writing $e=|E(H)|$, we have
$$
          e=2n+\sum_{0\le j<r-1}|\operatorname{supp}D_j|
                         \le 6n-4.                                \tag{2}
$$

## The words and local rotations

Use all directed face walks of $H$, reading inverse letters backwards.
Add the alternating walks for registration and the selected cycles.
Pinning a tree of $H$ alone reduces these words exactly to the stated
group test. Indeed the edges outside that tree join the faces as
a tree. The face graph is connected by transitivity of the rotation
and reversal. A nonempty cut supported on the original tree would be
an even nonempty subgraph of that tree, by summing the corresponding
face walks modulo two. Euler gives the edge count. Thus successive
leaves force all remaining coefficient labels to one, in any group.
Label $h_k$ by $x_{g k}$. The remaining words are the selected products
and registration up to cyclic shifts. Changing to $T$ preserves this
based presentation by vertex changes of coordinates, taking the
factor at a chosen root to be one and propagating along the tree.

At each original vertex the local turn graph has one vertex for
each incident end in $H$ and one for its moving end. The face
turns give a circuit through the former vertices in the rotation
of $H$. The other turns join them to the moving end. More precisely,
at an end $d$ in $H$ use the cyclic list consisting of the departing
face occurrence, the alternating uses in local time order, and the
arriving face occurrence. The local time order is chronological
at $I$ and reversed at $O$, as in the construction of $H$. At the
moving end use the reverse of the list of alternating turns around
the circuit, including the same local orders within each run.
These orders give a plane wheel with parallel spokes, since the
spokes occur in opposite orders at the circuit and centre. It is
connected even if some circuit vertices have no spokes, because
of registration. At opposite ends of every coefficient edge the
departing and arriving faces trade places and the intermediate
list reverses. At opposite ends of a moving edge its times of use
are identical and the local time sense reverses. Thus the two
orders at each edge are opposite as required.

## Contracting the tree

Delete the traversals of $T$ from all words, splicing the adjacent
turns. Retain occurrences literally, including adjacent inverse
letters. At the level of local rotations, each tree contraction
takes two distinct vertex systems, erases the vertices of their
turn graphs belonging to the contracted ends and joins the loose
turns at equal occurrences. Opposite cyclic orders therefore preserve
the plane test component by component. Explicitly, in plane
representations remove a small disk about each of the two vertices
and pair its incident stubs with the opposite list on the other
circle. Gluing these two boundaries preserves planarity. A loop at
a removed vertex gives a strand with both ends on its circle.
Closed strands without remaining ends are discarded, as are empty
words. This operation can be iterated in a tree since the next two
systems are always at distinct vertices. The rotations on surviving
ends are unchanged.

Here connectivity of the final turn graph requires a separate check.
Write $T_H=T\cap E(H)$. In $H/T_H$ the original face turns join
the incident ends in a circuit at every vertex. This follows by
concatenating the two rotations at each contraction of a forest edge,
or by deleting its two darts from their face cycles. Every vertex of
$H/T_H$ still has a protected incidence, since every original vertex
did. The contracted moving arrows connect these circuits as a tree,
since they are the other edges of $T$. For each such arrow the
registration now contains a direct turn between the two protected
ends at its original vertices. Every surviving moving end has a
registration turn to a protected end. Hence all remaining ends are
connected, even when $H/T_H$ has just one vertex. Every surviving
edge is used.

The signed walk transfer applies at the resulting single vertex.
If $t_h$ moving arrows were contracted, the length is
$$
   M=2(e-|T_H|)+2n-t_h+W_{\rm actual}
     =2e-2n+2+t_h+W_{\rm actual}\le 11n-6+W,
$$
using $|T_H|+t_h=2n-1$, $t_h\le n$ and (2).

## Reconstruction

Use the at most 48 readings of the signed walk transfer. Mark the
orientations and types of surviving edges, distinguish protected
ones, and mark the face and registration walks with their directions.
These are finite-alphabet marks, even when two words coincide.
Record $T_H$ as a subset of the fixed $e$ edges. Only its membership
is needed, with no order of contractions.

The marked directed face walks supply the permutation of darts of
$H/T_H$ advancing each dart to its successor. Every surviving
coefficient edge occurs once each way. Multiplication on the right
by dart reversal recovers the vertex rotations. The resulting
rotation graph is connected and prescribed from $H,T_H$. One
specified protected dart in working coordinates fixes the identification
by propagation under rotation and reversal. This costs at most $2e$
choices. Thus every protected edge has its original name, including
in the presence of repeated parallel edges.

After $b_i$ in registration, the next protected edge, skipping a
surviving moving arrow if present, is $b_{gR_0 i}$. This gives $g$
on the original names even if every moving arrow was contracted.
The marks and extra choices take $O(M+n)$ bits. Summing over the
allowed lengths proves (1).

One can also vary the clocks and count isomorphism classes of the
compressed rotation graph $H$ with the protected matching, the two
vertex classes and the extra moving matching. Record the unnumbered
rooted $H$ first by a rooted plane spanning tree, counts of unused
ends at its corners, a noncrossing matching of the remaining ends
in contour order and finite edge and vertex marks. These data cost
$O(e)$ bits. The same reconstruction then applies. This last version
counts no distinction between schedules giving the same marked
rotation graph with the same moving matching.

[Checks of run orders, contraction, charges and recovery](verify_sparse_transfer.py)

## Exact minimization using two spanning trees

For any passing $g$ take the graph $\Gamma$ of
[adjacent orbits](recovering-the-left-multiplier-from-an-arc-in-the-mother.md#two-trees-for-each-pair)
for the full cyclic list **including** the extra registration.
Its edges are the individual cycle words. For an edge $C$ give
each of its two-arrow visits cost equal to the number of arrows
outside $T$, except that registration costs zero. Write $w_T(C)$
for the sum. Then the minimum charge over all successful selections
and trees is exactly
$$
                \min_{T,S}\ \sum_{C\notin S} w_T(C),              \tag{3}
$$
where $S$ is any spanning tree in $\Gamma$. In particular there
is no group search over subsets. For fixed $T$ take a maximum
weight spanning tree $S$. For fixed $S$ take a maximum weight
spanning tree $T$ with the registration arrows excluded and weights
counting occurrences in the nonregistration cycles outside $S$.
These two separate optimizations do not claim that alternating
them gives a global minimum.

Indeed a successful selection together with registration has full
binary rank. The projection of the **whole** dependency space must
surject onto the omitted coordinates because the kept rows span
all rows. The dependency space is exactly the cut space. Its projection onto those coordinates
has full dimension precisely when the omitted graph is a forest.
Extend that forest to a spanning tree $S$. Conversely every such
tree can be dropped over arbitrary groups. At a leaf of the omitted
forest all products but one hold in a connected plane adjacent
pair. The [last product follows](partial-injections-in-the-six-return-mother.md#the-plane-identity).
Iterate until every product holds. Adding back every registration
cycle preserves the group and costs zero, proving (3).

## Local orders without a clock

The transfer before (3) also works without a sequence of coefficients.
Use any connected plane bipartite rotation $H$ with $e$ edges from
$I$ to $O$, a protected perfect matching $b$, and $H-b$ connected.
Take any moving matching $h$ back from $O$ to $I$. Include the
registration cycles of $hb$. The other walks may be arbitrary
alternating products of unprotected coefficient edges and moving
edges, allowing repetitions. On making all coefficient edges unit,
these walks and registration must kill the $n$ moving letters.
Use the following incidence rule.

* At each coefficient edge order its alternating occurrences at its
  $I$ end, using the reverse order at its $O$ end. At a vertex
  concatenate these lists in the rotation of $H$.
* For every moving edge these concatenations at its two ends must
  give opposite orders on its occurrences via the alternating turns.

The local rotations in the proof use precisely this rule. With
the same tree contraction the length is $2e-2n+2+t_h+W_{\rm actual}$.
The count uses $2^{O(e+W)}$ auxiliary choices. This permits repeated
turns that are consecutive at both ends in reverse orders to use a
single coefficient edge.

For instance, require $T$ to contain all moving edges. After contracting
them the unprotected coefficient edges give a connected multigraph
on the $n$ letters. Each transition from one moving letter to the next
uses exactly one edge of that multigraph. Choose any spanning tree
there. Every transition using a tree edge is then free, however often
it occurs in the words. Thus $W$ is just the number of transitions
outside that tree. Registration still reads the order even when
none of its moving edges survives.
