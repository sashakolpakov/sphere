# Active occurrences and singleton letters in the prism

Use the [prism test](prism-windows-in-the-positive-mother.md) with
$b\ge4$ even layers on $h>1$ names. The permutations $\sigma_i$ are
jointly transitive and each adjacent pair is plane in the product
convention on each joint orbit. Products of permutations act rightmost
first. Set
$$
 \Omega=\{(i,j):\sigma_i j\ne j\},\qquad s=|\Omega|.
$$
Every name occurs in this set. There is a positive two-list test on
$s$ positions with exactly the same based group as the prism. Its
simultaneous classes, with the marks below, have a direct sphere count
at size $8s$. This retains cyclic chronology along each name and all
nontrivial cycles of moves, with no uniform bound on $b$.

## Two permutations and marks

On $\Omega$ let $R(i,j)=(i,\sigma_i j)$, and let $\alpha$ take a
position to the next active occurrence of its name in cyclic level
order. Mark a position if there is at least one fixed intervening level
before that next occurrence. Define $\eta$ from $R$ by skipping marked
positions in each cycle and fixing every skipped position, discarding
empty cycles. Put
$$
 \gamma=R^{-1}\alpha,\qquad A=\alpha\eta\alpha^{-1}.
$$
The original transitivity gives transitivity of $R,\alpha$. Indeed the
$\alpha$ cycles are the names, and the $R$ cycles identify the actions
within each layer.

The vertices of a connected directed graph are the joint orbits $[x]$
of $R,A$. Use an edge per $\eta$ cycle, directed
$[x]\to[\alpha x]$, with label $z_x$ constant on the cycle.
These endpoints agree throughout each cycle by the definitions.
Connectivity follows from transitivity. Pin a spanning tree and impose
the positive products around the cycles of
$$
                          \alpha,\qquad \gamma .                  \tag{1}
$$
Both products follow closed walks since $[\gamma x]=[\alpha x]$.
As usual the unpinned requirement is that every solution in every
group be a vertex gradient $z_x=g_{[x]}^{-1}g_{[\alpha x]}$.

To verify the equivalence, keep the original prism notation. A letter
$D_{i,j}$ goes from $H_{i-1}(j)$ to $H_i(j)$, where $H_i$ denotes
the joint components of $\sigma_i,\sigma_{i+1}$. Keep precisely the
vertices that are sources of active letters. At level $i$ these
retained sources are the $H_{i-1}$ components meeting
$\operatorname{supp}\sigma_i$. Their partition there is given by
$\sigma_i$ and the first return of $\sigma_{i-1}$ on this support,
including its fixed points. Indeed the deleted sites are fixed by
$\sigma_i$. The latter first return is exactly $A$ on the active
positions of level $i$. Each nontrivial cycle comes from immediate
steps from the preceding layer, and every arrival across a gap is
fixed by $A$. Thus the retained vertices are precisely $[x]$.
The pair $R,A$ is plane on each component. Removing points fixed by
one permutation from an incidence pair drops leaves, with any whole
discarded component left out. This preserves plane equality.

For $x=(i,j)$ let $z_x$ be the original label $D_{i,j}$ followed
by the product along the intervening fixed levels at name $j$.
Each intervening edge is a singleton $\sigma$ cycle. Its internal
vertices along the gap have only those two consecutive incident edges.
Thus one can set all but the final edge of each such gap to one by
coordinate changes at the internal vertices. If all positions of an
$R$ cycle are marked, its active edge ends at a vertex incident to no
other active edge. Set this edge to one too, by a change at that
vertex. Otherwise the active edge label is the $z$ value at any of its
unmarked positions. These changes use disjoint internal paths and the
indicated terminal stars, all attached to retained vertices. They pin
a forest having one retained vertex per component. The remaining
labels are equivalent to $z$ constant on the $\eta$ cycles. Indeed
the last edge of each nonempty gap is recovered by cancelling its
active prefix. Only the coordinate changes at retained vertices remain.

The first prism words now read $z$ on $\alpha$. In the second words
the arrival at $R x$ crosses the same active edge as $x$, exits at
name $j$, and then passes through the gap following $x$. The next
active arrival is $\alpha x$, so the next exit is $\gamma x$.
This holds also at the wrap since the current name changes by
$\sigma_i^{-1}$ at every step. No closed word can consist only
of fixed steps, as every name is active somewhere. This proves (1)
with the stated group, in either direction.

## A transfer using just the active positions

The permutation $\eta$ is a shortest prefix of $R$, since each skipped
position can be split off as a singleton. Write $v=o(R,A)$ for the
number of vertices. The rotations satisfy
$$
     c(\eta R^{-1})=s+c(R)-c(\eta),\qquad
     c(RA)=s+2v-c(R)-c(\eta).
$$
Use $F_x,S_x$ for the two occurrences of $z_x$ in (1). Give each
edge the cyclic order $F_x,S_x,F_{\eta x},S_{\eta x},\ldots$ of
its occurrences. To count turns at a vertex, index a first turn
by $F^k$ for the step into position $k=\alpha x$ and the corresponding
second one by $S^k$ for the step into $R^{-1}k$. The two end rotations
on these turn indices are
$$
 \begin{array}{lll}
 \text{incoming:}&F^k\to S^k,& S^k\to F^{A k},\\
 \text{outgoing:}&F^k\to S^{R k},&S^{R k}\to F^{\eta k}.
 \end{array}
$$
Their components are the orbits of $R,A$ by following the two
rotations and their inverses. Their product acts by $\eta R^{-1}$
on $F$ and by $RA$ on $S$. Each rotation has $c(\eta)$ cycles,
giving plane equality on every component by the displayed counts.

All components have a level. Reverse both rotations at every component
of odd level. Reversing both preserves plane equality. Every edge
with $\eta$ cycle of size greater than one joins successive levels,
since each of its exits was unmarked. On singleton edges the order
on two occurrences is its own inverse. Thus every edge now has
opposite orders at its two ends, including loops. Apply the
[arbitrary walk transfer](a-single-walk-group-in-the-three-layer-action.md#arbitrary-words-and-triangles)
with total length $2s$. This gives $8s$ tetrahedra.

The count concerns $(R,\alpha,\text{marks})$ up to simultaneous
renaming on $\Omega$. The first and second occurrence types, the
orientations of edges and walks, and a bit to indicate which order
at each edge to take before reversal all have bounded cost per
occurrence. In the restored order the $S$ immediately after $F_x$
is $S_x$. Hence walking both lists recovers $\alpha,\gamma$, then
$R=\alpha\gamma^{-1}$. Marked exits take one further bit per position.
The number of passing classes of these records is therefore at most
$C^s S_{8s}$ for an absolute $C$. This inverse does not store numbers
of fixed intervening levels or a simultaneous schedule among disjoint
moves.

## A forest after separating singleton edges

The next argument needs only (1), its graph and transitivity, and only
the binary rank version of the group test. For **any** subset $L$ of
$\operatorname{Fix}(\eta)$, take out the corresponding edges and let
$v_0$ be the number of connected components that remain, including
isolated vertices. Assume $l=|L|>0$. The entire set of marked positions
is one possible choice of $L$.

Let $X,Y$ be the first returns of $\alpha,\gamma$ on $L$, and put
$\theta=Y X^{-1}$, $o=o(X,Y)$. The turn pairing on these positions
satisfies
$$
          cX+cY+c\theta=l+2o,\qquad c\theta=o+v_0-1 .              \tag{2}
$$
The graph with vertices the $o$ joint orbits and the $v_0$ components
and one edge per cycle of $\theta$ joining its two containing parts
is a tree.

For the proof set all labels outside $L$ to zero in the additive
binary system. The remaining matrix is the bipartite incidence
matrix on the $X,Y$ cycles, of rank $cX+cY-o$. By the group rank
condition its kernel consists precisely of vertex differences
constant in potential on each of the $v_0$ components. Thus
$$
                          l-cX-cY+o=v_0-1 .
$$
The cycle inequality on $X,Y$ gives $c\theta\le o+v_0-1$.
For each edge $x\in L$ its head and the tails of $Xx,Yx$ are in
one remaining component, since the intervening paths avoid $L$.
Thus $\theta$ preserves the tail components. Each component contains
a tail from $L$, since a component without one has no outgoing edge,
while the original directed graph is connected and balanced at
each vertex by its first walks. The claimed incidence graph is
connected since each removed edge goes from the component of $x$
to that of $Xx$, both meeting its joint orbit. Thus $c\theta$ is
at least $o+v_0-1$, giving (2) and the tree.

### What must be encoded

Suppose given the internally named components after cutting out $L$.
This means $R,\eta$, the two subsets $L$ and $K=\alpha L$, and
the partial arrows of $\alpha$ off $L$, up to separate renaming
on each component. All these data are internal since $A$ fixes $K$
pointwise and is already known from the partial arrows. Here
one can equivalently define components on $\Omega$ by paths in
$R$ and the remaining arrows of $\alpha$, in either direction.

The unknown registration is $\beta=\alpha|_L:L\to K$. Compute
$P:K\to L$ by starting at $k$ and following the known $\alpha$
arrows until a point of $L$ is reached, including zero steps.
Compute $Q:K\to L$ by starting at $R^{-1}k$ and doing the same
using the known $\gamma$ arrows. Both are bijections by cutting
permutation cycles. Therefore
$$
                 X=P\beta,\qquad Y=Q\beta,\qquad
                 \theta=QP^{-1}.
$$
In particular the $\theta$ cycles were already known separately
inside the components.

To make the inventory explicit, suppose there are at most $a_m$
allowed internally named component types of size $m$, up to
renaming. The total number of complete classes at size $s$ is at most
$$
      C^s\max_{m_1+\cdots+m_t=s}\prod_{i=1}^t a_{m_i}.              \tag{3}
$$
Indeed use a rooted ordered traversal of the tree in (2). Supply
component records in traversal order, and the plane pairs $X,Y$
on their joint orbits up to local naming. Such a connected plane
pair has an exponential code by recording its ordered spanning
tree with the remaining half-edges paired noncrossingly in the
spliced order. At both kinds of node, identify the parent cycle and
order the children by the remaining local $\theta$ cycles in any
fixed order from the record. Identifying two copies of a cycle
requires one phase since its direction is known. The product of
all phase choices is at most $2^l$. Parent marks, root choices,
sizes and tree shapes likewise cost an exponential. Then
$\beta=P^{-1}X$ recovers every missing arrow. This argument prices
the records in traversal order, without claiming that an arbitrary
multiset of many distinct records of unbounded size can be ordered
for free. When $v_0=1$ the bipartite graph on $X,Y$ cycles itself
is a forest by its rank, and the missing arrows cost just an
exponential over one fixed component.

## Exact signed presentation

The size restriction from (1) alone is already useful. If
$2g=s+2-cR-c\alpha-c\gamma$ then
$$
                 2g\le s-c\eta-cR+v=c(RA)-v .
$$
Indeed the two lists have the same sum of rows and have to give
rank $c\eta-v+1$. When $\eta=1$, (2) with all edges removed also
gives plane equality on $\alpha,\gamma$. The singleton letters in
the mixed case can all be removed exactly as follows.

Assume the numerical conditions (2) and their tree conclusion. Choose
a spanning forest $T$ of the bipartite incidence graph on $X,Y$
cycles, whose edges are $L$. Then $L\setminus T$ is a tree on the
$v_0$ remaining components. It has $v_0-1$ edges by (2). If it
were disconnected, a nonconstant binary potential constant along
those edges and on the remaining components would have nonempty
gradient supported on $T$, by original connectivity. Both lists
telescope on that gradient. This would give a nonempty even subgraph
of a forest, a contradiction.

Pin $L\setminus T$ together with a spanning tree in each remaining
component. Invert every second-list word, reversing its order and
inverting its letters. Leave the first-list words unchanged. For
each $x\in T$ the positive and negative occurrences of $z_x$
still lie on two different words when we come to eliminate it.
Indeed the graph on the words meeting $L$ contracts the forest
edges as we eliminate them. Rotate these two words to
$z_x u,z_x^{-1}w$. Solve $z_x=u^{-1}$ and replace the two words
by $uw$. Each such step is reversible on solutions over any group.
This gives one signed word per joint orbit of $X,Y$, together with
the original words missing $L$ (inverted in the second list).
Empty words are permitted. Retain the internal tree pins as separate
equations. The signed words before cancellation have total length
$2(s-l)$, with both signs once per remaining position. With
$L=\operatorname{Fix}(\eta)$ this gives exactly a presentation on
the nontrivial $\eta$ cycles, with no singleton variables left.
When $L$ is empty there is nothing to eliminate.

### A necessary internal test

One can also test each remaining component separately, with all
its data specified before any registration. Keep its words missing
$L$. In the constructions of $P(k)$ and $Q(k)$ let $p_k,q_k$ be
the respective products of labels of the steps taken before reaching
$L$. These products start at the same vertex since $[k]=[R^{-1}k]$.
For $i=P(k)$ put
$$
                 w_i=p_k^{-1}q_k .
$$
This is a path word from $[i]$ to $[\theta i]$. Include the
products of $w$ on all $\theta$ cycles in the component. At a pass
these internal equations alone must imply vertex gradients there.

To see this, take any internal solution and use identity labels
on every other component. The $\theta$ equations let us write
$w_i=g_i^{-1}g_{\theta i}$ with one $g_i$ per position in $L$.
Give the omitted edges the labels
$$
               z_i=g_i^{-1}g_{Xi}p_{\beta i}^{-1}.
$$
Then $z_i p_{\beta i}=g_i^{-1}g_{Xi}$ and
$z_i q_{\beta i}=g_i^{-1}g_{Yi}$. Both lists hold by telescoping.
The original gradient property now proves the internal claim.
This is a necessary test. The previous forest elimination is an
equivalence, and keeps the interactions of several internal
components within the same spliced word.

The [checker](verify_prism_active.py) compares the compressed
system to the original lists, verifies the turn rotations and
marked inverse, and checks the gap forest and signed elimination.
