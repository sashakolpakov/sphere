# A reflected reciprocal square and its free transport

For every fixed-point-free involution on \(n=2m\) packets, the ordinary shore-exchanging quotient below has group

\[
 \mathop{*}_{\{r,s\}} \big(F(u_{rs},w_{rs})*C_2(z_{rs})\big).
\]

The loop \(u_{rs}\) has its two germs at the prescribed numerical positions \(r,s\) of one marked vertex link. The involution \(z_{rs}\) is the difference between two equally oriented cross-packet edges.

## Native table

Take the first two squares per station of the [reciprocal table](two-private-peripheral-subgroups-per-reciprocal-packet.md) and retain the internal digons \(P_{2k+1}=P_{2k+2}\) with cyclic indices. In place of its other additions insert two digons per packet:

\[
 U_{2k+1}=O_k,\qquad L_{2k+1}=V_{2p(k)+1}.
\]

The reflection takes the square at \((i,d)\) to the one at \((j,d)\) and interchanges slots zero and two. It exchanges \(L_i,V_i\), takes odd \(U\)'s and \(O\)'s to their partners and fixes even \(U\)'s and all \(P\)'s. On sites it satisfies \(fAf=B\). At the lower member \(k<p(k)\) rotate the two original \(U_{2k+1}\) and \(O_k\) occurrences in end order followed by the return digon. At \(L_{2k+1}\) use even secondary, odd primary, odd comparison, reversing this order when \(k>p(k)\). Transport the order to each reflected letter in reverse. The other degrees are at most two. Thus \(fCf=C^{-1}\).

The first main chart starts as the numerical \(L,U\) circle. The old auxiliary component with \(V_{2s+1},V_{2s+2}\) meets that circle only at the consecutive germs \(U_{2r+1},L_{2r+1}\), where \(s=p(r)\). Its auxiliary germs and internal \(P\) comparison lie in this single patch. The two possible oriented patches and their numerical attachment edges occur in the two-packet template. The cycle Euler formula in the [verifier](verify_reflected_reciprocal_square_table.py) checks that template is plane. Different patches use disjoint numerical attachment edges, so each fits in the disk at its edge. The second chart is the reflected copy. The remaining ordinary link components are the individual squares and digons.

On the native bipartite table the operation exchanges shores and interchanges the colours \(A,B\). These two reversals preserve three-dimensional orientation. Equivariantly subdivide and truncate the fourth-link vertices. The ordinary quotient is an oriented three-manifold with boundary: at a fixed interior point the sphere link has an oriented surface quotient with positive Euler characteristic, hence a sphere. The links of points on that surface are circle quotients by rotations. Boundary points are treated by doubling locally. The thickened cellular spine retracts equivariantly, allowing the ordinary group to be read on its quotient.

## Signed quotient rows

Each auxiliary pole attaches to its main pole by one \(U,O\) digon. The two resulting material vertices are exchanged by the reflection. Write \(l_i\) for the directed image of \(L_i\), so \(V_i\) reads \(l_i^{-1}\). For \(r<s=p(r)\) write \(u\) for \(U_{2r+1}\). Its partner reads \(u^{-1}\), and the return digons give the same readings for \(O_r,O_s\). The odd comparisons give \(l_{2s+1}=l_{2r+1}^{-1}\).

Each even square is reflected across the midpoints of its fixed \(U\) and \(P\) sides. The quotient half-disk eliminates the new interval along this axis. The internal \(P\) digons work the same way. Every such fixed interval belongs to its own polygon. The surviving half-edges to fixed midpoints are pendant. The two odd square orbits now give precisely

\[
 (l_{2r+1}u^{-1})^2=1,\qquad l_{2r+2}u^{-1}l_{2s+2}^{-1}u^{-1}=1.
\]

The second eliminates \(l_{2s+2}\). The first defines \(z=l_{2r+1}u^{-1}\) of order two. Put \(w=l_{2r+2}\). All these variables belong to one pair, proving the stated free product. The original marked numerical turns survive as one complete circle in the quotient vertex link because the two original poles are exchanged. The two numbered \(U\) germs there have opposite readings \(u,u^{-1}\).

## Required additional relation and counting threshold

Send each \(u\) to a separate free generator and all \(w,z\) to the identity. This gives a retraction onto \(F_m\), so no \(u^2\) bounds a disk in this native material. The two based torsion loops at opposite numerical ends of a pair are \(z\) and \(u^{-1}zu\). Their difference in basing survives in the reduced normal form of \(\mathbb Z*C_2\). More generally, if all additional faces in a connected pair module still attach with its two numerical station vertices split, identifying those vertices at the end adds a free cyclic summand to its fundamental group.

For an explicit threshold take the \(m!\) bijections between two fixed banks. Suppose an additional native construction supplies disks for \(u_i^2\) for at least \(r\) pairs of each input, with total material cost \(L\), while keeping the selected images distinct and nontrivial. A quotient with independent binary coordinates for the selected images suffices to check distinctness. Each pair of opposite marked \(U\) germs now shares its satellite in the developed chart. The supplied disks fill the parallel-edge cycles. The [finite material folding lemma](folding-register-fillings-in-an-oriented-spine.md) gives a sphere of size \(O(m+L)\). Its bounded-palette marked register recovers the partial matching, which has at most \((m-r)!\) completions. The resulting logarithmic lower count would be

\[
       \log\frac{m!}{(m-r)!}-O(m+L).
\]

Thus \(r\gg m/\log m\) and \(L=o(r\log m)\) suffice. The verified native relation on \(z\) alone supplies zero of the required disks on \(u\).
