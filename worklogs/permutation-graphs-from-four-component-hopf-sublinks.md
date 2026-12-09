# Permutation graphs from four-component Hopf sublinks

For \(g\ge3\) there are \(\exp(g\log g-O(g))\) unoriented, unordered link types in \(S^3\) with \(g+1\) unknotted components in the family below. There are \(g\) positive Hopf fibres and one further unknot \(K\). All examples have the same sublink types, with multiplicity, through three components. Four-component sublink splitting detects the variation. The guaranteed ambient size is \(O(g\log(g+1))\) tetrahedra.

## Realization and detection

Take the inverse image \(V=D^2\times S^1\) of a disk in the base of the positive Hopf fibration. Over \(g\) points take their full fibres. Choose based positive meridians \(x_1,\ldots,x_g\) along a planar access tree, ordered so their product is the positive boundary word in the disk. Deleting punctures omits the corresponding factors. For a permutation \(\pi\), take a closed disk path \(\lambda_\pi\) tracing each meridian once, in that order. Add the circle

\[
 K(t)=(\lambda_\pi(t),\exp(-2\pi i t)).
\]

The second coordinate is a homeomorphism, so this graph stays embedded under any homotopy of its projection. Contracting the projection in the unpunctured disk gives an isotopy to a regular fibre and proves that \(K\) is unknotted. Free homotopies disjoint from retained punctures give isotopies in the complement of their fibres.

On \(\partial V\) let \(\mu\) be the positive meridian, \(f\) the positive Hopf fibre and \(\lambda_0\) the preferred longitude of the unknotted solid torus. Since two positive Hopf fibres link \(+1\), \(f=\lambda_0+\mu\). If the surviving word is cyclically the reference boundary word, isotope the projected loop to the positive outside boundary. Its graph has slope \(\mu-f=-\lambda_0\), bounding an exterior meridian disk. A ball about this disk splits \(K\) from the surviving fibres. This applies to any one or two fibres. In particular \(K\) is the unique component with zero linking number to every other component.

For a triple in reference order \(i,j,k\), agreement of cyclic orders gives splitting by the same exterior disk. For disagreement project the link complement of these three fibres to the three-punctured sphere, and put \(x=x_i,\ y=x_j,\ x_k=(xy)^{-1}\) in its free group. Up to conjugacy the reversed word projects to \(x(xy)^{-1}y=xy^{-1}x^{-1}y\ne1\). A split component has trivial class in that complement, so \(K\) does not split off. The fibres themselves cannot split from one another since their pairwise linking numbers are nonzero.

## Counting the unmarked links

Choose a stationary component \(o\). On the other \(g-1\) fibres draw an edge \(ij\) when the four-component sublink on \(K,o,i,j\) is nonsplit. Cutting the two cyclic orders just after \(o\) gives two linear orders that disagree on \(i,j\) exactly when \(ij\) is an edge. Thus every permutation graph on \(g-1\) vertices occurs. An unmarked link determines at most \(g\) distinct graph types as the pivot varies. The set \(\mathcal P_n\) of unlabelled permutation graphs satisfies \(\log|\mathcal P_n|\ge n\log n-O(n)\), so the number of link types is at least \(|\mathcal P_{g-1}|/g\). [Succinct Permutation Graphs, Theorem 2.4](https://link.springer.com/article/10.1007/s00453-022-01039-2)

## Independent words audit

The Hopf framing can be checked directly in complex coordinates. On a
boundary torus write \((z_1,z_2)=(c_1e^{i(\phi+\theta)},c_2e^{i\theta})\).
The exterior meridian keeps \(\phi+\theta\) constant, hence has slope
\((\phi,\theta)=(1,-1)\), exactly \(\mu-f\). A free homotopy of the
projected path is an isotopy of its degree-minus-one sections because the
fibre coordinate remains injective on the parameter circle. This proves
the stated split case without mistaking a null-homotopic knot for an
unknot. The nonzero free-group class proves the other case. Nonzero linking
among every pair of stationary components then makes the whole retained
four-component sublink nonsplit when K does not split off.

The pivot graph is intrinsic to an unmarked link, with only the g choices
of pivot. The cited Theorem 2.4 was independently checked: its set
\(\mathcal P_n\) is explicitly the set of UNLABELLED permutation graphs,
and the theorem gives \(n\log n-O(n)\), not merely the corresponding
labelled-graph bound. Thus the factorial unmarked-link conclusion passes.
This does not improve the presently stated geometric cost to
\(o(g\log g)\).

## An explicit subfamily and its ambient cost

After a pivot put k anchors in reference order, each followed by a private nonempty data block. In the varying order put all data in any interleaving preserving each internal block order, then the anchors in reverse. Temporarily designate the anchor set. Each anchor's number of data neighbours equals the sum of the sizes of its block and all later blocks, so the degrees order the anchors. The anchor neighbours of a datum identify its block. For data in different blocks their reference comparison is known, and the inversion edge tells their comparison in the varying order. These comparisons recover the word of block names: any two linear extensions differ by interchanging equal names at adjacent incomparable positions. For n data and block sizes d_i this gives n! divided by the product of d_i! records. Forgetting the pivot and anchor set loses at most g times binomial(g-1,k). Choosing block sizes of order log n gives exp((1-o(1))g log g) unmarked link types without a graph enumeration theorem.

Use a balanced plane binary tree of access paths ending in small puncture disks. Its regular neighbourhood, with the leaf disks installed, has a bounded-valence triangular disk chart of O(g) size. Each meridian uses O(log(g+1)) triangle passages. Perturb the traversals slightly inside their strips. The boundary trace of the thickened tree fixes their product order. In the product with the fibre circle, slice each triangle prism at passage events in that triangle and at three common fibre levels. Each wall takes the union of the cuts on its two sides. Extend vertical edge subdivisions from the bounded stars, install the moving segment in its prism slab, and attach collars for extra boundary subdivisions. The [adaptive prism mesh](../arc-presentation-knot-enrichment.md) charges O(g + total passages) cells. A spare outer collar keeps the moving path away from the outermost boundary; the complementary solid torus has the fixed Hopf framing. The product chart there has a meridian of the exterior of linear length; cut, cap, and cone to fill it at linear cost. This yields O(g log(g+1)) tetrahedra in the actual sphere.

A simplicial sphere with t tetrahedra has at most 2^(6t) edge subsets. A bounded derived subdivision handles generalized intermediate charts. A family of four-component splitting graphs of logarithmic cardinality omega(t) within budget t would therefore give a superexponential sphere count after size pigeonholing. Only the split/nonsplit answers and a bounded or polynomial choice of distinguished components are needed for this implication. The present mesh cost still has the same order as the entropy.
