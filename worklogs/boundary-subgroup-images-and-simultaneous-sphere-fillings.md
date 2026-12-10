# Counting sphere fillings from the boundary subgroup image

Let \(W\) be a compact connected nonorientable PL three-manifold with connected boundary. Choose \(k>0\) disjoint Möbius bands around one-sided simple seam curves in its boundary. Denote the complement of their open bands by \(F\). Cutting along a one-sided curve leaves its surface connected, since the cut creates just one boundary circle from that curve. Applying this successively shows that \(F\) is connected. Write

\[
 P=\pi_1W,\qquad P^+=\ker(w_1:P\longrightarrow C_2),\qquad
 J=\operatorname{im}(\pi_1F\longrightarrow P).
\]

Use access paths in \(F\) for the based seam cores \(b_i\). Form \(E\) from the ordinary orientation cover of \(W\) by identifying the two lifts of each point of \(F\). This orientable manifold has \(k\) torus boundary components. On each torus there are two canonical short slopes meeting both mirror axes once. Let \(Y_\epsilon\) be the closed orientable manifold obtained by choosing one of these two slopes on each torus. The test has two cases.

* If \(J=P\), every choice gives the same fundamental group \(P/\langle\!\langle b_1,\dots,b_k\rangle\!\rangle\). In particular, all \(2^k\) give spheres when the cores normally generate. For a free \(P\) of rank \(r\), all choices give spheres exactly when \(k=r\).
* If \(J=P^+\) and the cores normally generate \(P\), then \(k\) is even. For torsion-free \(H_1(W;\mathbb Z)\), precisely \(2\binom{k}{k/2+1}\) choices give spheres. In the other possible case \(H_1(W;\mathbb Z)\cong\mathbb Z^{k-1}\oplus C_2\), none do. These conclusions require no prior recognition of a Seifert fibration.

The orientation character of \(W\) restricts on its boundary to the surface orientation character. Thus \(F\) is nonorientable in the first case and orientable in the second. All counts refer to assignments on the actual cusps. Counting subgroup inputs requires a separate inverse.

## The fold and the two short slopes

The pushout that defines \(E\) is also a homotopy pushout. The preimage of \(F\) in the cover is collared, so one may insert a mapping cylinder for the fold. The fold to \(W\) is the covering projection away from the mirror and the inclusion on \(F\).

At the \(i\)-th seam, the orientation cover of its Möbius band is a single annulus. Write it as \((\mathbb R/2\mathbb Z)\times[-1,1]\) with involution \((t,y)\mapsto(t+1,-y)\). The torus in \(E\) identifies its two boundary circles by this involution. The mirror trace \(h=(2,0)\) is the circle along their common image. Let \(v=(1,-2)\) be the displacement of a path from \((0,1)\) to \((1,-1)\). The lattice has basis \(h,v\). Reflection fixes \(h\) and sends \(v\) to \(h-v\), so the primitive transverse eigen-axis is \(\mu=2v-h\). The two common distance-one neighbours, oriented to project to the same Möbius core, are \(v\) and \(h-v\). They project to \(b_i\), and \(\mu\) projects trivially. If \(F\) is orientable it is cooriented in \(E\), and the two neighbours have algebraic intersections \(+1,-1\) with \(F\), in some order. Indeed \(h\) is its boundary trace and the two neighbours cross it once in opposite directions. Access paths change none of these peripheral conclusions.

If \(J=P\), the preimage of \(F\) in the orientation cover is connected. Set \(G=\pi_1F\) and \(G^+=\ker(w_1|_G)\). Van Kampen gives the pushout of \(P^+\leftarrow G^+\rightarrow G\). The map \(G^+\to P^+\) is onto, and its kernel is precisely the kernel of \(G\to P\), since this latter kernel is contained in \(G^+\). The resulting group is \(P\), with this isomorphism induced by the fold. The slope computation and Dehn filling give the first group formula. A closed orientable simply connected three-manifold is \(S^3\).

There is also a geometric reason that normal generation becomes automatic when \(P\) is free of rank \(k\). The curve \(\mu\) is essential on its boundary torus and is nullhomotopic in \(E\) by the fold isomorphism. By Dehn's lemma it bounds a disk. Choose disjoint such disks on the distinct tori, removing circle intersections by innermost disk surgery. Cutting along one disk at a time leaves the manifold connected, since its boundary curve is nonseparating on the corresponding torus. After all cuts the boundary consists of \(k\) spheres. Cap them to obtain a closed orientable manifold \(M\). Replacing the disk handles gives

\[
                  P\cong\pi_1(M)*F_k.
\]

On each cusp either short filling slope crosses its disk meridian once. The local piece is a solid torus with a ball removed, and either filling converts it to a ball. Thus every \(Y_\epsilon\) is homeomorphic to \(M\). For \(P=F_r\), its subgroup \(\pi_1(M)\) is free, of rank \(r-k\) by abelianizing the displayed splitting. This proves the free-group test.

## The index-two image and the signed relation

Suppose \(J=P^+\). The preimage of \(F\) is \(F\sqcup F\). Cutting \(E\) open along \(F\) recovers the connected orientation cover. Let \(p:E\to W\) be the fold and let \(n:\pi_1E\to\mathbb Z\) count signed intersections with \(F\). There is an isomorphism

\[
 (p_*,n):\pi_1E\xrightarrow{\ \cong\ }
 D=\{(a,j)\in P\times\mathbb Z:w_1(a)=j\bmod2\}.
\]

For the proof, the graph-of-spaces presentation has one vertex group \(P^+\) and one stable letter crossing \(F\) once. Each attachment from \(\pi_1F\) surjects onto \(P^+\). The two maps have the same kernel since their projections to \(P\) agree up to base-path conjugacy and \(P^+\hookrightarrow P\). If the stable letter projects to \(a\in P\setminus P^+\), the HNN relations identify its conjugation on the vertex group with conjugation by \(a\). Every element has normal form \(x t^j\), \(x\in P^+\). It maps to \((x a^j,j)\), which gives the claimed isomorphism.

Orient \(F\), and orient each \(b_i\) so that its boundary cuff reads \(b_i^2\). The two filling slopes at \(i\) map to \((b_i,1)\) and \((b_i,-1)\). Suppose the \(b_i\) normally generate \(P\). The kernel of \(D\to P\) is central, generated by \(z=(1,2)\). Modding out by chosen lifts of all the \(b_i\) leaves a cyclic group generated by \(z\), because its quotient by \(z\) is trivial. Its order can therefore be computed in the abelianization.

Put \(A=P_{\rm ab}\), and let \(R\) be the kernel of \(\mathbb Z^k\twoheadrightarrow A\), \(e_i\mapsto [b_i]\). The abelianization of \(D\) is \(A\times_{C_2}\mathbb Z\). In fact any commutator of \(P\) lifts to that commutator at height zero. Killing \(([b_i],\epsilon_i)\) leaves \(2\mathbb Z/(\epsilon\cdot R)\), with heights measured in the second coordinate. Each relation has even signed height by the orientation character.

The half-lives half-dies theorem over \(\mathbb Q\) on the \(k\) boundary tori gives \(k\le b_1(E)=\operatorname{rank}A+1\). The boundary of the oriented \(F\) gives \(2(1,\ldots,1)\in R\). Since the \(k\) classes generate \(A\), these two facts force \(R\) to have rank one. Its generator is \(\nu(1,\ldots,1)\) with \(\nu=1\) or 2, so \(A\cong\mathbb Z^{k-1}\oplus\mathbb Z/\nu\). Finally \(\chi(F)=\chi(\partial W)=2\chi(W)\), hence \(k\) is even. It follows that

\[
       \pi_1Y_\epsilon\cong\mathbb Z/
             \left(\frac{\nu}{2}\left|\sum_i\epsilon_i\right|\right)\mathbb Z .
\]

Here an order of zero denotes the infinite cyclic group. For \(\nu=1\), the sphere choices have signed sum \(2\) or \(-2\). Their fraction is \(2\binom{k}{k/2+1}/2^k=\Theta(k^{-1/2})\). For \(\nu=2\), all finite orders are even. The proof uses the actual normal closure in \(P\) before taking abelianization.

## Two subgroup tests in a handlebody

When \(W\) itself is a nonorientable handlebody of free rank \(r\), there is also a rank test for the index-two case. Suppose \(J=P^+\). Then

\[
  k\le r+1,\qquad
  P/\langle\!\langle b_i\rangle\!\rangle\cong
       \pi_1(\text{closed orientable surface of genus }(r+1-k)/2).
\]

In particular, \(k=r+1\) makes normal generation automatic and gives the positive sphere fraction above. For smaller \(k\), every filled group still maps onto the indicated nontrivial surface group.

Indeed \(\chi(F)=\chi(\partial W)=2-2r\), so \(\pi_1 F\) and \(P^+\) are free of the same finite rank \(2r-1\). Their surjection is an isomorphism by Hopficity. Suppose \(r>1\) and identify \(K=\pi_1 F=P^+\). Conjugation by any odd element gives an outer automorphism of \(K\) of exact order two. If it were inner, some odd element would centralize \(K\), with its square in the trivial centre of \(K\). This contradicts torsion-freeness of \(P\). The outer automorphism fixes the oriented conjugacy class of each cuff \(b_i^2\), since one can choose the odd conjugating element to be \(b_i\) itself.

Treat the cuffs as punctures. By the punctured-surface Dehn–Nielsen–Baer theorem and finite-type Nielsen realization, this outer involution is realized by an orientation-preserving isometry of the punctured surface. It fixes every end individually. The extension of \(K\) by \(C_2\) formed by the lifts of the action to the universal cover is isomorphic to \(P\) relative to \(K\). To see this, in either extension conjugation embeds the group into \(\operatorname{Aut}(K)\). An element in the kernel cannot represent the nontrivial outer action, and an element of \(K\) in the kernel is central. The two images both equal the preimage of the same order-two subgroup of \(\operatorname{Out}(K)\), since both contain \(\operatorname{Inn}(K)\). A fixed point of the surface involution would give a lift fixing a point upstairs, of order two. Torsion-freeness of \(P\) therefore makes the surface action free. [Grant–Sienicka, Theorem 3.2](https://arxiv.org/pdf/1903.01916) · [Finite-type Nielsen realization](https://lvzhouchen.github.io/papers/Nielsen.pdf)

The quotient is an orientable punctured surface \(B\) with group \(P\). It has \(k\) ends, each with a single degree-two lift. A coherently oriented peripheral generator in \(B\) squares to its original oriented cuff \(b_i^2\), up to conjugacy. Unique roots in free groups identify it with \(b_i\) up to conjugacy. Now \(r=2g(B)+k-1\), and killing its peripheral generators caps its punctures. For \(r=1\), \(F\) is an annulus since it is orientable with nonempty boundary and Euler characteristic zero. Its two boundary generators generate \(\pi_1 F=2\mathbb Z\), so the two seam cores each generate \(P=\mathbb Z\) and the same conclusion holds.

Consequently a marked boundary diagram in an uncompressed covering handlebody admits the following effective test. Use the actual inclusion of \(F\) into the spine to read its based fundamental loops as words in \(P\); a spanning tree in its one-skeleton supplies generators. Stallings folding gives a based labelled graph for \(J\). Compare it to the rose for \(P\) and to the two-vertex labelled cover given by \(w_1\). Equality to the rose with \(k=r\), or to the orientation cover with \(k=r+1\), suffices for a sphere. A different image leaves this test inconclusive. This uses the positions of the seams on the boundary and requires no Whitehead moves or dual disk systems in the output mesh.

## Cost and the source count

In the CFMP model, first make the specified ordinary compressions and restore the other unused cusps. Apply the test when the resulting half has connected boundary. All slopes in the test use the native one-sided band charts. For a degree-\(d\) cover of a fixed triangulated nonorientable handlebody, adaptive disjoint boundary strips of total length \(s\) cost \(O(d+s)\). The marked underlying cover in the sphere recovers the subgroup conjugacy class up to a constant depending only on the base. Searching for generators of \(J\) or proving relations in \(P\) requires no changes to that triangulation. [Linear meshing and subgroup inverse](one-asymmetric-slope-on-a-nonorientable-mirrored-handlebody.md#a-transfer-directly-from-subgroup-conjugacy-classes) · [Ordinary compression and recovery](cyclic-seam-presentations-give-linear-sphere-hosts.md)

For instance, take the product with an interval of a nonorientable genus-\(r\) surface with one boundary circle. Put the \(r\) crosscap cores on one page. The other entire page lies in \(F\) and carries the full rank-\(r\) free group. All \(2^r\) assignments give spheres by the first test. This verifies that the rank can grow. Those \(2^r\) assignments on a single input supply no count of distinct subgroup conjugacy classes.

If \(M_d(s)\) conjugacy classes admit at least one qualifying system of length at most \(s\), there are therefore at least \(M_d(s)/O(1)\) sphere triangulations through size \(O(d+s)\). A superexponential lower bound follows if \(\log M_d(s)/(d+s)\) is unbounded. The formula counts successful assignments once the boundary image is known. It leaves this source-count estimate open.

More explicitly, fix a base rose of rank \(m\ge2\). Let \(q_d(s)\) be the fraction of **all** \((d!)^m\) labelled permutation tuples which are transitive and admit the required nonorientable half and boundary certificate at that cost. Each simultaneous conjugacy orbit has between \(d!/d\) and \(d!\) members, since a centralizing permutation of a transitive action is determined by the image of one sheet. Thus

\[
 (d!)^{m-1}q_d(s)\ \le\ M_d(s)\ \le\ d(d!)^{m-1}q_d(s).
\]

For \(m=2\) and \(s\le Cd\), even \(q_d(s)\ge (a_d/d)^d\) with \(a_d\to\infty\) along a subsequence would suffice. The test only needs one successful sign choice per qualifying orbit. Permuting the names of the cuffs or varying the proof words of a given boundary image adds no new orbit.

## Reproducible algebra check

The [boundary image verifier](verify_boundary_image_sphere_criterion.py) takes based words for the complementary surface and the actual seam cores in a free handlebody basis. Its regressions use a boundary sum of twisted solid tori and twisted interval bundles over planar surfaces with even \(k\) and odd monodromy on every cuff. They vary the free basis and the cuff orientations. For the interval bundles an independent determinant calculation gives 2, 8 and 30 sphere assignments at \(k=2,4,6\), respectively. These checks exercise the group and arithmetic after the seam data are supplied. They do not enumerate subgroup covers admitting such geometric data.
