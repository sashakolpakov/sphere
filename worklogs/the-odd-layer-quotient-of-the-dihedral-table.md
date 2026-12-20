# The odd-layer quotient of the dihedral table

Use the [dihedral table](dihedral-tables-with-six-hamilton-families.md)
over $H$, with $u=x$, $v=-y$ and $w=z$. The four odd layers of bits
$(\alpha,\beta,\gamma)$ are
$$
                 0=001,\qquad 1=010,\qquad 2=100,\qquad 3=111 .
$$
Even imposing **all** closed walks within each separate odd layer
leaves exactly the group $H$. This is independent of the offset
function. In particular no choice of turns confined to these layers
kills the group when $|H|>1$.

## Calculation

Each original edge belongs to one odd layer. All walks there give
potential labels $F_i(p)^{-1}F_i(q)$ on edges $p\to q$ of layer $i$,
since that layer is connected. This already handles all $K,M$
triangles. Each vertex belongs to two layers, so put
$g_{ij}=F_i F_j^{-1}$ at that vertex. The six types are
$$
\begin{array}{c|cccccc}
 ij&01&02&03&12&13&23\\ \hline
 \text{vertex}&A_0(u)&B_0(v)&C_1(w)&C_0(w)&B_1(v)&A_1(u).
\end{array}
$$
These transitions have no further restrictions before the $L$
triangles. Indeed at each vertex one of its two potentials can be
chosen freely, and changing that choice is precisely a common right
factor, the coordinate change on the original graph. Common left
factors on layers change the transitions by
$g_{ij}\mapsto d_i g_{ij} d_j^{-1}$, the gauge on the four-layer
graph. Equivalently one may pin a spanning tree on either graph.

In cyclic traversal order the triangle on the three pairwise
intersections of layers $i,j,k$ imposes
$g_{ij}g_{jk}=g_{ik}$. The four $L$ families therefore give
$$
\begin{aligned}
 g_{01}(u)g_{12}(u-v)&=g_{02}(v),&
 g_{01}(u)g_{13}(v)&=g_{03}(u+v),\\
 g_{02}(v)g_{23}(u)&=g_{03}(u+v),&
 g_{12}(u-v)g_{23}(u)&=g_{13}(v).
\end{aligned}
$$
At $u=v=0$ these are the complete triangle relations on four
vertices. Pinning $g_{0i}(0)=1$ makes every zero value one. The
first equation at $v=0$ and $v=u$ gives $g_{12}(u)=g_{01}(u)^{-1}$
and $g_{02}(u)=g_{01}(u)$. Thus $g=g_{01}$ satisfies
$g(v+t)=g(v)g(t)$ for all $v,t$. The next two families give
$g_{13}=g_{03}=g_{23}=g$ and the last holds automatically.
The reductions are reversible in any group. This is precisely
the multiplication-table presentation of $H$.

## Extensions retaining every old turn

Even adding edges and walks with the original walks and cyclic
orders retained leaves a quotient onto $H$, provided the local
graphs remain connected and plane. To see this, use the preceding
solution with $g$ the identity map into $H$. At an old vertex give
each original local face a potential there as follows.

* For an $L,K$ quadrangle use the potentials on its $K$ block.
* For an $L,M$ quadrangle use the potentials on its $M$ block.
* For a long $K,M$ face use the potentials of its odd layer.

Block potentials exist by the eight triangle relations, as in the
[block calculation](dihedral-tables-with-six-hamilton-families.md#exact-remaining-presentation).
Fix one choice per block and per layer. For any use of an old edge
inserted into an old gap, the corresponding gap at its other end
uses the same block or layer. Thus the difference of the assigned
potentials gives the old edge value.

Every new local edge-end belongs to one old face. Indeed first attach
a forest of the new local vertices rooted at the old graph. Each
tree attaches in one old gap. Each further local edge must split a
face by the plane count, so all its turns stay in the corresponding
old face. Give the new end that face's potential. At an entirely new
vertex take the same zero potential on all ends. Label new edges
by the differences of their endpoint potentials. Every added turn
then uses a common potential for its two adjacent occurrences, so
the products on all added walks telescope. The old walks in the
underlying graph still realize all of $H$. To change this quotient
one must change some part of the original system.
