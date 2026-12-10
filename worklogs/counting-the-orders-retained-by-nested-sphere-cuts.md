# The orders retained by nested sphere cuts

The [nested sphere construction](nested-sphere-cuts-on-a-factorial-register.md) produces a linear-size sphere from every permutation. Its partially cut material chart also retains a precise intermediate record. That record consists of the directed permutation cycles joined by surviving pieces of the old station order. The result below counts those records and gives their exact source fibres.

The count is for records recoverable with a fixed finite palette. It is not a count of all distinct resulting triangulations. Extra material structure beyond this record would need its own inverse.

## The source and the independent cuts

Use stations \(1,\ldots,m\) in the original nested order, and let \(\lambda\) be any permutation. Write
\[
                 c=c(\lambda),\qquad r=m-c.
\]
The baseline packet chart has the material disjoint spheres \(S_1,\ldots,S_m\) described in the source note. Its fundamental group is \(F_r\). The intersection row of \(S_i\), on the old generator loops, is
\[
       d_i(j)={\bf1}_{j>i}+{\bf1}_{\lambda j>i}
                      \quad\text{over }\mathbb F_2,
       \qquad d_m=0.
\]

Choose a subset \(L\subseteq\{1,\ldots,m-1\}\) of size \(c-1\). Its members designate the old adjacency seams that will remain. Cut and cap the spheres with indices in
\[
                         K=\{1,\ldots,m-1\}\setminus L.
\]
Keep \(S_m\) and the spheres indexed by \(L\) as marked material surfaces. There are \(r\) cut spheres.

Form a multigraph \(Q_\lambda\) by contracting each cycle support of \(\lambda\) in the path \(1-\cdots-m\). Retain its edge occurrences, including loops and parallel edges. Then
\[
 \{d_i:i\in K\}\text{ is independent}
       \quad\Longleftrightarrow\quad
 \text{the edges indexed by }L\text{ form a spanning tree of }Q_\lambda .
\]

For the proof, the suffix functions form a basis of station functions modulo constants. A linear combination \(f\) of suffixes lies in the kernel of \(f\mapsto f+f\circ\lambda\) exactly when \(f\) is constant on each cycle. The coefficient of suffix \(i\) is \(f(i)+f(i+1)\). A dependence supported on \(K\) is therefore a nonconstant function on the cycle vertices that is constant across all edges of \(L\). Such a function exists precisely when those edges fail to connect the quotient. Since there are \(c-1\) of them, connectivity is the spanning-tree condition.

The quotient is connected, so such choices always exist. For any such choice the cut manifold is connected. The sphere-cut van Kampen decomposition is
\[
                         F_r=\pi_1(Y)*F_r.
\]
Thus \(Y\) is simply connected. Its boundary components are spheres, and capping produces \(S^3\). The source construction supplies the original chart, all material surfaces, and all caps at total cost \(O(m)\). This argument uses an actual independent sphere system.

The counted source below consists of pairs \((\lambda,L)\) satisfying this condition. One permutation can admit several different cut witnesses \(L\). We count those witnesses separately.

## Reading the record from the material sphere

Keep the directed equator interval pieces, their old and packet endpoint roles, the surgery-cap roles, and the union of residual marked spheres. Also distinguish the terminal sphere \(S_m\). These are fixed cell roles. No station names or per-sphere identifiers are supplied.

Temporarily cut the residual marked spheres. Their connected components identify the two boundary copies belonging to each such sphere. This recovers the pairing for these residual seams only. The original surgery caps remain unpaired. Distinguish the caps from the original boundary components of the presentation thickening, which do not participate in this readout.

After this temporary cut, collapse each relevant boundary sphere or surgery-cap ball to a vertex in an auxiliary incidence graph. This is a combinatorial read of the marked cells. Denote the two vertices belonging to \(S_i\), for the purpose of the proof, by \(U_i,V_i\). The first is its outside bank, and the second its inside bank. At both ends of each old or packet tube, the omitted third strip identifies the outside bank. In particular the outside of the main lens and the outside of the tiny packet lens belong to the same \(U_i\). This alignment follows from the actual registered tube strips.

Put \(\rho=\lambda^{-1}\). Read the equator in its retained direction.

* The interval from \(b_i\) through \(E_{\rho i,c}\) to \(E_{\rho i,a}\) gives a directed edge \(U_i\to U_{\rho i}\).
* For \(i>1\), the interval \(a_{i-1}\to a_i\) gives \(V_{i-1}\to U_i\). The interval from \(E_{\rho i,b}\) through \(c_i\) to \(b_{i-1}\) gives \(U_{\rho i}\to V_{i-1}\). These form the other two sides of the corresponding bead.
* At \(i=1\), cyclic wraparound gives a second direct edge \(U_{\rho1}\to U_1\). Its endpoint identifies the first station.
* The tiny interval \(E_{i,a}\to E_{i,b}\) gives a loop at \(V_i\). The interval \(a_m\to b_m\) gives a second loop at the separate \(V_m\).

The interval roles in this list use a fixed alphabet. For example the first kind has an old \(b\) endpoint and a packet \(a\) endpoint. The ascending interval has two old \(a\) endpoints. Thus the decoder distinguishes the edges even at fixed points of \(\lambda\), where additional graph loops occur.

The direct edges read \(\rho\) on the set of outer vertices and hence read \(\lambda\). The terminal residual sphere identifies the pair \(U_m,V_m\), so it marks the last station. For an ordinary residual sphere \(S_i\), its known pair \(U_i,V_i\) together with the ascending interval out of \(V_i\) reads the directed old adjacency
\[
                              U_i\longrightarrow U_{i+1}.
\]
The known pairings of the residual spheres consequently recover exactly the old seams indexed by \(L\).

The resulting abstract record is
\[
                  (V,\lambda,s,\mathrm{first},\mathrm{last}),
\]
where \(s\) is the partial bijection consisting of these directed old adjacencies. Isomorphisms preserve the two named maps, their directions, and the two endpoint marks. Contracting the cycles of \(\lambda\) turns the seams into a tree. This explains the connected tree of necklaces in the material picture.

Every operation used by this decoder is available from the partially cut marked sphere. A bounded common subdivision makes the surfaces and interval pieces into literal subcomplexes if needed. Marking their finitely many cell roles, local orientations, and endpoint flags has at most \(\exp(O(m))\) possibilities on an \(O(m)\)-tetrahedron table. The decoder never guesses the missing \(r\) twin-cap pairings.

## Exact fibres of the old order

The seam graph is a directed linear forest. It has \(c-1\) edges on \(m\) vertices, hence \(r+1\) path components. The component containing the first mark must be the first block in the old order, and that containing the last mark must be the last block.

For \(r\ge1\) these two blocks are different. A single seam path containing both old endpoints would contain the whole old path, which would require \(r=0\). The other \(r-1\) directed blocks may be placed in any order. Their internal orders are already fixed.

Every such concatenation reconstructs a valid labelled source pair \((\lambda,L)\). It preserves the cycle-to-seam incidence tree and therefore the independence condition. Conversely every source with this record is one such concatenation.

There is no further automorphism divisor. The graph generated by \(\lambda,\lambda^{-1},s,s^{-1}\) is connected. An automorphism fixing its first vertex fixes every vertex reached by these named partial maps, so it is the identity. Therefore each record has exactly
\[
                         (r-1)!\quad (r\ge1)
\]
labelled source witnesses. When \(r=0\), the permutation is the identity and all old adjacencies survive, giving one record and one witness.

In particular, for full cycles \(r=m-1\), the record has \((m-2)!\) preimages when \(m\ge2\). There are exactly \(m-1\) such records, corresponding to the position of the last mark around the rooted necklace. This retains a relative endpoint position while losing the independent internal station order.

## Exact record count at every cut rank

For \(1\le r\le m-1\), the number of records is
\[
              N(m,r)=
                \binom{m-1}{r-1}\binom{m+r}{2r+1},
              \qquad N(m,0)=1.
\]
The number of labelled source witnesses is \((r-1)!\,N(m,r)\).

To count the witnesses, first fix \(L\). Its ordered path blocks have positive lengths \(\ell_1,\ldots,\ell_{r+1}\) summing to \(m\). Make a bipartite incidence graph with one vertex for each block, one vertex for each \(\lambda\)-cycle, and one edge for each station. The graph is connected exactly under the quotient-tree condition. It has \(m\) edges and
\[
                         (r+1)+(m-r)=m+1
\]
vertices, so it is a tree.

Write \(c=m-r\). Temporarily label the \(c\) cycle vertices and prescribe their positive degrees \(d_1,\ldots,d_c\), summing to \(m\). The bipartite tree degree formula gives
\[
       \frac{r!\,(c-1)!}
         {\prod_{i=1}^{r+1}(\ell_i-1)!\,
          \prod_{j=1}^{c}(d_j-1)!}
\]
trees. This formula follows from the bipartite Prüfer code, or by taking coefficients in its degree enumerator
\((\sum x_i)^{c-1}(\sum y_j)^r\).
Assign the fixed station labels to the incident edges at each block in \(\ell_i!\) ways. Give each cycle vertex a cyclic order in \((d_j-1)!\) ways. Sum over the \(\binom{m-1}{c-1}\) positive degree vectors and forget the temporary cycle-vertex labels by dividing by \(c!\). This gives
\[
                   \frac{(m-1)!}{(m-r)!}\prod_i\ell_i
\]
permutations for the fixed seam forest.

Every positive composition of \(m\) into \(r+1\) parts occurs once as a seam forest on the old path. Also
\[
 \sum_{\ell_1+\cdots+\ell_{r+1}=m,\ \ell_i\ge1}
                    \prod_i\ell_i
       =[x^m]\left(\frac{x}{(1-x)^2}\right)^{r+1}
       =\binom{m+r}{2r+1}.
\]
Dividing the resulting witness count by \((r-1)!\) proves the formula.

Each of these records has a finite-role realization in an \(O(m)\)-tetrahedron sphere. Consequently the ordinary unmarked sphere count satisfies the corresponding lower bound \(N(m,r)\exp(-O(m))\) cumulatively up to a constant times \(m\).

This record count is exponential in \(m\), uniformly over \(r\), as is clear from the two binomial coefficients. Summing over the at most \(m\) ranks preserves that rate. The improved inverse compared with arbitrary twin-cap pairing is only exponential:
\[
       \frac{(2r-1)!!}{(r-1)!}
           =\frac{r}{2^r}\binom{2r}{r}
           \sim 2^r\sqrt{\frac r\pi}.
\]
Thus this retained record alone does not establish superexponential sphere growth. This statement concerns the specified readout. It does not identify all full triangulations with the same record, or exclude a stronger inverse using additional protected cells.

## Reproducible checks

The [standalone verifier](verify_nested_cut_orders.py) uses the literal expanded slot tables from the existing [packet verifier](verify_sparse_return_packets.py). It reads lens intersection rows and consecutive cut-equator intervals from those tables. It then checks the quotient-tree criterion, connectivity after restoring the residual seams, and the material graph decoder after random renaming of all cap vertices.

Finally it canonically encodes the rooted record by traversing the four named partial maps. It checks the exact record formula and the uniform \((r-1)!\) source fibres, without using that formula to construct the records.

    python3 -B worklogs/verify_nested_cut_orders.py --max-stations 7

The recorded run passes 5,913 expanded packet tables, 58,327 independence comparisons, and 18,079 accepted labelled source witnesses. At \(m=7\) the record counts for \(r=0,\ldots,6\) are \(1,56,756,1800,1100,180,6\). Every record has the asserted fibre, including the six full-cycle records with 120 preimages each.

The check uses the Python standard library. It verifies combinatorial slot and incidence tables. The sphere assertion follows from the material construction and the sphere-cut proof above, and is not a claim of native tetrahedron recognition by this script.
