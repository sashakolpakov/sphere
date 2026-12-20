# An open chain of Latin fans in the walk mother

Use the [arbitrary-walk transfer](a-single-walk-group-in-the-three-layer-action.md#arbitrary-words-and-triangles).
An edge has a cyclic order of its occurrences at one end and the
reverse order at the other. At a vertex the local graph has the edge
ends for vertices and the turns of the walks for edges. It must be
connected and plane in these orders. Multiply labels in traversal
order, invert on a reverse step and pin a spanning tree.

For $p\ge2$, $s\ge3$ take **any $p$ permutations of $s$ letters**.
The construction uses $15ps$ triangular walks. Each permutation is
readable from the triangles. The based group is free of rank
$s(p-1)$. A special case using two Latin rectangles avoids all
parallel edges between the two halves of the $2s$-element list
below. The free group still needs to be killed. The large count
here precedes the triviality test.

## Positions and orders

Use $p$ layers $0\le i<p$ with vertices $H_i,A_i,D_i$.
Use $2s$ more vertices, collectively called $V$, with names
$L_x,R_y$ for $0\le x,y<s$. Finally use $2s$ vertices $B_j$, indexing
$j$ by the slots in an initial list of $V$. Write $Ty=y+1\bmod s$.
Denote the input permutations by $d_i$.

Define a permutation $\rho_i$ of $V$ by
$$
        \rho_i L_x=R_y,\qquad \rho_i R_{Ty}=L_x,\qquad y=d_i(x).
$$
It is one cycle since its square on the right indices is $T^{-1}$.
Its adjacencies are the pairs $L_x,R_y$ and $L_x,R_{Ty}$. Let
$\pi_0$ be the initial list of $V$, and use $\pi_{i+1}=\rho_i\pi_i$.
The indices of $\pi$ run from 0 to $p$. There is no closing
permutation condition.

For $s=2r$, $r\ge p$, take two Latin rectangles $P_b$ for $b=0,1$,
each with $r$ rows, $p$ columns and $r$ symbols. Put
$$
                  d_i(2h+b)=2P_b(h,i)+b .
$$
For fixed $x$ the pairs of indices $d_i(x),Td_i(x)$ are disjoint
over $i$. In particular when $r=p$ the $\rho_i$ cycles partition
the edges of $K_{s,s}$.

## Triangles

Introduce the edges in the following triangles as needed. Keep
parallel edges distinct where specified.

1. At every $i,v$ with $v\in V$, use both $H_i A_i v$ and $H_i D_i v$.
2. For each $j$ take the path with successive portions
   $$
        \pi_i j,\quad A_i,\quad H_i,\quad D_i,\quad \pi_{i+1}j
                  \qquad (0\le i<p).
   $$
   Consecutive portions share their common position. Use a triangle
   from $B_j$ to each step of the path. At every position $\pi_k j$
   use a distinct edge from $B_j$ even if the name occurs at other
   positions. The two steps at an interior position use the same edge.
3. For each $i,x$ put $y=d_i(x)$. Add
   $$
                      A_i L_x R_y,\qquad D_i L_x R_{Ty}.
   $$
   Use fresh edges from $L_x$ to $R_y$ and $R_{Ty}$ for each $i$.
4. For the same $i,x,y$, add $L_x R_y R_{Ty}$ using those two edges.
   Use just $s$ further edges $g_y$ directed from $R_y$ to $R_{Ty}$.

The four lists have respectively $4ps,8ps,2ps,ps$ triangles.
There are $16ps+2p+3s$ edges and $3p+4s$ vertices.

## All rotation orders

In an order at the end of an edge, name each triangle by its third
vertex. At the other end take the reverse. The following give all the
orders of length greater than two.

* At $H_i$ on $H_i A_i$, run through $v$ in $\rho_i$ order, listing
  $v,B_{\pi_i^{-1}v}$ each time. At $H_i$ on $H_i D_i$ take the
  reverse of this entire list.
* At $A_i$ on $A_i v$ take
  $(H_i,B_{\pi_i^{-1}v},w)$, where $w$ is the unique other vertex of
  $V$ in the step 3 triangle at this end. At $D_i$ on $D_i v$ take
  $(H_i,B_{\pi_{i+1}^{-1}v},w)$ using its own $w$.
* At $R_y$ on $g_y$ take the list $L_{d_i^{-1}y}$ for $i$ increasing.

Read a repeated position name with its edge index. The two lists
on $g_y$ must be reverses, which is why step 3 uses both $A_i$ and
$D_i$.

To check the local graphs, the one at $H_i$ consists of paths of
length two between the $A_i,D_i$ ends, one via each $v$ and one via
each $B_j$. The two lists are reverse orders. The local graph at
$B_j$ is its path with all positions separate.

At $A_i$ there is a central end $H_i$ adjacent to every $v$ and
every $B_j$. In that central cyclic order, $B_{\pi_i^{-1}v}$
immediately precedes $v$. Join these neighbours on the rim. At
$D_i$ the corresponding predecessor is $B_{\pi_{i+1}^{-1}v}$,
since the vertex before $v$ in the $\rho_i$ cycle is $\rho_i^{-1}v$.
These edges use the triangular sectors between consecutive spokes.
In each case the remaining turns are a matching on $V$ between
consecutive members of its order after suppressing the $B$ entries.
They lie on the outside of those sectors. This gives exactly the
three-term orders above, with the triangular sector between the
central spoke and the preceding $B$ entry.

At $v\in V$, write $E_k$ for its edge to $B_{\pi_k^{-1}v}$ at
position $k$. The first two steps give the path of edge ends
$$
 E_0,A_0,H_0,D_0,E_1,A_1,H_1,D_1,\ldots,E_{p-1},A_{p-1},H_{p-1},D_{p-1},E_p .
$$
Step 3 attaches one leaf at each $A_i$ and each $D_i$. In the path
direction, the rotation at $A_i$ is (previous, next, leaf) and at
$D_i$ it is (previous, leaf, next). Thus all $A$ leaves are on one
side and all $D$ leaves on the other.

At $L_x$, step 4 joins the two leaves of index $i$. In the contour
order they occur as the increasing list on one side and the
decreasing list on the other. Pairing equal indices is noncrossing.
The open ends of the path are important here. At $R_y$, the $A$
leaves all join the end of $g_y$ while the $D$ leaves join the end
of $g_{T^{-1}y}$. These are two separate fans. The orders at their
centres are respectively increasing and decreasing in $i$, exactly
the orders on the specified edges. This proves all the local tests.

In particular there are $p+1$ faces at each $L_x$. There is one
between each consecutive pair of joins, and one at each end. At
each $R_y$ there are $2p-1$ faces, namely a sector for each
consecutive pair of leaves in either fan and one common outside
face. These sectors constrain any additional turns inserted without
changing the old orders.

## Based group and the surviving letters

Pin $H_i A_i,H_i D_i$ for every $i$, all $H_0 v$, the $H_i R_0$ for
$i>0$ and the first edge $B_j$ to $\pi_0 j$ for every $j$. This is a
tree. Write $X_{i,v}$ for the label on $H_i$ to $v$.

The first two triangles at $i,v$ give $X_{i,v}$ also on $A_i$ to $v$
and $D_i$ to $v$. Every $B_j$ edge is then determined by proceeding
along its path. There is no relation at the last position, even
when the last name repeats an earlier one. The step 3 triangles
give the label on $L_x$ to $R_w$ at layer $i$ as
$$
                         X_{i,L_x}^{-1}X_{i,R_w}.
$$
In particular the two edges from $L_x$ in its step 4 triangle use
the same layer. Cancelling the common left factor gives
$$
                   g_y=X_{i,R_y}^{-1}X_{i,R_{Ty}}
                           \qquad\text{for every }i,y .
$$
Layer zero sets every $g_y$ to one. Since $T$ is full and $H_iR_0$
is pinned, all $X_{i,R_y}$ are one. Conversely assign arbitrary
elements of any group to $z_{i,x}=X_{i,L_x}$ for $i>0$. The
displayed formulas give all remaining labels and satisfy every
equation. This proves the claimed free group with $z_{0,x}=1$.
The two step 3 edges from $L_x$ at layer $i$ both read $z_{i,x}^{-1}$.
The path $A_i,L_x,D_{i+1}$ reads $z_{i,x}z_{i+1,x}^{-1}$. All
paths using only $A,D,H,R$ vertices read one.

## Counting and the missing step

With vertex names supplied the triangles $A_i L_x R_y$ give every
$d_i(x)$. No indexing of parallel edges is needed. Even when
$s$ is very large the vertex names can be supplied cheaply.
Mark the six vertex classes and name the $p$ layers of $A,H,D$
at cost $O(s+p\log p)$ bits. The directed $R$ cycle can be named
from a start and a direction. Now $d_0$ identifies all $L$ names
if we first normalize $d_0$ to the identity by a common relabelling.
Alternatively pay $s!$ to recover the original $L$ names. The $B$
names are unnecessary. This bounds the reading loss for the
$(s!)^p$ inputs by $s!\exp(O(s+p\log p))$.

Even with two Latin rectangles and $p\to\infty$, $s=2r\ge2p$,
the count after this loss is $\exp(\Omega(ps\log s))$. For
example construct the first $\min(p,\lfloor r/4\rfloor)$ columns
of each rectangle. In each, fill the first $\lfloor r/2\rfloor$
positions greedily with at least $r/4$ choices per position.
On the remaining positions and remaining symbols the admissibility
graph has minimum degree at least half its part size, so has a
perfect matching by Hall's condition. After completing these columns
each successive admissibility graph is regular of positive degree
and the same criterion applies.

The system costs $45ps$ walk occurrences. An extension killing the
free group at total length $o(ps\log s)$ for this many choices,
with the old triangles still readable at exponential cost in that
length, would give an unbounded logarithmic rate by the walk
transfer. The present system by itself does not meet the group
requirement.

The [checker](verify_open_latin_fans.py) builds the opposite rotations
and tests the connectedness, face counts and recovery. It starts
with the tree pins and the proposed free letters and solves one
missing edge at a time in the actual triangle words. It checks
that all remaining relations freely reduce to the empty word.
The cases include two Latin rectangles, repeated identical
permutations and independent permutations.
