# Length two and two Cartesian trees

Use the [permutation crossing test](free-products-at-the-crossings-of-a-permutation-and-its-inverse.md)
for the six returns of $F(t,p,q)$. Let $t_1,\ldots,t_m$ be any
permutation of $1,\ldots,m$, $m\ge2$, with inverse $s$. Label the
steps between time positions $i,i+1$ by words $z_i$. For each
$1\le k<m$, take the steps on the stretch between $s_k,s_{k+1}$
that cross between values $\le k$ and $>k$. Multiply their $z_i$
in **decreasing** $i$ to give $q_k$.

**Theorem.** Suppose $|z_i|\le2$ in a common free alphabet and
their exponent columns modulo two are independent. The number of
permutations admitting such labels with $\sum_k|q_k|\le b$ is
at most $C^b$ for an absolute constant $C$. Neither the alphabet
nor the assignment of the labels is prescribed.

In particular this bounds the direct price with time words of
length at most two. It also bounds the
[minimum of the two terminal gap lengths](projecting-two-gap-words-through-arbitrary-cuts.md#prices)
when the time inventory is included. The latter comparison uses
$|x_i|=|z_i|$ and $|y_k|=|q_k|$. The theorem allows repeated
cuts and uses no chosen tree of shuffles.

## Cancelling neighbours

First make **all** the step words differences. Use the signed
ends of the measuring letters, as in the
[forest substitution for historical adjacencies](forest-bases-for-historical-matching-adjacencies.md#the-basis-and-its-cost).
Give each measuring letter $g$ its own disjoint directed edge
$u_g\to v_g$ and read $g^{-1}$ backwards. For each two-letter
step add a link joining the end of its first traversal to the
start of its second. Contracting the measuring edges gives
the graph of unordered letter pairs in two-letter steps.
This is a forest, since a circuit, including a loop or parallel
pair, would sum to zero modulo two. Thus before contraction
the measuring edges and links together form a forest as well.

Contract the links instead. Assign distinct fresh letters to
the resulting vertices and substitute $g\mapsto u_g^{-1}v_g$,
using the vertex names after contraction. The measuring edges
still form a forest, so their binary incidence columns are
independent. The substitution is therefore injective on binary
columns. It sends each singleton to a difference, and each
two-letter step to a difference by cancellation at its link.
The step columns remain independent, so these new differences
also form a forest. Every reduced $q_k$ increases in length
by at most a factor two.

This construction handles mixed signs at a letter. For example,
the five factors
$wz^{-1},xy^{-1},y,x^{-1}z,w^{-1}a$
have independent columns and product $a$. Cancelling only
touching letters of neighbouring factors in the original list
misses cancellations across the singleton. In the substituted
list all four junctions cancel.

Orient the label of a step from its lower to its higher value,
writing it $A_i^{-1}B_i$. Thus the new forward time word is this
difference on a rise, its inverse on a fall. In a crossing product
the only possible cancellations are of a second letter with the
first letter of the immediately following factor. Indeed a
cancellation between a first and a later second letter would
erase a nonempty list of complete factors. A second letter
cancelling with a nonadjacent first letter would enclose such
a list. The letters in any such list represent distinct forest
edges, so their binary sum is nonzero. The other pairings have
equal signs.

Call the junction of two consecutive factors a seam, and call
it successful when the two touching letters cancel. All successes
can be cancelled simultaneously. Each crossing list is nonempty.
If $f_k$ seams fail, its new reduced length is $2+2f_k$. Hence
$$
                   m-1+\sum_k f_k\le b.                       \tag{1}
$$

## The two chord trees

Use gap vertices $0,\ldots,m$ in order. Make a min Cartesian
tree on the positions by taking the minimum of the permutation
as root and recursing on the parts on either side. For each
position $j$ with subtree interval $[a,b']$, draw a chord
$(a-1,b')$ above the gap order. Draw the corresponding chords
of the max Cartesian tree below the order. Throughout, a chord
is distinguished by its side. Each side is a noncrossing tree
on the gap vertices. In the min recursion, for example, the
left and right child intervals give trees on $[a-1,j-1]$ and
$[j,b']$ respectively, allowing a single vertex for an empty
child. The new chord joins them and encloses their chords.

The min subtree interval of $j$ is precisely the maximal run of
values $>k$ containing $j$ from $k=t_p$ through $t_j-1$, where
$p$ is its parent. Use level zero for the min root's parent.
Indeed the interval contains values at least $t_j$ and its
nearest neighbours outside are smaller, the larger of the two
outside values being $t_p$ when both exist. The max tree gives
the runs of values $\le k$ for $t_j\le k<t_p$, using level $m$
at the outside parent. This also follows by deleting positions
in increasing value order in the min tree, or decreasing order
in the max tree.

Every seam of the crossing test is therefore a chord. If its
two steps are $i<l$, the positions $i+1,\ldots,l$ are a complete
run. In decreasing time order a high run succeeds exactly when
$A_l=A_i$, a low run exactly when $B_l=B_i$. Thus success
depends only on the chord. Give each chord weight equal to the
number of occurrences as a seam. Chords incident with gap $0$
or $m$ have weight zero.

**The successful chords form a forest.** Take just the successful
chords of positive weight on the $d=m-1$ interior gap vertices.
Make a bipartite graph with one vertex for every high and every
low component separately, including isolated vertices of either
colour. Each interior gap gives one edge joining its components.
These edges map injectively to the difference forest, since the
high component has a common $A$ and the low component a common
$B$. A circuit would map to a closed walk with distinct edges
in a forest. Hence this bipartite graph is a forest.

If there are $c_H,c_L$ components in the separate colours, the
bipartite graph has $c_H+c_L-d$ components. Its components
correspond exactly to those of the union of the two colours,
by following gaps sharing a component of either colour. The
union has $(d-c_H)+(d-c_L)$ edges since each colour is a forest.
The component and edge counts prove the assertion, and the two
outside vertices can be included as isolated vertices.

## The complementary tree

The plane dual of the combined chord graph consists of the min
and max Cartesian trees on the positions, with both roots joined
to one additional outside vertex. To see this, the region between
a min chord and its child chords meets the gap line in the open
segment $(j-1,j)$. It joins the analogous max region there.
These give the $m$ position faces, with one more outside.
Across a chord the two regions correspond to child and parent,
including the outside case.

Extend the successful forest to a spanning tree of the chord
graph. The complementary dual edges form a spanning tree.
Indeed deleting the complementary primal edges successively
merges faces since the spanning tree remains intact. The dual
edges therefore join all faces with no cycle. Delete the outside
vertex of this dual tree. What remains is a forest $W$ on the
positions with at most two components, since the outside vertex
had degree at most two. Each vertex has degree at most six,
using two binary trees. By (1),
$$
            \sum_{e\in W}\operatorname{weight}(e)
                       \ \le\ \sum_k f_k\ \le\ b-m+1,           \tag{2}
$$
where weights are read on the corresponding chords.

## Two drawings of the same forest

First put position $j$ at $(j,t_j)$. Draw each edge of $W$
from parent $p$ to child $j$ by a horizontal segment to
$(j,t_p)$ followed by a vertical segment to $(j,t_j)$.

These edges do not cross. For a min edge, every position strictly
between $p$ and $j$ has value $>t_j>t_p$. For a max edge reverse
the inequalities. Two children of the same parent cannot be on
the same side, since this is excluded within each tree and the
opposite inequalities exclude it between trees. Incoming verticals
at one child come from opposite directions if both are present.
For a proper crossing with the horizontal of a min edge, the
vertical would end at a position $r$ strictly between $p,j$, with
$t_r>t_j$. It would have to be a min edge from a parent of value
below $t_p$. That parent lies outside the interval from $p$ to $j$.
Its edge to $r$ would have $p$ or $j$ strictly between its ends,
contradicting the min inequality. The max case is the reverse.
Distinct position and value coordinates exclude any further
contacts apart from incident ends and the bends themselves.

Draw the path in increasing **value** order by straight steps
from $(s_k,k)$ to $(s_{k+1},k+1)$. No step crosses a horizontal
segment in its interior. For a min edge $p$ to $j$, a proper
crossing of its vertical segment occurs precisely when
$$
            t_p\le k<t_j-1,\qquad
                \min(s_k,s_{k+1})<j<\max(s_k,s_{k+1}).
$$
During these steps both positions are outside the subtree run.
Thus this is exactly a seam traversing the run. The remaining
level $k=t_j-1$ in its lifetime has one endpoint at $j$ and
gives no seam. For a max edge the same test uses $t_j<k<t_p$,
excluding $k=t_j$. This proves that the number of proper
crossings of the path with $W$ is exactly the sum in (2).
The path itself is simple by its increasing second coordinate.
Marking the proper crossings as vertices gives a connected
plane map of size $O(b)$.

For the second drawing, put the positions in **position** order
and draw their path on the line. Draw min edges of $W$ on one
side, max edges on the other. Parent-child edges of one Cartesian
tree do not interlace, by its recursive intervals. This is a
second connected plane map of size $O(m)$.

## Recovering the permutation

Each map, with the path directed and its edges distinguished
from forest edges, takes $O(b)$ bits. Mark proper crossings in
the first map so they can be suppressed on reading the two
graphs separately. Bends can just be forgotten. For the size
bound, a rooted plane spanning tree is encoded by its parenthesis
traversal, the remaining edge ends by counts at its corners in
unary, and the pairing of those ends by a noncrossing matching
in contour order. All marks here have a bounded number of types.

Register the copies of $W$ in the two maps. Choose one root per
component in the first forest by a fixed rule and supply its
partner in the second. At most two roots cost $O(\log(m+1))$
bits. At each vertex specify the bijection of incident forest
edges, a bounded choice by the degree bound. Traversing the
components now identifies every position. The two directed paths
recover $t$ exactly, proving the theorem.

## Where a three-letter word can skip steps

For words of arbitrary length, link the touching signed ends
at **every** internal junction of each word. Contract the links,
retaining the measuring edges. If those edges form a forest, the
same proof works unchanged. In fact, even if they contain circuits,
it suffices that the resulting endpoint differences for the
steps have independent binary columns. Each word telescopes along
its sequence of linked ends, and the length bound on the images
of the $q_k$ still only uses the two ends of each measuring edge.
For a basis on the entire measuring alphabet the two conditions
are equivalent by invertibility of the original binary matrix.

A single three-letter step can create a circuit in this graph
and cancel across arbitrarily many complete steps. Fix odd
$l\ge1$ and take the following list in crossing product order,
with one further step outside this product:
$$
  a b c_0,\quad
  c_0^{-1}c_1,\quad c_1^{-1}c_2,\quad\ldots,\quad
  c_{l-1}^{-1}c_l,\quad c_l^{-1} b^{-1}
       \qquad\qquad\text{outside step } b a .
$$
The displayed list has $l+2$ factors. Take the first
$l+3$ permutation entries alternately below
and above a threshold, with ranks $k,k+1$ at the ends, where
$k=(l+3)/2$. Use ranks $1,\ldots,l+3$ there, and put the
largest rank $l+4$ last. Assign the listed factors in reverse
to the first $l+2$ time steps. The remaining time step uses $ba$.

These words are a free basis. The crossing product recovers $a$.
Then the outside step recovers $b$,
the final crossed factor recovers $c_l$, and the differences
recover the other $c_i$ in descending order.
The paired $b,b^{-1}$ enclose all $l$ middle factors together
with $c_0,c_l^{-1}$. In the contracted graph $a,b$ form a
two-edge circuit by the internal junctions $ab$ and $ba$.
This example exhibits a local
cancellation mechanism only. It gives no count of orders.

[Checks of the seams, complementary trees and both drawings](verify_two_cartesian_trees.py)
