# Registering the shared paths of two systems of triangle rotations

Take \(3d\) named flags \(A_j,B_j,C_j\), with \(j\) cyclic modulo \(d\), and the two fixed permutations
\[
 \alpha=\prod_j(A_j,C_{j-1},B_j),\qquad
 \beta=\prod_j(A_j,B_{j-1},C_{j-1}).
\]
Choose any involution \(m\), allowing fixed flags. Use one letter \(y_i\) per flag, with \(y_{mi}=y_i^{-1}\) and \(y_i=1\) at fixed flags. Impose the ordered polygon products of the \(y_i\) for all cycles of \(\alpha m\) and \(\beta m\). Denote this group by \(G\). If \(b=\dim H_1(G;\mathbb Q)\), there are at most
\[
                  C^d (3d)^{O(b+1)}
\]
choices of \(m\) with rank at most \(b\) on the specified **named** template. In particular every finite input lies in an exponential inventory.

This group is a quotient of an actual variable-phase native chart. In the [three-colour shifted clock](a-signed-comparison-on-the-shifted-three-slot-clock.md#independent-partners-and-arbitrary-local-phases) take \(\tau=S^{-1}\) and \(\sigma=\phi_0m\). Set its outside generator \(a=1\). The colour-0 cycles give exactly the stated pair inversions and units. The colour-1 and colour-2 cycles give the two displayed families, since \(\alpha=\phi_1\phi_0\), \(\beta=\phi_2\phi_0\). Thus the bound also applies using any upper bound on the rational first Betti number of the full native group. This includes the unique possible phases for sphere inputs with \(3\mid n\), \(\tau=S^{-1}\) and \(\phi_0\sigma\) involutive.

## The two rotation maps and their common paths

For each of \(\alpha,\beta\), use its \(d\) triples as vertex rotations and use \(m\) to join edge ends. Fixed ends may be completed by a private univalent vertex. The nonfixed edges, of which there are \(e=(3d-f)/2\) for \(f\) fixed flags, have the same signed coordinates \(y_i\) in both maps. Write \(c_A,c_B\) for the component counts and \(g_A,g_B\) for the sums of the orientable genera after capping faces. Let \(H_A,H_B\subseteq\mathbb Q^e\) be the two face-boundary spaces. A stub is traversed twice with opposite signs and contributes zero. For each map the graph cycle space has dimension \(e-d+c\); its image in the closed surfaces has rank \(2g\). Thus
\[
 \dim H_A=e-d+c_A-2g_A,\qquad \dim H_B=e-d+c_B-2g_B,
 \qquad b=e-\dim(H_A+H_B).
\]

On the flag set match \(A_j,C_{j-1}\) for each \(j\) and leave each \(B_j\) unpaired. Superpose this partial matching with the nonfixed pairs of \(m\). Its components are paths and alternating circles; an isolated flag counts as a path, and two coincident pairs make a circle of length two. If there are \(h\) circles, the component count is \(p=2d-e+h\), by subtracting the numbers of edges from the number of flags. Every piece occurs identically in the two rotation maps. Join the \(c_A+c_B\) connected map components by a bipartite incidence graph \(J\), with one edge for every such piece. This graph is connected: moving around any \(\alpha\)- or \(\beta\)-vertex stays in its respective component, and the two rotations act transitively on the flags. Therefore \(b_1(J)=p-c_A-c_B+1\).

A circle uses only \(A_j,C_{j-1}\) flags, and at each visited triangle it joins the two such flags. These are the same two flags at a common vertex in both maps. The \(h\) circles form vertex-disjoint graph cycles in each map, with identical oriented edge vectors up to reversing a whole circle. These vectors are independent by their disjoint supports. The image of their span in the homology of either closed orientable surface is isotropic for the intersection form, since the curves are disjoint, so its dimension is at most the corresponding genus sum. At least \(h-g_A-g_B\) dimensions of that span belong to both face-boundary spaces. Substitution gives
\[
 b\ \ge\ 2d-e-c_A-c_B+h+g_A+g_B=b_1(J)-1+g_A+g_B .
\]
In particular finite \(G\) allows at most one cycle of \(J\) and the two embedded genera **combined**.

## Decoding the registration

Record all connected, rooted, marked rotation maps on the two shores. Mark the three flag roles at each triangle and the private stub ends. At total genus at most \(b+1\), these records have inventory \(C^d(3d)^{O(b+1)}\) by a tree and cotree encoding for orientable maps. Distribute the sizes and genus between components using at most an additional exponential factor, since the total size and total genus are linear in \(d\). The common paths and circles incident to each rooted record can be ordered intrinsically by first appearance of a flag in a rooted traversal.

Use a rooted, ordered spanning tree of \(J\) and the two lists of vertex records in traversal order, as in the [fixed-sheet deletion argument](deleting-fixed-sheets-in-the-universal-six-return-count.md#counting-the-identifications-without-naming-sheets). Record the incidence leading to the parent in its local order. These choices cost an exponential in the degree sum. Record the two ends of each of the remaining at most \(b+1\) edges by specifying their record and local incidence, at polynomial cost per edge. The remaining children are read in local incidence order. This pairs every piece with its counterpart. An isomorphism of a given path or alternating circle costs at most twice its number of flags. Multiplying over the pieces costs at most an exponential in \(3d\), since they partition the flags. Repeated isomorphic components therefore incur no unaccounted factorial.

These identifications reconstruct the two rotations and the common involution up to simultaneous relabelling. The centralizer of the fixed transitive pair \((\alpha,\beta)\) has at most \(3d\) elements, since one flag image determines an intertwiner. This converts the count to the named template and proves the claim. The general Betti estimate also follows over any field, using the orientable surface intersection form over that field.

## Every permutation in the same clock

The matching condition on \(m\) can be dropped. For arbitrary \(m\), let \(G\) have one generator per flag and the three families of positive words around \(m,\alpha m,\beta m\). This is exactly the same native quotient by \(a=1\) at \(\sigma=\phi_0m\). If \(b=\dim H_1(G;\mathbb Q)\), the same inequality and named count hold for **all** such \(m\). Consequently the fixed outside registration \(\tau=S^{-1}\) with \(n=3d\) admits only exponentially many sphere inputs, even with unrestricted inner registrations and phases: the native mod-3 character in the linked clock forces the three-colour phase assignment on any sphere.

For each of \(\gamma=\alpha,\beta\), form the oriented polygon surface with one set of faces read around \(m\), and the oppositely oriented set read around \(\gamma m\). The vertices are the triples of \(\gamma\). The edge named \(i\) runs from the triple of \(i\) to the triple of \(mi\), giving the signed orientation in both surfaces. Write \(H_A,H_B\) for their face spans in \(\mathbb Q^n\), as before. There are \(n=3d\) actual edges now, with \(\dim H_A=n-d+c_A-2g_A\) and the analogous formula on the other shore.

Make a common complex with one vertex for each pair \(A_j,C_{j-1}\) and one for each singleton \(B_j\). Give it the same directed edges and attach each \(m\)-polygon. Its connected components are exactly the orbits of \(m\) and the involution exchanging each indicated pair and fixing each singleton. Denote their number by \(p\). Its graph before attaching polygons has cycle-space dimension \(n-2d+p\).

There is a common oriented subsurface realizing these graph cycles in the two capped polygon surfaces. Start with one oriented disk per \(m\)-cycle, labelled cyclically by its flags. Join the boundary points \(A_j,C_{j-1}\) by an untwisted ribbon; thicken the \(B_j\) points as free ends. Equivalently use the bipartite map with rotations \(m\) at one vertex class and \(\gamma\) at the other, with the sign convention giving the \(\gamma m\) faces. Keep the \(m\)-disks and truncate the \(B\)-flag edges just before their \(\gamma\)-disks. Each remaining \(\gamma\)-disk has precisely its two retained \(A_j,C_{j-1}\) attachments and becomes the stated ribbon. Their order at a two-valent endpoint is unique; all \(m\)-disk orientations agree in both surfaces. This gives the same oriented ribbon surface on both shores. It retracts to the common complex up to the contractible free ends, and its inclusions induce the literal common edge chains under the polygon cell structures.

The image of the common graph cycles in the direct sum of the two surface homologies is isotropic for the **difference** of the intersection forms. Indeed two cycles in this ribbon surface can be perturbed transversely inside it, and their signed intersection number in either ambient oriented surface is the same. This observation includes intersecting cycles and common pieces of positive genus. The direct sum is symplectic of dimension \(2g_A+2g_B\), so the image has dimension at most \(g_A+g_B\). At least \(n-2d+p-g_A-g_B\) independent common edge cycles therefore belong to \(H_A\cap H_B\). All three original word families together span \(H_A+H_B\) in abelianization. Their deficiency satisfies
\[
  b=n-\dim(H_A+H_B)\ \ge\ p-c_A-c_B+g_A+g_B
     = b_1(J)-1+g_A+g_B .
\]
Here \(J\) has one edge per orbit of the common pair of permutations, joining its two map components as before. Each orbit's whole pair can be read in either rooted marked chart. An isomorphism between two connected copies is determined by one flag image, including when their common surface has positive genus. The preceding tree and cotree decoder applies unchanged. This proves the count.

## Why the same argument does not yet count the universal tetrahedron table

In the [universal inverse-conjugate slice](the-inverse-conjugate-slice-contains-every-sphere.md#the-remaining-test-on-a-graph-including-invariant-triples), give all tetrahedra the rank framing available after flag subdivision. The three colours of its opposite-edge pairs then agree across all ordinary triangle gluings. At a single tetrahedron with face sites \(0,1,2,3\) they give the three matchings
\[
   E_0=(01)(23),\quad E_1=(02)(13),\quad E_2=(03)(12).
\]
Even in this framed case the candidate \(E_0,E_1\) and \(E_0,E_2\) surfaces see the four face ends around their single tetrahedron vertex in the respective orders \((0,1,3,2)\) and \((0,1,2,3)\). These are distinct up to cyclic shift and reversal. Thus a common labelled disk keeping all four half-edges cannot be embedded on both sides. Splitting this disk into its two \(E_0\)-corner disks introduces one further common-complex vertex per tetrahedron. In the universal groupoid the spanning tree among tetrahedra removes one free generator per edge of that tree. With \(t\) tetrahedra, \(2t\) face pairs, \(t\) vertices on each polygon surface and \(2t\) common corner vertices, the resulting genus and incidence estimate loses \(t\) in its right-hand side. It does not give the fixed-Betti bound for that universal construction.

The genera themselves can be checked on spheres. Start with any simplicial sphere triangulation with \(t\) tetrahedra and \(v\) vertices. Its other face counts are \(v+t,2t\). In its flag subdivision there are \(24t\) tetrahedra, and the new edges of rank pair \(i<j\) number \(N_{ij}=\binom{j+1}{i+1}f_j\). Thus the three totals for opposite rank pairs are
\[
 N_{01}+N_{23}=2v+6t,\qquad N_{02}+N_{13}=12t,\qquad
 N_{03}+N_{12}=10t.
\]
Each candidate surface contains the full connected dual graph and one face per selected primal edge; its orientability follows from the black-white orientation of the flag tetrahedra. Its three possible genera, using the three choices of two totals, are \(3t-v+1,4t-v+1,t+1\). Since every simplicial sphere vertex is incident to at least four tetrahedra, \(v\le t\). All three genera grow at least linearly even on these sphere inputs.

The [verifier](verify_triangle_registration_paths.py) checked the genus and registration inequality over the binary field for all 363,606 permutations on three, six and nine flags, including 126,322 equality cases. It also checked 4,000 seeded permutations on twelve and fifteen flags and independently checked the involutive edge convention.
