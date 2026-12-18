# Triangular positive returns with arbitrary permutation transports

**Counting update.** The [marked-edge decoding bound](recovering-positive-letter-mates-from-marked-return-edges.md) gives at most $m C^{md}$ passing registrations up to simultaneous conjugacy on each fixed triangular base below. The word criterion is exact. A superexponential construction using it would require changing the triangular hypothesis.

The [positive commutator criterion](an-exact-commutator-test-for-positive-returns-in-the-nielsen-mother.md) separates the normal-generation and counting problems for a class of imprimitive actions. The normal-generation test below allows arbitrary permutations on all edges simultaneously. A fixed finite word test would suffice for a factorial lower bound.

Choose a connected directed multigraph with totally ordered vertices, one loop per vertex and all other edges directed to smaller vertices. Number its $m$ edges. Let $t$ rotate the edges at each common tail, and $v$ rotate the edges at each common head. The orders at each vertex are arbitrary. Write $q$ for the number of vertices. Assume the base satisfies
$$
                 c(K)=m+2-2q,\qquad K=t^{-1}v t v^{-1}.
$$
For each edge $i$ choose a permutation $s_i$ of $d$ sheets. On the sites $(i,p)$, where $p$ is the coordinate at the tail, set
$$
 T(i,p)=(ti,p),\qquad V(i,p)=(vi,s_{vi}^{-1}s_i p).
$$
Thus $s_i p$ is the local sheet coordinate at the head. The $T$- and $V$-cycles split into $d$ copies of the corresponding base cycles.

## Normal generation and the registration group

Let $H_{w,b}$ name the $V$-cycle at head vertex $w$ and head sheet $b$. Reading the positive word of a $T$-cycle at vertex $w$ and sheet $p$ gives one letter $H_{w,s_i p}$ from the unique local loop $i$. Every other letter has vertex strictly smaller than $w$. Induction over the vertices kills every $H_{w,b}$, as $s_i$ is bijective. This proves triviality of the full positive presentation irrespective of the edge permutations.

The coordinate changes allowed by the pair $T,V$ are independent at its $2q$ tail and head vertices. Let $I$ be the bipartite incidence graph with these vertices and the original $m$ edges. It is connected. Normalize $s_i=1$ on a spanning tree of $I$, including the $q$ loops viewed as tail-to-head edges if desired. Then $T,V$ are transitive precisely when the remaining $m-2q+1$ edge permutations are transitive. Each step along an edge of $I$ transports the sheet by $s_i$ or its inverse, and visiting other sites of one cycle costs no transport in its local coordinates. Two normalized registrations giving the same edge-coloured pair up to conjugacy have simultaneously conjugate remaining transports. Indeed a conjugacy preserving every edge colour acts by one common sheet permutation along the spanning tree.

## The only remaining equality

Run the four arrows $v^{-1},t,v,t^{-1}$ in this order around each base $K$-cycle and concatenate the corresponding site transports. The $t$-arrows carry the identity, while either $v$-arrow $i\longmapsto j$ carries $s_j^{-1}s_i$. Denote the product on a cycle $F$ by $w_F$, defined up to conjugacy. Later transports multiply on the left. Each $F$ contributes precisely $c(w_F)$ cycles upstairs by first return to its initial site. With $|s|=d-c(s)$, we get
$$
 c(T^{-1}VTV^{-1})=d(m+2-2q)-\sum_F |w_F|.
$$
In the connected case the positive commutator criterion now gives a sphere of $30md$ tetrahedra exactly when
$$
                       \sum_F |w_F|=2d-2.                 \tag{1}
$$
For this conclusion no fibre-dependent group tests remain.

At fixed base, passing transitive normalized registrations up to simultaneous conjugacy give at least their number divided by $48m$ unmarked spheres. Indeed a projection from the transitive pair $T,V$ to the prescribed pair $t,v$ is equivariant under both generators. Its value at one site determines its value everywhere, giving at most $m$ choices when one forgets the base edge colours. The positive commutator criterion bounds the subsequent multiplicity by 48. Thus (1) is a transposition-length test on explicitly prescribed words that permits all edge transports to vary together.

For example, take the two loops $0,1$ and three parallel arrows $2,3,4$ from the second vertex to the first. Set $t=(1\,3\,2\,4)$ and $v=(0\,3\,2\,4)$, with other sites fixed. Normalize the tree labels on $0,1,2$, and write $a,b$ for the transports on $3,4$. The three $K$-cycles are $(0\,4),(1\,3),(2)$; their words, up to conjugacy and inversion, are $a,b,ab$. One can take $ab$ to be a prescribed full cycle and $a$ to be any transposition-length prefix of it, with $b=a^{-1}(ab)$. This gives $\mathrm{Cat}(d)$ registrations before forgetting the origin on that cycle and at least $\mathrm{Cat}(d)/(240d)$ unmarked spheres in size $150d$. For the lower-bound search one needs words admitting many more registrations than these planar factorizations.

## How many words must carry the two variables

The incidence-rank inequality in the positive commutator criterion implies $\sum_F |w_F|\ge2d-2$ for every transitive edge registration. Indeed the triangular presentation has full rank $qd$, so its commutator has length at least $2qd-2$. Apply this to the very same finite monodromy group $G$ generated by the normalized cotree labels, now acting regularly on itself. With $o_F$ the order of the word value in $G$, this gives
$$
             \sum_F (1-1/o_F) \ \ge\ 2-2/|G|.                 \tag{2}
$$
In particular if at most two words act nontrivially on the original sheets then $G$ is cyclic. For nontrivial $G$ with two such words, (2) forces both to have order $|G|$. The regular-action test prevents using a single pair of full circuits to account for two independent permutations.

Here is a three-word target. Assign fixed words in $C_2*C_3=\langle a,b\mid a^2=b^3=1\rangle$ to the cotree edges, jointly generating this free product. Suppose the nontrivial face words, up to conjugacy and inversion, are exactly $a,b,h(a,b)$. Realize $a$ by a fixed-point-free involution and $b$ by a triple rotation without fixed points. The only remaining requirement in a connected action of degree $d$ is then
$$
                         c(h(a,b))=d/6+2.                       \tag{3}
$$
Indeed the first two lengths sum to $7d/6$. Generation ensures that the edge data recover the pair $a,b$ by fixed words. Both the target word and the cyclic orders of the base are part of the construction problem.

Here is a direct factorial stock for this target. For any even $r\ge4$, take a path on $r$ sites, a perfect matching of its sites, and two extra parallel edges for each matched pair. Use paired darts for the involution $a$ reversing every edge, and a cyclic order of outgoing darts at each site for the rotation $b$. Choose these orders so $ab$ has one cycle. Start with the path, where this holds by leaf deletion. Insert the two new edges for each pair at one gap at each endpoint, in the same local order. Around the old cycle the four new positions alternate between the two new edges. Equivalently, first insert one edge and split the cycle at the two gaps. The ends for the other edge lie on distinct resulting cycles, and rejoin them. Finally split every degree-four site into two degree-three sites, putting two consecutive old darts at each and linking the two by a new edge. After omitting the two darts of that edge from a traversal, the rotation walk has exactly the old first return, and both new darts lie on that walk. The resulting $a,b$ have orders two and three, with $ab$ a full cycle on $d=6r-6$ darts.

Marking the splitting edges and the old path edges, and orienting the recovered path, recovers the initial matching. The marks use a fixed number of colours per dart. Thus there are at least $(r-1)!!/\exp(O(r))$ simultaneous conjugacy classes with these orders and full $ab$. For $d=6r-6$, equality (3) asks for $r+1$ cycles. A fixed base with the stated three-word reduction and $\exp(\Omega(r\log r))$ qualifying matchings would suffice. The argument supplies the full normal generation, the factorial transitive stock and the exact target cycle count. Establishing this last condition on an explicit base remains necessary.
