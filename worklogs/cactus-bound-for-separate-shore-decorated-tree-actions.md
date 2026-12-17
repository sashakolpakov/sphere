# Exponential inventory for separate-shore decorated-tree actions

Let \(S,T\) act on \(m\) sites, with \(S^{-1}T\) a full cycle and \(c(S)+c(T)=m+1\). Let \(P,Q\) be involutions subject to the [separate-shore commutation tests and signed square relations](a-transported-component-of-linear-cycle-rank-in-the-four-word-test.md). Write \(G\) for that full group and \(d=\dim H_1(G;\mathbb F_2)\). Up to simultaneous site conjugacy, the number of these quadruples with \(d\le d_0\) is at most
\[
                      C^m(m+1)^{O(d_0)}
\]
for absolute constants. In particular this entire construction produces at most exponentially many sphere registrations. This includes arbitrary numbers of fixed points and alternating cycles in the shore involutions.

### Integrating the square relations

Set \(R=QPQ=S^{-1}PS\), \(H=PQP=TQT^{-1}\). Draw one undirected labelled edge for each transposition of \(P\) or \(Q\), allowing a digon when a pair occurs in both colours. The components are alternating paths and alternating cycles; isolated sites count as paths. Write \(a,b\) for their respective counts. Both directions of one edge carry mutually inverse letters. Reindexing the exact square equations gives
\[
 X_{Si}=Y_iX_{Qi}Y_{PQi},\qquad
 Y_{T^{-1}i}=X_iY_{Pi}X_{QPi}.
\]
The right sides are paths from \(i\) to \(Ri\) and \(Hi\), respectively.

Form a quotient \(G_0\) by killing the circuit product in each of the \(b\) cyclic components. An arrow \(i\to j\) now reads \(v_i^{-1}v_j\), with one potential normalized to one per component: integrate the arrows along a forest and use the circuit product for each remaining edge. If only a single global potential is normalized, the resulting group is \(G_0*F_{a+b-1}\). Indeed multiply all potentials in each component by its independently chosen root potential on the left; these root potentials occur in no arrow difference.

Put \(s_i=v_{Si}v_i^{-1}\) and \(t_i=v_{T^{-1}i}v_i^{-1}\). The two square rows impose precisely \(s_i=s_{Ri}\) and \(t_i=t_{Hi}\). Before these identifications the free potentials are equivalent to all the \(s_i,t_i\) subject to their positive products in reverse order around every respective \(S,T^{-1}\) cycle. In the graph on sites with arrows \(i\to Si, i\to T^{-1}i\), the individual rotation cycles are attached as a tree of cycles, since the \(S,T\) incidence is a tree. Delete one arrow of each rotation cycle to get a spanning tree, then integrate the potentials along it. Thus
\[
                G_0*F_{a+b-1}\simeq G(S,R)*G(T^{-1},H),
\]
where \(G(A,B)\) has one generator per involution orbit of \(B\) and one positive relation around each \(A\)-cycle.

Call a component of \(\langle A,B\rangle\) closed if it contains no \(B\)-fixed site, and let \(z\) be the total number of closed components in the two factors. Over \(\mathbb F_2\) a dependency of the polygon rows is constant on components: a paired letter forces its two incident row coefficients to agree and a singleton forces its incident coefficient to zero. Exactly one independent dependency survives per closed component. There are \(m+a\) generators in the two factors (there are \(m-a\) paired edges) and \(m+1\) polygon rows. Therefore
\[
                     \dim H_1(G_0;\mathbb F_2)=z-b,\qquad z-b\le d.
\]

For a path forest this also gives an exact group criterion. Here \(G_0=G\). If \(z=0\), the positive polygon presentation of each component is free. Root its polygon adjacency graph at a polygon carrying a singleton. Eliminate the root polygon's relation using that singleton. In each subsequent polygon eliminate the occurrence of its edge to its parent; that generator now occurs in no other surviving relation. All polygon relations disappear. Thus \(G*F_{a-1}\) is free of rank \(a-1\), and \(G\) is trivial (its image as a free factor is free, and its abelian rank vanishes). When every path has odd size, \((PQ)^2\) cycles around each whole path. It belongs to the permutation group of each pertinent planar factor below, and both involutions have a fixed point in every odd path. Hence \(z=0\) automatically in that case.

### Two planar maps and one incidence tree

Let \(K=(PQ)^2\), with \(e=c(K)\). The identities
\[
                  K=(P S^{-1}P) S=T(QT^{-1}Q)
\]
exhibit two pairs of permutations with the same product. Call their orbit components black and white, with respective counts \(k_S,k_T\). Their face cycles are the \(K\)-cycles (or inverses, if using oriented facial reading), so make one edge per such cycle joining its black and white components. The resulting bipartite graph is connected: \(S,T\) both preserve any union of its connected components, and \(S^{-1}T\) is full.

Write \(|A|=m-c(A)\). The orientable map Euler formulas give
\[
 |S|=(m+e)/2-k_S+g_S,\qquad |T|=(m+e)/2-k_T+g_T,
\]
with \(g_S,g_T\) the sums of the genera. Since \(|S|+|T|=m-1\) and connectivity gives \(k_S+k_T\le e+1\), both genera vanish and the incidence graph is a tree.

The involution \(P\) interchanges the black rotations up to inverse, so it induces an involution on the black components. The \(\langle S,R\rangle=\langle S,P\rangle\) components are exactly the component orbits of this involution. Each exchanged pair is closed, since \(P\) has no fixed site there and \(R=S^{-1}PS\). Similarly \(Q\) interchanges the white rotations up to inverse, and every exchanged white pair gives a closed component in the second factor. Let \(r\) count the exchanged black and white pairs together. Thus \(r\le z\).

### Disjoint two- and four-edge circuits

Identify each exchanged pair of vertices of the incidence tree, retaining every edge. The quotient graph is connected of cycle rank \(r\). Both \(P,Q\) permute its named edge set, since they reverse \(K\). Each cyclic component of their original two-colour graph supplies a closed trail of distinct edges in the quotient. On a cycle of \(2n\) sites, \(PQ\) has two cycles of length \(n\). For \(n\) odd these are the two \(K\)-cycles, exchanged by both involutions. Their black endpoints coincide after the identifications, and so do their white endpoints, giving a digon. For \(n\) even each \(PQ\)-cycle splits into two \(K\)-cycles. On these four cycles \(P,Q\) are distinct commuting involutions with transitive joint action, since \(PQ\) exchanges the two classes within each of its site cycles. Following them alternately gives a four-edge closed trail: a \(P\)-step keeps the black quotient endpoint and a \(Q\)-step the white one. Distinct original cyclic components are disjoint on edges. Their nonzero binary cycles are independent, proving
\[
                      b\le r\le z\le b+d.
\]

Remove one marked edge from each of these \(b\) trails. The rest of each trail still joins its endpoints, so the graph stays connected. Delete a set \(F\) of \(r-b\le d\) further edges to reach a spanning tree. Restore the marked edge of each trail whose remaining edges avoid \(F\). Its remaining one or three edges in the tree form a simple path, and these paths are edge-disjoint. This builds a connected cactus of digons, squares and bridges. At most \(2d\) edges are missing: \(F\) and at most one rejected marked edge for each member of \(F\).

### Counting with the registrations retained

At a quotient vertex record its one or two connected bipartite planar maps, with roots and their rotation roles. The restriction of \(P\) or \(Q\) within one component or between a pair is determined by one dart image: the rotations generate a transitive action and its image interchanges the rotations up to inversion. Thus the necessary image and root choices cost at most exponential in the total number of darts. Rooted planar maps themselves have exponential inventory; for example open a depth-first spanning tree and retain the ordered complementary paired halfedges, which form a noncrossing matching. The total number of local darts is \(2m\); the costs of recording piece sizes and marking all incidence slots remain exponential.

Each \(K\)-cycle incident to a quotient vertex has its individual slot supplied by the local planar maps, with a deterministic slot order from their rooted traversals. Mark slots of preserved cactus circuits and slots of missing edges. The circuit's two slots at an articulation are already paired by the local \(P\)- or \(Q\)-map. This point is essential at unbounded degree: an arbitrary pairing of local slots would cost more than exponentially. In the rooted block-cut tree, order child blocks by their first local slot. Write down their local maps in this traversal, the entry slot(s), the length of each circuit and its traversal direction. These records determine exactly which slots are joined, since within a circuit each next slot is provided by its local involution. The entry slot choices contribute at most a fixed power of each local degree once per newly visited vertex, which is exponential in their sum. The underlying ordered tree and the bounded circuit data have exponential inventory.

Restore the at most \(2d\) omitted edges by specifying their two slots. On each reconstructed edge, align the two copies of its \(K\)-cycle by one phase, at most its length in choices. The logarithms of these factors sum to \(O(m)\) since the cycles partition the sites. The named slots already distinguish the two original components at a paired quotient vertex. The resulting attached dart sets read the four permutations \(S,T,P,Q\) up to simultaneous conjugacy. This gives the stated inventory.

For any finite native residual a uniform \(d_0\) suffices. Its compact orientable vertex truncation has finite fundamental group, so rational boundary duality makes every boundary component a sphere. After capping, its finite group acts freely on the spherical universal cover. There is an abelian subgroup of universally bounded index by Jordan's theorem in dimension four, as in the [spherical closure estimate](spherical-galois-closures-and-sharp-unlink-towers.md). Its generator rank is bounded by four by simultaneous block diagonalization. This also bounds the binary abelian rank of the whole finite group by an absolute constant. Consequently the number of finite separate-shore registrations is exponential even without restricting the orders of their groups.

The [checker](verify_separate_shore_cactus_bound.py) compares the mod-two dimensions obtained from the literal native rows and the integrated equations, and checks the two Euler equalities, exchanged-component counts, short trails and the exact path-forest test.
