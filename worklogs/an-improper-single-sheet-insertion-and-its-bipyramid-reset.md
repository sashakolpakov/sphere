# A single-sheet insertion with a genuine return-cycle merge

Fix a connected planar anchor \((1,A,B)\) and a sphere completion \(C\). Write \(K=A^{-1}B, F=A^{-1}C, G=B^{-1}C\). Append a fresh common fixed point \(j\), and then use the new complete table

\[
   1,\qquad A(vj),\qquad B(wj),\qquad C(tj).
\]

Suppose \(v,w\) lie in one \(K\)-cycle, \(v,t\) in one \(F\)-cycle, and \(w,t\) in distinct \(G\)-cycles. The new fixed anchor is connected and planar. **The completion is a sphere if and only if \(w,t\) lie in different \(\langle B,C\rangle\)-orbits.** In the successful case the operation merges two old \(G\)-cycles while splitting the selected \(F\)-cycle. The two added tetrahedra meet in their colour-zero face, yet they lie in the same remaining three-colour component, so this is an improper one-dipole insertion.

For the word calculation, collapse the anchor as in the [native moving-matching criterion](one-colour-sphere-switch-action.md). In the new presentation use \(x_t=g_tg_j\), \(y=g_j\), and \(x_i=g_i\) otherwise. The cycles of \(C(tj)\) give the old \(C\)-words. Let the old \(F\)-cycle be written \((t,P,Q)\), where \(Q\) starts at \(v\) and \(P\) runs from just after \(t\) to just before \(v\). If \(t=v\), use \(Q\) empty and \(P\) all other sites. The new cycles of \((vj)F(tj)\) give \(x_t y^{-1}Q\) and \(yP\). Eliminating \(y\) gives \(x_tPQ\), the original row, also when either interval is empty. The same split of \(K\) increases its cycle count by one, giving the claimed fixed-anchor Euler characteristic. The two \(G\)-cycles meeting \(w,t\) are replaced by a single row; all other \(G\)-rows persist after the substitution.

Both deleted old \(G\)-rows are dual two-cells at primal edges with endpoint colours zero and one. They share the colour-zero endpoint because the two same-cycle requirements put the three cut edges in one old \((A,B,C)\) component. Their colour-one endpoints are the \((1,B,C)\) components of \(w,t\). If these differ, each of those vertex balls has precisely one of the two deleted dual faces on its boundary, occurring once. Its boundary identity therefore recovers that relator from retained faces, allowing independent conjugating base paths. This is the two-edge primal-forest deletion rule. Even with both rows absent, the old group is still trivial. The additional merged row preserves triviality. Conversely, if the colour-one endpoints coincide, the modified \((1,B,C)\) residue remains connected there (the two new bands join the two formerly distinct \(G\)-cycles), while its Euler characteristic falls by two. Its link is no longer a sphere. For the remaining \((A,B,C)\) colours, the new \(G\)-cycle joins both cut paths and connects the new black and white tetrahedra. This also verifies impropriety directly.

The [Regina check](verify_improper_single_sheet_forest_surgery.py) exhausts all old numbered sphere completions with connected anchor through degree four in the indicated split/split/merge sector. At degree four it finds 20,616 spheres and 28,344 nonspheres, agreeing with the orbit test in every case.

## A reset with two perfect matchings

Suppose \(A,C\) are fixed-point-free involutions and their edges on the selected component form one alternating rim. Its \((1,A,C)\) surface is the suspension of this rim, and the two \(F=AC\) cycles are the two pole vertices. Choose \(v,t\) on the same \(F\)-cycle in the insertion above. In that suspension the newly inserted sheet gives a new colour-zero edge between the equatorial vertices specified by the chosen \(A,C\) cuts, separating the two daughters of the selected pole. The other pole is adjacent to both equatorial vertices. The triangle boundary formed with that pole provides a proper one-dipole of internal colour \(B\), with cuts again independent of the other letters of \(C\) on the fixed anchor. Indeed the external cuts for this second insertion are \(j\) for colour zero, \(Av\) for colour \(A\), and \(Ct\) for colour \(C\). The equator picture gives the two-component separation after cutting. Algebraically, if \(k\) is the second new site, renormalizing colour zero produces

\[
 A'=(jk) A(vj)(Av\,k),\quad C'=(jk) C(tj)(Ct\,k),\quad B'=(jk) B(wj).
\]

The old transposition \((v,Av)\) of \(A\) becomes \((v,k)(Av,j)\), and \((t,Ct)\) of \(C\) becomes \((t,k)(Ct,j)\). The two matchings stay perfect. Their old rim splits into two alternating rims, with known portals \(k,j\) in different rims. Repeating the paired-edge substitution with one edge from each rim instead joins those rims. Choosing the fixed \(A\)-edge at \(k\) and the moving \(C\)-edge at \(j\) keeps the old contact \(C'(k)=t\). This is an exact retained choice in the permutation arrays. The group and other marginal constraints of the joining substitution require their own test.

## Uniform cost of retaining one large rim

There is a direct counting constraint on this proposed iteration. Suppose \(A,C\) are perfect matchings on \(d\) sites. If their union has at most \(b\) alternating rims of length at least four, the number of sphere completions \(C\) at fixed \(A,B\) is at most

\[
                   \exp(O(d))\,(2b-1)!!,
\]

where the last factor equals one for \(b=0\). Arbitrarily many rims of length two are allowed. In particular one large bipyramid, even with a supply of common two-site rims, gives a uniform exponential inventory.

Each \(C\)-return gives \(x_{Ci}=x_i^{-1}\). Regard the sites as the darts of the \((B,C)\) map, with \(B\) giving the vertices, \(C\) the paired edges, and \(B^{-1}C\) the face walks. All its connected components are plane in a sphere. Its edge presentation with the face relations therefore becomes free on one vertex potential per \(B\)-cycle except for a single base potential in each component. Indeed integrating along a spanning tree gives every oriented edge as \(t_v^{-1}t_w\); the plane face relations guarantee path independence before the vertices are identified. The two cycles of \(AC\) on an alternating rim give mutually inverse rows up to cyclic shift. A shared edge of \(A,C\) gives the singleton row identifying its two vertex potentials. Each other rim supplies one relation.

Encode the shared edges by their subset of the fixed transpositions of \(A\). Contract a deterministic spanning forest of their subgraph of \(B\)-vertices. The free rank in the plane edge presentation decreases by precisely that forest size. The remaining \(b\) rows normally generate only if the remaining rank is at most \(b\), by abelianization. A spanning forest of at most \(b\) additional, unknown \(C\)-edges now reduces every map component to a single vertex. Encode their dart subset exponentially and their pairing in at most \((2b-1)!!\) ways. The vertex rotations after contraction are known from \(B\) and the specified forest edges. At each contracted vertex of a plane map the remaining paired darts are noncrossing in that cyclic order, with total inventory at most \(2^d\). Vertices with no remaining darts require no additional choices. This proves the bound.
