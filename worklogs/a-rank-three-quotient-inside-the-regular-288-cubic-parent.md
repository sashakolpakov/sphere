# A free rank-three quotient inside the regular 288-sheet cubic action

Put \(G=C_3*C_3=\langle P,Q\mid P^3=Q^3=1\rangle\), \(w=[P,Q]\), and \(J=\langle\!\langle w^2\rangle\!\rangle_G\). The [regular-parent calculation](one-and-two-exceptional-rectangles-in-the-cubic-mother.md) gives \([G:J]=288\). The free group \(J\) has rank 97. Its peripheral list consists of the 144 based first returns of \(w\), one for each two-cycle on \(G/J\).

**Fixed quotient.** One specified sublist of 128 peripheral rows normally generates the kernel of an epimorphism \(\phi:J\to F(x_1,x_2,x_3)\). Put \(x_0=1\). The images of the other 16 rows, up to conjugacy and inversion, are exactly \(x_i^{-1}x_j\) for \(0\le i<j\le3\). Pairs \(01,23\) occur four times each and the other four pairs occur twice each.

For an arbitrary transitive \(F_3\)-action on \(n\) sites, pull it back by \(\phi\). The resulting cover of the named regular parent passes precisely when the six first-return families \(x_i^{-1}x_j\) normally generate the original point stabilizer. The pullback preserves distinct simultaneous-conjugacy classes at exactly the same relative degree \(n\). This holds because each filled kernel row fixes every fibre site and all its based lifts are available, after which the presentations are identical. Surjectivity of \(\phi\) also gives injectivity on conjugacy classes of fibre actions.

Let \(D(n)\) count passing index-\(n\) subgroups of \(J\) up to \(J\)-conjugacy. For the ordinary sphere count \(S(N)\),
\[
                 S(N)\le D(12N), \qquad D(n)\le165888\,S(6912n).
\]
Indeed the ordinary [flag construction](pure-triple-origamis-encode-sphere-triangulations.md) gives a recoverable four-colour bipartite diagram on \(12N\) sites per shore. Its six comparison families are exactly the ones above. For the second inequality, forgetting the projection of the \(288n\)-coset action to the parent loses at most 288 readings. The [pure-mother transfer](the-nine-square-return-test-in-covers-of-k33.md) costs 24 tetrahedra per coset with at most 576 readings. In particular, the entire sphere growth question is retained by lifts of a single regular passing action. For \(n>1\) the lifted actions are nonregular as \(G\)-actions by the classification of regular passing actions. Among the index-\(n\) passing subgroups of \(J\), at most \(\tau(n)^{144}\) are normal in \(J\), where \(\tau\) is the divisor function. For a normal subgroup the periods of the 144 peripheral representatives divide \(n\); the normal closures in \(J\) of the corresponding powers then specify the subgroup, since all their \(J\)-conjugates are exactly the based returns up to conjugacy in that subgroup.

## The coset substitution

Take a bipartite four-colour diagram with matching involutions \(s_0,\ldots,s_3\) on its full flag set \(\mathcal F\). Replace it by \(\mathcal F\times\{0,1\}^3\). Three new colours flip the individual bits \(c=(\alpha,\beta,\epsilon)\). The fourth is
\[
                U(f,c)=(s_{j(c)}f,c),\qquad
                j(c)=
                \begin{cases}
                   \alpha,&\epsilon=1,\\
                   2+\beta,&\epsilon=0 .
                \end{cases}
\]
The new shore is the old shore plus the parity of the bits modulo two. The four fibres of \(j\) in each cube are disjoint edges, called dimers below. After contracting them, the resulting cube graph has underlying simple graph \(K_4\), with an extra copy on pairs \(01,23\). The two \(\epsilon\)-layers give these parallel pairs. Crossing between layers realizes each of the other four pairs once.

Every two-colour circuit in the new diagram has even half-width. Two distinct bit flips commute and give half-width two. The product of \(U\) and one bit flip changes that bit, so each of its periods is even as well.

Use the [two Klein actions](seven-involutive-squares-in-the-cubic-mother.md) on edge sites to turn this into a normalized \(K_{3,3}\)-cover with four matching permutations \(a,b,c,d\). At each black flag \(a,b\) switch edge colour by XOR 2 and XOR 3, respectively, and \(c,d\) make the same switches at white flags. Six rectangles have fixed-point-free involution monodromy. The three others traverse precisely the six two-colour systems of the new diagram, with opposite starting parities duplicating each circuit. After the six Klein families are imposed, the group is the ordinary graph group of the diagram, by contraction of its Klein factor orbits.

Use as the old base the dipole with one black flag and one white flag, joined by all four colours. It gives 16 new flags, 32 edge sites, and hence 288 cubic cosets. Every two-colour circuit upstairs has half-width two on this base: along the \(U\)-step the old dipole exchanges its two flags independently of \(j(c)\). The full filling passes by the contraction below, since the six comparisons fill the dipole graph group. The uniform-period classification now identifies this particular base with \(G/J\). All larger packet substitutions are its literal graph covers, with fibre degree equal to the old number of flags on one shore.

## Which 128 peripheral rows to use

The six Klein rectangles of the dipole base each have 16 two-cycles on the 32 edge sites. Impose these 96 rows. The resulting group is the graph group of the two cube packets with eight \(U\)-edges between them. Its rank is \(32-16+1=17\).

Among the other three rectangles choose all traces of the squares internal to the two cubes. These are six faces per cube, duplicated in the edge-site reading, for 24 more rows. The square boundaries normally generate the graph group of a cube, since the squares fill its boundary sphere. Thus these relations contract each cube packet to one vertex. Eight parallel directed old-colour edges remain between the two vertices.

A bit flip along a dimer joins two bit sites of the same old colour \(j\). Its circuit with \(U\) equates the corresponding parallel \(U\)-edges. There is one such base circuit for each of the four dimers and two edge-site readings for each, adding eight rows. The resulting graph is the old four-edge dipole, with free group of rank three. This computes the quotient by the stated \(96+24+8=128\) rows, including its full kernel.

For every other cube edge connecting different classes \(i,j\), the \(U\)-and-bit-flip circuit now traverses the old \(i\)-edge and comes back on the old \(j\)-edge. Choose old edge zero as tree. The word is \(x_i^{-1}x_j\) up to basing and inversion. Counting the eight edges between different dimers and their two edge-site readings gives precisely the claimed multiplicities. This also proves the full dipole filling used above and identifies the monodromy of arbitrary covers of the quotient.

The [word verifier](verify_regular_cubic_parent_quotient.py) traces the four normalized edge-site permutations with signed voltages in \(F_3\). It checks transitivity on all 32 sites, every native rectangle period, and the complete multiplicity table by free cyclic reduction. The quotient-by-kernel assertion uses the explicit contractions, independently of the word check.
