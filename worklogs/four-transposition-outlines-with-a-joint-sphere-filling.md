# Four transposition outlines with a joint sphere filling

In a sphere on 8,538 tetrahedra, four pairwise disjoint twelve-edge circles have a signed linking matrix that distinguishes all six pairwise comparisons of the permutation 2413. Simultaneous integer surgery on the four circles, with coefficients \(0,0,0,-1\) in the meridian conventions below, also gives a sphere. The [Regina verifier](verify_four_transposition_outline_fillings.py) checks both closed fundamental groups and the peripheral words.

## The four circles

Use the width-17 alternating stock of the [crossing-ear construction](crossing-ear-matchings-with-a-geometric-cost.md). On the A–C rows interleave the eight low heights \(3,1,4,2,6,8,5,7\) with the increasing high heights \(9,\ldots,17\), starting and ending high. Each intervening B–D write uses the increasing B and D orders. For A–C event \(r\) with height \(h\), the source and target left guard positions are \(3(16-r)\) and \(3(51-h)\). The two guards of an ear with left guard \(x\) have positions \(x,x+2\).

Number the first eight high–low pairs from zero. Connect each low source right guard to the preceding high source left guard along their common rim edge. On the target side, pair the high right guards in chronological order with the low left guards in increasing numerical position. These eight nested connectors are edges of the original ear disk. Triangulate its remaining polygons before coning at the poles. Traversing a switched ear from its source guard to its target guard through its matched tip now takes two edges.

Alternating these source and target connectors with passages through the ears gives four circuits. The induced permutation on the eight names is \((0\,5)(1\,7)(2\,4)(3\,6)\). For each transposition \(a,b\) with \(a<4\), its circle runs through low \(a\) from source to target, high \(b\) from target to source, low \(b\) from source to target and high \(a\) from target to source. The 48 vertices are distinct, and the verifier obtains a unique physical edge for each listed side. The construction defers the ordinary rear caps of these sixteen A–C ears. The finished marked edge still reads all 34 chronological tip pairs.

## The peripheral check

The dual graph of the tetrahedra has one generator per edge outside a maximal tree. A dual face gives the relation read around the corresponding primal edge. Omitting the dual faces of the 48 circle edges computes the complement group. Indeed the complement of a regular neighbourhood of this edge link retracts to the dual blocks of simplices outside the link, and the higher-dimensional blocks do not change the group.

For each component, the omitted relation around its first edge gives its based meridian. To obtain a longitude, choose an incident tetrahedron for each directed edge of the circle. At each knot vertex connect consecutive choices in the dual graph of its vertex link. These steps describe a small parallel copy of the curve, with a framing that can depend on the choices. Its self coefficient in the abelianised meridian basis is removed to obtain the preferred longitude. The meridian and push-off start in the same tetrahedron. All Tietze eliminations carry the based peripheral words with them.

In the orientation conventions of the verifier, the off-diagonal entries are

| Source name | 0 | 1 | 2 | 3 |
| --- | ---: | ---: | ---: | ---: |
| 0 | — | −1 | −2 | −1 |
| 1 | −1 | — | −2 | −2 |
| 2 | −2 | −2 | — | −1 |
| 3 | −1 | −2 | −1 | — |

The mod-two value is one precisely when the two transpositions interleave. For this bipartite stock, the order on the four smaller names is fixed, so these six comparisons recover the order on their four partners.

For a general bipartite matching, the graph of interleaving pairs is the complement of the inversion graph of its partner permutation. The all-width mod-two calculation makes even the unlabelled linking graph an archive with factorially many possibilities on simple permutations. Their inversion graphs are prime, and a prime permutation graph has at most four permutation representations up to relabelling its vertices. The number of simple permutations of length \(n\) is asymptotic to \(n!/e^2\). [All-width linking calculation](interlacement-of-transposition-outlines-in-all-widths.md), [prime permutation representations, Proposition 5.2](https://repository.derby.ac.uk/download/f1b6316075ec53c09b11973298f86bc6698b5f6216dd90d23210a17eaf9da015/280334/Korpelainen_2015_Well-quasi-order_permuration_graphs_omitting_path_and_clique.pdf), [simple permutation enumeration, Theorem 2.1](https://oro.open.ac.uk/23475/1/simples-survey.pdf)

The four meridians give an integral basis of the abelianisation. Adjoining them as relations reduces the complement presentation to the trivial group, verifying the original sphere. Adjoining the four preferred longitudes, with one negative meridian added on the last torus, also reduces the presentation to the trivial group. Each slope is primitive. The two fillings are closed, connected, orientable three-manifolds and the Poincaré theorem gives the sphere in each case.

This verifies a joint filling in a nonseparable permutation example. The tetrahedron count refers to the original chronological table. A uniform size bound for the fillings and an economical terminal triangulation retaining a labelled archive remain open.
