# Reverse sphere switches in one direction and across alternating colours

Use a fixed connected planar anchor with retained rows \(I,A,B\) and sphere partner \(X\). A reverse switch right multiplies \(X\) by a transposition. Its two sites are on the same return of exactly one retained colour \(D\) and in different components of the residue formed by \(X\) and the other two retained colours. This criterion uses the actual vertex residues. [Local reverse test](one-colour-sphere-switch-action.md)

## An exact endpoint test for a fixed split colour

Fix \(D\), put \(u=D^{-1}X\), and let \(\mathcal O\) be the component partition for the other two colours together with \(X\). If the other colours are \(L,M\), it is the orbit partition of \(\langle L^{-1}M,L^{-1}X\rangle\). A proposed endpoint \(X\tau\) is reachable by reverse steps all splitting colour \(D\) exactly when
\[
 \begin{split}
       |\tau|+|\tau^{-1}u^{-1}|&=|u|,\\
       |\mathcal O|-\big|\mathcal O\vee\operatorname{cyc}(\tau)\big|&=|\tau|.
 \end{split}
\]
Here permutation length is the minimum transposition length, and the join of partitions means their common coarsening obtained by taking the transitive closure. Every minimal transposition factorization of a successful \(\tau\) works.

Each step splits a cycle of \(u\) and hence increases its cycle count by one. The total number of steps \(s\) is at most \(|\tau|\) by the triangle inequality and at least \(|\tau|\) by its word in switches. Thus the history is minimal and gives the geodesic equality. Each step also merges its two distinct complementary residue components, leaving all others alone. The transposition graph of a minimal factorization of \(\tau\) has components exactly \(\operatorname{cyc}(\tau)\), since each successive transposition merges two orbits of the prefix. The second equality follows. Conversely a geodesic forces every prefix of a minimal factorization to split a cycle of \(u\). The join count forces every next pair to join two different components, since each edge can cause at most one merge. Induction with the local reverse test makes all prefixes genuine sphere states.

At \(s=|\tau|\) there are at most \(\binom ds^2\) such endpoints. A cycle of length \(l\) on the geodesic contributes the Narayana number \(l^{-1}\binom ls\binom l{s+1}\) at its local length \(s\) and this is at most \(\binom ls^2\). Summing products over the cycles is bounded by independently choosing two \(s\)-subsets of the whole site set. The component test can only lower the count.

Similarly, over one fixed degree-\(d\) history, consider a named lift where each site has a fibre of size \(p\). Suppose every base switch is made by a perfect matching between its two fibres, with all \(p\) lifted transpositions splitting the same lifted return. On the \(2p\) affected sites, the first returns on the split-colour cycles see only noncrossing pairings. This follows from the same geodesic test or by successively cutting circles without merges. Their number is at most \(4^p\), since every interval-factorization count of noncrossing perfect matchings on \(2p\) slots is bounded by the Catalan number \(K_p\). Prescribing the initial lift and the base history of length \(t\) therefore leaves at most \(4^{pt}\) registrations in this construction.

## What alternation gives from the identity

Starting at \(X=I\), every reverse switch merges two cycles of \(X\). In fact the complementary residue for a proposed split of the identity colour starts connected: it is the given connected anchor. A reverse switch only coarsens the component partition of its complementary residue. It leaves each of the other two residue partitions identical: on both sides the replaced edges still belong to their common three-colour component, whose old and new ends are joined by a common bicoloured circuit on the respective sides. Thus one may use either \(A\) or \(B\) as split colour, and the identity colour always undergoes a cycle merge.

Let \(M\) have an oriented edge per site from its \(A\)-cycle to its \(B\)-cycle. On identifying all oriented edges in each current \(X\)-cycle, including endpoints, write \(M\to Y\) for the quotient. A reverse step splitting \(A\) identifies two edge blocks of \(Y\) which share their \(A\)-end because their sites are on a common \(A^{-1}X\) return. Their \(B\)-ends are distinct, since the orbits of \((B,X)\) are the complementary residue components. The new \(X\)-cycle merges their edge blocks. This is an elementary graph fold whose opposite endpoints are distinct, and hence a homotopy equivalence. For a proof, factor the fold through a mapping cylinder for the common interval identification; sliding an endpoint back along one preimage edge and forward along its partner gives the inverse on paths up to homotopy. For split colour \(B\) exchange the ends. Every reachable \(M\to Y\) is therefore a succession of such proper folds, even for an unbounded number of alternations and repeated sites. [Graph quotient for an arbitrary cycle partition](fixed-orbit-partitions-and-native-sphere-substitution.md)

If all the transpositions use disjoint sites, the entire reachable family at a fixed anchor has at most \(\exp(O(d))\) endpoints. More generally this estimate covers every sphere partner which is an involution and whose prescribed edge pairs are foldable by successively identifying edges at a common endpoint. Before gluing the moving colour, the \(2d\) tetrahedra form the cone on the triangular anchor sphere. The two boundary triangles at the black and white occurrence of site \(i\) already share the boundary edge whose ends are the \(A\)- and \(B\)-vertices of \(i\). For each folding pair \(i,j\), the boundary triangles black \(i\), white \(j\) share the indicated previously identified endpoint; so do black \(j\), white \(i\). Glue these two pairs, then continue with the next fold. These two gluings identify precisely the required \(A\)- and \(B\)-endpoints for the next steps. The remaining identity pairs share their original edges. The initial cone itself can be built from a tree of tetrahedra by closing side faces, each pair already meeting at the cone point. The whole construction is 2-LC, which in dimension three allows each two boundary triangles to meet at one vertex. The colour roles keep cells regular throughout. The exponential count of 2-LC manifolds covers regular simplicial CW complexes, including these coloured triangulations. At a fixed connected named anchor, a colour- and shore-preserving identification requires only the image of one sheet, costing at most \(d\); the propagated colour and shore roles cost at most 48. [Benedetti–Pavelka, definition and count](https://arxiv.org/pdf/2106.12136)

## A repeated-site history beyond the direct cone construction

Take the degree-16 affine anchor \(A(z)=\omega z,\ B(z)=\omega^2z+1\) on the module \(\mathbb Z[\omega]/4\), writing \(x+y\omega\) as \(4x+y\) for residues \(0,\ldots,3\). Right multiply the identity by the following transpositions in the given order. Their split colours are indicated.
\[
 (9,12)_B,\ (7,11)_A,\ (2,9)_B,\ (5,6)_B,\ (7,14)_A,\
 (8,15)_B,\ (1,2)_A,\ (4,10)_A,\ (1,13)_A,\ (0,11)_B.
\]
Every step passes the genuine reverse criterion. The resulting sphere partner is
\[
 X=(0\ 7\ 14\ 11)(1\ 13\ 12\ 9\ 2)(4\ 10)(5\ 6)(8\ 15),
\]
with site 3 fixed. In the cone on this specified anchor, only four of its sixteen final moving-colour pairs can be glued using even a single identified vertex. After those four, every remaining pair has disjoint vertex sets. Indeed the three corner identifiers of black \(i\) are initially the cycles of \(A,B,C=A^{-1}B\) containing \(i\). Those of the target white \(Xi\) are the \(A,B\)-cycles of \(Xi\) and the \(C\)-cycle of \(A^{-1}Xi\). Close every pair with an equal identifier in some colour and merge its three pairs of identifiers. These tests are monotone, so exhaustion certifies the maximum obtainable from that cone regardless of order. The obstruction concerns this cone and these final gluings, without ruling out some different 2-LC construction of the same triangulation. [Endpoint, native recognition and closure checks](verify_reverse_sphere_switch_endpoint.py)

## The opposite fold history

Let \(I=\theta_0,\ldots,\theta_t=X\) be an arbitrary reverse history from the identity on the fixed anchor \(I,A,B\). With the new anchor \(X,A,B\), traverse the same list backwards as a moving row from \(X\) to \(I\). This is again an all-reverse history. A step whose old split colour was \(A\) has new split colour \(B\), and conversely.

The terminal anchor \(X,A,B\) is connected: its component partition stayed that of \(I,A,B\) during the old history. It is planar since \(X\) was a sphere partner. As the old path was minimal in transposition length, every prefix \(\theta_j\) lies on the absolute interval \([I,X]\). Therefore \(\theta_j\) preserves every \(X\)-cycle. Each connected component of the terminal planar link \(I,A,X\) is consequently preserved; on that component, adding a matching \(\theta_j\) geodesic between \(I\) and \(X\) gives a sphere by the [zero-defect calculation](face-tree-packets-for-every-natural-symmetric-pair.md). In particular the residue \((A,\theta_j,X)\) is planar on every component. The same holds with \(B\).

On undoing an old split of \(A\), the \(B^{-1}\theta_j\) return splits and the \(A^{-1}\theta_j\) return merges. The \(X^{-1}\theta_j\) return also merges, by minimality of the original history. Thus the total Euler characteristic of \((A,\theta_j,X)\) decreases by two. Since the components before and after are planar, its component count decreases by one, so the switching sites were in two different old components. This is precisely the reverse test with the new anchor and split colour \(B\). The other case exchanges \(A,B\).

It follows that both opposing plane graphs fold properly to the same quotient. Its edges are the \(X\)-orbits. On the second side the two source vertex classes are cycles of \(X^{-1}A,X^{-1}B\), whose vertex quotients along the \(X\)-orbits coincide with those of the corresponding first-side cycles of \(A,B\). Both maps induce free-group isomorphisms.

## An exact linear sphere test for every refinement

In the plane graph \(M\) above, let \(\mathcal P\) be any partition of its oriented edges such that \(f_{\mathcal P}:M\to Y_{\mathcal P}\) induces a fundamental-group isomorphism. Ordinarily the proper folds certify this property. It is immaterial whether \(\mathcal P\) itself has a simultaneous planar cyclic ordering. For a finer partition \(\mathcal Q\), consider any order \(\theta\) on its parts that passes the two planar bank tests \((A,\theta),(B,\theta)\). Then it gives a sphere exactly when \(\operatorname{rank}\pi_1(Y_{\mathcal Q})=\operatorname{rank}\pi_1(Y_{\mathcal P})\). Indeed factor \(f_{\mathcal P}=g f_{\mathcal Q}\) through the refinement. The map \(g_*\) is onto, and \(f_{\mathcal Q*}\) is split-injective. On abelianization its cokernel is free of rank precisely that difference. This is the abelianization of the actual [mapping-cone group](fixed-orbit-partitions-and-native-sphere-substitution.md). At equal ranks \(g_*\) is a surjection between free groups of the same finite rank and hence an isomorphism by Hopficity. The factorization now makes \(f_{\mathcal Q*}\) an isomorphism too. If only surjectivity of \(f_{\mathcal P*}\) was established, equality of ranks still suffices, since \(g_*\) is again an isomorphism.

If \(\mathcal P=\operatorname{cyc}(X)\) has a passing order \(X\), both planar tests for every \(\theta\in[I,X]\) are automatic. In either planar incidence map at an \(X\)-vertex, split the vertex according to its noncrossing partition into the cycles of \(\theta\), retaining the induced cyclic order in each part. Draw the separated vertex stars in the old vertex disk without crossings. This gives exactly the required planar marginal. Thus the rank comparison decides spherehood on the entire interval under the coarse-isomorphism hypothesis.

One linear idempotent computes the test on every refinement of \(\mathcal P\). Let \(V_{\mathcal P}\subseteq\mathbb Q^d\) consist of vectors whose entries sum to zero separately on every part. For a site vector \(h\), let \(Fh=(F_Ah,F_Bh)\) sum its entries at each incident \(A\)-vertex and each incident \(B\)-vertex. The kernel of \(F|_{V_{\mathcal P}}\) is the cycle space of \(M\) mapping to zero as a chain of \(Y_{\mathcal P}\); it vanishes by injectivity on first homology. The dimension of \(F_A(V_{\mathcal P})\) is \(c(A)\) minus the number of its quotient vertices: the differences on a part generate all vertex differences inside each identified class. The analogous expression holds on the \(B\)-side. Euler's graph formula now gives, for any partition \(\mathcal Q\),
\[
 \operatorname{rank}\pi_1(Y_{\mathcal Q})-\operatorname{rank}\pi_1(M)
  =\dim F_A(V_{\mathcal Q})+\dim F_B(V_{\mathcal Q})-\dim V_{\mathcal Q}.
\]
At \(\mathcal P\) this is zero, so \(F(V_{\mathcal P})=F_A(V_{\mathcal P})\oplus F_B(V_{\mathcal P})\). In particular the operator
\[
        T=(F|_{V_{\mathcal P}})^{-1}\operatorname{pr}_A(F|_{V_{\mathcal P}})
\]
is defined and idempotent. On every refinement its defect above vanishes exactly when \(F(V_{\mathcal Q})\) is invariant under the first projection, equivalently \(T(V_{\mathcal Q})\subseteq V_{\mathcal Q}\). This tests all refinement partitions with the same integer incidence data; it does not require a second graph-fold schedule for each \(\theta\).

### Counting all admissible orders inside one coarse partition

For each coarse part \(E\), let \(b_{E,l}\) be the number of connected components with exactly \(l\) edges in the restriction \(M[E]\) to those edges and their incident vertices. For an isomorphism certificate \(f_{\mathcal P*}\), this restriction is a forest: any nonzero cycle chain in it would map to zero on the single target edge of \(E\). The *entire* inventory of successful ordered refinements at this fixed coarse partition, without specifying an order on the coarse parts, is at most
\[
                         C^d\prod_{E,l} b_{E,l}!
\]
for an absolute \(C\). Thus even a coarse part of large size incurs no factorial when it is one tree.

Indeed for a successful refinement \(\mathcal Q\), the preceding test gives an isomorphism \(Y_{\mathcal Q}\to Y_{\mathcal P}\) on fundamental groups. Its subgraph over \(E\) must therefore be a forest. Form the quotient of \(M[E]\) using only the \(\mathcal Q\)-parts inside \(E\), keeping its incident vertices otherwise separate. This local quotient is still a forest: passing to the global quotient only merges vertices and preserves the distinct \(\mathcal Q\)-edges, so it cannot destroy a cycle chain.

Take the first returns of \(A,B\) on \(E\), dropping empty cycles, and restrict the ordered refinement \(\theta\). The two local incidence marginals are planar by deletion of edges from the corresponding global planar maps. Their component incidence across the cycles of \(\theta|_E\) is exactly the local quotient forest. Hence every connected component of this local coloured table is itself a sphere, by the two-bank argument. For the restricted anchor the difference \(D_E=(A|_E)^{-1}(B|_E)\) has one cycle for each tree of \(M[E]\), of length the number of its edges: its original plane ribbon rotations restrict to the tree and it has one face. In particular the third local marginal, after changing reference to \(A|_E\), is a planar permutation pair with one named row \(D_E\) and with second row \((A|_E)^{-1}(\theta|_E)\). Its unlabelled inventory is exponential in \(|E|\) by the rooted planar-map encoding, allowing disconnected maps. Registering the named first row costs at most \(|C(D_E)|=\prod_l l^{b_{E,l}} b_{E,l}!\), and \(\prod_l l^{b_{E,l}}\le 2^{|E|}\). Multiply over all coarse parts.

On the 16-site example, the verifier independently computed the rational idempotent, tested all \(4{,}704\) absolute-interval partners and ran Regina sphere recognition on each. Exactly 58 passed, with equality of the idempotent, graph-rank and native recognition tests on every partner.

## The cost of the large cycles

The disjoint-pair cone folding for involutions also appears in the [proper-fold construction](proper-normally-generating-folds-and-the-small-barbell.md). For arbitrary cycle lengths set
\[
                           J(X)=\sum_{Z\in\operatorname{cyc}(X)} (|Z|-3)_+.
\]
Across all connected planar anchors, the unlabelled fold-certified sphere charts at \(d\) sites with \(J(X)\le h\) have inventory at most \(\exp(O(d))\,h!\). In particular every all-reverse stock from the identity with \(h=O(d/\log(d+1))\) has exponential inventory. This applies to any successful ordered partition whose edge identifications possess a full fold schedule, including nonproper folds with both endpoints already equal.

Front-load \((l-3)_+\) actual final triangle gluings on a cycle of length \(l\): use consecutive arrows on its circle. The sites they join are now in a connected chunk, where original \(A\)-ends agree and original \(B\)-ends agree. Including singleton chunks gives at most three chunks in this entire cycle. For each fold in the schedule maintain that its source blocks have their sites in single existing chunks. If the two blocks are in distinct chunks, a final arrow joins the chunks, because distinct chunks among two or three cyclically ordered intervals are always neighbours. Its triangles have the shared \(A\)- or \(B\)-endpoint supplied by the fold and all earlier identifications. Glue that pair locally and merge the chunks. If the two blocks were in the same chunk, their endpoints are already identified and no action is needed. Once a whole cycle has been folded, the remaining arrows are local. This gives a tetrahedron-tree construction with at most \(J(X)\) nonlocal pairs. Apply the existing [front-loaded vertex-link count](vertex-link-seam-code-for-handlebody-completions.md) to obtain the estimate. With \(J(X)=0\) this gives the direct 2-LC construction even for three-cycles.
