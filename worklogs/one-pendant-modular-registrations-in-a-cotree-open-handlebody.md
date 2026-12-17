# A recoverable modular permutation in a handlebody of rank twice its map genus

Take an oriented trivalent one-face ribbon graph of genus $g$ with one additional univalent vertex. Let $\pi$ rotate the darts at the vertices, let $s$ reverse the edges and put $f=s\pi^{-1}$. Thus $f$ is a full cycle, $\pi$ consists of $v=4g-1$ triples and one fixed dart, and $s$ has no fixed darts. There are $m=3v+1=12g-2$ darts. The construction below gives a marked triangulated handlebody of genus $2g$, of size $O(g)$, from which the unmarked modular map is recovered. It also locates the boundary positions of each free edge generator. The family has $\exp(2g\log g-O(g))$ entries.

## The trivalent ladder

Use left and right copies of two numerical rosters $U,V$, each numbered by the $m$ darts. The underlying plane graph has the following five matchings or partial matchings, with endpoints in the displayed order.

| Kind | Left endpoint | Right endpoint |
|---|---|---|
| $I$ | $U_i$ | $U_i$ |
| $S$ | $U_i$ | $U_{f i}$ |
| $I$ | $V_i$ | $V_i$ |
| $S$ | $V_i$ | $V_{f i}$ |
| $C$ | $U_i$ | $V_i$ |

The two rails of $I,S$ edges are full cycles. The $C$ rungs join them in numerical order. Write $a$ for the vertex rotations, $b$ for edge reversal, and $H$ for a second pairing of slots. On left $U$ and right $V$ vertices use cyclic order $(I,S,C)$, and at the other vertices use $(I,S)$. These rotations give a sphere with two large faces and $m$ quadrilaterals. Pair left $U_i$ to right $V_{\pi i}$. Its slots $I,S,C$ go to $I,C,S$ respectively. At the unique fixed dart $\lambda$ of $\pi$ use $S,I,C$ instead. Pair left $V_{\pi i}$ to right $U_i$ with $I,S$ unchanged. All pairings reverse cyclic order.

Use the direct four-colour chamber table $(1,a,b,H)$ underlying the [sparse comparison construction](sparse-positive-comparisons-in-the-four-sheet-quotient.md). After the first two families there is one letter $u_i$ on left $U_i$ and one letter $z_i$ on left $V_{\pi i}$. Away from the pendant switch the $Hb$ returns give
\[
       I_i=u_i z_i,\qquad \Delta_j=u_{\pi j}u_j z_{f j}.
\]
The required $V$ shift closes the triangle since $\pi^2=f\pi f$. At $\lambda$ the switch replaces $I_\lambda,\Delta_\lambda$ by the singleton $u_\lambda$ and $u_\lambda z_\lambda u_\lambda z_{s\lambda}$ up to cyclic start. This follows by tracing the $C$ loop at $U_\lambda$, the two ordinary $I$ slots, and the $S$ return through $V_{\pi s\lambda}$.

## Opening one directed comparison per cotree edge

Choose a spanning tree of the underlying graph, including its pendant edge. There are $k=2g$ cotree edges. The cotree has degree at most two at each ordinary vertex. Orient each of its paths or cycles consistently and let $D$ contain its outgoing darts. Thus $D\cap sD$ is empty and at most one dart of any $\pi$-cycle lies in $D$. For every $i\in D$ delete precisely the slots of $\Delta_{\pi i}$, on both shores, using the sparse comparison rule.

Eliminating $z$ and the switched pendant gives the following group. Put $T_i=u_i u_{\pi^2 i}u_{\pi i}$ on ordinary darts. The vertex incident to the pendant has $T_i=1$ there, with all three cyclic starts equivalent by conjugation. On an internal edge $\{i,si\}$ its directed row at $i$, if kept, says $u_i u_{si}=T_i$. If both orientations are kept and $T_i=1$, it follows that $u_{si}=u_i^{-1}$ and $T_{si}=1$. All tree edges retain both orientations. Propagation from the pendant through the tree gives every triangle product and the inverse on every tree edge. The single remaining orientation on each cotree edge now gives its inverse too. The converse follows by substitution.

There is one letter on each internal unoriented edge and one additional boundary halfedge at the pendant neighbour. Each ordinary vertex has its cyclic triple product. Eliminate the edge to the parent in a postorder traversal, taking the boundary halfedge as the final parent. This leaves the cotree edge letters as an actual free basis. Their number is $k$.

The retained plane graph stays connected. To verify this, write $Q_j$ for the quadrilateral on the positive $S$ side of left $U_j$ and put $q_x=Q_{\pi x}$. In the dual graph, deleting $\Delta_{\pi i}$ adds the three identifications
\[
          U=q_i,\qquad V=q_{si},\qquad q_{\pi i}=q_{s\pi^2i}.
\]
The last arcs are restrictions of the full cycle $s\pi$, conjugate to $f^{-1}$. They form paths. An oriented one cannot leave $U$ or enter $V$, since its initial coordinate is in $\pi D$, disjoint from $D$, and its terminal coordinate is in $s\pi^2D$, disjoint from $sD$. A path from $V$ to $U$ would traverse a whole component of the tree. At each visited ordinary vertex it enters on the left of the outgoing cotree dart and exits on its right. An interior vertex of the path has exactly two tree sides. At each end the other side is an incoming cotree dart, leaving exactly one tree side, or no tree side for a one-vertex component. The tree is connected and contains the pendant, which has no outgoing cotree dart and cannot be on such a path. Hence the joined dual edges form a forest. Deleting edges whose duals form a forest leaves a connected plane graph.

Write $L$ for the total retained word length. The table $(1,a,b,H)$ has degree $2L$. Its three links involving colour 0 are componentwise spheres. For the remaining links the total Euler characteristic is
\[
       c(a^{-1}b)+c(a^{-1}H)+c(b^{-1}H)-2L
       =(L-4m+2)+L+2(2m-k)-2L=2-2k .
\]
The first count uses the connected plane graph, the second uses the paired rotations, and the third counts the two copies of every selected cycle. If there are $d$ remaining links, their total genus is $k+d-1$. The boundary-genus bound from $H_1$ gives $k+d-1\le k$, hence $d=1$. Capping just the spherical links leaves a handlebody of genus $k$ by the [free-group boundary classification](fixed-closed-manifold-groups-in-the-six-return-count.md#reading-an-arbitrary-triple-in-the-other-direction).

## Inverse and exposed positions

Mark the old rosters and edge kinds. All $I$ edges remain. The missing cross rungs are exactly at $\pi^2D$, so after aligning the two rails on visible cross rungs the hidden $\pi$-arrows have sources in $\pi D$. At most one arrow is missing per triple, and its other two arrows prescribe it. The pendant is visible. Thus the full alignment of the rails is recovered. The $U$ shift loses only sources $\pi D$ and the $V$ shift loses only sources $\pi sD$. They are disjoint, so both rails together recover all of $f$, and $s=f\pi$ is read. Only fixed finite slot and chamber roles were used.

The quadratic number of possible numerical displacements does not force a quadratic construction cost. To count inputs, begin with a rooted maximum-genus pairing on $4g$ slots. Replace its single vertex by a trivalent tree respecting that circular order, and subdivide one edge of the tree to attach a pendant. The inserted tree, root and old edge ends are recovered with finitely many marks per edge. There are $(4g-1)!!/(2g+1)$ pairings by the [one-face matching count](registering-one-face-chord-matchings-by-two-cyclic-layers.md). This proves the stated stock.

The plane gaps also locate one-letter surgeries. Before deletion an ordinary $u_i$ has gaps directed $q_i\to U$ and $V\to q_{si}$, both with weight $u_i$; the corresponding $z_i$ gives the inverse directions with weight $u_i^{-1}$. Deleting $\Delta_{\pi i}$ merges the two ends of each of these paths. The resulting one-letter comparison at either pole uses slots with numerical addresses $i$ and $\pi i=f^{-1}si$ up to the single perimeter step. A single such insertion is an independent basis relation. Simultaneous insertions must have disjoint turns on each disk. On an untouched quadrilateral $Q_j$, the two-step route $V\to Q_j\to U$ carries $u_{fj}u_{\pi^{-1}j}=1$ by the triangle and inverse relations when the involved slots are ordinary. Its two numerical positions differ by one step of $f$, uniformly in the registration. These formulas expose two registers in the handlebody. Counting a sufficiently large simultaneous reduction that beats the factorial terminal cost is still needed for a sphere lower bound.

The [verifier](verify_modular_cotree_ladder.py) reads the deleted permutations from the remaining slot types, computes the actual three-colour link genera and independently simplifies native chamber groups on the small inputs. It tests the closed and open versions on 72 instances, through 79 trivalent vertices.
