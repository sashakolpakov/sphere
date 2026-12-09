# A primitive sphere graph in every cyclic degree

There is a fixed twenty-tetrahedron coloured \(S^3\) with an embedded four-edge unknot \(K\) such that its cyclic branched cover of every degree \(d\ge2\), with its lifted tetrahedra, is a contracted simple \(S^3\) whose only four-edge cuts isolate one chamber. Its size is exactly \(20d\) tetrahedra. This produces an all-degree source in the [reduced Schreier class](cyclic-four-edge-cuts-and-the-sphere-registration-clock.md) with four named alternating cycles of length growing linearly in \(d\). Distinct covering degrees alone yield one example at each of these sizes. The [seed verifier](verify_primitive_cyclic_branch_seed.py) supplies the face tables, integral voltages and topological certificates.

## Why checking the double suffices

Let \(G\) be the bipartite dual graph of a contracted four-colour triangulation of \(S^3\), and let \(K\) be an embedded four-edge polygon visiting its four true vertices once each. Orient \(K\). An integral voltage on the oriented dual edges represents linking with \(K\); its coboundary on a bicoloured disk is signed one if the corresponding primal edge belongs to \(K\), and zero otherwise. Voltages differing by a chamber potential give isomorphic cyclic lifts. The degree-\(d\) dual graph has sites \((v,s)\), \(s\in\mathbb Z/d\), and transports \(s\) by the edge voltage. Its underlying 3-manifold is the cyclic cover branched along \(K\). At a true vertex its link is the connected cyclic cover of a 2-sphere branched fully at the two knot directions, another sphere. In particular every lift is contracted. Connectedness also follows from any unit-voltage bicoloured circuit. For the unknot the total space is \(S^3\) at every degree.

**Claim.** If the double lift has only the trivial four-edge cuts and no two-edge cuts, all \(d\ge2\) lifts have the same property. A connected contracted base has no two-edge cut: by colour balance such a cut would be monochromatic and deleting that colour would disconnect the graph. All its cuts have even size. A base four-edge cut has either four distinct colours or two colours twice each; contractedness excludes the monochromatic case. In either case its dual facets form an embedded sphere and both closed shores are PL balls by the [four-face proof](cyclic-four-edge-cuts-and-the-sphere-registration-clock.md#four-edge-cuts-give-actual-sphere-pieces).

Take a nonempty proper shore of a prospective lifted cut of size at most four. For each base chamber \(v\), let \(S_v\) be its occupied deck indices and \(k_v=|S_v|\). Each base edge contributes the size of the symmetric difference between its endpoint sets after voltage transport, hence at least their size difference. The discrete coarea identity gives
\[
  4\ \ge\ |\partial S|\ \ge\ \sum_{uv\in E}|k_u-k_v|
     =\sum_{j=1}^d \big|\partial\{v:k_v\ge j\}\big|.
\]
Base four-edge-connectivity leaves two possibilities.

**Equal fibre sizes.** If all \(k_v\) agree, every nonzero edge contribution is even. Delete the set \(F\) of at most two contributing base edges. The remaining base graph is connected, and its voltage image modulo \(d\) stabilizes a nonempty proper subset of the cyclic fibre. That image lies in a proper subgroup. For some prime \(p\mid d\) it maps to zero modulo \(p\). The voltage restricted to \(G-F\) is then a chamber potential modulo \(p\). Subtract it from the full voltage. The result corresponds to a 2-chain on at most two primal triangles whose oriented boundary modulo \(p\) is \(K\), up to the common choice of dual signs.

This forces \(K\) to bound an actual two-triangle disk. Every one of the four branch edges has nonzero coefficient. A triangle contains at most two of these edges, which use four different vertices in cyclic order. Hence exactly two triangles occur, each containing two consecutive polygon edges, partitioning them into two arcs. Their third edges have the same pair of vertex colours and must be the same physical diagonal because it must cancel. The union is a two-triangle disk. Its characteristic chain mod two has boundary \(K\). This gives a binary voltage supported on those two dual edges equivalent to the original double-cover voltage: their difference is a cocycle on the dual two-skeleton, which has \(H^1(S^3;\mathbb F_2)=0\). Selecting one layer in this gauge gives a nontrivial four-edge cut in the double cover. Both shores contain one copy of every base chamber. This contradiction handles composite \(d\) as well as primes.

**Two adjacent fibre sizes.** There is exactly one nontrivial level, a base four-edge cut; the sizes are \(a,a+1\). Each shore \(Z\) of the base cut is connected, and all internal edges contribute zero upstairs. The fibre subset on \(Z\) is invariant under its internal voltage image, after transport to one chamber. This image in the integers is either zero or all of \(\mathbb Z\). If a branch edge is interior to \(Z\), its entire dual circuit lies in \(Z\) and has voltage \(\pm1\). Otherwise the open shore ball is disjoint from \(K\), since each branch edge is interior, exterior or on its embedded facet boundary (for an interior edge its endpoints may be on that boundary). Every internal dual loop then has zero linking.

If a proper shore of a base four-edge cut has zero internal voltage and at least two chambers, its trivial double lift has two disjoint copies of that shore. One copy has four outgoing edges; it and its complement have at least two chambers. The double-cover hypothesis excludes this. Thus both shores of a nontrivial base cut have full internal voltage. Each invariant fibre subset would be empty or full, impossible for the adjacent sizes when \(d\ge2\). For a cut isolating a chamber, the large shore still has full internal voltage whenever it contains at least two chambers. Emptiness or fullness there forces the lifted cut to isolate one chamber. The exceptional two-chamber base cannot satisfy the double-cover hypothesis: in a connected four-regular bipartite graph with two vertices per shore a parallel pair gives a cut of at most four with both sides non-singletons. This proves the claim.

A parallel pair upstairs would give a cut of at most four around two vertices. Hence the asserted lifts are also simple. The proof uses the four-edge embedded polygon and the actual sphere boundaries of the base four-edge shores.

## Independent topology and integral-cut audit

Routing independently checked the two cases, including the binary case and
the trivial shore. In the equal-fibre argument the two face occurrences must
have the same physical diagonal, not merely the same endpoint colours. The
coefficient of any other diagonal would remain nonzero. Four distinct vertex
colours then make their union an embedded disk. The resulting binary cut has
one vertex over every base chamber on each shore, so it is nontrivial. In the
unequal-fibre case the internal dual graph lies entirely inside the open shore
ball. When that ball misses the branch polygon, every graph loop bounds an
integral chain there, giving zero linking. An interior branch edge instead
supplies its whole meridian circuit of voltage one. These statements also
cover a shore consisting of one tetrahedron.

For this particular seed there is a second proof of the all-degree graph
claim, using only finite integer arithmetic. The independent
[integral-cut verifier](verify_cyclic_seed_integral_cut_certificate.py) checks:

* For every one of the 821 sets of at most two base dual edges, deleting those
  edges leaves a connected graph whose integer cycle voltages generate
  `Z`.
* Among all `2^19-1` shores up to complement, the base has exactly 22 four-cuts
  and no smaller cuts. Twenty isolate a chamber. The two others have sizes
  `2/18`, with small shores `{8,12}` and `{6,16}` when black chambers are
  `0,...,9` and white chambers are `10,...,19`.
* Every shore of a base four-cut having at least two chambers has integer
  voltage image `Z`; singleton shores have image zero.

These are sufficient for every cyclic degree at once. Equal fibre sizes
would give a nonempty proper subset invariant under a full cyclic image after
deleting at most two edges. Unequal sizes force the unique base four-cut;
full voltage on both nontrivial shores contradicts their adjacent fibre
sizes. For a singleton cut the large shore has full image, forcing the
upstairs shore or its complement to be one lifted chamber. This arithmetic
certificate does not use the double-cover cut test or the two-triangle
argument, while the sphere certificate still uses the actual unknot cover.
