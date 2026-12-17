# An isotropic subspace controls the genus of the odd-cycle braid packet

Use the notation and the exact [cotree presentation of the odd-cycle packet](cotree-relations-for-odd-full-cycles-in-the-three-layer-braid.md). Suppose its comparison is planar, \(\delta=\mu F\) is one cycle of odd length \(m\), and the \((K,\mu)\) forest test holds. Write \(g=(|\mu|-c(F)+1)/2\). Then the entire native group \(G\) satisfies
\[
                       \dim H_1(G;\mathbb F_2)\ \ge\ g+1.
\]
In particular positive genus excludes an exact \(C_2\) residual. More generally, only exponentially many registrations in this whole sector can have finite native group, with their orders allowed to vary.

## The surviving binary equations

All letters in the following calculation take values in \(\mathbb F_2\). Put \(\tau=\delta^{(m+1)/2}\). As in the cotree presentation, let
\[
        s_j=q_{\tau^{-1}j}+q_{\delta^{-1}j}=q_{Rj}+q_{R\mu j}.
\]
The first substitutions are \(s_j=s_{\mu j}\), with zero at a fixed site. In particular the sum of the \(s_j\) on the whole contour vanishes. Integrate them once around \(\delta\):
\[
           s_j=w_j+w_{\delta^{-1}j},\qquad
           q_i=w_{\tau i}+w_i+z .
\]
The first formula defines \(w\) up to one global additive constant. For the second, substituting into the first expression for \(s_j\) works since \(\tau^2=\delta\); the only other solutions differ by a constant \(z\) since \(\tau\) is transitive. The original rows do not involve \(z\).

Define \(d_j=w_j+w_{F^{-1}j}\). The symmetry and fixed-point conditions on \(s\) are precisely that \(d_j=d_{\mu j}\) and that \(d_j=0\) on fixed sites. Also the sum of the \(d_j\) at each \(F\)-cycle is zero. Thus \(d\) is a binary cycle in the graph with an edge for each transposition joining its two incident \(F\)-vertices. This space has dimension \(2g\). Conversely integrate any such flow within each \(F\)-cycle to obtain \(w\), with freely chosen vertex constants modulo a single global constant.

Given \(d\), the remaining equations for these vertex constants have exactly the coefficient matrix obtained at \(d=0\). The forest test says that its kernel is zero after the overall constant is removed. There are \(c(F)-1\) unknowns and \(|\mu|=c(F)-1+2g\) rows, one per transposition. Each closed tree \(C\) of \((K,\mu)\), regarded as its set of darts, supplies one of the \(2g\) compatibility conditions. To see the condition explicitly, put \(v_j=w_j+w_{Kj}\). The row at the pair \(j,\mu j\) reads
\[
 v_j+v_{\mu j}=
 d_j+d_{Kj}+d_{K\mu j}+w_{\tau Rj}+w_{\tau R\mu j}.
\]
We used \(K=FR\), \(\delta^{-1}=F^{-1}\mu\), and the symmetry of \(d\). Sum once per edge of \(C\). The \(v\)-sum is zero since \(C\) is \(K\)-invariant. The two \(K\)-shifted \(d\)-sums cancel since \(C\) consists of whole pairs. Finally \(\tau R(C)=\tau F^{-1}K(C)=\tau^{-1}\mu(C)=\tau^{-1}C\). The resulting condition is
\[
              L_C(d)=\sum_{e\subset C}d_e+
                     \sum_{j\in C}w_{\tau^{-1}j}=0 .
\]
The first sum uses one coefficient per undirected edge. The second is independent of the vertex constants, since its terms occur in pairs in the same \(F\)-cycle by planar comparison. These row combinations have disjoint nonempty supports and their number is the full dimension of the left kernel, so they are all the compatibility tests. Consequently \(\dim H_1(G;\mathbb F_2)=1+2g-\operatorname{rank}\{L_C\}\).

## The half-turn pairing

Thicken the \((F,\mu)\)-graph with its prescribed rotations to the orientable surface \(\Sigma\) with one boundary component. A fixed site may be drawn as a terminal halfedge with its small end disk. It contributes no graph homology. The boundary traversal of the darts is \(\delta\), so the genus is \(g\). Place a marked point for dart \(j\) at the midpoint of its side of a band, numbering these points in cyclic order around the boundary at spacing one. The corner after that point lies at its incident \(F\)-vertex, between the incidences \(j\) and \(Fj\); put its marked position halfway to the next dart midpoint. Thus the corner indexed by \(\tau^{-1}j=\delta^{(m-1)/2}j\) is exactly a half turn from the midpoint of \(j\).

For each edge \(e=(j,\mu j)\), the arc across its band joining the two dart midpoints is transverse to \(e\). These arcs are disjoint. The comparison matching \(\nu=\tau R\mu R^{-1}\tau^{-1}\) gives disjoint arcs between corners in their respective \(F\)-vertex disks, since the prescribed chord order there is \(F\) up to reversal. They avoid the transverse band arcs.

Cap the boundary with a disk. Number its \(2m\) marked slots so the dart \(\delta^r j_0\) occupies slot \(2r\), and its following corner occupies slot \(2r+1\). For every dart \(j\) of a closed tree \(C\), connect its dart midpoint inside the cap to the corner indexed by \(\tau^{-1}j\). The two slots differ by \(2(m-1)/2+1=m\), so the connectors can be drawn as diameters. Combine these connectors, the transverse band arcs of \(C\), and the comparison arcs with endpoints indexed by \(\tau R(C)=\tau^{-1}C\). Every marked endpoint occurs twice, giving a closed binary cycle \(\gamma_C\) on the capped genus-\(g\) surface.

A flow \(d\) in the original graph can be drawn away from the cap. Its intersection with the transverse arcs is \(\sum_{e\subset C}d_e\). Its intersection with a comparison arc joining two corners \(u,v\) is \(w_u+w_v\). Indeed the occupied ports in that vertex disk have even total number. Join them in pairs. The parity of their crossings with the comparison arc is the number of occupied ports on either boundary interval between its corners, which telescopes to this difference. Thus \(L_C(d)=d\mathbin{\cdot}\gamma_C\). Capping the single boundary preserves the graph cycle space in first homology.

For distinct closed trees \(C,D\), their arcs outside the cap are disjoint. Inside the cap each connector of \(C\) crosses each connector of \(D\) once: their distinct antipodal endpoint pairs alternate on the boundary. A perturbation of the diameters can separate all crossings without changing these parities. Thus \(\gamma_C\mathbin{\cdot}\gamma_D=|C||D|=0\pmod2\), since both components consist of whole pairs. Self-intersection vanishes on an orientable surface. The cycles therefore span an isotropic subspace in its \(2g\)-dimensional symplectic intersection space, so their rank is at most \(g\). The asserted native rank bound follows.

## Counting consequence and exact checks

For a finite native group the forest test is necessary. In fact a finite native group forces \(g\le1\). As in the [spherical-closure argument](spherical-galois-closures-and-sharp-unlink-towers.md), after capping its spherical boundary components the group acts freely by orthogonal maps on the spherical universal cover. An orthogonal involution acting freely on the unit sphere is \(-I\), since an eigenvalue \(+1\) would give a fixed point. Hence a nontrivial Sylow 2-subgroup has a unique involution and is cyclic or generalized quaternion. In either case it has at most two generators. It surjects onto the elementary abelian 2-quotient of the whole group, whose rank is therefore at most two. Combine this with the genus inequality. [Conrad, *Generalized quaternion groups*, Theorem 4.10](https://kconrad.math.uconn.edu/blurbs/grouptheory/genquat.pdf)

The connected one-face maps \((F,\mu)\) of genus \(g\) have at most \(C^m m^{O(g)}\) rooted readings: open the \(2g\) edges outside a tree, record their marked endpoint slots along with any terminal darts, and record their pairings. For each such reading the planar local charts and the \((K,\mu)\) forest alignments have already been [bounded exponentially](cotree-relations-for-odd-full-cycles-in-the-three-layer-braid.md). This proves the claimed finite-residual count for a full odd contour.

The [enumerator](census_positive_genus_braid_packets.cpp) uses fixed forward order \(R\), ranges over all noncrossing \(K\) and all involutions \(\mu\), and computes the binary rank of the original \(m\) rows. It retains the unique root of a full odd \(\delta\), tests the actual local noncrossing chords, and checks the forest test. All the degree-eleven rows can be reproduced with a C++20 compiler.

| Indices | Genus | Full contour | Pass the forest test | Also pass the planar chord test | Counts by native binary rank |
|---:|---:|---:|---:|---:|---|
| 5 | 1 | 5 | 5 | 5 | 5 at rank 3 |
| 7 | 1 | 623 | 518 | 77 | 77 at rank 3 |
| 9 | 1 | 82,746 | 59,166 | 1,260 | 90 at rank 2, 1,170 at rank 3 |
| 9 | 2 | 189 | 189 | 108 | 81 at rank 3, 27 at rank 5 |
| 11 | 1 | 12,833,106 | 8,000,916 | 20,867 | 2,332 at rank 2, 18,535 at rank 3 |
| 11 | 2 | 101,475 | 91,080 | 3,586 | 2,464 at rank 3, 88 at rank 4, 1,034 at rank 5 |
