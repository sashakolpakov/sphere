# Nonorientable triangulations from orientation double covers

Let \(T\) be a connected nonorientable closed three-manifold triangulation with \(N\) tetrahedra and \(v\) vertices. Its orientation double cover \(U\) has \(2N\) tetrahedra and \(2v\) vertices. Its deck transformation is an orientation-reversing combinatorial involution with no fixed point. Conversely, every such involution of a connected closed orientable \(U\) has a nonorientable quotient, and \(U\) is that quotient's orientation double. The size statements concern the lifted triangulation, before any simplification.

## Automorphisms and rooting

Take one representative of each orientable combinatorial isomorphism class \(U\) with \((2N,2v)\). Write \(G=\mathrm{Aut}(U)\), \(G^+\) for its orientation-preserving subgroup and \(I(U)\) for the set of fixed-point-free reversing involutions. A combinatorial automorphism acts affinely on each open simplex. It has a fixed point exactly when it preserves a vertex, edge, face or tetrahedron setwise, since then it fixes its barycentre. Thus freeness is checked on all four dimensions of the given triangulation.

For a reversing involution it suffices to check the vertices and edges. A stabilized triangular face has a stabilized corner under its involution on the three corners. The action in a stabilized tetrahedron has odd sign and order two, and therefore interchanges just two corners and fixes the other two. The edge test is necessary. On the boundary of the four-dimensional cross-polytope the map \((a,b,c,d)\mapsto(-a,-b,d,c)\) reverses orientation and exchanges every vertex with another. Its two fixed points are the midpoints of \([e_3,e_4]\) and \([-e_3,-e_4]\).

An orientable double also satisfies \(b_1(U)=2b_1(T)-1\), with rational coefficients. Indeed the trace on \(H_2(U)\) of a reversing involution is minus its trace on \(H_1(U)\) by Poincaré duality. Its Lefschetz number is thus \(2-2\operatorname{tr}(\tau_*|H_1(U))\), which vanishes if it acts freely. The invariant subspace of \(H_1(U)\) is \(H_1(T)\) by transfer, giving the formula. Doubles with even first Betti number can be discarded, and all nonorientable quotients of any fixed double have the same first Betti number. The fixed-simplex test still carries information when the trace is one. On the three-torus, \((x,y,z)\mapsto(x,y,-z)\) has this trace and fixes two tori.

Two elements of \(I(U)\) give isomorphic quotients exactly when they are conjugate in \(G\). Indeed a quotient isomorphism lifts to the canonical orientation doubles and conjugates the deck transformations. Each automorphism downstairs lifts in two ways, interchanged by the deck involution \(\tau\), and exactly one lift preserves orientation. Consequently

$$
\mathrm{Aut}(U/\langle\tau\rangle)\ \cong\
 C_G(\tau)/\langle\tau\rangle\ \cong\ C_{G^+}(\tau).
$$

The \(G^+\)-orbits of \(I(U)\) also equal its \(G\)-orbits. For a reversing \(g\), the preserving element \(g\tau\) has the same conjugation effect on \(\tau\). Let \(B_{N,v}\) denote unrooted nonorientable classes and \(R_{N,v}\) those with a full flag distinguished. Every automorphism fixing a flag fixes the whole connected triangulation. Orbit-stabilizer gives

$$
B_{N,v}=\sum_U |I(U)/G|,\qquad
R_{N,v}=\sum_U \frac{48N\,|I(U)|}{|G|}.
$$

Equivalently, the summand for \(R\) is \(24N|I(U)|/|G^+|\) whenever \(I(U)\ne\varnothing\). Directly downstairs, each class \(T\) contributes \(24N/|\mathrm{Aut}(T)|\). One underlying double contributes at most \(24N\) rooted classes in total, since all eligible involutions lie in the odd coset of \(G^+\).

In the coset model let \(\Delta\) be the full flag group and \(\Gamma\) its subgroup preserving orientation. For a rooted nonorientable subgroup \(H\) put \(L=H\cap\Gamma\). Then \([\Delta:H]=[\Gamma:L]=24N\) and \([H:L]=2\). Fixing \(L\), the possible \(H\) correspond to odd involutions \(gL\in N_\Delta(L)/L\) that act freely on the corresponding closed orientable manifold. The subgroup is \(L\cup gL\). This last freeness test includes the vertices of the triangulation.

Given a specific orientable triangulation \(U\) of size \(2N\), existence of such an involution can be recognized in \(O(N^2)\) time with \(O(N)\) working space. Fix one flag and try each of its \(24N\) possible images of the opposite sign. The four coloured adjacencies of the connected flag graph propagate the entire candidate automorphism; reject any inconsistent assignment. Each candidate takes \(O(N)\) time including its involution and fixed-simplex tests.

The involution pairs edges of each degree. It also pairs vertices of each degree, and their oriented link triangulations are mirror images. Thus each self-mirror link type occurs evenly, and a chiral link type and its mirror have the same multiplicity. For example, of the 52,946 closed orientable six-tetrahedron triangulations, 11,245 have even vertex count. Of those, 198 have even multiplicity of each vertex degree; of those, 45 have even multiplicity of each edge degree. Six of these have odd first Betti number, and all six pass the oriented-link pairing test. Five are orientation doubles of triangulated closed nonorientable manifolds.

The exceptional triangulation `gLvQQadfedefbaaabgg` and the actual double `gLvQQadefdefbahhbgg` have the same multiset of oriented vertex links, the same edge degrees \((1,1,1,1,4,4,12,12)\), and sixteen automorphisms each, eight reversing. Both simplify in Regina to `dLQbcbchhcv`, a triangulation of \(S^2\times S^1\). In the exceptional case four of the eight reversing automorphisms have order greater than two, and the other four fix both vertices. In the actual double two reversing involutions act freely and are conjugate. Thus even the underlying manifold, oriented links, edge degrees and two automorphism counts *together* do not determine existence of a nonorientable quotient of a given triangulation.

Both full groups are abstractly \(D_8\times C_2\), where \(D_8\) is dihedral of order eight. This can be checked by giving the images of tetrahedron 0 and its four corners in the oriented Regina charts. In each triangulation, take \(r=(4,2310)\) and \(s=(0,0132)\). These satisfy \(|r|=4\), \(|s|=2\), \(srs=r^{-1}\). A central involution outside their group is \(z=(0,1023)\) in the actual double and \(z=(0,1032)\) in the exceptional one. The orientation characters differ. Both send \(r,s\) to the odd sign, and only the actual double sends \(z\) to the odd sign. The orientation-preserving subgroups in the two cases have five and seven nonidentity involutions respectively.

## A double with two quotients

Already at three tetrahedra there is a noncentral deck involution. The triangulation `dLQbcbcnkcv` has four automorphisms. Its orientation double `gLvQQadefdefbahhbgg` has sixteen, so its deck involution has centralizer of order eight and conjugacy class of size two. This gives eighteen flag-rooted quotient classes. The unique two-tetrahedron nonorientable triangulation has central deck involution.

The orientable eight-tetrahedron triangulation `iLLLMQccbdehhfghhbghhabgh` has two vertices and eight automorphisms. Its two free reversing involutions are both central. The one-vertex nonorientable quotients have isomorphism signatures `eLAkbcbddnxcnv` and `eLAkaccddbxqhg`. Both have four automorphisms and each contributes 24 rooted classes. Through three tetrahedra every nonorientable triangulation has its own underlying orientation double. At four tetrahedra the 45 unrooted triangulations yield 44 different doubles, with precisely the ambiguity above.

At five tetrahedra, 365 doubles have one quotient and six have two. At six tetrahedra, 4,709 doubles have one quotient, 46 have two, and two have three. Seven of the twelve-tetrahedron doubles have quotients with different first integral homology groups. For example, the triangulation `mvLAvQwQQedfijhgkljkllrwaharwharaar` is the orientation double of `gLALQbccfeffrrhwhwa`, with \(H_1=\mathbb Z^2\oplus\mathbb Z/2\), and of `gvLQQcdeffefnxnnnxx` and `gvLQQdefedffxqawrgg`, both with \(H_1=\mathbb Z^2\). The underlying double therefore also loses the homeomorphism type of the quotient in this range. These signatures can be checked directly with Regina's `Triangulation3.fromIsoSig`, `makeDoubleCover()` and `isoSig()` and `homology()`.

Regina's `StandardTriangulation.recognise(tri).manifold()` identifies this last double as the three-torus and its first listed quotient as the Klein bottle times a circle. The double has sixteen automorphisms and the three free reversing involutions are central. Its three quotient triangulations each have one vertex and eight automorphisms.

The same topological ambiguity has an elementary model. On \((\mathbb R/\mathbb Z)^3\) take \(a(x,y,z)=(x+1/2,y,-z)\) and \(b(x,y,z)=(x+1/2,z,y)\). Both involutions reverse orientation, and both act freely because of the translation in \(x\). Their quotients are torus mapping tori with fibre monodromies \(A=\operatorname{diag}(1,-1)\) and \(B(y,z)=(z,y)\). The mapping-torus formula \(H_1=\mathbb Z\oplus\operatorname{coker}(I-M)\) gives \(\mathbb Z^2\oplus\mathbb Z/2\) for \(A\) and \(\mathbb Z^2\) for \(B\). Both preserve the same periodic half-unit cubical grid and act simplicially on its barycentric subdivision.

## Arbitrarily many quotients of one triangulation

There are examples with at least \(cN/\log N\) pairwise nonisomorphic quotients of one orientable triangulation with \(2N\) tetrahedra. At each such size, all the exhibited quotients triangulate the same nonorientable manifold.

Let \(Q_k\) be the connected sum of \(k\ge3\) projective planes and put \(X_k=Q_k\times S^1\). Triangulate \(Q_k\) simplicially with \(O(k)\) triangles by connecting copies of a fixed triangulated crosscap block along boundary triangles. Triangulate the product with a three-edge circle by the staircase subdivision of its triangular prisms, using vertex orders on the two factors. This gives a simplicial triangulation of \(X_k\) with \(O(k)\) tetrahedra.

Take one barycentric subdivision. The barycentres of tetrahedra and triangles have tetrahedral incidence degrees 24 and 12 respectively. The barycentre of an old edge has degree four times its old degree, at least 12, and an original vertex has degree six times its old degree, at least 24. Perform one \(1\to4\) move. Its new vertex has degree four, and all other vertices still have degree at least twelve. Write \(t_k=O(k)\) for the resulting number of tetrahedra.

Take the product with the circle of the regular surface cover from \(\pi_1(Q_k)\to H_1(Q_k;\mathbb F_2)\). Its deck group is \(D=(C_2)^k\) of order \(d=2^k\). The surface orientation character factors through this quotient, so the cover \(U_k\) is orientable and exactly \(d/2\) deck elements reverse orientation. Every one is a fixed-point-free involution. The lifted triangulation has exactly \(d\) vertices of degree four. A chosen flag based at such a vertex has at most \(24d\) possible images, because there are four incident tetrahedra and six incident flags per tetrahedron there. Connectedness therefore gives \(|\operatorname{Aut}(U_k)|\le24d\).

The abelian group \(D\) centralizes each exhibited involution. Its conjugacy class under the full triangulation automorphism group has size at most \([\operatorname{Aut}(U_k):D]\le24\), regardless of whether \(D\) is normal. Thus at least \(d/48\) distinct conjugacy classes yield distinct quotients. Each has \(N=t_kd/2\) tetrahedra. Since \(t_k=O(k)\) and \(k=O(\log N)\), the bound is \(\Omega(N/\log N)\). Each quotient is a nonorientable surface times the circle; the quotient surface has Euler characteristic \((d/2)\chi(Q_k)\) for every odd involution, so the quoted equality of homeomorphism types follows by classification of surfaces. For comparison, a single \(2N\)-tetrahedron double contributes at most \(24N\) rooted classes and consequently at most \(24N\) unrooted classes.

In the other direction, the maximum number of *unrooted* quotients of one \(2N\)-tetrahedron double is \(o(N)\). Suppose for contradiction that there are at least \(\varepsilon N\) conjugacy classes of eligible involutions for arbitrarily large \(N\), with fixed \(\varepsilon>0\). Write \(G=\operatorname{Aut}(U)\). Then \(\varepsilon N\le |G|\le48N\), and the number \(q=48N/|G|\) of flag orbits is bounded. Choose a representative flag in each orbit. Following one of the four coloured adjacencies from one representative yields the translate of the next representative by a unique element of \(G\). These at most \(4q\) elements generate \(G\): along a path in the connected flag graph their products reach every translate of a fixed flag. Thus the generator rank of \(G\) is bounded in terms of \(\varepsilon\).

Set \(K=\lceil96/\varepsilon\rceil\). At most \(|G|/K\le\varepsilon N/2\) classes have size greater than \(K\). The remaining eligible involutions number at least \(\varepsilon N/2\) and each has a conjugacy class of size at most \(K\). Let \(L\) be the intersection of the kernels of all maps \(G\to S_j\), \(1\le j\le K\). Its index is bounded in terms of \(\varepsilon\), since a homomorphism is determined by the images of the boundedly many generators. Conjugation on the class of each of these involutions gives one such permutation representation, hence the involutions all lie in \(C=C_G(L)\). As \(|C|\ge\varepsilon N/2\), \(C\) has bounded index as well. The subgroup \(Z=L\cap C=Z(L)\) is abelian of bounded index in \(G\), so its generator rank is bounded by Schreier's inequality. It is central in \(C\). Each coset of \(Z\) in \(C\) contains at most \(|Z[2]|\) involutions, because \((gz)^2=g^2z^2\) there. Both \([C:Z]\) and \(|Z[2]|\) are bounded solely in terms of \(\varepsilon\). This contradicts the asserted number of involutions as \(N\) increases.

### A construction from regular maps

For each \(n\ge 11\) with \(n\equiv3\pmod4\), Jones constructs a regular orientable map \(K\) of type \(\{6,n\}\) with \(n!\) flags and \((n-7)/4\) pairwise nonisomorphic nonorientable quotient maps \(M=K/\langle a\rangle\). All the exhibited involutions \(a\) act freely and reverse orientation. The quotient maps still have hexagonal faces and valence \(n\). [Jones, Example 6](https://www.iam.fmph.uniba.sk/amuc/ojs/index.php/amuc/article/download/1030/657/#page=6)

Multiply \(K\) by a circle subdivided into three edges. Subdivide each hexagonal prism of the product by flags, with one tetrahedron per vertex–edge–face–prism incidence flag, retaining all face occurrences. The result \(U\) is an orientable closed generalized triangulation. Each \(a\times\mathrm{id}\) is a free reversing involution of \(U\), and its quotient is the same flag subdivision of \(M\times C_3\).

The uncoloured quotient triangulation determines \(M\). Its natural proper four-colouring records the dimension of each barycentre. Any other proper four-colouring agrees up to a single permutation of the colours: an assignment on one tetrahedron propagates uniquely across shared triangular faces. If \(M\) has \(V,E,F\) cells, the four colour classes in their rank order have sizes \(3V,3(E+V),3(E+F),3F\). Since \(V=2E/n<F=E/3<E\), all four sizes are distinct and their order determines each rank. The coloured flag gluing recovers the product cells and their flag incidences. Vertical edges have \(n\) incident prisms, counted with multiplicity; horizontal edges have four. The horizontal subgraph has three components, one in each circle layer. The faces with only horizontal sides in any component recover precisely \(M\), including its edge and corner identifications. Therefore distinct quotient maps give distinct uncoloured quotient triangulations.

Each hexagonal prism contains 72 flag tetrahedra and \(K\) has \(n!/12\) faces. Thus \(U\) has \(18n!\) tetrahedra. A single such triangulation is the orientation double of at least \((n-7)/4\) nonisomorphic triangulations with \(N=9n!\) tetrahedra each. This gives a subsequence with fibre size \(\Omega(\log N/\log\log N)\). The assertion distinguishes triangulations; all the quotient surfaces in this construction have the same Euler characteristic and nonorientable topological type, so their products with the circle are homeomorphic.

## Directly searching for equivariant gluings

Reserve \(N\) pairs of positively oriented tetrahedra, with \(\tau\) interchanging the copies by the same odd transposition. Every deck action is conjugate to this one by positive changes of frame. There are \(4N\) face orbits of size two. Pair distinct orbits by choosing one lifted face map and imposing equivariance to determine the other. Pairing a face orbit with itself would fix a geometric face. Require the oriented cover to be connected and to have spherical vertex links. The connectedness check excludes lifts of orientable quotients.

The search tracks partial links and partial primal edges. If either meets its deck image, that cell is fixed in every completion, so reject. In the positive flag charts, a dart \(u\) represents the direction from flag entry 0 to flag entry 2, and \(b^{-1}t\) gives the same direction after crossing the face. The partial edge equivalence therefore joins the local undirected edges of \(u\) and \(b^{-1}t(u)\) for each matched dart. A rollback disjoint-set structure tracks those identifications.

The centralizer of this prescribed \(\tau\) in the positive relabelling group has size \(C=24^N N!\). A commuting map chooses a permutation of the \(N\) blocks, the image of the first copy in each block, and a positive frame there. Its map on the other copy is forced. A quotient with automorphism group \(D=C_{G^+}(\tau)\) has \(C/|D|\) labelled pairings. Therefore the number of accepted pairings times \(24N/C\) counts flag-rooted quotients. Weight each accepted pairing by \(|D|\) and divide by \(C\) to count unrooted classes. For vertex-pointed unrooted classes, use as weight the sum over \(D\) of the numbers of downstairs vertices fixed.

To compute \(D\), try each image of one positive flag and propagate it through the rotations, side pairing and \(\tau\). A consistent map is bijective by transitivity. To record an unoriented link profile, normalize both oriented links in each deck pair and retain the lesser of the two codes. Repeated links keep their multiplicities.

One can also test a specified reversing candidate in linear time on an explicit positive coset table. Specify the image of a single flag, propagate using \(\sigma a=a^{-1}\sigma\), \(\sigma b=b^{-1}\sigma\), and \(\sigma t=t\sigma\), and check consistency and order two. Compute the tetrahedron, face, link and primal edge classes in linear time and verify freeness. Trying all possible images gives a quadratic-time search for all such involutions on a given orientable triangulation.

The discovery argument for the cyclic search gives \(e^{O(N)}N^N\) as a worst-case time bound before manifold pruning. There are \(N\) blocks and \(4N\) face orbits. Apart from the \(N-1\) tree discoveries, there are at most \(N+1\) pairs with unbounded target choice sets. The tests and weights add only polynomial work per search node. [Fixed-action implementation](cyclic_fixed_census.cpp) · [Order-dependent counting argument](cyclic-fixed-census.md#counting-cost-by-the-order-of-the-automorphism)

In the implemented range \(N\le8\) the counters fit in 128 bits. There are at most \((4N-1)!!\,6^{2N}\) labelled face pairings on the quotient blocks. The additional weight for unrooted classes with a marked vertex is at most \((24N)(4N)\) per pairing.

~~~sh
c++ -std=c++17 -O3 cyclic_fixed_census.cpp -o /tmp/cyclic_fixed_census
/tmp/cyclic_fixed_census 6 --nonorientable-rooted
/tmp/cyclic_fixed_census 5 --nonorientable --vertex-pointed --link-profiles
python3 -B nonorientable_regina.py 1 2 3 4 5 --profiles --vertex-pointed --compare /tmp/cyclic_fixed_census
~~~

## Literature and verification

Jones gives the orientation-double construction for maps in Theorem 1.1 of *Unstable maps*. Section 2 derives the subgroup intersection and normalizer formulas and the centrality criterion for all automorphisms of the double to descend. Section 4 discusses hypermaps and string Coxeter groups for abstract polytopes. The local vertex and edge tests above apply these ideas to closed 3-manifold triangulations. [Jones, Theorem 1.1 and §§2, 4](https://www.iam.fmph.uniba.sk/amuc/ojs/index.php/amuc/article/download/1030/657/)

Kwak, Mednykh and Nedela count connected finite covers of a **fixed** nonorientable base manifold or orbifold, including reflexible orientable covers and chiral pairs. Their Theorem 8 uses orientation-character restrictions on epimorphisms. In dimension three, Amendola and Martelli use orientation double covers for a low-complexity classification of closed \(P^2\)-irreducible nonorientable manifolds. Their Lemma 1.3 bounds the minimum spine complexity of the double by \(2c(M)-5\). Burton's closed nonorientable censuses use direct face-pairing enumeration with minimality and \(P^2\)-irreducibility filters. His unrestricted triangulation censuses separately include both orientabilities. [Kwak–Mednykh–Nedela](https://dmtcs.episciences.org/articles/3647/download) · [Amendola–Martelli, Lemma 1.3 and Proposition 1.4](https://arxiv.org/pdf/math/0312329#page=4) · [Burton's nonorientable census](https://arxiv.org/abs/math/0604584) · [Burton's unrestricted census, §3.1](https://arxiv.org/pdf/1011.4169#page=6)

The [Regina program](nonorientable_regina.py) directly enumerates the connected closed gluings, selects nonorientable manifold triangulations and computes each full flag-rooted weight from the automorphism group. Its optional double-cover check independently enumerates *every* orientable gluing of the doubled size, tests orientation, order and pointwise freeness, and sums the two formulas above. This check agrees in every vertex-count cell through \(N=3\). The numerical run uses Regina 7.4.1.

## Counts by number of vertices

Each cell gives the number of ordinary isomorphism classes followed by the number rooted at one of the \(24N\) full tetrahedral flags. A dash denotes zero. The ordinary row totals also appear in Burton's unrestricted census through ten tetrahedra. The fixed-action search agrees with direct enumeration on both counts by vertex number through six tetrahedra, and on rooted counts through seven. The completed seven-tetrahedron run gives all five rooted subtotals below, summing to 10,233,153, in 3,056.54 seconds. [Saved output](nonorientable-rooted-n7.tsv). The full unoriented link profiles, with an additional marked vertex, agree through five. [Burton, Theorem 7 and Table 2](https://people.smp.uq.edu.au/BenjaminBurton/papers/burton11-genus-issac.pdf#page=12)

| Tetrahedra | 1 vertex | 2 vertices | 3 vertices | 4 vertices | 5 vertices | Total |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | — | — | — | — | — | 0 / 0 |
| 2 | 1 / 12 | — | — | — | — | 1 / 12 |
| 3 | 5 / 126 | — | — | — | — | 5 / 126 |
| 4 | 36 / 2,016 | 9 / 300 | — | — | — | 45 / 2,316 |
| 5 | 310 / 28,590 | 61 / 4,770 | 6 / 270 | — | — | 377 / 33,630 |
| 6 | 3,824 / 491,409 | 861 / 98,838 | 114 / 9,840 | 8 / 432 | — | 4,807 / 600,519 |
| 7 | 50,589 / 8,152,725 | 12,016 / 1,853,544 | 1,549 / 211,764 | 127 / 14,490 | 10 / 630 | 64,291 / 10,233,153 |
