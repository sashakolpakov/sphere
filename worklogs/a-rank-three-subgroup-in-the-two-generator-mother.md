# A rank-three subgroup in the two-generator mother

Use right actions, including on right cosets. Fix once and for all
$$
 F=F(t,v),\qquad
 L=\langle v,\ t^{-1}v^{-1}t^2,\ t^{-3}v t^3\rangle.
$$
For $P\le F$ let
$$
       N_L(P)=\langle P\cap g L g^{-1}:g\in F\rangle .
$$
This subgroup is normal in $P$. For a transitive action of $F$
of degree $d$ write
$$
 T=t^\Omega,\quad V=v^\Omega,\quad
 A=T^{-1}V^{-1}T^2,\quad S=T^{-3}V T^3,\quad H=V^{-1}A.
$$
Let $q=o(V,A,S)$ be the number of $L$ orbits, equivalently the
number of double cosets $P\backslash F/L$. Here $P$ is a point
stabilizer and $c$ counts all cycles.

**Subgroup bound.** Count conjugacy classes of index-$d$ subgroups
by the two tests
$$
                  P=N_L(P),\qquad c(V)+c(H)=d+q.                  \tag{1}
$$
Their number satisfies
$$
                            M_d\le 2304\,S_{72d}.                  \tag{2}
$$
There is no prescribed full cycle. For a formulation without
subgroup intersections, set $k=c(V)+c(H)-d-1$. Count the
simultaneous conjugacy classes of transitive pairs $T,V$ for
which $k\ge0$ and **some** $k$ sites $I$ suffice in
$$
    z_i z_{iT}=z_{iV},\qquad z_{iH}=z_i,\qquad z_j=1\quad(j\in I)
             \quad\Longrightarrow\quad z_i=1\text{ in every group}.             \tag{3}
$$
This counts exactly $M_d$. The choice of $I$ need not be recorded.
Whenever it works, $q=k+1$ and the arrows $j\to jT$ on $I$ form
a tree on the $L$ orbits. Every such tree works.

This removes both the condition on the return $RJ$ and the
restriction on which sites can be pinned from the
[seven-site construction](seven-site-lifts-and-pins-in-the-free-mother.md).
It applies in particular to all the original
[equal binary products](equal-binary-products-for-two-images-of-a-full-cycle.md)
with $T$ full and $k=0$.

## The coefficient subgroup and its coset graph

Use the following four-vertex labelled graph with base vertex zero.
There are six arrows in the indicated order.
$$
 \begin{array}{c|rrrrrr}
       &0&1&2&3&4&5\\ \hline
   \text{source}&1&2&3&0&2&3\\
   \text{target}&0&1&2&0&1&3\\
   \text{label}&t&t&t&v&v&v
 \end{array}
$$
The $t$ arrows form a tree. The other three give the first
generator of $L$, the inverse of the second and the third.
As the graph is folded, a reduced path has a reduced label,
so these words freely generate $L$.

Lift the graph on the sheets of the coset action. For each base
arrow from $a$ to $b$ labelled $w$, put an arrow
$(a,i)\to (b,iw)$ at every $i$. The $t$ tree identifies its
components with the $q$ orbits, using the vertices over zero.

Number the ends of arrow $j$ by $2j$ at the source and $2j+1$
at the target. Use the following rotations at vertices $0,1,2,3$
and copy them to all sheets
$$
            (1,6,7),\quad(0,3,9),\quad(2,8,5),\quad(4,11,10).
$$
Reverse the end along its arrow and then apply the rotation.
The four base cycles are
$$
          (0,6,1,3,8),\quad (2,9,5,11,4),\quad (7),\quad(10).
$$
Their labels are cyclic shifts of $H^{-1},H,V^{-1},V$ when
evaluated on sheets. Thus the lift has $2c(V)+2c(H)$ such
cycles. With $4d$ vertices and $6d$ edges, the permutation
cycle inequality gives
$$
                        c(V)+c(H)\le d+q.                         \tag{4}
$$
Equality is exactly the rotation equality on every component.

## Reading the stabilizer quotient

Take the Schreier graph on the $d$ sheets with directed $t,v$
arrows. Give each arrow a group label, using its inverse on the
reverse traversal. Products are in traversal order. Requiring
identity products on all closed walks read from the lifted
four-vertex graph presents precisely $P/N_L(P)$ after setting
a spanning tree of the Schreier graph to one. Indeed a path
labelled $g$ to a sheet followed by a closed $L$ walk and the
reverse path reads an element of $P\cap g L g^{-1}$. All its
elements occur this way. Walks based off vertex zero of the
four-vertex graph can first be transported to zero by the $t$
tree. This gives the same normal closure.

Equivalently, take arrows of $V,A,S$ individually labelled one
by their readings in $t,v$, and pin a tree between $L$ orbits
by $t$ arrows. To see this, on each orbit choose a spanning
tree of the $V,A,S$ graph. A change of coordinates at each
sheet kills the labels on these tree paths. Every remaining
$V,A,S$ arrow then has identity label by the closed walks.
A tree of $t$ arrows connecting the orbits exists since $V$
already belongs to the subgroup. These last changes of
coordinates are constant on each orbit. Fixing the coordinates
at one base sheet gives uniqueness. Conversely trivial labels
on all three words imply trivial products on all the required
closed walks. This is the usual based Schreier calculation,
valid for arbitrary target groups.

The $v$ labels are now one. Denote the $t$ labels by $z_i$.
The label of $A$ vanishes precisely when $z_i z_{iT}=z_{iV}$.
The label of $S$ says the product $z_i z_{iT} z_{iT^2}$ is the
same at $i$ and $iV$. Using the first equality twice reduces
this to $z_{iT^2}=z_{i V T V}$, exactly $H$ invariance.
This gives (3) with the tree pins.

Conversely, if $k$ pins suffice in (3), they must connect the
$q$ orbits. Otherwise choose integer potentials $f_i$ constant
on these orbits and across all the pinned arrows, but globally
nonconstant. In additive notation $z_i=f_{iT}-f_i$ solves (3)
by telescoping the three words. It is nonzero by transitivity.
Thus $k\ge q-1$, and (4) gives equality. This proves the
equivalence to (1).

## The count at degree $d$

Use the [signed walk transfer](a-single-walk-group-in-the-three-layer-action.md#arbitrary-words-and-triangles).
Start with the Schreier graph. Add one vertex for each component
of the lifted four-vertex graph. For each $(a,i)$ in a component
add a spoke from its new vertex to sheet $i$. Use one triangle
per lifted arrow. Go out along the spoke at its source, follow
the specified Schreier arrow and return along the target spoke.

The based group is exactly the one just computed. In each
component, add one spoke to the Schreier spanning tree. The
triangles on a spanning tree of the component determine every
other spoke by transport. The remaining triangle words are
the transported closed walks, imposing exactly the required
normal subgroup.

At a component vertex the local turn graph is its lifted graph,
with the rotations displayed above. In particular it is connected
and satisfies the rotation equality. At a sheet the eight ends
are the four spokes and the four ends $t^+,t^-,v^+,v^-$,
where $+$ denotes outgoing. Its twelve turns have the same
numbers as the base ends. Use the reverse of the displayed
rotations at the spoke ends, and at the four Schreier ends use
$$
           (0,2,4),\quad (1,5,3),\quad (6,10,8),\quad (7,9,11).
$$
These orders are opposite across each edge, with each occurrence
followed to its other end. The local incidence graph is a cube.
For the rotation check, alternate the two lists of rotations
on the twelve turns. Their product has six cycles, giving
$8-12+6=2$, and the turn graph is connected. This works with
loops and repeated neighbours as well. Total walk length is
$18d$, giving the size $72d$ in (2).

For multiplicity, take one abstract system of walks with orders.
A choice of one sheet vertex and one identification of its
oriented turn graph with the numbered cube determines all the
Schreier arrows. At the other end of a known arrow its type and
the three incident turns are known from the three walk
occurrences. They determine the whole local identification
there, since a connected rotation graph is determined under
an isomorphism by the image of one directed end. Propagate by
transitivity. For a chosen vertex there are at most $24$
identifications, the number of directed ends of the cube.
There are $d+q\le2d$ vertices to try. Every possible action
class uses at least $d$ of these choices on the fixed system,
one per possible initial sheet. Distinct classes have disjoint
choices. There are thus at most $48$ classes per system, and
the walk transfer loses at most another $48$. This proves (2).

## Fixing the restriction to $L$

This formulation leaves only **one conjugator** after an
exponential number of coefficient choices. The identities are
$$
          T^2=V T A=A T S,\qquad T^{-1}H T=A S^{-1}.
$$
Conversely the first two expressions for $T^2$ determine $A,S$
from $T,V$. Thus one can fix $V,A,S$, enumerate conjugators
from $H$ to $A S^{-1}$ and retain the equation $T^2=V T A$,
transitivity and the stabilizer test.

For the coefficient count, let $p=o(V,A)$, $r=o(A,S)$.
Make the bipartite graph between these two sets of orbits with
one edge per $A$ cycle. It has $q$ components. At equality in
(4) the two permutation cycle inequalities give
$$
          p+r-q\le c(A)\le \min(2p-q,2r-q).
$$
Indeed $V$ and $S$ are conjugate, and both difference counts
are $c(H)$. Thus $p=r$, the graph is a forest, and both
pairs have the rotation equality on every joint orbit.

Up to renaming, transitive pairs attaining that equality have
exponential inventory in their size. Use the incidence graph of
cycles with one rotation reversed. Encode an ordered spanning
tree, the remaining positions in its corners and a noncrossing
matching of these positions on the tree circuit. The matching
is noncrossing because after contraction every remaining
edge must split a circuit to reach equality. Root and order
the components of the bipartite forest. At each vertex give
the corresponding pair, marking which $A$ cycle leads to the
parent and visiting the children in the order of the other
cycles in the code. Across an edge, aligning two cycles of
length $l$ costs at most $l$ choices of offset. These lengths
sum to $d$. This gives $\exp(O(d))$ choices up to names for the
entire restricted action, even with $q$ unbounded.

For example, if $m_j$ is the number of $j$-cycles of $H$, the
number of remaining named conjugators is at most
$\prod_j j^{m_j} m_j!$. Hence $c(H)=O(d/\log(2d))$ gives an
exponential bound for this part of the count. To use the
criterion for a superexponential lower bound it suffices to find
one fixed coefficient system at each chosen degree with
superexponentially many passing extensions modulo the simultaneous
centralizer of $V,A,S$.

[Checks](verify_rank_three_subgroup.py) compare the lifted
rotations, the word equations, the orbit forest and the two
presentations of the quotient.
