# Closed walks and a tree of open returns

The [tree on the gaps of static intervals](a-tree-on-the-gaps-of-static-intervals.md)
has a path of row letters. Allow an arbitrary connected directed
multigraph instead. With the centered choice on even closed walks,
there is an exact test on the closed walks alone.

## Input and claim

Let $T$ have $r$ vertices and $k\ge1$ edges, with connected underlying
graph. Its cycle rank is $g=k-r+1$. Use nonempty directed walks,
allowing repeated occurrences, and use every edge. Separate them
into two lists.

* The open walks have distinct ends. On the vertices of $T$ join
  each start and end by one undirected edge. Require the resulting
  graph $U$ to be a tree.
* The $p$ closed walks have even length.

Let $P$ rotate the occurrences of each walk in its walking order,
closing up even the open lists. Let $R$ put a cyclic order on the
occurrences of each edge of $T$. At a vertex $v$ of $T$ take one
node for every incident edge end. Each internal turn through $v$
joins the incoming end to the outgoing end. This includes the
last-to-first turn of a closed walk and omits the last-to-first
step of an open list. Use forward $R$ order at each node, deleting
the missing turns. Require the graph at each $v$ to be connected
and plane, allowing a single node with no links.

On the $d$ occurrences use the [paired equations](letter-choices-in-the-square-relations.md)
$$
 W_i=x_{Ri}x_i^{-1},\qquad W_{Pi}=x_i^{-1}W_i x_i,\qquad
 W_i^{n_J}\prod_{a\in J}^{P}x_a=1.                             \tag{1}
$$
The product starts at $i$ and is imposed once per $P$-cycle $J$.
Take $n_J=|J|/2$ on the closed walks and arbitrary integers on the
open ones.

**Theorem.** The coefficient pair $R,PRP^{-1}$ is connected and
plane. The group (1) is trivial if and only if both of the following
hold.

1. $p=g$.
2. The closed walks normally generate the fundamental group of
   the graph $T$. Equivalently, set one edge letter per edge of
   a spanning tree to one and impose the products around the
   closed walks on the other $g$ letters. The resulting group
   must be trivial.

In particular, for $T$ a tree and no closed walks the group is
always trivial. The proof uses only the occurrence permutations,
vertex products and one binary incidence calculation.

## Bridge contacts and the open equations

In the comparison graph each edge $e$ of $T$ gives two nodes,
one at its source and one at its target. Put a link for each
occurrence $i$ between the target node of its edge and the source
node of the edge of $Pi$. This is exactly the union of the given
local graphs and the extra links closing the open lists. Every
extra link is a bridge, since contracting the connected local graphs
gives $U$. Adding these bridges in their prescribed gaps preserves
the plane rotations. Indeed each bridge joins two different
components and merges two circuits. Thus with
$$
       C=PRP^{-1},\qquad L=RC,\qquad D=RP
$$
the comparison is connected with $2k+c(L)=d+2$.

Use the [two-potential calculation](alternating-products-on-paired-coset-cycles.md#two-potentials-on-each-row).
Write $[i]$ for the $L$-cycle of $i$, write $F_i=F_{[i]}$, and
write $e(i)$ for the edge of the occurrence. There are row
letters $A_e,B_e$ such that
$$
 x_i=F_i^{-1}A_{e(i)}=B_{e(i)}F_{Di},\qquad
 W_i=F_{Ri}^{-1}F_i.                                          \tag{2}
$$
One $F$ letter may be pinned.

Number comparison links at their head sites $j=Pi$. Walking
around a circuit from a head across a link and taking the next
link at its tail gives $Cj$ at the next head. The successor there
has index $RCj$. Thus the two circuits incident to a link with
head site $j$ are represented by $[j]$ and $[Rj]$. The two sides
of a bridge belong to one circuit. In particular if $i$ is last
on an open walk then $[Pi]=[Di]$. Consequently $W_{Pi}=1$,
and all $W$ on the open walk are one by conjugacy. This also
explains why the powers on open returns do not affect the group.

## Necessity

Let $H$ be the tree-pinned group in the theorem. Give $T$ its
canonical edge labels in $H$, with identity products on the
closed walks. For oriented edge labels $y_e$, a vertex change
of coordinates replaces them by
$h_{s(e)}^{-1}y_e h_{t(e)}$, with $s,t$ the source and target.
One can make the products on all the open walks one by such a
change. Starting with $h=1$ at a root, each open product determines
the factor at the next vertex of the tree $U$, in either direction.
Now put $x_i$ equal to the resulting label on $e(i)$. This solves
(1). If all these labels are one then the original pinned labels
are also one, since the initial spanning tree forces all changes
of coordinates to be equal. Triviality of (1) therefore implies
$H=1$.

Abelianizing $H$ shows that the $p$ closed edge-count vectors
span the $g$-dimensional cycle space over the rationals and over
the binary field. Indeed projecting cycles onto the edges off a
spanning tree is an isomorphism. Thus $p\ge g$. If $p>g$,
the ordinary occurrence-count matrix $N$ with rows the edges of
$T$ and columns the walks has a nonzero rational kernel vector
supported on the closed columns. Here the walks are directed,
so these columns are the signed edge counts as well. The diagonal
matrix $Q$ with entries $n_J-|J|/2$ kills this vector. Hence
$$
                    \begin{pmatrix}0&N\\N^t&Q\end{pmatrix}
$$
is singular. By the [exact abelian determinant](alternating-products-on-paired-coset-cycles.md#an-exact-determinant-for-arbitrary-lengths-and-integers)
this contradicts triviality of (1). This proves necessity.

## Two systems of edge labels

Assume $p=g$ and $H=1$. The closed vectors are now independent
over the binary field. Since their lengths are even and they span
the cycle space, every graph cycle is even. Thus $T$ is bipartite.
Choose signs $+,-$ on its vertices alternating along each edge.

For an edge $e$ starting at $+$ put $(a_e,b_e)=(A_e,B_e)$,
and on edges starting at $-$ interchange the two entries.
Both labelings have product one on every closed walk. Indeed,
choosing shifted factors in alternate positions in (1) gives
pairs $x_{Ri}x_{Pi}=B_{e(i)}A_{e(Pi)}$. The two choices of
alternation give precisely the two products, up to cyclic start.
By $H=1$ each labeling is therefore a vertex potential in the
group (1), say
$$
         a_e=l_{s(e)}^{-1}l_{t(e)},\qquad
         b_e=m_{s(e)}^{-1}m_{t(e)} .
$$
This follows by normalizing along a spanning tree.

An $L$-cycle can occur at several vertices of $T$. Keep the
vertex in the subscript. For occurrence $i$ of edge $e$ put
$$
              S_i=(s(e),[i]),\qquad E_i=(t(e),[Di]).
$$
For each such pair $(v,f)$ let $h_{v,f}$ be $F_f$ at a positive
vertex and $F_f^{-1}$ at a negative vertex. Equation (2) reads
$$
             a_e=h_{S_i} b_e h_{E_i}^{-1}.
$$
At a positive source this is $A_e=F_i B_e F_{Di}$, and at a
negative source it is $B_e=F_i^{-1} A_e F_{Di}^{-1}$. It follows
that
$$
                       l_v h_{v,f} m_v^{-1}                     \tag{3}
$$
takes equal values at $S_i$ and $E_i$ for every occurrence $i$.

## Connectivity of the equalities

Make an undirected graph on the pairs $S_i,E_i$ with one edge
between them for each $i$. To prove connectivity, put arbitrary
binary values $u$ constant on its components. Define
$$
      w_i=u(S_i)+u(S_{Ri})=u(E_i)+u(E_{Ri}).
$$
The identity $DRi=LPi$ gives $[DRi]=[Pi]$. At every internal
turn, $E_i=S_{RPi}$ and $E_{Ri}=S_{Pi}$, so $w_i=w_{Pi}$.
At the last site of an open list, the bridge equality
$[Di]=[Pi]$ instead gives $E_i=E_{Ri}$ and $w_i=0$.
Thus $w$ vanishes on the open walks and is constant on each
closed walk.

Summing $w_i$ along any $R$-row gives zero. The constants on
the closed walks therefore give a binary dependence among their
edge-count vectors. Independence forces $w=0$. All $S_i$ on an
edge of $T$ now have the same bit, and all $E_i$ on that edge
have the same bit as well. At any internal turn the bits on
the incident ends agree. Local connectivity and connectivity
of $T$ force one common bit. This proves the equality graph
connected.

Consequently (3) is constant over that graph, in the actual
group. In particular $S_i,S_{Ri}$ have the same vertex $v$
and the same value in (3). This implies $F_i=F_{Ri}$, so
all $W_i$ are one. The remaining labels $x_i$ depend only
on the edge of $T$. Their products on closed walks show they
are vertex potentials. Products on the open walks equate these
potentials along $U$. Since $U$ is a tree, all edge labels are
one, proving sufficiency.

[Checks of the rotations, equality graph, noncommuting labels and determinants](verify_open_tree_closed_walks.py)
