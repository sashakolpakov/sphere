# Four layers with arbitrary endpoints in the matching mother

Let $A,B$ be matchings on disjoint supports partitioning $n=2m$
sites, and let $D=AB$. Let $P$ be any permutation with
$\langle P,D\rangle$ transitive. In the matching mother use exactly
the four layers
$$
                   P,\quad PA,\quad PD,\quad PB.
$$
Keep all cycle words. There is **no** single-cycle condition.
We give the group, the necessary plane tests, and an inverse showing
that four layers in this form already carry the whole growth problem.

Take a graph with vertices the cycles of $P$ and edges the pairs
of $D$, joining the cycles at the two sites. Give the latter
opposite readings $z_i=z_{Di}^{-1}$ and pin a spanning tree.
Use these three sets of cycle products.

* On $PA$ read only $A$ sites.
* On $PB$ read only $B$ sites.
* On $PD$ read every site.

Let $L_n$ count simultaneous conjugacy classes of triples $P,A,B$
for which this group is trivial. For the unrestricted count $S_N$,
$$
                  S_N\le L_{24N},\qquad L_n\le 48 S_{2n}.
$$
In the first inequality one may require $P$ to interchange the two
supports and every cycle of $P$ to have length four, every cycle
of $PD$ length six. Separately, for one-vertex inputs one may instead require
all four pairs below to be transitive, allowing an exponential
factor in the count.

## The four words and the necessary equalities

Use the four-colour table of matchings
$$
                            1,\ A,\ P,\ PB
$$
between the two shores. It is connected by the assumed transitivity.
The six two-colour returns are exactly the pure $A,B$ returns
and the four layers, up to cyclic changes of origin. Indeed,
$P^{-1}(PB)=B$, and the two products starting with the $A$
matching are $PA$ and $PBA$ after taking the $A$ edge backwards.
Keep arrow labels in traversal order. Set the first matching
to one, identifying the two shores. Replace the $PB$ labels
by labels on the two-step $B$ arrows followed by the $P$ arrows
at their targets. This change is invertible. The pure returns
make the $A,B$ labels unit at fixed sites and opposite on pairs.
Set all these labels to one by vertex changes, possible because
the two matchings are disjoint and together form a forest.
The remaining vertex changes have one value per $D$ pair.
Thus one has exactly the moving $P$ labels and the four layer
words. By the [four-colour transfer](a-single-walk-group-in-the-three-layer-action.md#the-mother-and-the-three-blocks)
this action costs $2n$. Ordering the colours and choosing the
first shore recover $P,A,B$ up to simultaneous renaming, giving
at most 48 readings.

Write the moving labels $p_i^{-1}p_{Pi}$, possible by
the $P$ products with one common left multiplier available per
$P$ cycle. On a layer $PS$ the cycle products then read
$p_i p_{Si}^{-1}$ after shifting the cut. Rooting the square vertices
allows one $p$ per pair to be set to one by common right changes
there. The remaining labels $z_i=p_i p_{Di}^{-1}$ transform by the
left changes at $P$ vertices, exactly the graph gauge that permits
the stated tree pins. Equivalently, from any edge labels choose
$p$ separately on each pair with those differences and from these
recover all moving labels. This proves the stated presentation.

Write $o(E,F)$ for joint orbit count, with isolated vertices included.
Put
$$
 u=o(P,A),\quad v=o(P,B),\quad p=o(PD,A),\quad q=o(PD,B).
$$
Each of the four pairs here must be plane on its components, that is
$$
            \delta(E,F)=n+2o(E,F)-c(E)-c(F)-c(EF)=0.
$$
Indeed the three lists before pinning have $c(PA)+c(PB)+c(PD)$
binary rows. Their dependencies include $u,v$ independent component
constants on the first two lists. On the last list put a function
constant on the $p$ components and copy it to the $PB$ list,
using $PB=PD A$. Each $A$ edge then cancels in the last list and
each $B$ edge cancels between the two lists. Likewise use the $q$
components and the $PA$ list. These last-list spaces intersect
in just the constants by transitivity, adding at least $p+q-1$
independent dependencies. Hence row rank is at most
$$
 c(PA)+c(PB)+c(PD)-u-v-p-q+1
       = m-c(P)+1-\tfrac12\sum\delta .
$$
The sum is over the four pairs, each term nonnegative by the
permutation Euler inequality. The pinned graph has $m-c(P)+1$
letters, proving the assertion even for full binary rank.

## An exact product test on three sets of components

Under the plane equalities form the graph with vertex classes
$p,v,u$ from the corresponding joint orbits. Give it one edge $g_i$
per $PB$ cycle directed from its $p$ vertex to its $v$ vertex,
and one edge $h_i$ per $P$ cycle from its $v$ vertex to its $u$
vertex. These incidences are defined since $PB=PD A$ and $P,PB$
generate the middle orbits. The $h$ graph is connected by
transitivity, and every $p$ vertex meets a $g$ edge.
Pin any tree and impose only
$$
                  g_i h_i=g_{Ai} h_{Ai}\qquad(i\in\mathrm{supp}(A)).
                                                                  \tag{1}
$$
This gives exactly the based group above.

For the calculation use the plane graph fact that circuit products
on $EF$ make the $F$ edge labels gradients on $E$ vertices when
$F$ is a matching and the pair is plane. In each component pin a
tree. The remaining edges form a tree on the $EF$ cycles by Euler
and connectivity. Indeed a cut missed by those edges would be an
even subgraph of the pinned tree, by summing its circuit words
modulo two. Removing leaves kills every remaining label.

Apply this first to $P,A$ to set all $A$ labels to one, leaving one
vertex change per $u$ component. By $P,B$ the other labels are now
$h_i^{-1} h_{Bi}$ with $h$ constant on $P$ cycles, up to a common
left factor per $v$ component. Write $V=PB$. In particular the
$PB$ transitions have labels $h_i^{-1}h_{Vi}$. On changing $V$ to
$VA=PD$, substitute these prefixes as before. The $A$ edges now
carry $h_i h_{Ai}^{-1}$ on the $V$ cycles. By planarity of $V,A$
their products vanish precisely when these are gradients
$g_i^{-1}g_{Ai}$ on those cycles, giving (1). The $g$ are determined
up to one left factor per $p$ component. Together the remaining
changes act precisely at the vertices $p,v,u$ of this graph,
which proves the assertion after a tree pin. All calculations
use ordered products in arbitrary groups.

## A small number of unpinned edges at any corner

For $r=c(P)-u-v+1$ the number of such triples at fixed $n,r$
is at most $\exp(O(n))\,r!$. Indeed the $P$ vertices are edges
of the connected incidence graph on $u,v$. In each of its nodes
the plane rotation graph of the corresponding colour, with one
vertex per $P$ cycle in that component, costs exponentially many
choices in its size. Ignore opposite-colour sites by first return
for now. A component with no edges is a single isolated vertex.
For a nonempty plane graph use the usual rooted tree, corner counts
and noncrossing pairing of the remaining ends.

Choose a spanning tree of the incidence graph. Root the node maps
at their parent vertices, giving each a deterministic ordering of
its remaining vertices. Record for each of these vertices whether
it leads to a child or belongs to a nontree edge. Attach the child
maps in this order. The resulting ordered tree and all marks cost
$O(n)$ bits, since local sizes sum to $O(n)$. The remaining $r$
pairs require only a bijection between the two lists of marked
nontree slots, costing at most $r!$ choices. Finally
interleave the two local rotations at each $P$ vertex at exponential
cost in its degree, including their cyclic offsets. This proves
the bound. The same argument at $PA,PB,PD$ follows by rotating
or reversing the four layers. Thus superexponential growth
requires many unpinned edges at **every** corner.

## Direct inverse from the unrestricted flag action

Use the [rank-flag table](a-rigid-pair-and-one-free-permutation-for-the-sphere-count.md#splicing-the-two-returns-through-the-same-sheet)
on $12N$ black names. In colour order $0,2,3,1$ write its four
matchings as $1,A_0,P_0,P_0B_0$ by naming the second shore using
colour 0. Here $A_0,B_0,P_0$ are fixed-point-free involutions
since each uses two nonconsecutive ranks and the two moves change
distinct flags. Also $P_0 B_0 A_0$ is the two-colour return of
ranks 2 and 1 on one shore. It has cycles of length three, as these
moves run around a fixed vertex in a tetrahedron. Thus the two
first returns below double to lengths four and six. Split each name into $i_0,i_1$ and set
$$
       P:i_0\longmapsto i_1\longmapsto(P_0i)_0,\qquad
       A=(A_0\text{ on bank }0),\qquad B=(B_0\text{ on bank }1).
$$
In particular the new action is transitive. To compare the
presentations keep the labels of $A,B$ as well as those of $P$.
Use the same calculation with the six returns above, **before**
normalizing $A,B$. Set the new arrows $i_0\to i_1$ to one by
independent vertex changes on the second bank. The pure returns
on fixed sites kill their loop labels. The four layers now have
first returns $P_0,P_0 A_0,P_0 B_0 A_0,P_0 B_0$ on bank zero,
with the same ordered labels as the original six-return table.
Indeed $A_0$ acts before the trivial first arrow, and $B_0$
acts after it and before the second arrow of $P$. The remaining
vertex changes agree across the two banks at each name. Conversely
the old arrows supply these new labels, proving equality of based
groups.

The support of $A$ identifies bank zero. On it read $A_0=A$,
$P_0=P^2$ and $B_0=P^{-1} B P$. This recovers the rank-coloured
table up to renaming. Its internal rank moves recover the old flags
and the remaining move their face identifications. No additional
marks are required. Choosing one of the two shore assignments for
each original input therefore suffices for the first inequality.

## A different inverse with all four pairs transitive

Take the balanced matching chart $X,Z,A$ of the
[six-run construction](six-monotone-runs-in-the-two-tree-mother.md#the-chart-to-be-represented)
on $2a$ old sites with $x+z=a+2$, $x=c(X)$ and $z=c(Z)$.
For a one-vertex input of size $N$ we have $a=6N$.
Perform just [the middle blue expansion](six-monotone-runs-in-the-two-tree-mother.md#introducing-the-middle-blue-batches).
This gives $P=R$ on $4a$ sites and a perfect matching $B$ of
the new sites. First returns of $P,PB$ on the old sites are $X,Z$
with every cycle meeting the old sites. Thus $(P,A),(PB,A)$ are
transitive and plane by the old tests. Also $(P,B)$ is transitive
by transitivity of $X,Z$ and plane by $x+z=a+2$. The fourth
pair is transitive by the old $(XA,ZA)$ connectivity and plane
by the old cycle counts. Hence $u=v=p=q=1$ and (1) is precisely
the chart presentation with one $g$ and one $h$ pinned. The
sites of $A$ and the two first returns recover the input up to
simultaneous renaming. As in the six-run proof, the ambiguity in
naming a given fixed pair is at most $2a$ by transitivity.
This proves $s_N\le K^N L_{24N}^{\rm tr}$ for the one-vertex count $s_N$
and the all-transitive restriction, with an absolute $K$.

[Permutation, rank and group checks](verify_four_nonfull_layers.py)
