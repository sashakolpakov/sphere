# Square roots of one involution as exact starred sphere duals

Let \(S_n\) count unlabelled generalized sphere triangulations with \(n\) tetrahedra. Let \(a_n\) count matchings of the rooted oriented circle of \(m=2n\) stations whose quartic quotient admits some sphere face gluing. Write \(q_n=a_n/(2n-1)!!\). The quotient identifies matched stations and retains every circle edge, including loops. Its circle specifies an Euler circuit.

Each signed matching gives a degree-\(4n\) action of \(F=\mathbb Z*C_4=\langle x,y\mid y^4=1\rangle\). For every supported matching the undirected Schreier multigraph is the entire tetrahedral dual of a sphere with exactly \(4n\) tetrahedra. Almost every signing of each matching gives full symmetric monodromy, uniformly over the input.

## The geometric dictionary

Number the flags \(2i+e\), with \(i\in\mathbb Z/m\) and \(e\in\{0,1\}\). Fix the full cycle \(x:j\mapsto j+1\bmod 2m\) and the involution \(u:2i+e\mapsto 2i+(1-e)\). Require \(y^2=u\). Then \(y\) commutes with \(u\) and permutes its two-element orbits. It cannot fix any such orbit, since every permutation of two points squares to the identity. Thus

\[
y(2i+e)=2\tau(i)+(e\mathbin{\oplus} f_i),\qquad f_i\mathbin{\oplus} f_{\tau(i)}=1.
\]

Here \(\tau\) is a station matching. There are two signs per matched pair, the two orientations of one 4-cycle. There are \(2^n(2n-1)!!\) square roots in all.

Star each parameter tetrahedron of a realizing face table by coning its four facets to an interior point. Its four new dual vertices form \(K_4\), one per old facet occurrence. On each visit of the old Euler circuit, enter the vertex of the incoming facet, traverse the internal edge to the outgoing facet, and exit along the old gluing. The two disjoint internal edges per tetrahedron thread the new dual in a Hamiltonian circuit \(x\). Number its successive incoming and outgoing flags \(2i,2i+1\). The four remaining edges of each local \(K_4\) form a square whose opposite pairs are precisely the two station flag pairs. Its orientations give the two choices of \(y\). This uses only parameter facets and works with old self-gluings and parallel edges.

Conversely the \(y\)-orbits identify the old chambers and \(y^2\) identifies their station pairs. Remove the two internal \(x\)-edges between opposite flags per square and contract each square. This recovers the old quartic graph with all external edges, even external loops. Equivalently an internal edge here is a step of \(x\) that agrees with \(u\). The directed, generator-labelled action recovers the station matching up to rotation. Face identifications require extra data. Say an action is *star-supported* when its contracted quartic graph admits a sphere gluing. This makes no assumption about other face tables on the same expanded graph.

## Recovering the unmarked triangulation

The stellar operation itself is injective, even for generalized face tables. Measure vertex degree by the number of tetrahedral corner occurrences. A new centre has degree four. An old vertex of degree \(d\) now has degree \(3d\), since each old corner occurs in three of that tetrahedron's four new chambers. Hence the centres are exactly the vertices of degree four. Their incident chambers mark the blocks and the facets opposite the centres mark the old seams, including self-gluings. Replacing these parameter stars by their original tetrahedra recovers the full face table canonically. Every isomorphism of stellar tables descends uniquely and each parent isomorphism extends uniquely. In particular their automorphism groups agree and there are exactly \(S_n\) unlabelled canonical stellar sphere tables at size \(4n\).

Even the unlabelled dual multigraph recovers its parent graph. The planted \(K_4\)'s are precisely the four-cliques in the underlying simple graph. Each vertex has only one external incidence. An outside vertex cannot complete a clique containing two vertices in one block, and a clique cannot meet four blocks singly. Remove one copy of each internal edge per clique and contract the blocks. Extra parallel copies inside a block recover old loops. To reconstruct the parent tetrahedral face maps, use the preceding degree argument on the actual triangulation.

## Full monodromy for every matching

The product \(xu\) shifts the even flags in a single \(m\)-cycle and fixes all odd flags. Conjugating by \(u\) gives the odd shift. Together with \(u\) they generate \((C_m\times C_m)\rtimes C_2\), where the involution exchanges the factors. This is the same transitive action of \(\langle x,y^2\rangle\) for all inputs.

Every nontrivial block system for a group containing \(x\) consists of residue classes modulo a proper divisor \(k>1\) of \(2m\). The block through zero consists of the shifts stabilizing it. Odd \(k>1\) fails for \(u\), since 0 and \(k\) have images differing by \(k-2\). For \(k=2b\), preserving these classes means that both \(\tau(i)\bmod b\) and \(f_i\) depend only on \(i\bmod b\). Opposite signs on mates force the induced matching on residues to be fixed-point-free. These conditions are also sufficient. Hence the possible obstructions are indexed by the even proper divisors \(b\mid m\).

For each fixed matching, such a divisor allows at most \(2^{b/2}\) exceptional signings, one per choice of signs on its residue pairs. The exceptional fraction is at most

\[
\epsilon_n=2^{-n}\sum_{\substack{b\mid 2n,\ b<2n\\ b\ {\rm even}}}2^{b/2}=O(2^{-n/2}).
\]

Indeed \(b\le n\) and the sum is bounded by a geometric series. Summing over all even \(b<2n\) also shows that this fraction is strictly below one for every \(n\). When \(n\ge2\), the single cycle \(xu\) fixes \(m\ge4\) points. Jones's primitive-cycle theorem implies that any primitive image contains \(A_{4n}\). The odd permutation \(x\) gives equality with \(S_{4n}\). At \(n=1\) the same conclusion follows because \(xu\) is a transposition and primitivity makes the graph of its conjugate transpositions connected. [Jones, Corollary 1.3](https://arxiv.org/abs/1209.5169)

## From roots to conjugacy classes and kernels

Transitive generator-labelled actions up to simultaneous conjugation are conjugacy classes of point stabilizers in \(F\). A conjugation between the displayed normal forms commutes with \(x\) and \(u\), so it is exactly an even power of \(x\). These \(m\) station rotations act freely on roots with full image, whose natural action has trivial centralizer. The point stabilizers in \(F\) are maximal. Different such classes have different normal kernels because all automorphisms of \(S_{4n}\) are inner (\(4n\ne6\)). Every stabilizer here is torsion-free since no nonidentity element of \(C_4\) fixes a flag and all torsion in the free product is conjugate into \(C_4\). It is free of rank \(1+3n\), by the free-product Euler characteristic.

Let \(K_n\) count star-supported full-image classes, and \(U_n\) all full-image classes in this family. Then

\[
(1-\epsilon_n)\frac{2^n a_n}{2n}\le K_n\le\frac{2^n a_n}{2n},
\qquad \frac{K_n}{U_n}=q_n\bigl(1+O(2^{-n/2})\bigr).
\]

The same relative estimate applies to any nonempty rotation-invariant set of matching sources. In particular \(K_n\) and \(S_n\) have equivalent exponential boundedness by the [Euler inverse](euler-support-recursions-and-the-smoothing-threshold.md). Maximality and full monodromy can be imposed at negligible relative loss even conditional on sphere support. A single sphere may admit many generator labellings. Rotation accounts for subgroup isomorphism, while the Euler inverse supplies the additional comparison to unlabelled triangulations.

## Certified degree 32

At \(n=8\) there are 518,918,400 square roots, of which 110,848 are imprimitive. There are **32,425,472** subgroup conjugacy classes with image \(S_{32}\). Exactly **32,326,244** are star-supported. Of the 2,027,025 rooted matchings, 2,020,817 have a certified sphere gluing. Among the signed roots from supported matchings 109,248 are imprimitive. Each supported class has a sphere dual on 32 tetrahedra. The count concerns distinct labelled actions up to isomorphism, and a single unlabelled triangulation can contribute repeatedly.

For an admissible \(b\), before unioning overlaps the unrestricted exceptional count is \((b-1)!!\,[(m/b)!]^{b/2}2^{b/2}\). Choose the residue matching, one bijection between fibres for each residue pair and its sign. The program unites these lists and classifies the contracted pairings against the completed sphere census. Independent exact group-order, primitivity and rotation-orbit checks cover every square root through \(n=4\). [Census program](verify_square_root_subgroup_census.py) · [Exact output](square-root-subgroup-census-n8.json) · [Input witness audit](exact-euler-matching-support-at-eight-tetrahedra.md)

Forgetting the two directed generator labels on the 32,326,244 supported classes gives exactly **1,616 undirected dual multigraphs**. There is one per supported parent graph, because of four-clique recovery and the existence of a full-image signing on every matching. Choosing one witnessing sphere face table per parent graph suffices to carry every one of the supported subgroup classes. Those 1,616 chosen starred spheres are pairwise non-isomorphic already by their undirected dual graphs. Other parent sphere face tables can share a graph. An independent native check constructed all 1,616 witness stars, recognized each as a 32-tetrahedron sphere, and compared its actual dual multiset against every square orientation on one Euler tour per witness. All 413,696 comparisons passed, including cases with self-gluings. [Native geometric check](native-square-root-sphere-duals-geometric-check.md)
