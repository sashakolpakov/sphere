# Adding sheets to a sphere-hosted Schreier graph

Let \(q_d(t)\) be the fraction of **all** ordered pairs in \(S_d^2\) which act transitively and whose undirected Schreier multigraph has a subdivision in the one-skeleton of some triangulated \(S^3\) with at most \(t\) tetrahedra. Count loops and parallel edges with multiplicity. Let \(f_s(u)\) be the fraction of permutations in \(S_s\) having a triangulated ball tangle of size at most \(u\) between two ordered banks of \(s\) sites, with its boundary registration included. Put \(d=m+s\), where \(m,s\ge1\).

There is an absolute \(C\) such that
\[
 q_d(C(t+s+u+1))\ \ge\ q_m(t) f_s(u)
 \left(1-\frac{s}{d(m+1)}\right).                                      \tag{1}
\]
In particular **every** source fraction transfers with a factor of at least one half, including when a single old sheet is retained. A stronger estimate at the same order of geometric cost replaces the last factor by \(1-o(1)\), uniformly as \(d\to\infty\). The old pair may be restricted to any specified collection in the definition of \(q_m\). The proof works conditionally on each connected old pair and on each selected bank permutation.

## First returns and the relative matching

Delete the designated new sheets by skipping over them in each cycle of each generator. For a fixed permutation on the old sheets, each of its \(m\) outgoing arcs receives an ordered list of new symbols. The remaining symbols carry a permutation consisting of the cycles disjoint from the old sheets. Call these *detached* cycles. There are \(d!/m!\) extensions. Inserting successive new symbols into one of the preceding outgoing arcs or as a singleton proves this count and also shows that restriction of a uniform extension to any intermediate sheet set is uniform over the corresponding extensions.

Use two private copies of the new symbols. Independently sample uniform extensions of the two old permutations. A uniformly random bijection between the copies identifies the new sheets using the names on the first copy. The resulting pair has exactly the uniform independent extension law. Indeed for any fixed bijection, transporting the second uniform extension preserves its law. One can first compute an arbitrary geometric order on the two banks from both private extensions and then take a uniform permutation between those orders. Conditional on the private data the actual bijection is still uniform. The same holds on composing a uniform bank permutation with an independently sampled change of bank order, conditional on the private data. The inequalities below restrict the bank permutation only *after* setting up this coupling.

## The material graph

Take an old sphere host and keep both germs of each arc, including a loop. Subdivide its arcs by the slots in their list orders. A private small ball contains polygonal circles for the detached cycles, with a separate station for each slot. Singletons and doubletons can be subdivided to polygons with distinct local germs. These data require \(O(t+s)\) cells. In a long edge tube one can put all additional slots in the interior of a single subedge, using a bounded cross section and one longitudinal slice per slot. First separating the material graph in a fixed derived refinement and using relative tube and vertex-ball charts bounds the sum of the original frontiers by \(O(t)\). A sphere host here retains the abstract graph, including its arc incidences. [Preparation of whole strands](prepared-strands-for-composition-and-cabling.md)

Expose one foot per slot on a single ball. Use a tetrahedral dual spanning tree disjoint from the refined graph, with private twigs approaching each slot through an incident tetrahedron. Subdivide locally so that a tetrahedron contains boundedly many twig ends. Take a thin regular neighbourhood stopping just short of the slots. The neighbourhood is a ball, with the remaining short arms to the slots outside. Its frontier has linear size and one private disk per foot. On this frontier the contour of a tree joining the disks supplies a cyclic order through all the feet in linear size. Binary stable partition separates the two colours into banks, with the induced order in each. Any subsequent change to the order within a bank contributes to the cost. [Dual-tree contour construction](reading-all-schreier-cycles-at-one-sphere-edge.md) · [Relative binary partition ports](adaptive-routing-of-sparse-catalogue-supports.md)

Replace the ball interior with a registered port, using its boundary order and linear-size collars on the two complementary disks of the rim. Its disjoint strands and the private arms now match the two sets of slots. Turn each joined pair of slots into one four-valent vertex. For this last step use disjoint thin ball neighbourhoods of the matching paths, stopping on the four incident arc germs. Replace each by the cone on its actual frontier with four radial arcs to the cone point. The total frontier inventory is linear in the existing mesh after a bounded refinement. The remaining arcs form the two successor permutations on the identified sheets. All replacements take place in balls, so the result is still a material graph in a three-sphere. The total cost is \(O(t+s+u+1)\) plus any extra bank-order changes used below.

## One binary mask proves (1)

All old sheets belong to one orbit because the first returns act transitively on them. Call a slot anchored if its cycle meets an old sheet. Suppose that the second extension has \(b\) detached slots. Choose a uniformly random \(b\)-subset of its ordered port bank to feed those slots. Group the chosen and unchosen positions by a stable binary partition and undo the corresponding grouping on the actual bank. This costs \(O(s)\) for every mask.

Fix the middle bank permutation, however rare. The preimage of this mask is a uniform \(b\)-subset of the first bank. All new sheets reach the old orbit if every detached cycle of the first extension meets the complement of that subset. Conditional on both private extensions, the mask is uniform among the subsets of that size in the first copy, even when the contour depends on both extensions. Conditional on \(b\), averaging over the first extension gives an exact probability of \((d-b)/d\) for this sufficient event. To see it, fix the \(b\)-subset in the named first copy. Restrict the first permutation to its other \(d-b\) sheets and extend it back. Exactly \((d-1)!/(d-b-1)!\) of its \(d!/(d-b)!\) extensions have no cycle wholly inside the \(b\)-subset. Each successive insertion in this count uses an existing arc of the growing permutation. Each particular new symbol in the second copy is detached with probability \(1/(m+1)\), by first restricting to it and the old sheets. Thus \(\mathbb E b=s/(m+1)\). Averaging the positive success count proves (1). The estimate counts successes separately for every eligible middle permutation.

## Sampling parts of the detached cycles

Let \(P_{m,s}\) denote the transitivity probability for two unrestricted extensions of a fixed connected old pair. It is independent of that pair. Classify by the whole complement, of size \(j\), of the orbit containing the old sheets. The two permutations on the complement are arbitrary and the remaining extensions must be connected. Dividing the resulting count by \((d!/m!)^2\) gives
\[
   P_{m,0}=1,\qquad
   P_{m,s}=1-\sum_{j=1}^s
   \frac{\binom{s}{j}}{\binom{d}{j}^2}P_{m,s-j}.
\]
In particular \(P_{m,s}=1-O(1/d)\) uniformly, since any invariant new \(j\)-set has probability \(1/\binom{d}{j}^2\) and \(\sum_{j=1}^{d-1}1/\binom{d}{j}=O(1/d)\).

A partial shuffle gives the following uniform transfer for any ordered port library:
\[
 q_d(C(t+s+u+1))\ \ge\ q_m(t)f_s(u)
 \left[P_{m,s}-O\!\left(\frac{\log^3(s+1)}{s+1}\right)\right].       \tag{2}
\]
To prove it take \(K=\lceil 8\log(s+1)\rceil\) and \(L=\max(1,\lfloor s/(K\log(s+1))\rfloor)\), using natural logs. Conditional on its \(b\) detached slots, the second private extension induces a uniform permutation on them. Its cycle count \(R\) satisfies \(\mathbb E[2^R\mid b]=b+1\), by successive insertion. Discard the event \(R>K\), of probability at most \((s+1)2^{-K}\).

On each remaining detached cycle of length \(\ell\) select \(\min(\ell,L)\) distinct slots in any private order. Place these \(w\le KL\) individual slots at a uniformly random ordered choice of \(w\) positions on the second port bank. Stable gathering at both ends and a general sorter on just \(w\) strands cost \(O(s+w\log(w+1))=O(s)\). On the complementary positions keep their induced order. For each fixed middle permutation the selected slots now mate to a uniform ordered sample of first slots. Couple this matching to a fully uniform matching by prescribing the same mates for the selected slots and filling the other positions uniformly in the comparison matching.

Call a second detached cycle long if its length exceeds \(L\). If each long cycle has a selected mate anchored in the first permutation, then all long cycles join the old orbit in both matchings. The short detached cycles have identical full supports in the two matchings on the first sheets. Every position outside those supports lies on an anchored or already joined second cycle. After identifying these joined positions with the old orbit, the first permutation and the supports of the short cycles determine connectivity exactly. The two transitivity indicators therefore agree on this event.

For a specified long cycle the probability that all \(L\) selected mates are detached in the first permutation is \(1/\binom{m+L}{L}\). Restrict to the old sheets and these \(L\) uniform new symbols. These new symbols must form a union of cycles disjoint from the old sheets in this restriction. This calculation averages the first extension and the mask, and is valid conditional on the second private extension. Given \(b\), the expected number of detached cycles is \(H_b\le H_s\), where \(H_0=0\) and \(H_s\) is the harmonic sum. A union bound gives the explicit total error
\[
 (s+1)2^{-K}+H_s/\binom{m+L}{L}.
\]
It is \(O(\log^3(s+1)/(s+1))\) even for \(m=1\). After averaging over both private extensions the comparison matching has transitivity probability \(P_{m,s}\). This proves (2). Combining (1) and (2) gives the asserted uniform \(1-o(1)\) as \(d\) grows, also when \(s\) stays bounded. With the full port library every matching costs \(O(s\log(s+1))\). In that case the exact transfer factor \(P_{m,s}\) is available without a mask.

At the same degree this yields a direct comparison of the two uniform models. Delete the strand starting at the last input of a cheap \(d\)-port, forget its output position, and use the inherited orders on the other \(d-1\) inputs and outputs. The retained tangle costs \(O(u+d)\) including the outer chart. There are at most \(d\) preimages for the resulting permutation, one for each deleted output. Since \(d!=d(d-1)!\), the fraction at degree \(d-1\) is at least \(f_d(u)\). Use this library with \(m=1\), a fixed host for the pair of identity permutations, and \(s=d-1\) in (2). For \(d\to\infty\) this gives
\[
 q_d(C(d+u))\ \ge\ \left(1-O\!\left(\frac{\log^3 d}{d}\right)\right)f_d(u).
\]
The error multiplies the port fraction, however small that fraction is. Both fractions use the same sheet degree.

## Absolute lower estimate from planar maps

Take a connected rooted bipartite sphere map with \(m\) edges, a black root vertex, and its edges labelled with the root edge numbered one. The rotations at the black and white vertices give a connected permutation pair on the edge labels. Its graph embeds in the sphere by drawing the two cyclic systems around their vertex stars, meeting at the edge midpoints. A regular polygonal neighbourhood and disks for the faces give a linear-size sphere mesh containing a subdivision of this graph, even with bridges or repeated incidences. Suspending the triangulated two-sphere gives a three-sphere host of size \(O(m)\).

The number of these rooted maps before labelling is \(B_m=3\cdot2^{m-1}(2m)!/[m!(m+2)!]\). Their directed root kills all oriented map automorphisms, and the two rotations with distinguished edge one recover the rooted map. Thus there are exactly \((m-1)!B_m\) such named pairs and \(q_m(Cm)\ge B_m/(m\,m!)\). Here \(B_m=\exp(m\log8-O(\log(m+1)))\). [Noy, Requilé and Rué, equation (5) and its coefficients](https://arxiv.org/pdf/2202.13929#page=4)

Using the full port library in the preceding theorem gives
\[
 d!\,q_d(C[m+s\log(s+1)])\ \ge\
 \frac{d!}{m!}\,\frac{B_m}{m}\,P_{m,s}.                            \tag{3}
\]
For every fixed \(a>0\), set \(s=\lfloor a d/\log d\rfloor\) and \(m=d-s\). Then \(\log(d!/m!)=ad+o(d)\). There is one absolute \(C'\) for which
\[
 \log\bigl(d!\,q_d(C'(1+a)d)\bigr)\ \ge\ (\log 8+a)d-o_a(d).
\]
At \(a=0\) use the planar seeds alone. The one-edge decoder converts this estimate into a lower count of distinct unmarked sphere triangulations and charges at most a constant multiplicity at each fixed linear cutoff. The increasing coefficient \(\log8+a\) accompanies an increasing tetrahedron allowance \(C'(1+a)d\). Proving superexponential growth through this inequality still requires an unbounded coefficient at **one fixed** allowance per sheet. [One-edge subgroup readout](reading-all-schreier-cycles-at-one-sphere-edge.md) · [Exact finite checks of the extension law](verify_schreier_sheet_insertions.py)
