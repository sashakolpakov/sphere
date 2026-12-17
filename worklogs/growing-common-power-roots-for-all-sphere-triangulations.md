# Every contracted sphere gives a full root of a prescribed involution

Let \(C_j\) count isomorphism classes of contracted bipartite four-colour sphere tables on \(2j\) tetrahedra. Fix \(d\ge2\). On \(dj\) sites prescribe \(K=(0,\ldots,dj-1)\) and \(S=K^j\). Consider the connected plane pentagon charts constructed below, with named comparison \(E\). Write \(A_{j,d}\) for the maximum over those charts of the number of full cycles \(\tau\) with \(\tau^j=S\) for which \(E\tau\) gives a sphere. Then
\[
             C_j\le\exp(O(dj)) A_{j,d},\qquad
             A_{j,d}\le 144dj\,S_{6dj}.
\]
Already \(d=2\) suffices. By the [reduction to contracted tables](../positive-dipole-descendants.md), unbounded logarithmic growth per tetrahedron is equivalent to unbounded \(\log A_{j,2}/j\). A fixed chart has exactly \((j-1)!d^{j-1}\) candidate roots.

Use left-to-right matching maps and functional composition. For fixed side matches \(L\) and moving partner \(P\) the group has one generator \(x_i\) per paired polygon and the word read along each cycle of \(P^{-1}L\) as a positive relator. Reversing every cycle gives the equivalent convention obtained by inverting all generators. For a connected planar side chart this is the group of the truncated pairing. Triviality detects the sphere. [Polygon dictionary and decoding](one-sparse-fixed-pair-for-all-long-sphere-conjugates.md) · [Positive presentation](one-colour-sphere-switch-action.md)

## Insert two full comparisons

Suppose \(L,R\) are consecutive matches of a connected plane chart. A matching \(Z\) geodesic between them in transposition distance can be inserted between the two side colours. Keep opposite cyclic rotations at the two shores. The new rotation system has the same Euler characteristic since \(c(L^{-1}Z)+c(Z^{-1}R)=j+c(L^{-1}R)\). Connectivity persists.

Given a reference \(J\), assume \(J^{-1}L,J^{-1}R\) generate a transitive action. There is such a \(Z\) with \(J^{-1}Z\) full. Start at \(Z=L\), put \(U=J^{-1}Z,V=Z^{-1}R\), and, while \(U\) has several cycles, choose two sites in distinct \(U\)-cycles and in the same \(V\)-cycle. They exist by transitivity. Right multiply \(Z\) by their transposition \(t\). This joins two \(U\)-cycles and splits one \(V\)-cycle. The new pair \(Ut,tV\) is still transitive, since its orbits are \(t\)-invariant (the two sites now belong to one \(Ut\)-cycle), hence invariant under \(U,V\). The successive splits of \(V\) ensure geodesicity.

Write the original contracted sphere as \(I,A,B,P\) with \(P\) the moving partner. Use \(J=I\) to insert \(C\) between \(A,B\), then \(J=P\) to insert \(E\) between \(B,I\). The two transitivities are precisely connectivity of the corresponding three-colour residues. The new side order is \(I,A,C,B,E\). Both \(C\) and \(E^{-1}P\) are full \(j\)-cycles. All old relators persist in the positive presentation. Thus the augmented table is a sphere.

## Delete the rows of a single paired polygon

Take any closed orientable manifold polygon table of this kind. Its paired polygons have one corner of each named corner type and one edge of each side type, preserved by the gluings. Choose a site \(i_0\). Delete \(x_{i_0}\) and all relators containing it. The resulting group \(U\) maps isomorphically to the original group \(G\).

Each missing relator has cyclic form \(x_{i_0}R_L\), exactly one for each side \(L\). In the boundary of the dual three-cell at a corner of the chosen polygon, exactly two missing edge relators occur, each once. These are its two incident sides. Every other side has different endpoint types. Each of the incident edges has distinct endpoint types and therefore gives only one occurrence at this vertex. The spherical boundary of the dual cell gives an identity among conjugates of its oriented face words: remove the interiors of small disks in the faces and use the boundary-loop relation on the punctured sphere. Thus after imposing the retained rows and one of the two missing rows the other follows. Propagate around the polygon. One missing relation restores every omitted relation, and that one eliminates the freely adjoined \(x_{i_0}\). In particular every \(R_L\) represents the same element of \(U\).

## Lift the two cycles and compute the group

Use coordinates \((s,i)\in\mathbb Z/d\times[j]\). Lift a matching \(L\) by \((s,i)\mapsto(s+a_i,L(i))\). Use zero shifts for \(I,A,B,E\). Both \(C\) and \(P\) use a single shift \(+1\) at \(i_0\). The permutations
\[
      \widetilde I^{-1}\widetilde C,\qquad
      \tau=\widetilde E^{-1}\widetilde P
\]
are full cycles. Each induces a \(j\)-cycle below and winds exactly once after \(j\) steps. Their \(j\)-th powers are the same shift \(S:(s,i)\mapsto(s+1,i)\). Naming sites in the order of the first full cycle puts it in the prescribed form \(K\).

The lifted anchor is connected by the full first cycle. Two face circuits, one on either side of the distinguished \(C\) edge, have primitive voltage and each lifts to a single circuit. All other circuits lift to \(d\) copies. The anchored surface has Euler characteristic \(2d-2(d-1)=2\).

The lifted group is the free product of \(d\) copies of the augmented base group. Rows avoiding \(i_0\) give independent groups \(U_s\). Write \(x_s\) for the pivot in layer \(s\). The exceptional rows for \(C\) are \(x_s R_{C,s+1}\). Every other side \(L\) gives a single exceptional row, the cyclic product of \(x_sR_{L,s}\) in decreasing order of \(s\). These formulas follow by following the cycle of \(P^{-1}L\) from \(i_0\). The \(C\) shift is at departure, the inverse partner shift at return. They include one-letter relators. Eliminate the \(x_s\) using the \(C\) rows. In \(U_s\), \(R_{L,s}=R_{C,s}\), so the remaining products telescope. Every sphere input therefore gives a sphere upstairs.

## Recover the input and count the roots

Read the five side matchings and the partner from the role-marked table. Take the orbits of the recovered \(S=K^j\). Every matching preserves this partition, so quotient and discard \(C,E\). This recovers the original four-colour table up to isomorphism. Rooted plane maps have exponential inventory in their number of edges, the local decorations have bounded cost per vertex, and numbering in \(K\)-order costs at most \(dj\) choices. Counting all successful pairs of a chart and a root therefore gives the first inequality.

The fan uses three triangles per pentagon, hence \(6dj\) tetrahedra. Fix one tetrahedron of an unmarked output. Its three possible fan types and 24 role assignments propagate across all faces. Choosing the shore and an origin for the full \(K\) costs at most \(2dj\) more. This proves the second inequality.

Every candidate root commutes with \(S\). On its \(j\) orbits a full root induces an arbitrary \(j\)-cycle. Its \(j\) additive shifts must sum to 1 modulo \(d\), which also suffices. This gives the candidate count. At \(d=2\), for any fixed chart, counting the distinct induced \(j\)-cycles that admit at least one successful lift changes the count by a factor of at most \(2^{j-1}\). Thus the unrestricted growth question is equivalent to counting the admissible orders of the pairs of the involution.

In fact there is an exact test for these orders that uses **no search over shifts**. Fix a base pentagon chart from the construction and its pivot. For *every* full order \(T\) on its \(j\) sites put \(P=ET\). The following three conditions are equivalent.

1. Some full root with block order \(T\) gives a sphere.
2. The five base cycle families for \(P\) present the trivial group.
3. For every \(d\ge2\), the specific lift of \(P\) with the single shift at the fixed pivot gives a sphere and the prescribed full root.

For the first implication, identify all lifted letters over the same site. Each lifted row then becomes a power of a base row. Mapping the lifted letters onto the base group therefore gives a surjection, even for nonprimitive row voltages. For the second implication the base polygon criterion gives a closed sphere, so the deletion and telescoping proof above applies with this \(P\). The last implication is immediate. Consequently the set of successful block orders is independent of \(d\). Even if the only roots counted are these canonical single-shift roots, the two growth inequalities still hold, by the same recovery from every contracted sphere.

## An integral restriction on the possible shifts

Fix the base partner \(P\), the \(r\) base side maps \(L\), and their shifts \(a_{L,i}\). Allow the partner shifts \(\phi_i\) to vary. For a base cycle \(Z\) of \(P^{-1}L\) put \(w_Z=\sum_{i\in Z}(a_{L,i}-\phi_i)\) in \(\mathbb Z/d\). Project the upstairs abelian generators over \(i\) onto \(e_i\in\mathbb Z^j\). Each lifted row over \(Z\) projects onto
\[
                  \frac{d}{\gcd(d,w_Z)}\,\mathbf1_Z .
\]
If the upstairs abelianization vanishes, these vectors generate \(\mathbb Z^j\). For each prime power \(p^a\parallel d\), the indicators with \(w_Z=0\bmod p^a\) must span \(\mathbb F_p^j\), since all other rows vanish mod \(p\). Select \(j\) independent indicators. Their voltage equations then determine \(\phi\) uniquely modulo \(p^a\) by an invertible determinant. With \(M=\sum_L c(P^{-1}L)\), there are at most \(\binom{M}{j}^{\omega(d)}\) successful shift vectors by the Chinese remainder theorem (zero if \(M<j\)). In particular a growing prime-power sheet modulus permits at most exponentially many shifts per base order for fixed \(r\).

[Literal verifier](verify_growing_common_power_roots.py) · [Exact counts in a natural symmetric conjugate sum](full-roots-in-the-natural-symmetric-conjugate-sum.md)

## For a sphere base the integral test counts simple paths exactly

Fix a successful base order \(T\), put \(P=ET\), and keep the single shift on side \(C\). Let \(\Gamma\) be the edge graph of the base pentagon pairing. One can construct it directly from the permutations. For each corner between sides \(L,R\), its vertices are the orbits of \(\langle P^{-1}L,P^{-1}R\rangle\). An edge of side type \(L\) is one cycle \(Z\) of \(P^{-1}L\); its endpoints are the two incident corner orbits containing \(Z\). Orient every edge from its initial to its terminal corner type around the pentagon. Let \(e_*\) be the type \(C\) edge containing the pivot, from vertex \(u\) to vertex \(v\). These vertices have different types.

For \(a=p^b\parallel d\), let \(H_a\) count the simple paths in \(\Gamma\) from \(u\) to \(v\) whose signed number of crossings of any one chosen side type other than \(C\) is \(-1\bmod a\). A crossing along an oriented edge counts \(+1\). The total is the same for all four choices of side type, by projecting the path to the directed cycle of five types. For this fixed order the number of full roots passing the **projected integral abelian test** above is exactly
\[
                              \prod_{p^b\parallel d} H_{p^b}.
\]
Without the full-root restriction each factor is the total number of simple paths from \(u\) to \(v\). These counts include arbitrary shifts on the moving partner. They give necessary conditions for the full nonabelian sphere test.

Indeed let \(M\) have one row \(\mathbf1_Z\) per edge of \(\Gamma\). Its columns are the directed edge boundaries of the \(j\) paired pentagons. In the one-ball cell structure of the base sphere the boundary of the single three-cell is zero, since the two copies of each pentagon have opposite orientations. The equalities \(H_2=H_1=0\) therefore identify \(M:\mathbb Z^j\to\mathbb Z^{E(\Gamma)}\) with an integral basis map onto the cycle lattice of the graph. This remains a basis map over every \(\mathbb Z/a\), as one can see by using the edges off a spanning tree as cycle coordinates.

Write \(w=\mathbf1_{e_*}-M\phi\) for the edge voltages. For \(a=p^b\parallel d\), reduction of the projected rows modulo \(p\) keeps precisely the edges where \(w=0\bmod a\), up to nonzero scalars. Their rows span \(\mathbb F_p^j\) exactly when the edges where \(w\ne0\bmod a\) form a forest. Indeed failure to span means that a nonzero cycle vector modulo \(p\) is supported on those edges. For primes outside \(d\) the projected rows always span. Full integral span is equivalent to spanning modulo every prime.

The boundary of \(w\) modulo \(a\) is \(v-u\). On a forest the only flow with this boundary is the signed unit flow along the path from \(u\) to \(v\). Every such simple path occurs once: subtract its flow from \(\mathbf1_{e_*}\) and use the cycle basis \(M\) to recover the unique \(\phi\bmod a\). Its sum is the negative of the signed path count on any side other than \(C\), because the rows of any one side partition the sites. The full-root condition gives the stated congruence. The Chinese remainder theorem finishes the count. The canonical passing lift corresponds to the four other edges of the pivot pentagon traversed backwards.

For an **actual sphere upstairs**, the paths for the different prime powers must even coincide. At \(u\) the corner residue has a primitive shift on one anchor face circuit, the one through the distinguished \(C\) edge. All its other anchor circuits have zero shift. The lifted corner residue is connected, since first-return shifts include 1. Both the base and lifted corner residues are spheres. In their permutation Euler counts the total deficit over all three face families is therefore \(2d-2\). The anchor circuit uses \(d-1\). Each remaining nonzero shift costs at least \(d/2\), so there is exactly one nonzero incident polygon edge, and its shift is primitive. Its signed value is fixed to \(1\) by the flow boundary.

Follow this edge. At each reached vertex other than \(u,v\), its primitive shift again gives a connected residue, and no anchor circuit there is charged. The Euler count forces exactly one further charged edge, with its signed value determined by conservation. At \(v\) the charged anchor circuit uses the remaining deficit. Thus the walk traces one simple \(u\)-to-\(v\) path with oriented unit flow. For every prime power dividing \(d\), this already supplies its unique path in the projected integral test. Every other edge has zero shift by the Chinese remainder theorem. It follows that the number of potentially spherical full roots for a fixed successful block order is bounded by the number of simple paths with the required crossing count modulo \(d\), at most \(2^{|E(\Gamma)|}\) **uniformly over every modulus**. At most one shift vector can work for each such path. The singular corner count uses only permutation cycles in the three incident colour pairs; it requires no classification of finite group actions.

## Test the block order with two remaining families

Put \(F=T^{-1}\), \(u=E^{-1}\), \(v=E^{-1}B\). First require \(c(w)+c(Fw)=j+1\) for both \(w=u,v\). The corners adjoining side \(E\) have matches \(E,P,I\) and \(E,P,B\). Their maps are connected since \(E^{-1}P=T\) is full. The equalities are their necessary sphere Euler counts.

Write \([i]\) for the cycle of \(B\) containing \(i\). Use one letter \(g_{[i]}\) per such cycle, setting one chosen letter to the identity. After the two cycle tests the whole remaining group has just the relators
\[
    \prod_{i\ \mathrm{along}\ Z} g_{[T i]}^{-1}g_{[i]},
    \qquad Z\ \text{a cycle of }T^{-1}E^{-1}A
                   \ \text{or of }T^{-1}E^{-1}C.
\]
Thus the exact test is normal generation of a free group of rank \(c(B)-1\) by two explicit word families of total length at most \(4j\). It applies to every block order on every chart used for the unrestricted reduction.

Eliminate the full \(F\)-row by the substitution \(x_i=g_{T i}^{-1}g_i\) with one prefix value fixed. This is an invertible change of presentation since \(T\) is full. For \(w\) geodesic from \(I\) to \(T\), the \(Fw\)-rows impose exactly \(g_i=g_{wi}\). Start at \(w=I\) and follow a transposition geodesic through the specified \(w\) to \(T\). Each step \(w'=w(a\,b)\) joins two \(w\)-cycles and splits one \(Fw\)-cycle. With the old identifications the word along any path of \(Fw\)-steps telescopes since \(x_i=g_{Ti}^{-1}g_{TFwi}\). The two split faces together imply the old face relation: if the old word was \(x_a U x_b V\), the two new words are \(x_a V,x_b U\), which imply that old word by substitution. Conversely, modulo the old identifications, the new cycle at \(a\) follows the old path from \(Fw b\) back to \(a\) after its first letter. Its word is \(g_{Ta}^{-1}g_a g_b^{-1}g_{Ta}\). Thus the new rows impose exactly \(g_a=g_b\). This proves the assertion by induction, including singleton split faces.

Apply this separately for \(u,v\) and combine their literal identifications on the same prefix generators. Their joint orbits are the \(B\)-cycles: \(B=u^{-1}v\), and \(E\), geodesic between \(I,B\), preserves every \(B\)-cycle. Substitution into the only two unused families gives the displayed presentation.

For example let \(j=2n\), \(B=C=D=(0,\ldots,j-1)\), and \(A=E=(0\,1)(2\,3)\cdots\). This chart occurs in the construction. A contracted seed is \(I,E,D,P\) with \(P=E^{-1}D\), the ascending cycle on the odd sites with all even sites fixed. Both \(E,P\) are noncrossing on \(D\), and the opposite comparisons \(D,E^{-1}P=D\) are full, giving connectivity of all four residues. The desired \(C,E\) are geodesic interpolants with the specified full differences. Here the residual rank is zero. A passing order \(T\) is precisely an order in which the pairs of \(E\) are noncrossing and the odd sites occur in the prescribed cyclic order. There are exactly
\[
                             2^{n-1}\operatorname{Cat}_n
\]
distinct passing block orders on this one chart, each with its canonical lift at every modulus. To count, place a noncrossing matching on \(2n\) numbered positions, choose the odd end of each matched pair, and choose which odd label occurs first. The remaining odd labels and their matched even labels are forced. Divide by \(2n\) numerical origins.

More generally let \(m_s\) be the number of components of each isomorphism type \(s\) of the ordered pair \((u,v)\), with \(b_s\) sites per component. The two cycle tests alone allow at most
\[
                  16^j\,\prod_s b_s^{m_s} m_s!
\]
named orders. In the order of the candidate full cycle the two permutations are independently noncrossing, giving at most \(\operatorname{Cat}_j^2\) numbered records. Aligning a record to the prescribed pair costs at most its centralizer order, bounded by the displayed product: component isomorphisms are determined by the image of one site. Since \(\sum_s b_sm_s=j\), the product of the first factors is exponential. Conversely if all \(k\) components are isomorphic, fix a passing cyclic order for the two tests on one component and transport it to every copy. Such an order exists here since the restriction of the two permutations to each \(B\)-cycle gives a plane bipartite tree (the cycles of \(E\) and \(E^{-1}B\) are complementary there, with the orientation of the \(E\)-cycles reversed for \(u\)); its edges can be placed in a cyclic order with the two rotations noncrossing. To see this, delete a leaf edge, then insert its mark next to the preceding mark in the rotation at its only nonleaf endpoint. Concatenating the resulting linear records in cyclic order of the components realizes at least \((k-1)!\) orders passing the two tests. The two remaining relator families decide which of those registrations survive.

The verifier compares the reduced presentation with the full base group and checks single-shift lifts against direct sphere recognition. For five charts with \(j=3,d=6\), 38 of 360 roots pass the projected integral test. Exactly 22 of the 38 use different paths modulo 2 and 3. Direct recognition gives 16 spheres. This equality for those charts uses recognition; the general path bound above is a necessary condition.

[Exact registration for contiguous blocks and a bound for interleaved runs](split-runs-in-the-full-root-sphere-count.md)
