# A free mother on the edges of a plane graph

Let $B$ be a connected plane multigraph with $v$ vertices, $e>0$
oriented edges and $f$ faces, allowing parallel edges. For simplicity
exclude loops. Its rotations specify the plane structure, with
$v-e+f=2$. Use the free group on the $e$ edges. Take as returns

* each generator separately,
* at each vertex the cyclic word of the incident generators in
  rotation order, positive at their tails and negative at their heads.

Read steps in traversal order. On a triangle oriented cyclically the
three generators $t^{-1},p,q$ give exactly the six returns of
$F(t,p,q)$ up to cyclic shift and inversion.

Let $P_a$ denote the permutation of edge $a$ on $n$ names. Require
transitivity of all generators together. A pass means that the
point stabilizer is normally generated in itself by all based first
returns. For a binary pass require just that they span its binary
abelianization. Relabelling always means simultaneous conjugacy.

**For fixed $B$ the number of passes is at most**
$$
                            C^{en} S_{12en}.                    \tag{1}
$$
The constant is absolute. We give an exact gradient test and a graph
$\Gamma$ with one edge per first return. On a binary pass its cut
space is exactly the space of dependencies of the return rows.
Omitting the edges of any spanning tree of $\Gamma$ also preserves
the full group test. The [imprimitive version](imprimitive-actions-on-the-graph-of-first-returns.md)
uses the same graph at every level.

## Two orbit counts

Use the Schreier graph $X$ on the $n$ names, with an arrow
$i\to P_a i$ of colour $a$ at every name. Its based walk group has
rank $en-n+1$. Each generator cycle gives a pure return, and each
cycle of a vertex word $R_u$ a mixed return. A word is based by
transport to its start in $X$, and a change of path conjugates
it inside the based group.

At $u$ use the joint orbits of the incident permutations. Write
$b_u$ for their number and $b=\sum b_u$. For a second graph put a
vertex at each pair (face of $B$, name). The arrow $i\to P_a i$ now
crosses $a$ from one face to the other. Specifically the positive
step in the rotation at its tail goes from the preceding corner
to the following corner. Use the faces of these corners as source
and target. The negative step at the head crosses in reverse.
A bridge gives the same face on both sides. Write $Y$ for this
graph with $fn$ vertices and $en$ edges, and $r$ for its number
of orbits, meaning connected components. The mixed returns are
closed walks in both $X$ and $Y$.

Make $\Gamma$ on $b+r$ vertices.

* A pure return joins its two containing vertex orbits at the ends
  of the base edge.
* A mixed return joins its containing vertex orbit to its $Y$ orbit.

It is connected. At a fixed name the pure edges connect its vertex
orbits along $B$. A generator step links the connections at its two
names because it stays in a single pure cycle. Every $Y$ orbit meets
a mixed return.

## Equality from the binary test

Write $p$ for the number of pure returns and $m$ for the number
of mixed returns. At one vertex orbit the sum of the pure rows
equals the sum of the mixed rows over the binary field. Each
incidence arrow occurs once on each side. At a $Y$ orbit the mixed
rows sum to zero since each arrow occurs twice. These are exactly
the vertex cuts of $\Gamma$, giving $b+r-1$ independent dependencies.
On a binary pass
$$
                    p+m\ \ge\ en-n+b+r .                         \tag{2}
$$

For the reverse inequality consider any connected graph with
closed words in which each edge is used twice in opposite directions.
Use one link per edge between its two words, permitting loops.
Suppose this graph on the words is connected. After removing the
links of a spanning tree in the original graph it stays connected.
A cut supported on those tree edges would be a sum of closed
binary walks supported on a forest and hence empty. Thus the number
of words is at most the cycle rank plus one. At equality the
remaining links are a tree. In **any group**, labels satisfying
all but one word then also satisfy the last one and are differences
of vertex potentials. Normalize the original tree labels to units,
root the remaining tree at the possible exception and eliminate
non-tree labels at leaves.

Apply this twice.

* At a vertex orbit use the incident part of $X$. Take the pure
  words, reversing orientation as needed, and the mixed words.
  The links are connected since at each name successive edge types
  meet through a mixed word, and the pure cycles connect incident
  names. Summing the bounds gives $2p+m\le 2en-vn+2b$.
* Within each component of $Y$ use the mixed words. At each face
  and name, the successive corners around the face communicate
  by links through the incident arrows. This connects the words
  along the whole component. Thus $m\le en-fn+2r$.

Adding and using Euler gives the reverse of (2). This proves equality
in every orbit and identifies the entire dependency space. Moreover
the last-word argument works on $X$ and on $Y$ with arbitrary arrow
labels on $X$, since the latter calculation only uses the products
of the same labels in the same orders. Thus in any forest of omitted
returns one can successively recover the words at leaves of the forest.
After omitting a spanning tree the remaining $en-n+1$ words are a
binary basis, and have the same normal closure as all the returns.
This does not assert that they are a free basis.

## The gradient test

Only the equality on the vertex orbits is needed here. Equivalently,
with $|P|=n-c(P)$ counting transposition length, require at each $u$
$$
                 \sum_{a\ni u}|P_a|+|R_u|=2(n-b_u).              \tag{3}
$$
For a binary pass we have proved this automatically. Join each name
$i$ to the orbit over each vertex $u$ containing $i$. Give this arrow
from name to orbit a letter $z_{u,i}$. Pin any spanning tree of this
connected bipartite graph to one. Impose precisely the equations
$$
              z_{u,i}^{-1}z_{w,i}=z_{u,P_a i}^{-1}z_{w,P_a i}
                        \qquad(a=uw,\ 1\le i\le n).              \tag{4}
$$
The presented group is isomorphic to the first-return quotient.

Indeed labels on the arrows of $X$ with all return products one
are differences of potentials on each vertex orbit by the first
equality argument. Write the potential as $z_{u,i}^{-1}$, so the
label on $i\to P_a i$ is $z_{u,i}z_{u,P_a i}^{-1}$. Agreement of
the two readings is (4), which conversely gives labels satisfying
all products by telescoping. The freedom of potentials is right
multiplication per orbit. The based changes of arrow labels are
left changes of $z$ per name, fixing the factor at the base name.
These are precisely the changes normalized by the prescribed tree.
The two directions use word operations, or equivalently give natural
bijections of based solutions in every group.

When every $b_u=1$, across **every nontrivial cut of $B$** the edge
permutations must together act transitively on a binary pass.
Otherwise put $z_{u,i}$ equal in additive notation to a nonconstant
indicator of a crossing orbit on one side of the cut, zero on the
other. It satisfies (4) and cannot be removed by vertex and name
changes, since the difference between two rows is nonconstant.
Consequently when the permutations in two pieces are internally
named, the crossing permutations allow at most $n$ alignments.
The image of one name forces all others by propagation. This holds
when the crossing permutations are recorded in each piece's names.

## Reading the action back

Give each pure cycle of $a=uw$ a new arrow from its orbit at $u$
to its orbit at $w$. Use one triangle per pair $a,i$ going from $i$
to the first orbit, then along the new arrow and back to $i$. Its
product sets the new letter equal to the common value in (4).

In the [triangle transfer](a-single-walk-group-in-the-three-layer-action.md#arbitrary-words-and-triangles)
use opposite occurrence orders at the ends of every arrow. At a
name the local turn graph is $B$ with **reversed** rotations. Thus
at each orbit the ends belonging to individual names have the
vertex rotation of $B$. Use the forward $P_a$ order at the tail of
each new arrow and its inverse at the head. The local graph at a
vertex orbit has the names on one side and pure cycles on the other.
It is connected. Each face walk alternates the two types and,
on taking first returns to one incident colour at a name, follows
exactly $R_u$ up to cyclic starting point. Its Euler equality
is (3) on that orbit. Hence these rotations meet the transfer test.
The total of $en$ triangles costs $12en$ tetrahedra.

Mark the names and the arrows of the two kinds, with directions,
at exponential cost. Root the ordered copy of $B$ at each name
using one specified dart, with at most $(2e)^n$ choices. This
labels all triangles there by the base edges, since $B$ is
connected. Now the forward order of each new arrow reads its
generator cycle in the recovered names. Only simultaneous
renaming remains, proving (1).

[Checks of the orbit equalities and both word presentations](verify_graph_mother.py)
