# A four-entry matrix bound and the full amalgam homology count

Let A be a nonsingular square matrix of order s over any field, with at most four nonzero entries in every row. It has an invertible block-triangular submatrix of order at least alpha s, where
$$
\alpha=\frac{64}{191},
$$
and all diagonal blocks have order at most 64. Row and column orders may differ. The argument extends [the three-entry matrix lemma](bounded-block-three-entry-minors.md); it is independent of the field and of the sizes of the entries.

Consequently, for the two-triangle amalgam and return subgroup defined in [the subgroup dictionary](cubic-peripheral-amalgam.md),
$$
\#\{H\le\Lambda:[\Lambda:H]=6a,\ H\text{ torsion-free},\
 H_1(H/R_H;F)=0\}
\le C^a a^{127a/191}.
$$
The set includes all sphere subgroups, all numbers of cut-surface components and both orientation-character sectors. The parameter a is one sixth of the new subgroup index; this does not improve the original-size tetrahedron bound.

More generally, for 0 at most b at most a+1 the same constant gives
$$
\#\{H:[\Lambda:H]=6a,\ H\text{ torsion-free},\ b_1(H/R_H;F)\le b\}
\le C^a(a+1)^{(127a+64b)/191}.
$$
For a finite field of order q at least (a+1)^(64/191), this yields the evaluated reciprocal homology sum
$$
\sum_{\substack{H\le\Lambda\text{ torsion-free}\\[\Lambda:H]=6a}}
 |\operatorname{Hom}(H/R_H,(\mathbb F_q,+))|^{-1}
 \le C^a(a+1)^{127a/191}.
$$
This is a reciprocal for an abelian target. Its weight cannot distinguish a nonspherical integral homology sphere from a sphere.

## Removing small row sets

For a set R of rows let Gamma(R) be its nonzero columns. If 1 at most |R| at most 64 and u=|Gamma(R)| at most 3|R|−1, choose |R| columns giving an invertible block on R. This is possible by row independence. Discard the remaining columns of Gamma(R). The remaining s−u columns vanish on R and are independent on the remaining rows, so choose a nonsingular square residual restriction of order s−u. Put the selected block before any certificate in that restriction. The fraction retained is at least
$$
\frac{|R|}{u}\ge\frac{64}{191}=\alpha.
$$
Also remove any degree-one column with its unique row, leaving a nonsingular complementary square matrix. Its pivot can be placed after all residual pivots. Iterate these two operations. Their column counts telescope, so it remains to retain at least alpha of the terminal residual order s'. Every residual column has degree at least two.

## Separated incidence squares

The support graph is bipartite on rows and columns. Join two rows in an auxiliary graph when they share a column. Each component has more than 64 rows: a component of a nonsingular square support graph has equal row and column counts, and a smaller component would meet the removal condition.

Two distinct four-cycles in the bipartite support graph have row-graph distance greater than 61. Otherwise a shortest joining path, together with the two cycles, uses at most 64 rows (at most d+3 at distance d, and at most four if the cycles meet). The full incidence graph on these rows and all their neighbouring columns is connected and has cycle rank at least two. Since there are at most 4|R| edges,
$$
2\le4|R|-|R|-|\Gamma(R)|+1,
$$
forcing |Gamma(R)| at most 3|R|−1, contrary to termination.

Choose one representative row per four-cycle. Their balls of radius 30 in the row graph are disjoint and each contains at least 31 rows, since its connected component has more than 64 rows. At most 2s'/31 rows therefore lie on any four-cycle.

## Random priorities

Order rows by independent continuous priorities. Any row first at an incident column can choose such a column as its pivot. Chosen columns are distinct and vanish at all earlier chosen rows, giving a triangular nonsingular submatrix.

For a row on no incidence four-cycle, the competing rows at its distinct columns are disjoint. Given the chosen row's priority u, let its chance of beating the other d−1 rows in a column of degree d be u^(d−1). Pad a row of degree less than four with zero-success events. Conditional independence and the arithmetic–geometric mean inequality give a success probability at least the average, over the four slots, of 1−(1−u^(d−1))^4. Integrating and summing all incidences, a degree-d column contributes
$$
g_4(d)=\frac d4\left(\frac4d-\frac6{2d-1}+\frac4{3d-2}-\frac1{4d-3}\right)
=1-\frac{3d}{2(2d-1)}+\frac d{3d-2}-\frac d{4(4d-3)}.
$$
For d at least two this is increasing. Indeed
$$
g_4'(d)=\frac3{2(2d-1)^2}-\frac2{(3d-2)^2}+\frac3{4(4d-3)^2}>0,
$$
because even the first two terms have positive sum: 3(3d−2)^2−4(2d−1)^2=11d^2−20d+8 is positive for d at least two. Also g_4(2)=2/5.

Ignoring the excluded rows loses at most one per row. Thus some priority ordering gives at least
$$
\left(\frac25-\frac2{31}\right)s'=\frac{52}{155}s'
>\frac{64}{191}s'
$$
pivots. Together with the removals this proves the matrix theorem.

## Turning blocks into short total insertion paths

Let Y be a connected graph of maximum degree at most three, with cycle rank r. Suppose closed walks of total length L span its cycle space over F, and each edge occurs in at most four of those walks, counted with raw multiplicity. Choose a spanning tree. Restriction to the r cotree edges identifies the cycle space with F^r. Select r walks whose restricted circulations form an invertible matrix A, with cotree edges as rows. Its row weight is at most four.

Apply the theorem. Install the spanning tree and every cotree edge outside the chosen block-triangular minor. These use at most (1−alpha)r seed edges. Order blocks so that a selected walk column has no entries in the future blocks. In a current block of order j, invert its j by j restriction. For each current edge e this expresses a circulation whose only nonzero coefficient on the still uninstalled edges is that at e. Its remaining support lies in the installed graph, within the union of the block's j walks.

The endpoints of e lie in one connected component of this installed support. Otherwise the circulation has nonzero total flow across the cut of a component containing just one endpoint. Choose a path in that support, of length at most the sum L_B of those walk lengths. A loop needs length zero. Install the block's edges one by one. Each costs at most L_B+1 including the inserted edge, so the total charged length is at most
$$
64L+r.
$$
No bound on an individual walk length is needed. The [total-length decoder](dual-cycle-basis-length-count.md#encoding-unlabelled-gluings), with three ports per vertex and no affine face maps, counts these unlabelled graphs on v vertices by
$$
\exp(O(v+L+r))(v+1)^{(1-\alpha)r}.
$$
The basis, matrix and block certificate are witnesses, not additional labels to enumerate. The decoder records the resulting seeds and path-radius annotations and recovers the graph by a deterministic queue.

If the given walks instead have span of codimension at most b, select r−b independent columns and a nonsingular restriction to r−b cotree rows. The four-entry theorem now retains at least alpha(r−b) rows. Seed every other cotree edge and apply exactly the same block argument. The seed bound becomes (1−alpha)r+alpha b, with the same charged-length bound. Thus the argument needs only this rank estimate and includes nonzero first homology.

## The exact exponent for Lambda

For an actual torsion-free index-6a subgroup H of Lambda, the quotient Bass–Serre graph has v=2a vertices, 3a edges and r=a+1. Each p-cycle of width j gives a closed walk of length 2j. The widths total 6a. Every edge occurs exactly four times across all these walks: the 6a flags give the successive half-edge segments of the A- and B-moves, with the two flags on each C2 orbit supplying the two traversals in each direction after all segments are counted. Equivalently the curve-incidence edge has four adjacent surface-face sectors. Hence L=12a and every matrix row has weight at most four.

If H_1(H/R_H;F)=0, these return circulations span. The preceding decoder gives
$$
\boxed{\quad
\#\{H\le\Lambda:[\Lambda:H]=6a,\ H\text{ torsion-free},\
 H_1(H/R_H;F)=0\}
\le C^a a^{127a/191}.
\quad}
$$
To recover the action from its graph attach the fixed regular six-flag S3 model at each vertex, assign its three C2 orbits to the three incident edges, and choose one of the two equivariant identifications at every edge. These choices cost exponentially. A root flag recovers an actual subgroup. The polynomial contribution from r=a+1 also fits in the exponential factor.

This evaluates a restriction on the full new amalgam ensemble, rather than only its ambient free-subgroup recurrence. It uses the homology of the exact return quotient. It does not prove the desired exponential count under H=R_H.

For the general b estimate, the codimension of the return span is exactly b_1(H/R_H;F); use the rank variant with r=a+1. The additive constant 127/191 in the exponent is absorbed by C^a. For the reciprocal statement, the additive finite-field target has q to the power b_1 homomorphisms. Sum the bound for each exact Betti value 0 through a+1, multiplied by q to its negative. The factor ((a+1)^(64/191)/q)^b is at most one; the remaining a+2 terms are absorbed by the exponential constant.
