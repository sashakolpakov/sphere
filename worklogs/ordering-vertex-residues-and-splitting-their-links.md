# Ordering vertex residues and splitting their links

Here are two tests for the [two matching rules](two-closure-rules-for-a-flag-mother-matching.md)
in the flag mother. The first uses a vertex order, complementing the
[order of factor orbits](ordering-the-factor-orbits-in-the-flag-mother.md).
The second characterizes the optimum for the two rules by reversing
the additions. Both allow the six local edges of a packet to be
disconnected in the initial record.

Use the packet notation with $N$ packets, $2N$ faces, $e=N+v$ edges
and $v$ vertex residues. We assume distinct vertex residues within
each packet. Multiple edges and faces on the same vertices can be
kept as separate occurrences. The upper-bound problem can be put in
this regime at linear cost by using the four differently coloured
vertices in each chamber of the
[flag subdivision](pure-triple-origamis-encode-sphere-triangulations.md).
For the inverse keep the four ranks as bounded marks. Crossing each
rank is then the original rank-changing involution.

An angle joins two edges at an end in one triangular face. A marked
angle provides both readings of the matching pair at its two incident
packets. The graph $A$ on edge ends uses the known angles as links,
and $D$ identifies the opposite ends of each edge. We use two free
steps.

* Join two ends in the same component of $A$ when they form an angle.
* Join two local edges forming an angle when they are connected by known
  angles in a single packet.

Call these the vertex and packet rules. Both preserve components of
$D$. For a set of marks $S$ enabling full recovery, $D(S)$ must
therefore be connected. The cost in the matching bound is
$$
          \delta(S)=r_A(S)-r_D(S)\le |S|-e+1,
$$
where the ranks are forest ranks. In particular the number of action
classes admitting cost at most $d$ is at most $C^N d!$. Neither
the order used in the proof nor a global numbering of the residues
is required for the count.

## Sweeping the vertices

Fix any vertex order. At $x$ form the **lower link** $L_x$ with one
node for each edge $xy$ to an earlier vertex, and one link between
$xy,xz$ for each face $xyz$ with $y,z<x$. Write $c_x$ for its
component count, $i_x$ for its number of isolated nodes. An empty
graph has count zero. Then
$$
                \min_S\delta(S)\le 1-v+\sum_x c_x .               \tag{1}
$$

There is a sharper formula using the earlier stages. At every $y<x$
take the graph on ends at $y$ of edges whose two vertices are earlier
than $x$. Join ends by all angles there of faces entirely earlier
than $x$. In $L_x$ discard the isolated nodes and split each remaining
node $xy$ into parts according to these earlier components at $y$.
Specifically, the link for $xyz$ uses the component containing the
$y$ end of $yz$. Use only parts hit by at least one link. Call the
result $L'_x$, and let $h_x=c(L'_x)$. For a simple original edge graph,
using graph cycle rank $\beta$,
$$
\begin{split}
 \min_S\delta(S)&\le 1+\sum_x(h_x-c_x)\\
 &=1-v+\sum_x c_x-\sum_x\big(\beta(L_x)-\beta(L'_x)\big).          \tag{2}
\end{split}
$$
The subtraction can be made before choosing the marks. Both link
graphs and the earlier components are determined by the action and
the vertex order.

**Proof.** Mark one spanning forest of $L_x$ for each $x$. These are
angles at the largest vertex of their face. The vertex rule gives
all remaining angles at the largest vertex. The forests together
have $e-\sum_x c_x$ links.

At stage $x$ all angles of faces strictly earlier than $x$ have
already been recovered. In each component of $L'_x$ choose a first
link $xyz$ and mark its angle at $y$. Its third angle at $z$ follows
by the packet rule in the face. Reach the remaining links by following
incident links. If $xyw$ is next to a recovered $xyz$ at the same
part of $xy$, the ends of $yz,yw$ at $y$ are connected by earlier
angles. The end of $xy$ there is already joined to the end of $yz$.
Thus the angle of $xyw$ at $y$ follows by the vertex rule, and the
one at $w$ follows by the packet rule. This proves the induction,
using just one additional mark per component, including when its
only link is the first one. Every triangle is processed only at its
largest vertex. Counting all marks gives the first line of (2).

For the equality in (2), put
$$
              m_x=|V(L'_x)|-|V(L_x)|+i_x .
$$
Track the number of components in the graphs on ends of edges
inside a growing prefix of vertices, using every angle in that
prefix. On adding $x$, the ends there give $c_x$ components.
The isolated nodes of $L_x$ also add $i_x$ isolated ends at the
earlier vertices. Each other new end at $y$ joins the old components
indexed by the parts of $xy$. There can be several edges $xy$
with the same $y$ if multiple edges are allowed. In that case the
mergers made by different ends can repeat, so the number of actual
mergers $m_x^*$ is at most $m_x$. For a simple graph $m_x^*=m_x$,
and the final component count is $v$, giving
$$
                    \sum_x m_x=\sum_x(c_x+i_x)-v.
$$
Since $L'_x$ retains all links,
$\beta(L_x)-\beta(L'_x)=c_x-i_x+m_x-h_x$. Substitution gives (2).
Splitting nodes can only reduce cycle rank.

With parallel edges, keep the first upper bound of (2), and
alternatively at any stage use only $c_x-i_x+m_x^*$ additional
marks. For this second option traverse each nonisolated component
of $L_x$ starting with a marked angle at its first link as before.
When a new link $xyw$ shares the node $xy$ with an earlier link
$xyz$, the $y$ end of $xy$ has already been joined to an old end,
that of $yz$. If its angle to $yw$ does not yet follow by the
vertex rule, marking this angle merges two different classes of
old ends at $y$. This happens at most $m_x^*$ times in the stage.
Each time, the angle at $w$ follows by the packet rule. Taking
this option throughout proves (1) also with parallel edges since
$\sum_x m_x^*=\sum_x(c_x+i_x)-v$. One can choose the cheaper
option independently at each stage since both recover the entire
prefix. In particular, the saving to subtract in (1) in general is
$$
      \sum_x \max\{0,\beta(L_x)-\beta(L'_x)-(m_x-m_x^*)\}.
$$

## Reversing the free steps

The rest of the note allows parallel edges. At each vertex $x$
partition its incident ends into parts, each connected by angles
at $x$. Retain **all** angles internal to the parts. This describes
a state saturated under the vertex rule. Let $R$ be the
[split graph](recovering-packet-angles-from-a-split-vertex-graph.md):
its vertices are these parts, with one edge between the two indicated
parts for every original edge. In a packet $T$ write $R_T$ for
the graph of its six edges on their current ends in $R$.
The components on edges in $R_T$ are precisely the components
given by known angles there. Indeed at a packet vertex each pair
of incident local edges forms an angle.

Start with no splitting, so $R$ is the original connected edge
graph with $\beta(R)=N+1$. Perform the following operations.

1. Split a part at $x$ into two nonempty angularly connected parts.
2. Require some cycle of $R_T$ before the split to use two ends
   separated by this split at $x$, for some one packet $T$.

Such a split preserves connectivity and lowers $\beta(R)$ by one.
Indeed the rest of the cycle gives a path connecting the two new
parts. In the forward direction the packet rule recovers their
crossing angle and the vertex rule then restores the entire old
part.

**Exact reverse test.** The minimum final $\beta(R)$ over these
sequences equals $\min_S\delta(S)$ in the matching rules. In
particular any sequence of $r$ splits gives cost at most $N+1-r$.

To prove the converse, take a successful set of marks. Saturate
under the vertex rule initially and after every application of
the packet rule. Only steps merging two parts need be recorded.
These two parts are connected in $R_T$ by the known local path,
since the two local edges of the trigger are connected there.
After identifying the parts, a shortest path between them gives
a cycle as required. In fact the path cannot be a single edge
since no local edge has two ends at $x$. Reversing the merges
therefore gives an allowed sequence. The initial split graph on
the components of $A(S)$ is connected since $D(S)$ is, and has
cycle rank $e-c(A(S))+1=\delta(S)$, proving equality.

## A cycle-rank test at every stage

Use binary cycle spaces. Assume as in the matching bound for
passing actions that the first returns span the cycle space of
the graph $Q$ with packets as nodes and faces as edges. Inside
$Z_1(R)$ let $U$ be the span of all cycles in the $R_T$.
There is an exact test using only $Q$ and local data.

Call a face live if its three edges still form a triangle in $R$.
Delete the corresponding edge of $Q$ for every live face. In a
packet whose only cycle is a square, split its node into two
nodes of degree two as follows. Pick one diagonal of the square
on the original four vertices. The two triangular faces along
that diagonal belong together, and the two others belong together.
Use this pairing on the four ends of the packet. Write $Q'$ for
the resulting graph, retaining isolated nodes. Then
$$
                  \dim U=N+1-\beta(Q').                            \tag{3}
$$

Indeed each simple cycle of $R_T$ projects to an edge-simple closed
trail in $K_4$, necessarily a triangle or a square since all degrees
of the trail are even and at most three. If a square and a triangle
both survive, the triangle supplies a diagonal with both ends in
the parts used by the square. Thus the square is the sum of two
live triangles. If two distinct squares survive then at each corner
all three ends coincide in a part, so every triangle survives. This
leaves exactly the lone squares as additional generators.

Let $L$ send a face coordinate to its three-edge boundary in the
original graph. The rows of $L$ are the vectors of the first returns
on $Q$, read modulo two. Thus $L$ has rank $N+1$ and kernel the cut
space of $Q$. Its image is the entire original cycle space, also
of dimension $N+1$. Pair $Lz$ with $u\in Z_1(Q)$ by $z\cdot u$.
This pairing is well defined and perfect. The annihilator of $U$
requires zero on each live face and equal bits on the pair of faces
whose sum gives each lone square. The other pair has equal bits too
by conservation at the packet. These are exactly the conditions
for $Z_1(Q')$, proving (3).

After $r$ allowed splits the codimension of $U$ in $Z_1(R)$ is
$\beta(Q')-r$. This is nonnegative and nondecreasing. At each
split all new local cycles are old local cycles and at least the
one witnessing the split is lost, since it has odd degree at each
of the two new parts. Whenever $U\ne0$ some split is available.
Choose a cycle and a corner on it. Take a spanning tree of the
part at that corner containing the corresponding angular link,
and delete that link from the tree to supply the two new parts.
Thus at a terminal state the codimension is exactly the remaining
cost. Obtaining a uniform $O(N/\log(2N))$ bound on this cost by
choosing the splits is still required to deduce an exponential
bound by this method.

One useful sufficient condition for a split to cost zero in this
codimension is connectivity of the following graph. Use as nodes
the packets with a cycle separated by the split. Link two packets
across each live triangle separated by the split. At each such node
the loss inside its local cycle space is exactly one dimension,
by evaluating parity at one new part. Each link identifies the two
lost generators modulo the surviving cycles, using that triangle.
Connectivity therefore makes the total loss exactly one. This
condition can be checked before splitting.

## Processing each adjacency once

A stage may use any connected subgraph $U$ of a packet having at
least one edge. Request the angles between all incident pairs of
edges of $U$. Work in a list of stages covering all angles.
A repeated request for an angle already processed has no effect.
Compute the following score solely from the ordered requests.

* Partition ends at each original vertex by connectivity using all
  earlier requested angles.
* Form $R_U$ on the edges of $U$ with ends split according to these
  parts, keeping only parts incident to those edges. Score
  $\beta(U)-\beta(R_U)$.

There are successful marks of cost exactly
$$
                  N+1-\sum_U\big(\beta(U)-\beta(R_U)\big).        \tag{4}
$$
In particular for a whole packet the score is $3-\beta(R_T)$.
This allows processing faces or smaller pieces between the packets.

To see this, saturate the vertex rule before each stage, which
does not change the partition. Write $k=c(R_U)$, $p=|V(R_U)|$,
$q=|V(U)|$. Connecting the $k$ local components costs $k-1$
marks, by using requested angles connecting them in a tree.
Such angles exist because $U$ is connected. Each mark increases
the rank on ends, since connectivity through prior angles at
a vertex would already put the two edges in the same local
component. This also holds as the tree grows. All other requests
in the stage follow by the packet rule. The total increase on ends
is $p-q$. The difference $p-q-(k-1)$ is the score. Overall the
end rank grows from zero to $2e-v$, so the total marks have size
$2e-v$ minus the sum of scores. Each was independent even in
the presence of earlier inferred angles, hence the marks alone
have that same rank. Subtract $e-1$ to obtain (4).

**It suffices to optimize a list of triangles and squares.** A
simple cycle in a packet scores one if some corner has its two
ends in different parts, otherwise zero. Take the maximum length
$r$ of a list of such cycles, every one scoring one. Then
$$
                        \min_S\delta(S)=N+1-r .                    \tag{5}
$$
In one direction append two-edge paths at the end for every
missing angle. These score zero, so (4) applies. Conversely
take an optimal successful set and replay the reverse splits
described above in the forward direction. Use only the witnessing
cycles, in that order. Every corner of each earlier cycle was
available by the end of its step. Dropping all the initial
marks and any other angles can only refine the parts, so the
separated corner at each step still scores one. The number of
cycles is exactly the number of reverse splits, proving (5).

There is a graph-only interpretation when restricting (5) to
triangles. For each vertex residue $x$, let $Q_x$ be the subgraph
of the packet graph $Q$ on the packets and faces containing $x$.
This is the plane dual of the angle graph at $x$. Choose a
connected spanning subgraph of $Q$, then add a face for free
whenever the ends of its edge in $Q$ are already connected by
present edges in one of the three $Q_x$ for that face. The least
cycle rank of a starting graph permitting completion equals the
right side of (5) with triangles alone.

Indeed a triangle scores one exactly when at some corner its
angular link joins two components formed by earlier links. In
a connected plane graph this is equivalent to its dual edge
having a path between its ends using only later edges. A cut
avoiding the earlier links and containing this link gives the
path by duality. Conversely a dual cycle with this edge and
otherwise only later edges gives such a cut. Take a full order
of faces, appending unused faces if needed, then run it backwards.
The positive steps can all be added for free. The remaining edges
already connect $Q$ since a free step never merges two components.
Their cycle rank is $N+1$ minus the number of positive steps.
Conversely a successful starting graph gives a positive list
by reversing the order of the free steps.

[Checks of the sweep, reverse moves and dual ranks](verify_vertex_order_and_link_splits.py)
