# A spectral endpoint test for native triangle presentations

Take permutations \(A,B,D\) on \(q\) gaps, with compatible rotations giving three connected plane bipartite dessins \(AB,BD,DA\). Let \(X\) be the three-vertex triangle complex with a directed edge on its corresponding side for each block of \(A,B,D\) and one triangle for each gap. Its three link multigraphs are exactly the three incidence graphs. Insert the three full cycles supplied by the drawings. The resulting native table has \(6q\) tetrahedra, and the fundamental group of its orientable vertex-truncated manifold is \(\pi_1X\). [Six-layer construction and recovery](pole-ring-permutation-actions.md#six-layers-with-three-full-cycles-suffice)

Give each triangle \(t\) any positive real weight \(w_t\). In all three links give its incidence edge that same weight, retaining multiplicities. For each vertex type \(v\) let \(\lambda_v\) be the smallest positive eigenvalue of the normalized weighted graph Laplacian on its connected link. Suppose there are positive constants \(a_v\), one per vertex type, such that for each of the three choices of the opposite vertex \(z\),
\[
                   a_v\lambda_v+a_w\lambda_w>a_z
                   \qquad(\{v,w,z\}=V(X)).
\]
For example, unit constants suffice if the two smallest link gaps sum to more than one. Then \(\pi_1X\) is finite. If \(H_1(X;\mathbb Z)=0\), the universal cover of the actual native table is a triangulated \(S^3\) of size \(6q\) or \(720q\). Conductances and constants certify an existing table and contribute no tetrahedra or extra combinatorial markings.

The existence of these three positive constants is equivalent to the single inequality
\[
                 \sum_{v=1}^{3}\frac{\lambda_v}{1+\lambda_v}>1.
\]
Indeed put \(u_v=a_v\lambda_v\) and \(U=u_1+u_2+u_3\). The inequality opposite \(z\) becomes \(u_z/U<\lambda_z/(1+\lambda_z)\). Positive numbers \(u_z/U\) summing to one can lie strictly below these three positive bounds exactly when their sum exceeds one. All three spectra must use the same triangle weights. Optimizing the link weights independently does not supply a certificate.

## The finite-cover energy identity

Let \(Y\) be any connected finite cover of \(X\), with all weights pulled back. Each edge \(e\) has weight \(m(e)=\sum_{t\ni e}w_t\), summing triangle incidences. Represent any class of \(H^1(Y;\mathbb R)\) by a closed cocycle \(\phi\) orthogonal to coboundaries for this edge inner product. At each lifted vertex \(v\), use the link function whose value at the germ of the outgoing edge \(e\) is \(\phi(e)\), using antisymmetry for reversed orientations. Its degree-weighted mean is zero by orthogonality to the coboundary of the indicator of \(v\).

At the \(v\)-corner of a triangle \(vwz\), closedness gives
\[
        \big(\phi(vw)-\phi(vz)\big)^2=\phi(wz)^2 .
\]
Apply the link Poincaré inequality, multiplying by \(a_v\), and sum over all lifted vertices. Each edge \(e=vw\) appears on the right at its two endpoints, and its opposite vertex always has the third type \(z\). Thus
\[
 \sum_{e=vw}m(e)\,a_z\,\phi(e)^2
 \ \ge\ \sum_{e=vw}m(e)(a_v\lambda_v+a_w\lambda_w)\phi(e)^2 .
\]
Strictness and positivity give \(\phi=0\). Every finite cover therefore has first real Betti number zero. The calculation takes place on the original triangle incidences, including parallel edges and repeated triangles with identical block names. It is the real-cochain version of the local spectral vanishing argument. [Valette, Séminaire Bourbaki, exposé 913, Theorem 11](https://www.numdam.org/item/SB_2002-2003__45__97_0/)

## From finite quotients to sphere triangulations

Real homology vanishes in degree one already for the base. Poincaré–Lefschetz duality and the exact sequence of the pair force the boundary of the truncated orientable manifold to have zero first real homology. Its boundary components are spheres, so the original table is closed after restoring the vertices, with the same fundamental group. Every finite-index subgroup of \(\pi_1X\) is the group of a finite cover of \(X\). An infinite fundamental group of a closed orientable three-manifold has a finite-index subgroup with positive first Betti number. For an irreducible manifold this follows from the Seifert, toroidal and hyperbolic cases. In the reducible case prime decomposition suffices: an infinite prime group is a retract, \(S^2\times S^1\) contributes \(\mathbb Z\), and a nontrivial free product of nontrivial finite groups has an infinite free subgroup of finite index. Hence the native group is finite. [Boyer–Gordon–Hu, introduction and references to Luecke and Agol](https://arxiv.org/pdf/2607.10529#page=1)

Finite fundamental group makes the closed manifold spherical. Among spherical manifolds the only nontrivial perfect fundamental group is the binary icosahedral group of order 120. Thus if integral homology vanishes in degree one, the lifted face table has \(d\,6q\) tetrahedra for \(d=1\) or \(120\). One may recover \(H_1(X;\mathbb Z)\) directly by contracting two tree edges and taking the Smith normal form of the triangle exponent matrix. [Aschenbrenner–Friedl–Wilton, Theorem 1.12 and the spherical group classification](https://www.mi.uni-koeln.de/~stfriedl/papers/3-manifold-groups-v3.pdf#page=12)

For a connected uncoloured face table of \(T\) tetrahedra, a combinatorial automorphism is determined by the image and frame of one tetrahedron. There are at most \(24T\) automorphisms and at most \((1+24T)^{120}\) possible deck subgroups of order at most 120. Each subgroup acting as a deck group gives one quotient face table. Consequently, if \(P_q\) counts certified triples **up to simultaneous renaming of the gaps**, or with a standard named reference full cycle, the construction and its inverse give
\[
          P_q\le C^q(1+24\cdot720q)^{120}\big(S_{6q}+S_{720q}\big).
\]
The \(C^q\) factor uses the original six-layer chart recovery. Fixing the reference cycle leaves at most \(q\) cyclic choices of its first gap. A superexponential count of mutually inequivalent compatible triples passing both tests would therefore give a superexponential sphere count. Such a family has yet to be constructed.

## A common order of rows

Suppose the rows after an initial triangle can be ordered so that each introduces at most one new block among the three alphabets. All prefixes have connected plane link graphs: each pair projection adds an edge incident to at least one old vertex, with the rotations restricted from the final plane map. Every prefix has trivial polygon group. A row on old blocks imposes one more relation, and a row with one new block introduces one generator solved by that relation. The auxiliary four-coloured graph therefore represents a sphere at each prefix. [Auxiliary graph for a finite polygon group](bridge-assignments-in-the-three-partition-frame.md)

In that graph one new block of type \(A\), for instance, gives a fresh pair of vertices joined in colours \(0,A\). The selected old \(B,D\) edges are in the same bicoloured circuit: inserting the new edge in the connected plane \(BD\) map splits a face. The fresh vertices consequently belong to distinct resulting \(BD\) circuits, giving a proper two-dipole. With no new block, each of the three pair maps splits an old face. The total Euler characteristic of the \((A,B,D)\)-residue surfaces rises by \(3-1=2\). Those surfaces are spheres, so one component is gained. If the two fresh vertices belonged to the same resulting component, all three cut old edges would still have their endpoints connected there, precluding the gain. The fresh colour-zero edge gives a proper one-dipole. Thus all these endpoints are positive dipole descendants of the two-vertex sphere, a class of size at most \(C^q\). The same argument applies over any specified finite-group seed with these connected links, since each prefix group remains a quotient of the seed group. [Positive dipole descendants](../positive-dipole-descendants.md)
