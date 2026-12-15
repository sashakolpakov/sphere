# Fifteen crossing choices over one seven-site sphere

Fix the old rotations
\[
 R=(0,2,1,6,5,4,3),\qquad V=(1,3,2,0,6,5,4)
\]
in zero-based image-list notation. The old registration is \(A\). On two copies of the sites, \(R'=(R,1)\), \(V'\) sends an old \(i\) to a new \(i\) and a new \(i\) to the old \(Vi\), and \(T'=(A,B)\). The resulting triangulation has 28 tetrahedra. Let \(c(P)\) count permutation cycles, including fixed points, and put
\[
  \delta_D(B)=\tfrac12(7+c(D)-c(B)-c(BD)),\qquad C=R^{-1}V .
\]
Each support triple has precisely one orientation \(B\) with \(\delta_C(B)=1\), the crossing orientation. The other orientation has defect zero. We range over all \(A\) for which the one-block registration gives a sphere and its white shore is a tree. The doubled white shore remains a tree for arbitrary \(B\). [Two-block construction and unshifted defect](crossing-sphere-transport-on-the-second-block.md)

Of 5,040 possible \(A\), 1,728 give a white tree and 526 of these give a sphere. Among the \(526\cdot35=18{,}410\) designated crossing children, 824 are spheres, over 250 different parents. The maximum over one parent is **15 of 35**, attained exactly at
\[
 (0,3,6,1,5,4,2),\qquad (0,6,3,2,4,5,1).
\]
For either parent, there is one winning triple for each choice of a site in \(\{0,1,3\}\) and an unordered pair among \(24,25,26,45,56\). These 15 children have 15 distinct unoriented isomorphism signatures for each fixed parent.

Two additional orders are \(D_1=AV\) and \(D_2=R^{-1}AV\). Among the 824 winners, the two shifted defects have the following distribution.

| \((\delta_{D_1},\delta_{D_2})\) | Sphere children |
|---|---:|
| \((0,0)\) | 62 |
| \((0,1)\) | 188 |
| \((1,0)\) | 188 |
| \((0,2)\) | 20 |
| \((2,0)\) | 20 |
| \((1,1)\) | 346 |

Eighty of the 526 parents give at least one sphere with both shifted defects positive. The maximum is **12 per parent**, attained by \(A=(3\ 6)\) and \(A=(1\ 2)(4\ 5)\) in cycle notation. Their 12 supports form the full Cartesian product
\[
                   \{0,1,3\}\times\{2,5\}\times\{4,6\}.
\]
For each of these parents the 12 children have distinct unoriented isomorphism signatures.

## A three-cycle lemma

Let \(R\) be any involution on \(n\) old sites, with \(R,V\) defining a black shore tree. Form \(A\) from any subset of the disjoint transpositions of \(R\). In the double above, take \(B\) to be a three-cycle supported on \(X\). Suppose the first returns of \(D_1=AV\) and \(D_2=R^{-1}AV\) to \(X\) are **different transpositions**. Then both orientations of \(B\) give spheres. Each gives \(\delta_{D_1}=\delta_{D_2}=1\), using \(n\) in the defect formula.

Indeed, use the four positive cycle-word families of \(T',T'V',T'R'^{-1},T'V'R'^{-1}\). Each old generator is a singleton in the first or the third family, because \(A\) and \(AR^{-1}\) have disjoint supports. After deleting these letters the two block-preserving families give the words of \(B\). The alternating families give the words of \(BD_1\) and \(BD_2\) by reading the two-step returns on the new block. [Four-family presentation and sphere criterion](positive-cycle-presentations-on-tree-shore-maps.md)

Singletons of \(B\) kill every new letter outside \(X\). Reading a remaining \(BD_i\)-word on \(X\) multiplies \(B|_X\) by the first return of \(D_i\) there, since \(B\) fixes the complement. Multiplying a three-cycle on three sites by two different transpositions gives two different transpositions, each with a distinct fixed point. Their singleton relations kill two letters. The \(B\)-word kills the third. For the defects, before and after left multiplication by \(B\), the restricted \(D_i\) and \(BD_i\) each have two cycles on \(X\). All other cycles avoid \(X\). Thus \(c(D_i)=c(BD_i)\), giving defect one.

For \(A=(3\ 6)\) the cycles of \(D_1\) are \((0\ 1\ 6\ 4\ 3),(2),(5)\). Those of \(D_2\) are \((0\ 2\ 1\ 3),(4\ 6\ 5)\). Each triple in the displayed Cartesian product satisfies the lemma, which certifies all 12 crossing spheres directly from their permutations.

## Simultaneous disjoint crossings

There are 70 unordered disjoint pairs of crossing three-cycles on this fixed seven-site parent template. Among all \(526\cdot70=36{,}820\) products, **none give a sphere**. This includes 136 products where both factors individually succeed over the same \(A\), all of which have \(\delta_C=2\). Across all products 36,730 have both shifted defects positive.

The verifier enumerates the permutations and uses singleton elimination, mod-two homology and length-two Tietze elimination in the four-family presentation, followed by Regina recognition on unresolved tables. It checks all 35 crossing children natively at each maximizer and computes the uncoloured isomorphism signatures there. [Reproduce the census](census_crossing_triples_above_seven_sites.py)
