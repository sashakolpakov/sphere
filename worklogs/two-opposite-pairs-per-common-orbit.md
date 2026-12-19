# Two opposite pairs per common orbit

In the [four-cycle construction in the cubic mother](two-four-cycle-rotations-in-the-cubic-mother.md), suppose every orbit of $X=VU$ and $I=U^2$ contains exactly one $A,a$ pair of $I$ and one $B,b$ pair of $I$. The number of passing data $(\tau,V)$ up to common renaming of the $n$ indices is at most $C^n$. In fact for $n\ge3$ the numerical permutation $\tau$ is either the identity or the half-turn of a full cycle determined by the table. This allows all local cyclic orders of $X$, including unbalanced cycles.

The argument uses only connectivity at permutation Euler equality for $(X,U^{-1})$ and $c(XJ)=c(X)$ for $J=\prod_i(A_i\,a_i)(B_i\,b_i)$. These follow from the [two projected rotation tests](the-dual-words-and-the-fixed-involution-of-the-four-cycle-action.md). Products act rightmost first.

## The two graphs on the same edges

Write $i^-=\tau^{-1}i$. An orbit $H_i$ contains the red pair $(A_i,a_{i^-})$. Define $m$ by putting the blue pair $(B_j,b_{j^-})$ in $H_{mj}$. This is a permutation of the indices. The $U$ square at $j$ joins the red pair in $H_j$ to the blue pair in $H_{mj}$. The $H_i$ are already connected under $X,I$, so transitivity of $X,U$ makes $m$ a full cycle. We can assume $n\ge3$, absorbing the two smaller sizes into the constant. Each pair $H_i,H_{mi}$ then meets in exactly one $U$ square.

Consider a graph with vertices the $X$ cycles and edges the pairs of $J$, allowing loops and parallel edges. Its rotation is $X$. Set $g=c(X)$, and let $o$ be its number of components. It has $2n$ edges and $c(XJ)=g$ face cycles, so its total Euler genus divided by two is
$$
                            G=n+o-g\ge0 .
$$
Identify all vertices within each $H_i$ to obtain a graph on the $n$ indices with the very same $2n$ edges. The red directed edges of $J$ now give $\tau$ and the blue ones give $\eta=m\tau m^{-1}$. Let $b$ be the number of orbits of $\tau,\eta$, and $l=c(\tau)=c(\eta)$.

Every binary cycle of the graph on the $X$ cycles is also a cycle of the identified graph. By subtracting their cycle ranks, the codimension of that subspace in the identified graph is
$$
                   L=(n+b)-(2n-g+o)=b-G\le b\le l.             \tag{1}
$$
These are the ordinary graph cycle spaces, with one coordinate per $J$ edge. In particular the $2l$ monochrome circuits of $\tau,\eta$ are independent in the identified graph, including one-edge loops and two-edge circuits.

## One independent restriction per numerical cycle

Inside $H_i$ make the connected graph with vertices its $X$ cycles and edges its two $I$ pairs. Call one of these local edges a bridge if deleting it disconnects that graph. For each $i$ either the red edge in $H_i$ or the blue edge in $H_{mi}$ is a bridge.

Here is a permutation proof of this alternative. If the red edge is a nonbridge, take a binary cycle in the local graph through that edge. Give the function $e$ value one on the two darts of every edge in this cycle and zero elsewhere. It sums to zero on the $X$ cycles and the $U$ squares. The [plane potential identity](the-common-square-of-the-two-four-cycle-rotations.md#balance-forces-connectivity), with $U^{-1}$ as second rotation and coefficients in $\mathbb F_2$, gives
$$
                  e_j=v_j+v_{U^{-1}j},\qquad v_{U^{-1}Xj}=v_j .
$$
Indeed $v_{U^{-1}j}=v_{X^{-1}j}$, so every such difference has zero sums at both rotations. The functions $v$ map to these differences with kernel the constants, by connectivity. Their image has dimension $c(U^{-1}X)-1=4n-g-c(U)+1$, the binary cycle rank of the connected bipartite incidence graph of $X$ and $U$. This proves existence. On $H_{mi}$ we have $e=0$, hence $v_j=v_{X^{-1}j}$ and $v$ is constant on its $X$ cycles. On any opposite pair in $H_{mi}$, the sum of $v$ at its two ends is the value of $e$ on the intervening dart of the same $U$ square by adding the two consecutive potential equations, one of whose $e$ values is zero. If the blue edge there is also a nonbridge, sum over an $H_{mi}$ cycle through that edge. The vertex values cancel. Of the intervening darts, only the one from the unique square between $H_i,H_{mi}$ contributes, with value one. This contradiction proves the alternative.

Assign one binary coefficient to each of the $2l$ monochrome circuits. To survive the splitting of an $H$ vertex into its $X$ cycles, these coefficients must give zero boundary on each new vertex. At a given $H$, the contribution of each colour is precisely the boundary of its local $I$ edge multiplied by its monochrome coefficient because its incoming and outgoing $J$ darts are the two ends of that $I$ edge. A bridge cannot lie in a local binary cycle. Thus if a local edge is a bridge, its monochrome coefficient is forced to zero.

For a $\tau$ cycle $D$, pick any $i\in D$. The bridge alternative forces either the red coefficient of $D$ or the blue coefficient of $mD$ to vanish. The $l$ pairs of coefficients obtained for different $D$ are disjoint. This gives $l$ independent restrictions even on the monochrome subspace, so $L\ge l$. Equality in (1) gives
$$
                      L=b=l,\qquad G=0 .
$$
It follows that the $\tau$ and $\eta$ cycle partitions coincide since their join already has the same number of parts as each partition. The permutation $m$ carries each $\tau$ cycle to an $\eta$ cycle, so it permutes these common blocks. Since $m$ is full, it acts transitively and cyclically on the blocks, all of the same size.

## Each common block has at most two indices

Each common block $D$ supports one full red and one full blue cycle. Write $d$ for their common length and $L_D$ for the cycle-space codimension of the splitting on this block. The full cycle spaces are direct sums over the blocks. The monochrome subspaces also split this way and have just two coordinates on each block. Globally the $l$ forced-zero coordinates already account for the entire codimension $L=l$. Consequently they are all the conditions on the monochrome coordinates, and $L_D$ is the number of these forced-zero coordinates that belong to $D$. In terms of the number $g_D$ of split vertices and the number $o_D$ of components on this block, subtraction of the two cycle ranks gives
$$
                          L_D=g_D-d+1-o_D .
$$

For each $D$ exactly one side of the pair red $D$, blue $mD$ is forced to zero. If it is the red side, the bridge alternative at every $i\in D$ forces the red edge in $H_i$ to be a bridge, since a blue bridge in $H_{mi}$ would force the second coefficient to zero as well. In that case none of those blue edges is a bridge. The other choice exchanges the colours. Let $\epsilon_D$ be one for a red bridge and zero otherwise. Throughout $D$ the red edge is a bridge precisely when $\epsilon_D=1$, and the blue edge is a bridge precisely when $\epsilon_{m^{-1}D}=0$.

If these bits vary in the cyclic order of the common blocks, choose $D$ with $\epsilon_{m^{-1}D}=0$ and $\epsilon_D=1$. In every $H_i$ of this block the two $I$ edges are bridges, so their connected graph is a two-edge tree. As $X$-cycles, its three vertices are two singletons and a mixed transposition. Both monochrome coefficients are forced to zero, so $g_D=3d$, $L_D=2$ and $o_D=2d-1$. The split graph of $J$ on this block has cycle rank $2d-3d+(2d-1)=d-1$. It has only $d$ vertices of degree two, all others having degree one. If $d>1$, both directed colours are full cycles on $D$, so there are no $J$ loops even before splitting. Every circuit then needs at least two of the degree-two vertices, and distinct circuits are disjoint. This gives $d-1\le\lfloor d/2\rfloor$ and hence $d\le2$.

If all bits agree, every $H_i$ has one bridge and one loop, with the same colour serving as the loop throughout. Indeed in a connected graph with only two edges, a nonbridge that accompanies a bridge is a loop. The $X$-cycles are therefore a three-cycle and a singleton. Each block gives $g_D=2d$ and $L_D=1$, hence $o_D=d$. All the three-cycle vertices are already connected by the full cycle on $D$ in the loop colour. The other components can only be single $J$-edges between two of the $d$ singleton vertices. Thus $d\le1+\lfloor d/2\rfloor$ and again $d\le2$.

## Counting the relative registrations

When $d=1$, $\tau$ is the identity. When $d=2$, there is only one transposition on each common block, so $\eta=\tau$ and $m$ commutes with $\tau$. The centralizer of a full cycle consists of its powers. Since $\tau$ is a fixed-point-free involution, $n$ is even and $\tau=m^{n/2}$.

Up to common renaming fix $m$ to be the numerical successor. There are at most two choices for $\tau$. These determine all sites of $H_i$, namely $A_i,a_{i^-},B_{m^{-1}i},b_{\tau^{-1}m^{-1}i}$. Record one of at most $4!$ local permutations at each $H_i$ to recover $X$, and compute $V=XU^{-1}$. This gives the bound $2(4!)^n$ for $n\ge3$.

There is an additional restriction in the half-turn case. Whenever neither local $I$ edge is a bridge, neither monochrome coordinate on that block is forced to zero. Parallel nonloop edges would impose a further equality of these two independent coordinates. Thus both edges are loops on a single vertex. In every local graph the vertex count is consequently one plus the number of bridges. Each $U$ square supplies exactly one bridge, so $g=2n$. For the half-turn, $J$ exchanges $H_i$ and $H_{\tau i}$, which are distinct. Hence $XJ$ has no fixed sites, and $c(XJ)=2n$ forces it to be a perfect involution.

## Allowing more pairs in a common orbit

Drop the two-pair restriction and let $h$ count all the $(X,I)$ orbits. Put $t=n-h+1$ and let $z$ count orbits containing only one colour of $I$ pair. Under the same two numerical tests the inventory is at most
$$
                           C^n(2n)^{O(t+z)}.                       \tag{2}
$$
In particular this is exponential when all common orbits contain both colours and $n-h=O(n/\log(2n))$. The count in (2) allows an unbounded number of pairs at an individual orbit.

Write $H$ for the common orbits. The $U$ squares form a connected multigraph on them with $n$ edges, so $t\ge0$ is its cycle rank. At most $2t$ of its edges are loops or belong to a multiple-edge class. Indeed a spanning tree omits every loop and all but at most one edge of each parallel class, and $k\le2(k-1)$ for $k\ge2$. At every other square the bridge alternative still holds. Its proof above applies to arbitrary local graphs because a cycle through the selected edge in one $H$ supplies the binary test, and the two distinct common orbits have only this one square between them.

Form the split graph with vertices the $X$ cycles and edges the $J$ pairs as before, and then identify its vertices inside each $H$. Call the resulting directed two-colour graph $B$. Each $\tau$ cycle now yields one red and one blue monochrome circuit, possibly revisiting a vertex. Their edge sets are disjoint and nonempty, so the $2l$ circuit vectors are still independent. The $B$ components will be denoted by $D$, and $b$ counts them. Form another connected directed multigraph on these components by drawing one arc per $\tau$ cycle from the component of its red circuit to the component of its blue circuit. This graph is connected because each $U$ square joins the two common orbits at matching index positions of those circuits and the $U$ squares connect all $H$. In particular $b\le l+1$.

For each $\tau$ cycle meeting a square to which the bridge alternative applies, select one red or blue coefficient forced to zero. There are $q\ge l-2t$ independent pins. To see that the argument still works at high degree, a monochrome combination on $B$ has boundary on the split vertices in $H$ equal to the boundary of its selected local $I$ edges. A bridge cannot belong to such a selection when this boundary vanishes.

Write $G_D$ for the sum of the genera of the split rotations over $D$, and $L_D$ for the loss of binary cycle rank when splitting the vertices of $D$. Then $L_D\ge q_D$, where $q_D$ counts the selected pins in $D$. Writing $o$ for the number of split components, $g=c(X)$ still gives
$$
          \sum_D G_D=n+o-g,\qquad \sum_D L_D=g-h+b-o.
$$
The first identity uses $c(XJ)=g$. Thus
$$
  \sum_D (G_D+L_D-q_D)=n-h+b-q\le3t,\qquad l-b\le3t .
$$
All terms on the left are nonnegative. The last inequality follows also from $l-2t\le q\le n-h+b$.

To get a rotation on $D$, splice the split $X$-vertex cycles in each $H\subset D$ into a single vertex cycle. A splice is multiplication by a transposition joining two cycles, so its effect on the face count is a split or a join. If it joins two graph components it joins two faces and the genus sum stays unchanged. Otherwise it raises the genus by at most one. With $g_D$ split vertices, $h_D$ identified vertices and $o_D$ split components, the number of splices that do not join components is
$$
                       g_D-h_D-o_D+1=L_D.
$$
The equality follows by subtracting cycle ranks on the same edge set. The resulting rotation on $D$ has genus $\gamma_D\le G_D+L_D$.

Let $r_D,s_D$ count the red and blue circuits in $D$. Since $q_D\le r_D+s_D$ and $\sum_D(r_D+s_D)=2l$, we obtain
$$
   \sum_D(\gamma_D-2)_+
       \le 3t+\sum_D(r_D+s_D-2)_+
       \le 3t+2(l-b)+z
       \le 9t+z.
$$
Every component has at least one circuit, and each with just one circuit contains only single-colour $H$ vertices. This bounds the total contribution of $(2-r_D-s_D)_+$ by $z$ in the middle inequality.

We can now specify the data up to simultaneous index relabelling.

* For each $D$ store its rooted, directed, edge-coloured rotation. The [bounded-deficit count for connected rotations and their edge involutions](six-occurrences-in-the-index-six-cubic-subgroup.md#using-the-cyclic-orders-at-the-joint-vertices) gives a factorial $(2\gamma_D)!$ in addition to an exponential in its size. Across $D$ the factorials cost at most $(4!)^b(4n)^{2\sum_D(\gamma_D-2)_+}$. Edge directions and colours cost exponentially many choices. At a vertex $H$ with $a_H$ red and $b_H$ blue opposite pairs, route its incoming edges to its outgoing edges of each colour, specifying the actual monochrome circuits. The product of $a_H!b_H!$ costs at most $(2n)^{2(n-h)+z}$, since $\sum_H((a_H-1)_++(b_H-1)_+)=2(n-h)+z$.
* Store the connected directed multigraph on the $b$ components described above. Root an ordered spanning tree, and record the $l-b+1$ extra edges by naming their endpoints among the tree vertices. Edge orientations, the ordered tree, and the choices of component sizes in tree order have an exponential cost. The extra edges cost $(2n)^{O(t)}$ since $l-b+1\le3t$ follows from $l-2t\le n-h+b$. Now attach the stored component records to the tree vertices in that order. Assign outgoing arcs to the recovered red circuits and incoming arcs to the blue circuits. The product of the $r_D!s_D!$ costs at most $(2n)^{2(l-b)+z}$ because a component missing an entire colour contains a single-colour $H$. The head and tail circuits of each arc have the same length. Choose one image of a dart between them. The orientation then determines all common index registrations on that arc. The product of circuit lengths is at most $2^n$.
* The red outgoing darts supply the index set and the red circuits determine $\tau$. The circuit registrations identify the blue indices. At each $H$ all incoming and outgoing marked darts, with their four roles, are now known. With $d_H=a_H+b_H$ pairs, store $X|_H$ using at most $(2d_H)!$ choices. Since $\sum_H(d_H-2)_+\le 2(n-h)+z$ (every one-pair vertex is single-colour), their product costs at most $C_0^n(4n)^{O(t+z)}$. This recovers $V=XU^{-1}$.

All rooted records above can be chosen for each input. Decoding any valid record gives at most one class. The ordered tree is also used for the one-vertex case, with no tree edges. This proves (2).

[Permutation, bridge, cycle-space and block-registration checks](verify_two_pairs_per_common_orbit.py)
