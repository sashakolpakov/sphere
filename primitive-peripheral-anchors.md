# Primitive edge meridians before abelianization

Fix a dual spanning tree in a generalized connected orientable closed 3-manifold triangulation with \(N\) tetrahedra. The remaining \(r=N+1\) paired faces give generators of the free group \(F_r\). Each primal edge gives its cyclic meridian word, with one letter each time its circuit meets a face outside the tree. Every generator occurs three times in the complete family, counting signs and multiplicities. The words are cyclically reduced: cutting open at the nontree face pairings produces a stacked ball with simplicial boundary; an inverse-letter cancellation would give two successive crossings linked by a boundary edge with the same signed boundary triangle on both sides. Equivalently, its Whitehead graph would have a loop, while that graph is the dual graph of the stacked boundary. This argument uses all edge words, for any number of primal vertices. [Stacked-ball word construction](sphere-whitehead-presentations.md)

Say that a set of these peripheral conjugacy classes is **primitive** if one can choose representatives which together belong to a free basis. Suppose its words can be ordered \(R_1,\ldots,R_m\) with distinct pivot generators \(x_i\) such that \(x_i\) occurs exactly once in \(R_i\), counting raw letters of either sign, and never in a later \(R_j\). Then the set is primitive. The substitution replacing \(x_i\) by \(u x_i^{\pm1}v\) with \(u,v\) words in the other generators is invertible while fixing all those generators. Apply this first to \(R_1\). The remaining words belong to the free factor on the other generators, where the same argument applies inductively. In particular
\[
       F_r/\langle\!\langle R_1,\ldots,R_m\rangle\!\rangle\simeq F_{r-m}.
\]
Thus exactly \(|Q|^{r-m}\) homomorphisms to any finite group \(Q\) kill these meridians. In a fixed connected flag action, multiply by \(|Q|^{12N-1}\) for the associated wreath lifts. The remaining primal edges still impose all the other manifold relations.

The native half-rank theorem gives at least \(\lceil r/2\rceil\) raw triangular edge meridians in every nonsingular maximal binary minor on a mod-two homology sphere, including repeated face sides. For arbitrary \(d=b_1(M;\mathbb F_2)\) its bound is \(\max(0,\lceil(r-4d)/2\rceil)\). The earlier one-third construction below also gives the independent five-level elimination with 96 residual intersections per surviving dual disk. [Native half theorem](native-half-primitive-elimination.md) · [Five-level construction](bounded-primitive-elimination.md)

## A native one-third bound for the binary homology-sphere class

**Theorem.** Set \(d=b_1(M;\mathbb F_2)\), \(h=r-d\). From every nonsingular binary \(h\)-by-\(h\) minor one can choose at least \(\max(0,\lceil(h-3d)/3\rceil)\) columns giving a primitive system by the raw occurrence criterion. In particular every nonsingular maximal minor on every mod-two homology sphere gives at least \(\lceil r/3\rceil\) such meridians, including the unimodular maximal minors on integral homology spheres. [Integral minors and primal spanning trees](homology-projector-estimates.md#a-positive-determinant)

The full bipartite raw incidence graph between the \(r\) nontree face pairs and all primal edges is connected. It is obtained from the triangle–edge incidence graph of the stacked ball boundary by identifying triangles in pairs, identifying boundary edges by final primal edge, and discarding duplicate incidences. In particular, if a face pair uses all its occurrences on one edge, that edge must also meet another face pair: otherwise the two nodes would be an entire component, whereas \(r=N+1\ge2\).

Match the rows to columns of the chosen minor by a nonzero determinant term modulo two. A matched pair has one or three raw occurrences. Suppose \(b\) are triples. Each such row has all its occurrences on its own column; other triple columns never meet it. There are \(n=h-b\) surviving rows, each with its primary matched column in which its generator occurs exactly once. Classify the triple columns by their numbers of other raw occurrences among these \(n\) rows. Write \(b_0,b_1,b_2\) for the numbers with zero, exactly one, or at least two. By full graph connectivity each \(b_0\) column meets an omitted row, so \(b_0\le3d\).

Use all \(n\) primary columns and all \(b_1\) triple columns as candidates. Assign each primary column to its matched row and each \(b_1\) column to its unique surviving incident row. Each surviving row \(i\) owns \(1+p_i\) columns on which it gives a raw singleton, and the ownership sets are disjoint. Let \(t_i\) count *all* different candidate columns appearing on the row, including incidences that vanish in the binary matrix. Then
\[
  1\le t_i\le3,\qquad \sum_i p_i=b_1,\qquad \sum_i t_i\le3n-2b_2 ,
\]
since the discarded \(b_2\) columns consume at least \(2b_2\) occurrences in those rows.

Order the candidates uniformly at random. A row succeeds if its last incident candidate is in its own pool, and retains that column. Its success probability is \((1+p_i)/t_i\). For \(t_i=1,2,3\) one has \(1/t_i\ge(5-t_i)/6\) and \(p_i/t_i\ge p_i/3\). Some order therefore gives at least
\[
 \sum_i\frac{1+p_i}{t_i}\ge\frac{5n-\sum_i t_i}{6}+\frac{b_1}{3}
    \ge\frac{n+b_2+b_1}{3}
    =\frac{h-b_0}{3}\ge\frac{h-3d}{3}
\]
successful rows. Their columns are distinct. In increasing order each corresponding pivot occurs once in its own word and never in a later selected word. The raw triangular criterion proves the theorem, including when all sums are empty. A specified binary anchor can still fail, as the next example shows.

## A trefoil group left by one binary pivot on a one-tetrahedron sphere

Label one tetrahedron's faces by their opposite vertices \(0,1,2,3\). Identify face 0 to face 1 by the permutation \((0\,1\,2\,3)\), and face 2 to face 3 by \((2\,3)\). Both maps reverse boundary orientation. All four vertices are identified. There are two primal edges: \(01\) by itself and the class of \(12,23,30,13,02\). The connected orientable vertex link has four corner triangles, six edges and four vertices (two ends per primal edge), hence is a sphere.

Label the faces \(x,x^{-1},y,y^{-1}\) in order. The two edge-meridian words, up to cyclic shifts, inversions and orientation of the generators, are
\[
           R=x^2 y x^{-1}y,\qquad y .
\]
For a direct check, a turn between successive letters \(u,v\) uses the boundary edge between faces \(u^{-1},v\). The six turns of these two words give exactly the six edges of \(K_4\), the boundary dual. At an \(x\) crossing the three side-neighbour labels of face \(x\) are mapped by \(x^{-1}\mapsto y,\ y\mapsto y^{-1},\ y^{-1}\mapsto x\). At a \(y\) crossing the labels \(x,x^{-1}\) are fixed and \(y^{-1}\mapsto y\). These are exactly the two affine face bijections above. The full presentation is trivial, since \(y=1\) forces \(x=1\); by Poincaré the closed manifold is \(S^3\).

The integral meridian matrix has columns \((1,2)^{\mathsf T},(0,1)^{\mathsf T}\) and becomes the identity modulo two. Thus the singleton \(\{R\}\) is admissible for the binary test. But with \(z=yx^{-1}\), the word \(R=x^2z^2x\) is cyclically \(x^3z^2\). Killing \(R\) alone gives the trefoil group \(\langle x,z\mid x^3z^2=1\rangle\). It maps onto \(S_3\) by sending \(x\) to a 3-cycle and \(z\) to a transposition, ruling out a free rank-one quotient. Indeed it has twelve homomorphisms to \(S_3\): \(x\) can be the identity or either 3-cycle while \(z\) can be the identity or any transposition. A transposition for \(x\) is impossible since \(z^2\) is even. A free rank-one group has only six such homomorphisms. Thus raw-letter information is necessary even for a single anchor on a genuine sphere. The algebraic two-row test also includes this singleton pivot. [Classical trefoil group presentation](https://friedl.app.uni-regensburg.de/2018_algebraic-topology-iv.pdf#page=539)

The pair \((R,y)\) on this sphere is itself a unimodular two-row system. It normally generates \(F_2\) but cannot be a free basis since \(R\) is nonprimitive. For a two-row pivot with **no available singleton** take a second one-tetrahedron gluing. Keep face \(0\to1\) as before and glue face \(2\to3\) by \((0\,2\,3\,1)\). Its two words are \(x^2y\) and \(xy^{-2}\). Their six Whitehead turns again give the six distinct edges of \(K_4\); the \(x\)-crossings give the same side map as before and the \(y\)-crossings give \(x^{-1}\mapsto x,\ y^{-1}\mapsto x^{-1},\ x\mapsto y\). Both face maps are odd, there is one vertex and two edges, and the connected orientable vertex link has Euler characteristic two. This genuine closed 3-manifold has group \(C_5\) by its presentation, so it is a mod-three homology sphere. Its matrix
\[
       \begin{pmatrix}2&1\\1&-2\end{pmatrix}
\]
is nonsingular modulo three with all four entries nonzero. Killing these two meridians leaves \(C_5\), while two simultaneous primitive meridians in rank two would leave the trivial group. This checks the local two-row implication directly; the half-rank return statistic at \(r=2\) uses only one anchor.

## Distinct side edges and a generator bound

Suppose \(b\) of the nontree faces have a repeated primal edge among their three sides. Discard their rows. For \(t=\dim H_1(M;\mathbb F_2)\), the remaining binary matrix has rank at least \(h=\max(0,r-t-b)\). Choose a nonsingular \(h\)-row, \(h\)-column minor. The [singleton half-rank lemma in characteristic two](anchored-half-rank.md) gives at least \(\lceil h/2\rceil\) singleton-peelable columns in it. Each witnessing row has at most one raw occurrence in any original column, so its binary support is the precise physical support. The resulting raw triangular subsystem is primitive in \(F_r\). In particular the ordinary generator number satisfies
\[
             d(\pi_1 M)\le r-\lceil h/2\rceil .
\]
When all nontree triangular faces have distinct side edges, this gives \(d(\pi_1 M)\le\lfloor(r+t)/2\rfloor\) and every nonsingular binary maximal minor, when one exists, contains a primitive subsystem of size \(\lceil r/2\rceil\).

The first barycentric subdivision of any generalized face pairing has distinctly ranked vertices on every triangular face, hence three distinct primal edges there. It multiplies the number of tetrahedra by 24 and preserves the underlying manifold. The dimension ranks on the subdivided vertices admit at most 24 choices for a connected source: once fixed on one tetrahedron they propagate across every face. With the ranks, the original flags, tetrahedra and attaching maps are recovered from the corresponding chamber adjacencies. Thus the distinct-edge result also applies to a uniformly recoverable subdivision model. This size change preserves an exponential-growth question but changes any coefficient normalized by the original tetrahedron number.

Identifying a free quotient after imposing only the primitive meridians leaves a group presentation for \(\pi_1M\) on fewer generators. Sphere recognition still requires the remaining relators to normally generate that free group. The unconstrained free-group homomorphism count on the partial quotient supplies no estimate for the number of triangulations satisfying this final requirement.

## Zero-return marginal for nonabelian finite targets

Take \(m=\lceil r/2\rceil\) and \(k=\lfloor r/2\rfloor\). The earlier choice \(m=\lceil r/3\rceil,\ k=r-m\) also satisfies the same argument. For each actual free index-\(12N\) subgroup use a fixed based dual tree, and let \(A^{\rm raw}_m(H)\) count \(m\)-subsets satisfying the raw triangular test. Count each subset once regardless of elimination order. Then
\[
     \sum_H A^{\rm raw}_m(H)=N^k\exp(O(N)).
\]
For the upper bound each raw triangular set is binary-singleton-peelable, since its raw singleton stays nonzero and absent letters stay zero after binary reduction. The parity-path encoding attaches \(k\) initial face pairs at cost \(C^N N^k\), then finishes exponentially. The code holds for any specified \(m\), using the number \(k=r-m\) of initial pairs. The leaf-tetrahedron lower construction applies for \(m\le\lceil r/2\rceil\), with its \(m\) meridians actual single dual-loop generators for every dual tree. Its remaining \(2k\) faces give the matching lower bound since \(k\) is a fixed positive fraction of \(N\). [Upper code and lower construction](zero-anchor-marginal.md)

For a uniform connected projected action followed by a uniform wreath lift to \(Q\wr S_{12N}\), with **any finite group** \(Q\), let \(Z^{\rm raw}_m\) count these sets whose returns are all the identity. For each fixed raw triangular set \(J\), the quotient \(H/\langle\!\langle J\rangle\!\rangle\) is isomorphic to \(F_k\). Exactly \(|Q|^k\) of the \(|Q|^r\) based homomorphisms kill its meridians. Path trivializations preserve whether a return is the identity, so its zero-return probability is exactly \(|Q|^{-m}\). With \(f_N\) the number of actual subgroups,
\[
  \mathbb E Z^{\rm raw}_m= |Q|^{-m}f_N^{-1}\sum_H A^{\rm raw}_m(H)
                      = |Q|^{-m}N^{-m}\exp(O(N)),
\]
with exponential factors uniform in \(Q\). Conditional on the marked subgroup and set, the remaining based homomorphism is uniform on the free rank-\(k\) quotient. Every mod-two homology sphere admits such a mark at the half-rank size. The lower family also contains projected actions with other vertex links. Deciding whether the remaining edge words normally generate the residual free group, and counting the projected actions where they do, requires an additional estimate. [Native half theorem](native-half-primitive-elimination.md) · [Waldhausen good systems and genus bounds](meridian-heegaard-genus.md)
