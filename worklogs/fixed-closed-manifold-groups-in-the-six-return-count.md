# Counting three permutations for a fixed closed manifold group

Let \(\Pi\) be the fundamental group of a closed connected orientable three-manifold. For a prime \(p\ge7\), take three permutations generating the natural \(S_p\). Write them as \(x_0,x_1,x_2\), put \(x_3=1\), and use the six fixed words \(w_{ij}=x_i x_j^{-1}\), \(i<j\), in the free mother group \(F_3\). In this notation the \(x_i\) denote the formal generators when forming words. In the point stabilizer, quotient by the normal closure of one based first return per cycle of each word. Let \(A_\Pi(p)\) count triples for which this quotient is isomorphic to \(\Pi\), up to simultaneous conjugation. Equivalently divide the labelled count by exactly \(p!\), since a generating triple has trivial centralizer. The test uses just the three permutations and the specified abstract group.

**Theorem.** Write \(T_n(M)\) for the number of unmarked generalized triangulations with \(n\) tetrahedra. The following two statements are equivalent.

1. For every fixed closed connected orientable \(M\) there is a finite \(C_M\) such that \(T_n(M)\le C_M^n\).
2. For every fixed closed orientable three-manifold group \(\Pi\) there is a finite \(D_\Pi\) such that \(A_\Pi(p)\le D_\Pi^p\) at every prime \(p\ge7\).

The same equivalence holds using simplicial triangulations, by the [linear subdivision comparison](../sphere-reduction.md). For \(\Pi=1\) the equivalence already holds for \(M=S^3\) individually. There is also an individual equivalence whenever \(\Pi\) has no infinite cyclic free factor and determines a unique unoriented closed manifold \(M\). This includes every closed orientable hyperbolic \(M\), with arbitrary first Betti number. The prime and the three generators are independent of \(M\).

### From a triangulation to the three permutations

Given any \(n\)-tetrahedron triangulation, take its flag subdivision and make the three marked chains of elementary dipole insertions of the [prime block construction](prime-block-symmetric-monodromy-for-all-spheres.md). Every insertion replaces the same face by a pair of tetrahedra, and the proof of reversibility, primitivity and the isolated three-cycle uses only the coloured chamber adjacencies. All these steps apply to every closed orientable input and preserve its manifold. The least prime \(p>12n+6\) suffices, with \(2p<48n+24\). Thus
\[
                     T_n(M)\le A_{\pi_1(M)}(p).
\]

### Reading an arbitrary triple in the other direction

Use the four black-to-white matchings \(x_0,x_1,x_2,1\) to glue \(2p\) tetrahedra by named colours. Truncating all vertices gives a connected compact orientable three-manifold \(C\). Its boundary is the union of the oriented three-colour link surfaces. Its dual spine has the two-shore Schreier graph with one disk on each two-colour circuit. Contract the matching of colour 3. The graph group is now the point stabilizer in \(F_3\), and its disk boundaries are precisely the six families of first returns. Therefore \(\pi_1(C)\cong\Pi\). [Six-word dictionary](a-single-imprimitive-target-for-sphere-triangulations.md#counting-on-one-block-with-six-words)

Cap just the spherical boundary components by balls to form \(C_0\). We claim that only finitely many unmarked homeomorphism types of \(C_0\) occur, depending on \(\Pi\). More precisely each positive-genus-boundary prime summand is a handlebody, and the sum of their genera is at most the free rank in the Grushko decomposition of \(\Pi\).

To see this, apply prime decomposition first to a closed manifold realizing \(\Pi\). In its Grushko decomposition the noncyclic freely indecomposable factors are finite groups or fundamental groups of closed orientable aspherical prime summands. The latter have integral cohomological dimension three by Poincaré duality. The remaining free rank comes from \(S^1\times S^2\) summands. In a prime decomposition of \(C_0\), a summand \(V\) with boundary is irreducible. Its boundary has positive genus. The sphere theorem and the vanishing of top-dimensional homology in its universal cover give asphericity. A compact triangulated manifold with nonempty boundary has a two-dimensional spine, by collapsing the tetrahedra along a dual tree rooted at the boundary. Consequently \(\pi_1(V)\) is torsion-free and has cohomological dimension at most two. Every nonfree Grushko factor of \(\pi_1(V)\) would be a factor from the closed decomposition above and would be a subgroup of \(\pi_1(V)\), which excludes both possibilities. Thus \(\pi_1(V)\) is free. [Prime decomposition and classification by fundamental group, Chapters 1–2](https://www.maths.gla.ac.uk/~mpowell/Aschenbrenner-Friedl-Wilton-3-manifold-groups-final-version-031115.pdf) · [Sphere and loop theorems and free decomposition](https://www.numdam.org/item/10.5802/wbln.22/)

Cut \(V\) along a maximal system of compressing disks. The cut components are irreducible and their groups embed in the original free group by van Kampen. A remaining positive-genus boundary component would inject its closed surface group by the loop theorem. All subgroups of a free group are free. Thus the cut components have spherical boundary and, by irreducibility, are balls. Reattaching the disk handles exhibits \(V\) as a handlebody. Each such summand consumes its genus in the Grushko free rank. The closed prime factors have finitely many possible homeomorphism types for their specified groups, with the lens-space and orientation choices finite. The same free-rank budget bounds the number of closed \(S^1\times S^2\) summands. This proves the finiteness claim, including when the closed source has positive first Betti number and zero Grushko free rank.

### Uniform recovery cost

If \(C_0\) is closed, encode the triple there. Otherwise double \(C_0\) by the identity across its entire remaining boundary and distinguish the first copy. The set \(\mathcal D(\Pi)\) of closed types used in these two cases is finite by the claim. This step requires no choice of short meridians on the boundary. Truncate each parameter tetrahedron by the same fixed template and subdivide its truncated polyhedron by flags, respecting every old face identification. Cone each triangulated spherical link that is capped, at cost one tetrahedron per boundary triangle. Taking two copies costs a further factor at most two. Finite marks on the resulting \(O(p)\) tetrahedra distinguish the retained half, cap cells, old chamber positions and their local colours and shores. Removing caps and contracting the marked templates recovers every original coloured adjacency. A two-shore graph with these named matchings determines the simultaneous-conjugacy class of the triple. In particular, for an absolute constant \(K\),
\[
          A_\Pi(p)\ \le\ K^p\sum_{D\in\mathcal D(\Pi)}
                                       \sum_{j\le Kp} T_j(D).
\]
This proves the reverse implication with a constant depending only on \(\Pi\). If its Grushko free rank is zero, the original chart already has only spherical vertex links. When the closed type is unique, colouring one tetrahedron and choosing its shore gives the sharper bound \(A_\Pi(p)\le48T_{2p}(M)\).

This gives a single primitive extension of the fixed free parent of rank three for the statement quantified over all fixed manifolds. The block-chain criterion for the Coxeter mother instead passes to *quotients* of the fixed group at intermediate levels. For the three-permutation test the one terminal quotient must be isomorphic to the given group. Bounding these simultaneous-conjugacy classes exponentially, already for the trivial group, is the remaining counting estimate. [Block-chain criterion](fixed-manifold-quotients-through-every-block-of-the-flag-action.md)

### A second group that suffices for the sphere question alone

There is an exact alternative with \(\Pi=\mathbb Z\). For a triple define \(c_{ij}\) to be the cycle count of \(x_i x_j^{-1}\), including fixed sheets. For each triple of colours let \(o_{ijk}\) be the number of orbits of its two-colour differences on the black sheets. Compute
\[
             g=2p+\sum_{i<j<k} o_{ijk}-\sum_{i<j} c_{ij}.
\]
Each three-colour component is an orientable surface. Summing its Euler characteristic over one colour triple gives \(c_{ij}+c_{ik}+c_{jk}-p\). Hence \(g\) is the total genus of all vertex links. Let \(Z_1(p)\) count simultaneous-conjugacy classes of generating triples with six-return quotient infinite cyclic and \(g=1\). Then
\[
      (\exists C\;\forall n\ S_n\le C^n)
                \quad\Longleftrightarrow\quad
      (\exists D\;\forall p\ Z_1(p)\le D^p).
\]
On a triple counted on the right, after capping spherical links there is exactly one torus boundary. The compact-core classification above makes the result a solid torus: its boundary handlebody uses the one free generator of \(\mathbb Z\). The [linear sphere extension for a triangulated solid torus](a-linear-sphere-extension-for-every-triangulated-solid-torus.md) embeds the marked chart in a sphere of size \(O(p)\); the same finite role marks recover the triple. This gives \(Z_1(p)\le e^{O(p)}\sum_{j\le Cp} S_j\).

For the converse, fix one triangulated solid torus, cone its boundary to a vertex, and puncture a small tetrahedral ball in its regular interior. Prepare its boundary as the four faces of a tetrahedron using a fixed collar if necessary. Replace one parameter tetrahedron of an arbitrary sphere input by this fixed punctured complex, attaching along those four faces. The complement of the torus-link cone in the result is again a solid torus, up to the inessential punctures at ordinary vertices: the operation is connected sum with the input sphere in the regular locus. Relative subdivision in the parameter tetrahedron handles face identifications at constant cost. The distinguished fixed patch recovers the input with at most polynomially many inverse choices; even a fixed palette on all cells costs only \(e^{O(n)}\). Flag subdivision and the prime dipole chains apply to this oriented coloured pseudomanifold as well: the two-colour flag moves and their transpositions are local to a parameter tetrahedron, the graph remains connected, and the dipoles preserve all link types except for adding ordinary vertices. They give a generating triple at \(p=O(n)\) with the required infinite cyclic quotient and the same torus link. Thus a sphere upper bound and this rank-one upper bound imply each other. In the lower direction one can leave a genuine infinite cyclic residual whenever the orbit formula still reads one. A free cyclic residual with \(g=0\) instead caps to \(S^1\times S^2\).

[The verifier](verify_fixed_group_six_return_counts.py) checked 200 generating triples at each of degrees 3, 5 and 7. It compared the orbit formula with every actual vertex link and the signed six-return abelianization with the triangulation homology. At degree 7, 49 of the sampled triples gave a one-generator presentation without relators and total link genus one. Direct solid-torus recognition succeeded for all 49. The sample checks the dictionary and does not estimate the growth of conjugacy classes.

### One unknown permutation over four specified link maps

There is a further reduction of the fibre to a single permutation. Let \(f\) be the Grushko free rank of \(\Pi\). The proof above gives \(g\le f\), including for inputs with nonspherical links. Thus the four three-colour restrictions together have total genus at most \(f\). The number of possible four-tuples of their unlabelled, colour- and shore-preserving map types is \(C^p(1+f)^{O(f)}\). Indeed, for each connected component encode a plane spanning tree, its slots for the \(2g_v\) extra edges of a tree-cotree decomposition, the pairing of their ends, and the noncrossing edges omitted along the dual tree. Finite local marks distinguish the two-colour paths and cyclic orders. Components can be put in a list, with exponentially many size allocations. The product of the exceptional-end pairing counts is at most \((4f-1)!!\) when \(f>0\). This accounts for independent renamings of the sheets in *each* link map.

Use the right-action convention. Fix a representative \((y,z)\) of the first map, with colour 3 the identity. Write \(C(t)\) for its centralizer in \(S_p\), \(C(y,z)=C(y)\cap C(z)\), and \({\cal O}_H(v)=\{h^{-1}vh:h\in H\}\). If the prescribed common two-colour types disagree there is no completion. Otherwise normalize the other three maps as follows. Choose \(a\) representing the prescribed \((x,y)\) map with its second generator equal to \(y\). Choose \(b\) representing \((x,z)\) with second generator \(z\). In the fourth map use colour 2 as reference matching. Choose \(d\) representing \((xz^{-1},yz^{-1})\) with second generator equal to \(yz^{-1}\). Then the possible values of the remaining generator on the named sheets are precisely
\[
  {\cal I}={\cal O}_{C(y)}(a)\ \cap\ {\cal O}_{C(z)}(b)\ \cap\
                        \bigl({\cal O}_{C(yz^{-1})}(d)\,z\bigr).
\]
Two conjugations taking a common generator to the same value differ by its centralizer. This proves the formula for all four links, including disconnected ones. The number over these four map types counted by \(A_\Pi(p)\) is exactly
\[
 \frac{\#\{x\in{\cal I}:\langle x,y,z\rangle=S_p,\ Q(x,y,z)\cong\Pi\}}{|C(y,z)|}.
\]
The base pair still permits its centralizer to rename sheets, and the full symmetric-image condition makes that last action free. Thus a uniform bound \(D_\Pi^p\) on this normalized intersection for each feasible four-tuple is equivalent to the fixed-group estimate. Different map representatives give the same normalized count. The quantifier on the fixed group is essential: even planar links at all four colours constrain only manifoldhood.

There is an unconditional exponential sector in the full six-word model. Of the six pairs of three-colour maps, take any two. Their common two-colour map is one permutation \(t\), and their respective colour- and shore-preserving automorphism groups \(U,V\) are subgroups of \(C(t)\) after an alignment. Gluing the common sites is a double-coset choice. On any gluing with natural symmetric image the two stabilizers intersect trivially after conjugation, since their intersection centralizes all four matchings in coordinates with a common reference colour. Each such double coset uses exactly \(|U||V|\) elements of \(C(t)\). Consequently the normalized intersection above is at most the minimum of the six ratios
\[
                            \frac{|C(t)|}{|U|\,|V|}.
\]
All quantities in these six bounds are read from the four unlabelled maps. For any fixed \(K\) the inventory for fixed \(\Pi\) is therefore exponential on tables with at least one ratio at most \(K^p\), even when a linear number of transitions are nonlocal. To cover the rest one has to exploit the intersection and its six-word condition when all six ratios are large. [Finite orbit and fibre check](verify_four_link_orbit_intersections.py)

A useful integer version of this condition comes from a bipartite graph. Its vertices are the components of the two chosen maps, with one edge for each common two-colour circuit joining the components that contain it. This graph is connected because the union of the two maps contains all four colours. If the maps have \(u,v\) components and the shared permutation has \(c\) cycles, put \(j=c-u-v+1\), its cycle rank. A three-colour map with \(u\) components has automorphism group of size at least \(u!/C_\Pi^p\). In fact, if its distinct component types have multiplicities \(m_i\), there are \(u!/\prod m_i!\) different ordered lists of these types. The genus-bounded map code above bounds their number by \(C_\Pi^p\); independently permuting the identical components gives at least \(\prod m_i!\) automorphisms. Also \(|C(t)|\le e^p c!\) by the cycle multiplicity formula. Thus each shared colour pair gives the bound \(C_\Pi^p c!/(u!v!)\). If \(j\ge1\), dividing the factorial ratio by \((j-1)!\) gives a multinomial coefficient at most \(3^c\); when \(j=0\) the ratio is at most \(2^{c+1}\). The full fixed-group inventory with at least one such graph of cycle rank at most \(j\) is therefore at most
\[
                        C_\Pi^p\,\max(0,j-1)! .
\]
The formula includes disconnected individual link maps, any three generators of the natural symmetric group, and any closed orientable manifold group. It is exponential through \(j=O(p/\log(p+1))\). A uniform estimate on the conditional fibre when all six incidence graphs have larger rank would finish the count. The graph argument concerns a projection with two entire maps known. It does not charge a factorial merely for naming the vertices of either map.

### Every input can be encoded where all six pairwise estimates are factorial

For fixed \(\Pi\), the magnitude of each pairwise estimate itself satisfies the two-sided identity
\[
                  \log\frac{|C(t)|}{|U|\,|V|}=(j-1)\log p+O_\Pi(p).
\]
Indeed \(|C(t)|\ge c!/2^p\): ordering the multiset of cycle lengths yields a composition of \(p\), with at most \(2^p\) possible orders. The automorphism group of a \(u\)-component map with named colours and shores has size at most \(e^p u!\), because on each connected component the image of one black sheet determines a colour-preserving automorphism. Combine these inequalities with the bounds in the preceding paragraph and \(0\le m\log p-\log(m!)\le p\) for \(0\le m\le p\), from \(p^m/m!\le e^p\). In fact the number of double cosets before checking the other two links or the filled group is at least \(|C(t)|/(|U||V|)\), since no orbit of alignments uses more than \(|U||V|\) elements.

For the ordinary flag subdivision of any closed connected orientable \(n\)-tetrahedron input with \(v\) vertices, the six ranks \(j\), in order \(01,02,03,12,13,23\), are
\[
    n+1,\quad 4n-v+1,\quad 3n-v+1,\quad
                        3n-v+1,\quad 4n-v+1,\quad n+1.
\]
The components of the four missing-colour links number \(v,n+v,2n,n\) by simplex rank. The six common circuit counts are \(4n,6n,6n,4n,6n,2n+2v\), respectively. Subtract the counts of the two containing link maps and add one. An elementary melon on colour \(s\) creates a new common circuit for pair \(ij\) exactly when \(s\notin\{i,j\}\). Exactly one of the two containing maps then acquires one extra component, namely the one missing colour \(s\). The rank is consequently unchanged by every insertion in the prime encoding. A dual spanning tree gives \(v\le n+3\) by adjoining one parameter tetrahedron at a time, so for \(n\ge3\) the minimum of these six ranks is exactly \(n+1\). [Flag circuit counts](surface-routing-cost-for-the-full-mother-action.md) · [Prime insertions](prime-block-symmetric-monodromy-for-all-spheres.md)

Since \(p=\Theta(n)\), each of these six genuine pairs of link maps admits at least \(\exp(n\log p-O_\Pi(p))\) inequivalent raw alignments. This applies even when the input is a sphere and even when all four map types were extracted from that particular sphere. Thus testing two link maps at a time has a factorial ambiguity on a subclass into which every input embeds at linear cost. What is left for an exponential upper bound is the *joint* orbit intersection constrained by the return group; the six pairwise upper estimates do not bound it exponentially on this subclass.
