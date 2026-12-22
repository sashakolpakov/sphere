# A short walk and the binary cycle space of the coset graph

Here is a multiplicity bound for the
[opposite conjugates](opposite-conjugates-in-the-flag-mother.md)
in $\Gamma=A_4*_{C_3}S_3$. It works with labelled edge sets,
including bridges, large series classes and all orders at
separating pairs.

**Walk lemma.** Fix a binary subspace $Z$ on $q$ named coordinates
and an ordering of those coordinates. There are at most
$$
                        2^{O(q+L)}
$$
connected loopless multigraphs of maximum degree three with those
edge names, up to vertex renaming, with cycle space $Z$ and admitting
a closed walk of length at most $L$ that crosses the edges in the
prescribed order as a subsequence. Edges of the walk may recur.
The walk itself need not be given.

We prove the lemma, then apply it to the short square. All recorded
orders in the proof can be taken relative to the given names.

## Reading the components and the three-edge cuts

Use a matrix with columns any basis of $Z$. The vector $m_i$ in
row $i$ evaluates the $i$ coordinate on cycles. Zero rows give
exactly the bridges. Group the other edges by equality of $m_i$,
calling each class a series class. Every cycle uses a whole
class or misses it. Distinct classes admit a cycle using the
first and missing the second, by independence of the two
distinct nonzero binary forms.

Delete the bridges. In each resulting component with edges,
any two edges are related by a chain of intersecting simple
cycles, where intersection means sharing an edge. Indeed every
edge is on a simple cycle, and cycles through a common vertex
share an edge by the degree bound. So the labelled edge sets
of these components are known from $Z$, using its minimal
nonempty supports. Isolated vertices will be handled separately.

At a vertex of degree two the two incident edges have the same
class. At degree three the three classes are distinct and
their three vectors sum to zero. There are only $O(q)$ possible
unordered triples of this kind. To see this, in one bridgeless
component contract all but one edge per class. The contracted
set is a forest since it contains no whole class. Projection
onto the retained edges is an isomorphism of cycle spaces,
by injectivity and the unchanged cycle rank. The contracted
graph can have loops. It has no cuts of sizes one or two, by
the nonzero distinct rows. A sum-zero triple is a cut of size
three, by the orthogonality of cuts and cycles. For instance,
one can integrate an edge indicator orthogonal to cycles from
a root to obtain a vertex indicator giving the cut.

The shores of these cuts away from the root form a laminar
family. If two shores cross with four nonempty parts, both
their intersection and union have cuts of size at least three.
Since the original sizes sum to six, there are no edges
joining the two differences and both new cuts have size
three. Applying the same argument with one shore complemented
excludes edges between the intersection and the outside.
All four parts now have cuts of size three. The original
shore, the union of two such parts, must have even cut size,
a contradiction. A laminar family on $k$ points has at most
$2k-1$ nonempty members for $k>0$, by including the full set
and singletons and counting branching nodes. This proves the
linear bound. Record the multiset of vertex triples in unary
in this inventory, at a total cost of $O(q)$ bits.

## Ordering all series classes at linear cost

Fix a class $S$ in its bridgeless component $B$. In $B-S$ every
remaining edge is still on a cycle, since it has a different
nonzero row. Thus the edge sets of nonempty components are known
as before, by restricting to cycles missing $S$. Moreover every
other class of $B$ belongs to just one such component. There is
a cycle using that class and avoiding $S$, and some simple cycle
in its decomposition uses the entire class.

Contracting the components of $B-S$, including isolated vertices,
leaves a single circuit on the edges of $S$. Indeed any simple
cycle of the contracted graph lifts to a cycle of $B$ by connecting
the ends within each component. It must use all of $S$. Every edge
is on a cycle since contracting preserves the absence of bridges.
This includes a loop for $|S|=1$ and a digon for $|S|=2$.

To specify this circuit, consider $2|S|$ positions alternating
between vertices and edge midpoints. Take the marked occurrences
in the supplied order of all the edges of $S$ and of one agreed
edge from each nonempty component of $B-S$. An occurrence of an
edge in $S$ marks its midpoint and an occurrence of a component
representative marks its vertex. Use the first position as origin.
Specify signed distances to the successive positions in this
known subsequence, using one orientation of the circuit. Empty
vertex positions are the isolated vertices.

These distances can be taken along the given walk projected to
the circuit. A trip out of $B$ along bridges returns to the
same vertex, and every step inside a component of $B-S$ is
constant on projection. Every crossing of an edge of $S$ costs
two half steps. Thus the sum of absolute distances across **all**
classes is at most $2L$. Unary recording with signs and separators
uses $O(q+L)$ bits. No pointers to the representative positions
in the walk are needed.

For each isolated vertex the two incident edges of $S$ are
now known. For a recorded triple $S,T,U$, its incidence with
$S$ must be in the component of $B-S$ containing $T$ and $U$.
This determines a vertex on the recorded circuit. There are
just two incident ends of $S$ to choose from. Use one bit for
this choice and likewise for $T,U$. These choices reconstruct
all the degree-three vertices, also when a triple occurs twice.
Thus the entire graph with bridges deleted is recovered apart
from the isolated vertices created by deleting bridges.

## Reattaching the bridges

Contract each bridgeless component to a node, treating an isolated
vertex as a node too. The resulting graph is a tree. Root it at
the node containing the start of the walk. In each known nonempty
component specify the starting vertex for the root or the entry
vertex from its parent otherwise. Give each original vertex a list
of at most three ports in a local order, recording the incident
internal edges by local positions in the reconstructed graph,
and which ports lead to children or to the parent. This is
$O(q)$ bits, including the choice of one entry vertex per component
since the sum of component sizes is at most $2q$ for $q>0$.

For each step of the walk record whether it is an internal step,
goes down the tree or goes up. Give the local outgoing port and
mark the $q$ steps of the specified subsequence. The down and up
steps match by the usual parenthesis rule. Each down step starts
one excursion into a child, ending at its matching up step.
Record the same local data for isolated vertices in the order
they are first identified below.

To decode, start with the whole walk at the root. At any node
the decoder has **all** intervals visiting it from its parent.
Within these intervals skip the subexcursions, using the
parentheses. If any remaining internal step is marked, its edge
name identifies the component. If none is marked, the node is
an isolated vertex, since every internal edge anywhere in the
graph has a marked crossing. This also identifies the root.

Replay these intervals from the specified entry vertex using the
port numbers. Skipped excursions return to their exact starting
ports. Thus the down steps are grouped by the physical child port
used at the current vertex. They supply all the intervals for each
child because the contracted graph is a tree. The marked crossings
in either direction give every bridge its name. Process children
in order of first down step. This recursion needs no permutations
at high-degree nodes of the contracted tree. It finishes the
proof of the walk lemma.

## Application to the flag mother

Fix $A,C$ on $q$ names as in the [short square](closing_shores.md).
Both have only transpositions and triples. Write $\lambda(i)$
for the fixed $CA$ cycle at $i$. On the set of these cycles take
the binary vectors
$$
      H_i=\mathbf e_{\lambda(i)}+\mathbf e_{\lambda(C i)}.
$$
Take $v^2 C=A v$ and require the binary character test
for $x_{C^{-1}i}=x_i x_{v i}$. Put
$$
        m_i=H_i+H_{v i}+H_{v C i},\qquad
        Z(v)=\text{column space of the matrix with rows }m_i.   \tag{1}
$$
Thus the coordinates of $Z(v)$ are the original $q$ names.

**Multiplicity theorem.** At fixed $A,C$, each space $Z(v)$
arises from at most $2^{O(q)}$ such $v$. In particular this holds
at each fixed list $(H_{v i})_i$ and does not require full
nonabelian triviality.

Indeed take $r=vC$ and $p=v C v^{-1}$. In the basis calculation
of the [opposite conjugates](opposite-conjugates-in-the-flag-mother.md#an-integral-basis-carried-by-the-coset-graph)
rename edge $r i$ by $i$. Its ends are now the $C$ and $r$ cycles
of $i$ because $r^{-1}p r=C$. In these coordinates the rows are
exactly (1) by the equation $h_{v C i}=h_i h_{v i}$ there.
Keeping the pinned column makes no difference to the column
space since all columns sum to zero. Hence $Z(v)$ is the entire
binary cycle space of this connected graph.

The fixed $A,C$ Schreier graph supplies the order for the walk
lemma. Traverse a spanning tree in both directions and at first
visits mark the names. In the graph of $C,r$ the step $C$ just
changes edges at a shared vertex, and
$$
                        A=r C^{-1} r C r^{-1}
$$
costs at most five such changes. The inverse steps have the
same bounds. This gives a closed walk of length $O(q)$ visiting
the edges in the fixed order. Formally one can start at the
$C$ end of each edge, cross it and return when marking it,
and simulate each change by walking to the shared vertex and
then to the $C$ end of the next edge. Thus every mark is on
an actual crossing. The walk lemma gives at most $2^{O(q)}$
graphs. Choosing the two parts and a cyclic order at each
vertex costs at most another exponential factor and recovers
$r$, hence $v=r C^{-1}$.

## A bound and an equivalent lower target

For the same coefficient table let $n_z$ count the occurrences
of $z$ among the **known** $H_i$. A direct upper bound for
the number of binary passes is
$$
                   2^{O(q)}\frac{q!}{\prod_z n_z!} .             \tag{2}
$$
Consequently bounded Shannon entropy of the empirical distribution
$n_z/q$ gives an exponential bound, by the multinomial theorem.
The multiplicity theorem can be sharper than (2) since it
only needs the column space.

Restrict now to the full group test. In the universal comparison
one can replace the number of passing permutations at one table
by the number of distinct binary spaces (1) that they realize.
One can equally use the number of distinct ordered lists
$(H_{v i})_i$. Both replacements change the count by a factor
between $1$ and $2^{O(q)}$. For example, to obtain unbounded
$\log S_N/N$ it is necessary and sufficient to obtain unbounded
logarithm per name of the number of these lists on passing
solutions, maximizing over admissible fixed tables of each size.
Binary rank alone does not suffice for the lower implication.

[Checks of the labelled reconstruction and the square coordinates](verify_short_walk_cycle_space.py).
