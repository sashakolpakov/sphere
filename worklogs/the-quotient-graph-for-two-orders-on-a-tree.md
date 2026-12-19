# The quotient graph for two orders on a tree

Use the [comparison of two orders](comparison-of-two-orders-over-a-bipartite-tree.md)
with arbitrary $V$. The two sets of components become the shores
of a directed bipartite graph. The free letters of the intermediate
comparison correspond exactly to choices of origins. Permutations
compose rightmost first. Multiply group elements in traversal order.

## Starting with the quotient graph

Choose a connected directed bipartite multigraph $Q$ with $k\ge1$
vertices on each shore, called left and right. Call the edges directed
left to right positive and those directed right to left negative.
Give a collection of nonempty closed directed walks, retaining cyclic
order, repetitions and multiplicity. Every edge must occur. Let $e$
be the number of edges and $n$ the total number of positive occurrences.
There are also $n$ negative occurrences. Require
$$
                     \#\text{walks}=e-2k+1.                     \tag{1}
$$
Use the group of walks in $Q$ modulo the given walks. Explicitly,
pin the edges of any spanning tree to one and impose one product
relation per given walk on the remaining oriented edges. Inverses
are used when traversing edges backwards on access paths. All the
given walk words themselves are directed.

Name each positive occurrence $i$, and give the negative occurrence
immediately before it the same name. The next positive occurrence
in that walk is $Ji$. Choose a cyclic order of occurrences of each
individual edge. These give two permutations on the $n$ names, $M$
for positive edges and $C$ for negative edges.

At each left vertex take the slots at which a negative edge ends
and a positive edge starts. On these slots require the pair $(M,C)$
to be plane and connected. At each right vertex take the slots at
which a positive edge ends and a negative edge starts, **numbered by
the negative occurrence**. Require $(J M J^{-1},C)$ to be plane and
connected there. The test for a pair $(U,W)$ on $d$ slots is
transitivity and
$$
                    c(U)+c(W)+c(UW^{-1})=d+2 .                   \tag{2}
$$
The positive occurrence entering a right slot $i$ is $J^{-1}i$,
explaining the conjugation. The two shores use the **same** choice
of order at each edge.

There is one additional connectivity test. Set $F=M C^{-1}$.
Require the incidence graph of the $F$- and $J$-cycles, with one
edge per slot, to be connected. In fact it is then a tree. By
(1) and (2),
$$
          c(F)=n+2k-e,\qquad c(J)=e-2k+1,\qquad
          c(F)+c(J)=n+1 .                                      \tag{3}
$$
Thus connectivity is equivalent to $FJ$ being a full cycle, by the
cycle inequality for a transitive pair and the converse implication
from a full product.

**Theorem.** With these conditions, take
$$
             L=FJ,\quad X=F J F^{-1},\quad V=M F^{-1}.           \tag{4}
$$
After naming the full cycle $L$ these are input permutations for the
two-order comparison. Its pinned group $G$ is isomorphic to the group
of walks just described. Conversely every input meeting the three
numerical conditions (1) of the comparison gives such a graph with
ordered occurrences. Both constructions are inverse up to renaming.

If $T_n$ counts these graphs with their cyclic walks and occurrence
orders up to isomorphism preserving this structure and the shores,
and requiring trivial group of walks, then
$$
                          T_n\le144 S_{18n}.                     \tag{5}
$$

## Recovering the graph and checking the numerical tests

Start with the notation of the comparison. Thus $L=XF$ is full,
$X\le L$ and
$$
 A=L V X^{-1},\qquad B=V^{-1},\qquad
 M=VF,\qquad C=F^{-1} V F,\qquad J=F^{-1} L .
$$
These definitions give (4) and $F=MC^{-1}$. The left vertices are
the orbits of $F,V$, equivalently those of $M,C$. The right vertices
are the orbits of $A,B$. Write $l(i)$ and $r(i)$ for the respective
orbit names. The identities
$$
        A=L M L^{-1},\qquad
        F^{-1} A F=J M J^{-1},\qquad F^{-1} B F=C^{-1}
$$
show that the slots at a right vertex $r$ are the $i$ with $r(Fi)=r$.
On both sides the local tests (2) are exactly the plane equalities of
the comparison, since $C$ is conjugate to $V$, $M=VF$ and $MC^{-1}=F$.

Each $C$-cycle is a negative edge $r(Fi)\to l(i)$ and each $M$-cycle
is a positive edge $l(i)\to r(Li)$. The indicated ends are constant
on those cycles. Since $FJi=Li$, a $J$-word traces a closed directed
walk, alternately using the negative and positive occurrences indexed
by each successive $i$. The $F$- and $J$-cycles have connected
incidence by fullness of $L$. Moving by $F$ stays at one left
vertex, and moving by $J$ joins the two left vertices by a path
in $Q$. All right vertices occur. This proves connectivity of $Q$.
Equation (3) now gives (1).

In the forward direction (4) and the two local tests give $k$ orbits
on each side and both plane equalities. Equation (3) gives $X\le L$.
The remaining prefix $VXV^{-1}\le L$ follows also by direct counts.
Writing $s=c(A)+c(B)+c(BA)$, right planarity gives $s=n+2k$,
and left planarity gives $c(A)+c(B)=n+2k-c(F)$. Thus $c(BA)=c(F)$.
But $BA$ is conjugate to $L(VXV^{-1})^{-1}$, so this is precisely
the remaining prefix equality. The formulas recover all the marked
incidences, including occurrences of repeated edges.

## Local elimination on the left

Use the comparison's intermediate group
$$
 \mathcal D=\left\langle z_i\ \middle|\ W(X;z),
                     W(F;z_i^{-1} z_{V^{-1} i})\right\rangle
$$
where $W(P;w)$ means one word per $P$-cycle on the list $w$.
Put
$$
            w_i=z_{Fi},\qquad u_i=w_{M^{-1}i}w_i^{-1}.
$$
The first words become $W(J;w)$. The second become $W(F;u)$ by
moving an initial factor to the end, since
$z_{V^{-1}i}=w_{M^{-1}i}$. Also $W(M;u)$ telescopes.

On one left vertex, $W(F;u)$ and $W(M;u)$ hold exactly when
$$
                   u_i=v_i^{-1}v_{Fi},\qquad v_{Vi}=v_i.          \tag{6}
$$
The $v$'s are unique up to common left multiplication there.
Indeed draw an arrow labelled $u_i$ from the $V$-cycle of $i$ to
that of $Fi$. Since $Mi=VFi$, both orders give closed walks.
The arrow graph is connected by transitivity. Propagate potentials
along a spanning tree and gauge the labels to one on that tree.
The incidence graph of the $F$ and $M$ words on the arrows is
connected by the same transitivity. Removing the tree arrows leaves
it connected, since a nonempty cut supported by the tree would give
a nonempty even subgraph of the tree on summing the selected closed
walks modulo two. For $d$ local slots there are $c(F)+c(M)$ word
vertices and $d-c(V)+1=c(F)+c(M)-1$ arrows left, by left planarity
with local cycle counts. Leaf elimination kills all their labels.
This proves (6), including uniqueness by propagation. Conversely
the products in (6) telescope in both orders.

By (6) the elements
$$
                         a_i=v_{Fi} w_i
$$
are constant on $M$-cycles. Indeed $F M^{-1}=V^{-1}$, so
$a_{M^{-1}i}=v_i w_{M^{-1}i}=v_{Fi} w_i$. Conversely any such
$a$ and any $v$ constant on $V$-cycles give (6) for
$w_i=v_{Fi}^{-1}a_i$. Label the positive edge at $i$ by $a_i$ and
the negative edge by $v_{Fi}^{-1}$. These are legitimate edge labels
since $F C=VF$. The remaining words are precisely
$$
                          W(J;v_{Fi}^{-1} a_i).                 \tag{7}
$$
The common left multiplication of the $v$'s and $a$'s at each
left vertex is the freedom in (6). Quotienting by it recovers
$\mathcal D$ in the sense of solutions in every group.

## The remaining origins are exactly the right-vertex gauges

For a fixed target group, a vertex gauge $h$ changes the edge label
on $p\to q$ from $d$ to $h_p d h_q^{-1}$. Fix the gauge to be one
at a chosen right vertex $r_0$. Solutions of (7) modulo the other
vertex gauges are exactly assignments satisfying the pinned walk
presentation, since one can normalize uniquely on any spanning tree
starting at $r_0$.

After the left gauges have been removed, the right gauges act by
$$
                w_i\longmapsto h_{r(Fi)} w_i h_{r(Li)}^{-1}.
$$
In the comparison's [nonabelian substitution](comparison-of-two-orders-over-a-bipartite-tree.md#the-nonabelian-comparison)
choose one site $i_0$ at $r_0$ and set $s_{i_0}=1$. Solutions of
$\mathcal D$ then correspond bijectively to solutions of
$$
          s_{LVj}s_{Vj}^{-1}=s_{Xj}s_j^{-1},\qquad
          w_i=s_{Fi}s_{Li}^{-1}.
$$
Under this correspondence the right gauges multiply $s_j$ on the
left by $h_{r(j)}$. This preserves the comparison equation because
$r(Vj)=r(j)$ and $r(LVj)=r(Xj)$ by $B=V^{-1}$ and $AX=LV$.
It gives the displayed action on $w$ and preserves the chosen origin.
Hence the remaining $k-1$ gauges are removed uniquely by pinning
one $s$ in each other right component. These are precisely the
extra pins recovering $G$. All maps, tree normalizations and inverses
use fixed group words. Applying them to the universal generators
in the two presentations gives inverse group maps.

Finally a passing input uses $3n$ sites in the
[full-square sector](the-cubic-mother-at-six-tetrahedra-per-sheet.md#one-full-square-and-two-independent-prefixes)
and thus $18n$ tetrahedra. Each of at most 144 readings of the
unmarked output gives the four permutations of that sector up to
simultaneous conjugacy. Its prefixes exchange $o_i,x_i$ and
$x_i,y_i$ respectively. The $x$ sites are moved by both, and the
other two types and their common numerical names follow by the two
exchanges. The comparison recovers $L,X,V$ up to renaming, hence
also the quotient data. This proves (5).
