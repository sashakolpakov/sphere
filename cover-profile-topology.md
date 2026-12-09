# Ordinary covering spaces detected by complete vertex links

Fix a closed connected oriented 3-manifold \(M\). The [stellar subdivision theorem](cover-forcing-links.md) gives an oriented simplicial triangulation \(S\) of \(M\), with \(q\) tetrahedra and complete multiset of oriented vertex links \(\mathcal L_M\). For every \(d\ge1\), the connected oriented triangulations realizing \(d\mathcal L_M\) are exactly the connected degree-\(d\) covers of \(M\) with their lifted triangulations. They all have \(qd\) tetrahedra. The projection to \(S\) is intrinsic and unique.

Write \(G=\pi_1(M)\), let \(s_d(G)\) count its index-\(d\) subgroups, and let \(c_d(G)\) count their conjugacy classes. The ordinary realization count is \(c_d(G)\). For the subgroup \(H\), the automorphism group of the oriented triangulation is its deck group \(N_G(H)/H\). Its contribution to the flag-rooted count is \(12qd/|N_G(H)/H|\). The conjugacy class of \(H\) has \(d/|N_G(H)/H|\) members, so the total flag-rooted count is exactly \(12q\,s_d(G)\). The automorphism group of \(S\) itself is trivial. These identities recover ordinary subgroup enumeration inside a family of exact realization problems. [Mednykh, Theorem 1](https://arxiv.org/pdf/math/0403317#page=2)

## Which realizations are spheres?

The exact number of \(S^3\) realizations of \(d\mathcal L_M\) is
\[
 \begin{cases}
 1 & \text{if }G\text{ is finite and }d=|G|,\\
 0 & \text{otherwise.}
 \end{cases}
\]
A simply connected covering corresponds to the trivial subgroup. This gives a finite covering precisely for finite \(G\), and the closed simply connected covering manifold is then \(S^3\) by the Poincaré theorem. The resulting sphere triangulation has automorphism group \(G\). For \(M=S^3\) its own profile has a unique realization, and all larger multiples have no connected realization. For a lens space with group \(C_p\) for prime \(p\), the only admissible degrees are 1 and \(p\), each with one ordinary realization. Their underlying spaces are respectively the base lens space and the 3-sphere. General sphere profiles can have multiple realizations.

## Free groups and tori

Take \(M=H_r=\#^r(S^1\times S^2)\), \(r\ge2\). Put \(J_h(k)=\sum_{a\mid k}\mu(k/a)a^h\), the number of epimorphisms from a rank-\(h\) free group onto \(C_k\). The ordinary count has Liskovets's exact formula
\[
 c_d(F_r)=\frac1d\sum_{km=d}s_m(F_r)\,J_{1+m(r-1)}(k).
\]
To compute \(s_m(F_r)\), let \(t_m\) count transitive ordered \(r\)-tuples of permutations on \(m\) letters. Partition all tuples by the orbit of 1. Then \(t_1=1\) and
\[
 t_m=(m!)^r-\sum_{j=1}^{m-1}{m-1\choose j-1}t_j((m-j)!)^r,\qquad
 s_m(F_r)=t_m/(m-1)!.
\]
These are Hall's recurrence and the free-group specialization of Mednykh's conjugacy formula. [Mednykh, Theorem 2 and following recurrence](https://arxiv.org/pdf/math/0403317#page=5)

For fixed \(r\ge2\), \(s_d(F_r)\sim d(d!)^{r-1}\) and \(c_d(F_r)\sim(d!)^{r-1}\). The probability of intransitivity is at most \(\sum_{j=1}^{\lfloor d/2\rfloor}{d\choose j}^{1-r}=o(1)\), by considering invariant subsets. The terms \(k\ge2\) in the conjugacy sum have \(m\le d/2\). Using \(s_m\le m(m!)^{r-1}\) and \(J_h(k)\le k^h\), their total after division by \(d\) is at most \(\exp((r-1)(d/2)\log d+O_r(d))\). Almost every ordinary realization has trivial deck group since \(c_d-s_d/d\) is the sum of \(1-1/|\operatorname{Aut}|\) over the ordinary classes. All degree-\(d\) covers have exactly the same underlying homeomorphism type \(H_{1+d(r-1)}\), by prime decomposition and the Nielsen–Schreier theorem. [Friedl–Park–Petri–Raimbault–Ray, Main Theorem and §10](https://arxiv.org/pdf/1807.09861v3#page=2)

For \(M=T^3\) every subgroup is normal. Hermite normal form gives
\[
 c_d(\mathbb Z^3)=s_d(\mathbb Z^3)=\sum_{abc=d}bc^2,\qquad
 \sum_{d\ge1}c_d(\mathbb Z^3)d^{-s}=\zeta(s)\zeta(s-1)\zeta(s-2)
 \quad(\Re s>3).
\]
At prime index \(p\) there are \(p^2+p+1\) ordinary triangulations. Every covering manifold is \(T^3\), and each deck group has order \(d\). [Grunewald–Segal–Smith, abelian groups](https://gdz.sub.uni-goettingen.de/download/pdf/PPN356556735_0093/LOG_0014.pdf#page=7)

## Circle bundles over surfaces

Let \(M_e\) be the oriented circle bundle of Euler number \(e\) over the closed orientable surface \(\Sigma_g\), \(g\ge2\). Project an index-\(d\) subgroup to an index-\(a\) surface subgroup \(J\) and write its intersection with the central fibre group as \(b\mathbb Z\), with \(ab=d\). The lifted base has genus \(h=1+a(g-1)\). Pulling the bundle back to this base multiplies its Euler number by \(a\). Modulo \(b\mathbb Z\) its fundamental group is a central extension of \(J\) by \(\mathbb Z/b\). The desired subgroups correspond to sections of this extension. Its obstruction class is \(ae\bmod b\) in \(H^2(\Sigma_h;\mathbb Z/b)\). If it vanishes the sections form a torsor for \(H^1(\Sigma_h;\mathbb Z/b)\) and number \(b^{2h}\). This gives the Liskovets–Mednykh formula
\[
 s_d(\pi_1M_e)=\sum_{\substack{ab=d\\b\mid ae}}s_a(\pi_1\Sigma_g)\,b^{2+2a(g-1)} .
\]
Multiplication by \(12q\) gives the flag-rooted realization count. [Liskovets–Mednykh, *Enumeration of subgroups in the fundamental groups of orientable circle bundles over surfaces*](https://doi.org/10.1080/00927870008826924)

The distinct homeomorphism types in the same profile are indexed exactly by the factorizations \(ab=d\) with \(b\mid ae\). For each such pair there is a degree-\(a\) base cover, and the section construction gives a covering manifold. It is the circle bundle of Euler number \(ae/b\) over \(\Sigma_{1+a(g-1)}\), since the covering has degree \(b\) on each fibre. A fixed \(a\) gives one oriented homeomorphism type. Different \(a\)'s are distinguished by the first Betti number, which is \(2h+1\) for \(e=0\) and \(2h\) for \(e\ne0\). Thus for \(\Sigma_g\times S^1\) the number of homeomorphism types at exact degree \(d\) equals the divisor count \(\tau(d)\). [Friedl–Park–Petri–Raimbault–Ray, Lemma 7.3 and Proposition 7.4](https://arxiv.org/pdf/1807.09861v3#page=21)

## A dichotomy for closed orientable 3-manifold groups

Set \(C_M(x)=\sum_{d\le x}c_d(G)\), the cumulative number of ordinary realizations along this sequence of repeated multisets. Every such \(G\) is either virtually polycyclic or large. Here “large” means that an index-\(\ell\) subgroup \(G_0\) surjects onto a nonabelian free group. The dichotomy includes graph manifolds. In the first case \(C_M(x)=O_M(x^{A_M})\) for a constant \(A_M\), since finitely generated virtually polycyclic groups have polynomial subgroup growth. For finite \(G\) it is constant once \(x\ge|G|\). [Aschenbrenner–Friedl–Wilton, (H.12)–(H.13)](https://www.maths.gla.ac.uk/~mpowell/Aschenbrenner-Friedl-Wilton-3-manifold-groups-final-version-031115.pdf) · [Lubotzky–Mann–Segal, *Finitely generated groups of polynomial subgroup growth*](https://doi.org/10.1007/BF02808118)

In the large case \(C_M(x)=\exp(\Theta_M(x\log x))\). Choose a surjection \(G_0\to F_2\). The preimages of actual index-\(k\) subgroups of \(F_2\) are distinct index-\(\ell k\) subgroups of \(G\), and each conjugacy class has size at most \(\ell k\). Consequently \(c_{\ell k}(G)\ge s_k(F_2)/(\ell k)\) for every \(k\). Taking \(k=\lfloor x/\ell\rfloor\) gives the cumulative lower bound. If \(G\) has \(a\) generators then \(s_d(G)\le(d!)^a/(d-1)!\), by transitive permutation representations. This proves the upper bound and the same growth dichotomy for flag-rooted counts. For closed hyperbolic \(M\), Sun's virtual degree-one domination theorem supplies a direct source of a free quotient by using \(H_2=\#^2(S^1\times S^2)\) as target. A degree-one map onto a closed oriented manifold is surjective on fundamental groups, by lifting to the cover corresponding to its image and using degree. [Sun, *Virtual 1-domination of 3-manifolds*](https://arxiv.org/pdf/1610.03937#page=1)

## Hyperbolic homeomorphism types at fixed degree

For a closed hyperbolic \(M\), let \(e_d(M)\) count the unoriented homeomorphism types of its connected \(d\)-sheeted covers. Friedl, Park, Petri, Raimbault and Ray record
\[
               \limsup_{d\to\infty}\frac{\log e_d(M)}{d\log d}>0
\]
along admissible degrees, using largeness and the counting results of Burger–Gelander–Lubotzky–Mozes and Belolipetsky–Gelander–Lubotzky–Shalev. This allows arithmetic \(M\). For every closed hyperbolic base there exist \(\alpha_M>0\) and infinitely many \(d\) for which a **single complete multiset** \(d\mathcal L_M\) is realized by at least \((d!)^{\alpha_M}\) different hyperbolic homeomorphism types on \(qd\) tetrahedra. Their volumes are all \(d\operatorname{vol}(M)\). Proposition 4.5 of the same paper gives sequences with unboundedly many pairwise nonhomeomorphic *regular* covers of the same degree. For these regular realizations the simplicial automorphism group has order \(d\). [Friedl–Park–Petri–Raimbault–Ray, §4.2 and Proposition 4.5, arXiv v3 (2020)](https://arxiv.org/pdf/1807.09861v3#page=12)

More generally \(d\mathcal L_M\) has exactly one underlying homeomorphism type at every admissible degree if and only if \(M\) is exceptional in the sense classified by those authors. This condition allows factorially many triangulations, as \(H_r\) shows. The factorial lower bound for distinct hyperbolic types uses their separate geometric result. The growth dichotomy for covering triangulations counts conjugacy classes of subgroups. [Friedl–Park–Petri–Raimbault–Ray, Main Theorem](https://arxiv.org/pdf/1807.09861v3#page=2)

## Earlier local conditions on vertex links

Cooper and Thurston constructed five fixed combinatorial 2-spheres such that every closed oriented 3-manifold has a triangulation using only those vertex-link types. Their proof starts with covers branched over the Borromean rings. Frick's three-type refinement, previously observed by Kevin Walker, uses the boundaries of a triangular prism, cube and pentagonal prism with each old polygon coned from its own centre. These are three unoriented combinatorial types; each admits a reversing automorphism, so a choice of link orientation adds no type. The multiplicities in these results may depend on the manifold and its triangulation. [Cooper–Thurston, Theorems 1–2](https://web.math.ucsb.edu/~cooper/3.pdf) · [Frick, *Combinatorial restrictions on cell complexes*, §3.6, Theorem 3.32 and preceding attribution](https://api-depositonce.tu-berlin.de/server/api/core/bitstreams/90961972-2e0b-4b4e-bc23-17bd46322906/content#page=61)

The lower bound above on different hyperbolic topologies in one repeated multiset already follows by lifting **any** fixed triangulation of a hyperbolic base and applying Friedl and coauthors' cover count. Choosing a three-type triangulation of that base gives the lower bound with at most three fixed oriented types. The stellar subdivision theorem identifies the **entire** realization set for its own multisets, including its exact counts, automorphisms and permitted topologies. An arbitrary undecorated triangulation supplies the lifted covers as examples inside its realization set.

Special local rigidity was known for individual triangulations and regular tessellations. Frick describes a particular simplicial 3-sphere characterized by the link at every vertex being an octahedron with two opposite triangular faces stacked. For cusped manifolds, Fominykh and coauthors identify ideal tetrahedral tessellations with all edge orders six as the quotients of the regular \(\{3,3,6\}\) tessellation of hyperbolic space. Their Lemma 5.2 characterizes covers of its symmetry orbifold. Both examples start from a particular local type or geometry. The present stellar subdivision theorem starts from any closed oriented triangulated manifold and constructs a new triangulation of it with an intrinsic projection from every realization of its repeated complete multisets. These precedents establish no priority claim for that general construction. [Frick, *A minimal irreducible triangulation of \(S^3\)*](https://doi.org/10.1007/978-3-319-20155-9_10) · [Fominykh–Garoufalidis–Goerner–Tarkaev–Vesnin, Lemma 5.2](https://arxiv.org/pdf/1502.00383#page=16)
