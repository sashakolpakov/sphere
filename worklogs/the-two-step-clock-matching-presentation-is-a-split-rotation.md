# The two-step clock matching presentation is a split rotation

Let $T$ be one full cycle on $n$ named sites, $J$ any involution, and use ordinary rightmost-first composition. Give site $i$ a letter $x_i$, with $x_{Ji}=x_i^{-1}$ at a paired site and $x_i=1$ at a fixed site. Write $W(F;x)$ for one word per cycle of $F$, reading the $x_i$ in the forward cycle order. Consider the entire group
\[
  H(T,J)=\langle x\mid W(TJ;x),\ W(T^{-2}J;x)\rangle
\]
with the indicated pair identifications understood. When $n$ is odd, $T$ and $T^{-2}$ are both full clocks. The results also hold without this parity condition.

There are at most $K^n$ matchings $J$ for which $H(T,J)$ has finite abelianization. All of these groups are trivial. The criterion and the exact rational rank depend only on a rotation formed by splitting the even cycles of $TJ$.

## The graph and its split rotations

Put $A=TJ$, and form the graph $\Gamma$ with one vertex per $A$-cycle. A paired orbit $\{d,Jd\}$ is an edge with darts $d,Jd$ and tails at the vertices containing them. For each fixed dart $d$, add a fresh univalent vertex with a fresh dart paired to $d$. The graph is connected because $AJ=T$ is full. Write $c$ for its number of vertices, including the new leaves, and $e$ for its number of edges.

Replace the cyclic order $A$ on the old darts by $A^{-2}$. Split each original vertex according to the cycles of this new rotation. A vertex of odd degree stays a single vertex. One of even degree becomes two vertices, each of half its original degree. Keep the leaves univalent. Denote the resulting oriented rotation graph by $\Gamma'$, let $c'$ be its vertex count, let $d'$ be its component count and let $g'$ be the sum of its rotation genera. The graph retains the same edges. Then
\[
              \operatorname{rank}_{\mathbb Q}H(T,J)_{\rm ab}
                     =2g'+c'-c+1-d'.                                      \tag{1}
\]
In particular the group is trivial exactly when $\Gamma'$ is planar in its specified rotation and the $c'-c$ identifications that restore $\Gamma$ join its components as a tree.

## Changing the edge weights

The following calculation applies to weights in any group. Impose the first return family $W(A;x)$. Choose $z_d$ on the old darts of each $A$-cycle with
\[
                       x_d=z_{A^{-1}d}^{-1}z_d .
\]
This is possible precisely because its cyclic word is trivial. The $z$'s on each vertex may all be multiplied on the left by one common element. Set
\[
                   y_d=z_d z_{A^{-1}Jd}^{-1}.
\]
The equality $x_{Jd}=x_d^{-1}$ gives $y_{Jd}=y_d^{-1}$. At a fixed dart $y_d=1$ since $x_d=1$; give the fresh leaf dart the unit as well. Changing $z$ by constants $k_V$ at the old vertices replaces an ordinary edge weight from $V$ to $W$ by $k_V y_d k_W^{-1}$. Give a leaf the same gauge constant as its neighbour when retaining its unit weight.

For additive rational weights these operations give an isomorphism from the $x$ satisfying the first family onto $H^1(\Gamma;\mathbb Q)$, the graph edge cochains modulo vertex differences. To see injectivity, if $y$ is a vertex difference use the constants to set it to zero. Then $z_d=z_{A^{-1}Jd}$ on the old darts. The permutation $A^{-1}J=JT^{-1}J$ is full, so $z$ is constant and $x=0$. For surjectivity, the dimension of the source is $e-c+1$: it is the space of flows of the connected graph, with opposite weights on paired darts and sum zero around each old vertex. A leaf necessarily has zero flow. This equals the dimension of the target.

Put $\beta=T^{-2}J$ and change the return origin from $i$ to $d=A^{-1}Ji$. Since $T=AJ$, the new successor is $d'=A^{-2}Jd$. The original weight at this site reads
\[
                x_i=x_{J A d}=x_{A d}^{-1}=z_{A d}^{-1}z_d .
\]
In the product around a cycle, move its initial $z_{A d}^{-1}$ factor to the end. The successive factors are now $z_d z_{A d'}^{-1}=y_d$. Thus every second return is exactly a face word of the split order $A^{-2}$ in the $y$-weights, up to conjugacy. If $Jd=d$, the formal successor $A^{-2}d$ shortcuts the new leaf. In the ordinary dart model the walk goes to the fresh dart and back first. Both weights equal one, and deleting the fresh dart from the permutation recovers precisely the formal successor. No separate face consists only of fresh leaf darts.

In rational homology the pulled-back face equations have rank $f'-d'$, where $f'$ counts the faces of $\Gamma'$. Indeed their signed edge vectors are the incidence rows of the dual graph of each connected rotation component, and the dual is connected there. These vectors remain identical on the common edge set after vertex identifications, and are cycles in $\Gamma$. Their pairing against $H^1(\Gamma;\mathbb Q)$ therefore has the same rank. The first family left dimension $e-c+1$. Euler's identity $c'-e+f'=2d'-2g'$ gives (1). Both terms $2g'$ and $c'-c+1-d'$ are nonnegative since the $c'-c$ identifications connect $d'$ components.

For the nonabelian conclusion suppose the right side of (1) vanishes. In each planar split component its boundary loops normally generate the graph group. For example, contract a spanning tree and eliminate the remaining edges using the face rows along a dual spanning tree. Restoring $\Gamma$ joins different connected components at vertices in tree order, adding no graph cycle. Therefore the vanishing $y$ face words imply trivial holonomy on every closed walk of $\Gamma$, so vertex constants make all $y=1$. Fullness of $A^{-1}J$ again makes all $z$ equal and all $x=1$. Apply this in $H(T,J)$ itself. If (1) is strictly positive, the infinite abelianization prevents finiteness.

## Counting the matchings

Start with the specified planar split components and add one marked connector edge between the halves of every split even vertex. Each connector joins different components when installed in tree order. It can therefore be embedded at arbitrary corners of those components, preserving their given cyclic orders. This produces a connected planar map of $O(n)$ edges. Mark the connectors, the fresh leaves and an origin amongst the old darts with at most exponentially many choices. Rooted planar maps with this many edges have exponential inventory: recording an embedded spanning tree, the positions of the loose cotree ends among its corners and their noncrossing pairing gives such a code.

Delete the connectors to recover the split orders. At an unsplit old vertex of odd degree its original cycle $A$ is uniquely recovered from $A^{-2}$. At the halves of one even vertex, the known two cycles have a common length $\ell$. The inverse square $A^2$ is known there. Its square roots joining them into one cycle have exactly $\ell$ possibilities: choose the image of one distinguished dart in the other cycle, then commutation with the square and the square equation force every other image. The product of these phase factors is exponential since $\sum 2\ell\le n$. Drop the marked leaf darts, reinstating their neighbours as fixed points of $J$. The reconstructed $A,J$ give the full numerical clock $AJ$, which fixes all site names once an origin has been chosen. This proves the exponential bound for the original labelled involutions at fixed $T$.

The [independent rank checker](verify_two_step_matching_rotation.py) builds the two original permutation return families, forms their incidence rows over $\mathbb F_2$, and compares them to the split rotation with explicit leaf darts. It checks 20,455 inputs, all partial matchings through nine sites and all generating numerical steps. The graph-incidence rank argument itself works over every field; equation (1) uses rational coefficients to detect infinitude.

## Inventory at a specified surviving rank

In fact at most $\exp(O(n))\,r!$ matchings have rational rank $r$. Put $\delta=c'-c+1-d'$, so $r=2g'+\delta$. Install only the connectors of a spanning tree on the $d'$ split components. The resulting connected rotation map has genus $g'$ and $O(n)$ edges, and its other $\delta$ connectors have two marked loose ends each. Recording the loose-end positions at the old vertices costs exponentially many choices by insertion into corners. Pairing those ends costs at most $(2\delta-1)!!$ choices.

To encode the connected map, mark a primal spanning tree and a disjoint dual spanning tree. The latter exists since the duals of the edges outside a primal tree connect all faces. Deleting the dual-tree edges gives a one-face map containing the primal tree, with $2g'$ edges outside it. A plane tree and the corner positions of the $4g'$ ends of these edges cost exponentially many choices. Pairing them costs at most $(4g'-1)!!$. Restore the deleted edges as noncrossing pairs of loose ends in the single face, again at exponential cost. The markings and the recovery of the square roots have the same exponential costs as before. Finally
\[
           (4g'-1)!!(2\delta-1)!!
              \le 2^{2g'+\delta}(2g')!\,\delta!
              \le 2^r r! .
\]
The conventions also cover zero genus and zero omitted connectors. This inventory bounds the total possible successes even after adding $O(n/\log(n+1))$ further independent rows.

For odd $n$ the factorial term in this bound is attained within exponential factors for every even $r$ with $2r+6\le n$. Restrict the two clocks to any $2r+6$ named sites by first return. The [common-clock insertion](factorially-many-common-involutions-preserving-full-return-clocks.md) supplies $r/2$ successive insertions of two disjoint crossing transpositions. At the final insertion ten unused sites remain available beforehand. Formula (1) of that count gives at least $\exp(-O(r))\,r!$ distinct matchings, each with exactly $r$ pairs and both clock products full. Indeed the numerator includes $(2r+6)!/6!$, with its exponential factors and the overcount $r!$ as in that formula. Keep all other sites fixed. Each of the two resulting full signed rows has zero abelianization because it reads both ends of every pair. The residual rational rank is exactly $r$.
