# Weighted separators for permutation charts

Give each vertex a nonnegative mass and a deletion cost $w>0$.
Write $M=\sum_v w_v^2$. Allow loops and multiple edges. The genus
is the cycle-count genus, added over components. Deleting edges or
vertices cannot increase genus, so vertex-disjoint subgraphs have
summed genera at most the total.

For total genus $g>0$ there is a deletion of cost at most
$5\sqrt{gM}$ leaving plane lists.

First, in a rooted graph of genus $h$ with a spanning tree whose
root paths each cost at most $r$, delete paths of total cost at
most $4hr$. Take a spanning tree of the dual disjoint from the
given tree. It exists since any face cut gives an even primal
subgraph, so a nonempty cut cannot be supported on a tree. The
remaining $2h$ edges have endpoints on at most $4h$ root paths.
Their union with these paths has genus $h$. Indeed remove the dual
tree edges, each of which merges faces, and prune unused branches
of the primal tree. This leaves one face and rank $2h$. Consequently
the remaining vertices support only plane components. This argument
allows a root of cost zero.

Next choose $r>0$. In each connected component take shortest path
distances $d(v)$ from a root, charging every vertex including the
root. Use a uniform offset of $r\mathbb Z$. Delete vertices whose
intervals $(d(v)-w_v,d(v)]$ meet the grid. The expected cost is
at most $M/r$, so fix such an offset avoiding endpoint ties.

Surviving components lie in single bands by the shortest path
inequalities on edges. Process the vertices in bands according to
$d(v)$, keeping all induced edges on each growing prefix, including
deleted vertices. In a band add deleted vertices first. A deleted
nonroot has a shortest-path predecessor in an earlier band. Thus in
one original component the prefix before adding surviving components
is connected if nonempty. The initial component containing a surviving
root uses that root. In each other surviving component $B$, add a
temporary root of cost zero with the edges to the prefix redirected
to that root, preserving positions at $B$. Following shortest-path
predecessors gives root paths of cost at most $r$.

Let $k_B$ be the number of faces in the isolated lists on $B$
touched by redirected edges and $h_B$ its genus. Order the temporary
root to give genus at most $h_B+k_B-1$. For one touched face, insert
a root with edges in reverse order along the face, so all edges
after the first split faces. Use separate such roots and amalgamate
them by concatenating lists, at a genus increase of at most one per
amalgamation. Conversely adding $B$ to the actual prefix increases
genus by at least $h_B+k_B-1$. Add one edge per touched face first.
The first connects components. Every next one joins an untouched
$B$ face to a distinct face in the connected component, increasing
genus by one. The remaining edges cannot decrease genus. Thus the
summed rooted genera are at most $g$ by telescoping.

Apply the rooted construction, discard the temporary roots and set
$r=\sqrt{M/g}$. The cost is at most $M/r+4gr=5\sqrt{gM}$.

For a plane graph there is a deletion of cost at most $4\sqrt M$
so each remaining component has at most half the original mass.
Use those bands at $r=\sqrt M$. The rooted lists are plane.
At most one component has more than half the original mass.
Triangulate it by a zero-cost, zero-mass centre per face joined
to all corners, extending the tree to each centre by one incident
edge. A lone vertex can instead be deleted directly.

The complementary dual is a tree. Assign each vertex's mass to
an incident face. Choose a centroid face in the weighted dual tree,
with each branch of weight at most half. Delete root paths to its
three corners. For each branch, the primal edges separating its
faces from the rest form an even subgraph with one edge off the
primal tree, incident to the centroid face. Thus the cut is the
fundamental cycle of that edge, inside the deleted paths.
Each surviving vertex has all incident faces in one branch, and
neighbors have the same branch. This gives balance and cost.

## Cutting links

Give a vertex of degree at most $2w_v$ mass $w_v$, with
$1\le w_v\le U$ and total mass $N$. Then the graph can be divided
into parts of mass at most $U$ with
$$
                   O(\sqrt{gM}+\sqrt{MN/U})
$$
edges between parts. First use the genus deletion above and keep
each removed vertex as a singleton part. Apply the plane deletion
recursively to components with mass greater than $U$, again keeping
removed vertices as singleton parts. All crossing edges are covered
by deleted vertices.

For integer $j\ge0$, components processed at mass in
$(2^j U,2^{j+1} U]$ are vertex-disjoint by the halving property.
There are at most $N/(2^j U)$ of them. The sum of the square roots
of their respective squared-cost sums is at most
$\sqrt{MN/(2^j U)}$ by Cauchy–Schwarz. Sum over $j$ and use the
degree hypothesis.
