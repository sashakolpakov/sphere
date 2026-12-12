# Shared tests certify pairs of teeth with equal source classes

Divide the \(j=bg\) sources of the fixed-knot path family into \(g\) specified classes of size \(b\ge2\). Number the targets by the surviving directed trunk. A target has the class of its original matching partner, so the hidden target word \(w\) is balanced. Use the forward cuts that leave all the matching edges as teeth. The two variable contact slots at a tooth supply 224 readable states, independently at all \(j\) teeth. Their placement can depend on the input and their readout is in *target* order. The original source order can be lost completely. [Native forward-cut construction and verifier](verify_forward_path_cuts_in_knot_covers.py)

For \(g\to\infty\) and every such \(j\), one shared scheme certifies
\[
         r=(\log 224-o(1))\,j/\log g
\]
**disjoint pairs of target teeth with equal source class for every matching**. Neither the class nor either tooth's source number is required. The pairs can be read from the original degree-\((26m+4)\) sphere cover after unwelding, using zero additional modules. They can also be made actual disjoint marked paths between the corresponding target sites in a triangulated \(S^3\) of size \(O(m+j)\). The construction determines the pairs jointly. There is no per-tooth inscription of a source class, an address, or the name of a partner tooth.

## A finite library shared by all inputs of the same size

Partition the targets into consecutive windows of lengths between \(2g\) and \(4g\), merging a short last window into its predecessor. Distribute the \(r\) pairs among the windows proportionally to window length, using successive differences of the floors of cumulative quotas. In particular, when \(r=o(j)\), the prescribed number \(r_I\) is at most \(|I|/8\) for all sufficiently large \(g\). In each window take \(r_I\) uniformly random disjoint unordered pairs, one at a time without replacement. This distribution on tests depends only on \((j,g,r)\).

Fix **any** target colouring. When \(n\) sites remain in the current window with class counts \(n_a\), the probability that the next pair agrees is
\[
 \frac{\sum_a n_a(n_a-1)}{n(n-1)}\ \ge\ \frac{n-g}{g(n-1)}\ \ge\ \frac1{3g}.
\]
The second inequality follows from \(n\ge3|I|/4\ge3g/2\). This holds for every successful history, even when a window's own colouring is far from balanced. Thus each test passes with probability at least \((3g)^{-r}\). Taking \(K=\lceil(3g)^r(1+j\log g)\rceil\) independent tests leaves fewer than one of the at most \(g^j\) words uncovered in expectation. Take the lexicographically first list of \(K\) tests covering them. This is a definite finite algorithm given the three sizes. Constructing this common list has no asserted polynomial running time. No input-dependent parameters describing the list accompany a sphere.

Choose the first passing test for the input and write only its index in base 224 in the \(j\) paired contact slots, before cutting. Upon reading the slots from the sphere one can regenerate the list and recover all the particular true pairs. The permitted state assignment can be made before welding because the encoder knows which source meets each numerical target. For all sufficiently large \(g\), the nonnegative integer
\[
 r=\left\lfloor\frac{j\log224-\log(2(1+j\log g))}{\log(3g)}\right\rfloor
\]
satisfies \(K\le224^j\) and has the asserted asymptotics. The fixed-base flag argument costs at most \(24q\) readings per bare lifted table when the base triangulation has \(q\) tetrahedra. [Projection bound](positive-genus-sphere-covers-of-one-fixed-hyperbolic-knot.md)

The [native check](verify_shared_knot_class_tests.py) built two finite covers of the space of comparison tests. At eight sites, a 70-test library covers all 2,795 words up to renaming of four classes. With two four-site windows and two classes, a 12-test library covers all 128 words. In each case the tests certify two disjoint pairs. Twenty-four independently relabelled native weld–unweld trials recovered the chosen library index and both correct pairs.

The leading constant is optimal for a common index with \(224^j\) possibilities and an always-correct output of \(r=o(j)\) disjoint pairs. Fix one such test and give the assignment uniformly random balanced classes. At any step the conditional probability of a correct pair is at most \((b-1)/(j-2r-1)\le2/g\) for large \(j\). This bound holds even after the labels at the previously exposed endpoints are specified. Thus the proportion covered by a test is at most \((2/g)^r\). Covering all balanced words requires \(224^j(2/g)^r\ge1\). The recovered equality data have order \(j\) logarithmic multiplicity at this baseline. For example, when \(\log g\asymp\sqrt{\log j}\) the guarantee concerns order \(j/\sqrt{\log j}\) true disjoint comparisons; the two previously unknown sources in a comparison are never given names.

## Placing the comparisons beside the actual trunk

In the unit-twist sheet model for the resulting tree take a track parallel to the target backbone, with one short side spur reaching each tooth at its target module. Use separate intervals of this track for the disjoint windows. Each resulting bounded-valence tree has a regular neighbourhood which is a ball. Its boundary encounters the private spurs in target order on a contour arc, using fixed charts in the corresponding modules. The old marked target trunk and its teeth stay outside the interior of the ball. This is the one-bank version of the [material return-ball construction](longitudinal-surgery-with-a-different-return-matching.md#a-single-ball-beside-both-protected-banks). It costs \(O(m+j)\) over the whole comb.

In the ball for a window with \(W\) sites, isolate the \(2r_I\) chosen tips in their boundary order using a collar of size \(O(W)\). Mark the first and second end of each pair by their numerical order. A stable binary partition within the active tips puts first ends together and second ends together. A binary permutation port on the \(r_I\) ends of each kind joins the prescribed pairs, using \(O(r_I\log(2+r_I))\) tetrahedra, including the standard terminal disks and outer chart. Glue back to the same triangulated frontier, extending each strand along its private spur. This is a relative ball replacement. The sphere now carries all the certified equalities as disjoint paths touching the actual teeth, with a bounded number of simplex roles. In total the size is \(O(m+j+r\log(2+g))\), which is \(O(m+j)\) at the stated baseline. [Disk port conventions](matching-conjugator-cost.md)

## A gain can come from inaccurate, unnamed comparisons

A new sphere construction need only produce a **test graph** on the target teeth. Its edges need not be material strands. For example a fixed number of group words acting on readable sites can supply the graph, provided both ends refer to the same intrinsic target numbering. Let it have at most \(Dj\) candidate edges for a fixed \(D\). A test may assert equality or, more generally, \(w_v=\sigma_e(w_u)\) for a permutation of the class alphabet determined by the output. The permutations may differ from edge to edge. The decoder can be completely unable to tell which tests are true.

Suppose that on a proportion at least \(e^{-A j}\) of all original matchings, the true tests contain a forest with \(s\) edges. Assume that the corresponding sphere uses at most \(N\) tetrahedra and its marked readings have multiplicity at most \(e^{A'N}\) per bare table. A fixed forest and its edge permutations allow at most \(g^{j-s}\) assignments, by freely selecting one value at each root and propagating. There are at most \(2^{Dj}\) choices of the forest edge mask. There are at least \(e^{-j}g^j\) balanced assignments, by \(j!/(b!)^g\ge (j/e)^j/b^j\), and all have equally many underlying contact matchings. Consequently
\[
       \log\!\left(\sum_{n\le N} S_n\right)
          \ \ge\ s\log g -(1+A+D\log 2)j-A'N.
\]
This permits unbounded error rates, no named representative at any site, and predicted differences in place of identical labels. A family with \(s\log g/(j+N)\to\infty\) suffices; a surplus of order \(N\log^*N\) gives that logarithmic growth along the corresponding size bounds. In the bounded-outdegree case there is a physical way to confirm the tests: with at most seven canonically ordered tests leaving a tooth, the seven truth bits fit in its 224 native states. This assumes an independently decoded test graph, or one insensitive to these reserved states, so choosing its confirmations does not change the questions. The shared scheme above reaches the linear-information baseline on every input. A sufficiently stronger material predictor to exceed it has not been constructed here.
