# Determine sphere growth without assuming its scale

Let \(S_N\) be the number of combinatorial isomorphism classes of connected uncoloured generalized triangulations of \(S^3\) with \(N\) tetrahedra, forgetting orientation. Problem 6 asks whether
\[
 \lambda=\limsup_{N\to\infty}\max(1,S_N)^{1/N}
\]
is finite or infinite. The connected-sum argument below proves that the extended ordinary growth rate exists as well. The bounds and restricted classes proved so far do not decide whether it is finite. The current search pursues the superexponential lower bound.

The recent literature still states the exponential-bound question as open. Durhuus–Pavelka prove that the question for simplicial spheres is equivalent to the one for generalized one-vertex spheres; their theorem does not decide either outcome. [Durhuus–Pavelka, introduction and Theorems 7–8](https://arxiv.org/html/2611.16518v1#S3)

By joining different sizes in one recoverable word, a proposed base \(q>1\) is beaten as soon as a finite sum of unlabelled counts \(\sum_{n\le K}S_n q^{-(n+9)}\) exceeds \(1-q^{-9/2}\). In particular a lower family of size \(q^n/(n\log n)\) at every sufficiently large size forces a strictly larger exponential base. [Word construction and critical sum](worklogs/stellar-slit-words-and-the-critical-sphere-series.md)

## Current quantitative and structural results

In the one-face chord family all \((2m-1)!!\) inputs give distinct subgroup conjugacy classes with full symmetric monodromy and an intrinsic root. If a fraction \(p\) has spatial hosts of size at most \(t\), at least \((2m-1)!!\,p/((m+t+1)\exp(O(m+1)))\) ordinary sphere triangulations occur at size \(O(m+t+1)\). The original record fits in one connected small handlebody. Thus a surviving fraction \(m^{-m/2}\) with cost \(O(m\log m/\log\log m)\) would already prove superexponential growth. All inputs have cost \(O(m\log m)\). [Group marker, spatial transfer and unmarked count](worklogs/symmetric-monodromy-on-the-one-face-chord-sector.md) · [Four-site inverse on arbitrary input spheres](worklogs/four-site-euler-records-in-one-boundary-matchings.md)

PR 1 gives the sphere-wide limsup coefficient \(25/84\). In its separate fixed-plane-map count the mod-two seed coefficient improves from \(8/15\) to \(1/2\), sharp for the abstract seed problem. Each unknown pair of faces is confined to one component visible before receiving any seed matches. This proves an exponential bound in the subclass with linear total component encoding cost. The unconditional exponential and superexponential alternatives remain open. [Sharp seed bound and component criterion](worklogs/half-seeds-and-component-localization-in-planar-dipoles.md) · [PR comparison and thresholds for both directions](worklogs/from-the-25-84-pr-to-the-sphere-growth-threshold.md)

An unknot and an unlink already suffice to test the original growth question using only their ordinary linking numbers. From any n-tetrahedron sphere its Euler matching can be encoded, at O(n) tetrahedra, in an unordered multiset of integers with two nonzero binary digits each. Those digits recover the two matched stations. This gives the same growth alternative for a purely numerical invariant. The unresolved step is realizing sufficiently many different multisets below their logarithmic count. [Dyadic cable construction and both counting inequalities](worklogs/ordinary-linking-numbers-recover-the-whole-euler-matching.md)

On the fully occupied q-by-q join, two degree-two edges at each token recover both permutation outputs without marks, including coincidences with anchor endpoints. Every noncrossing row and column matching works at exactly 8q² tetrahedra. For arbitrary row permutations π, the formal crossing chart has a once-bordered page of genus (q+1−c(π)−c(sπ⁻¹))/2, where s is the cyclic successor. At odd q precisely 2(q−1)!/(q+1) permutations have maximum genus. Any sequence of such rows admits an S³ open-book completion. For factorially many choices per row, the missing estimate is a transition mesh using o(q log q) tetrahedra per row on average. [Dense sphere count and expanding subgroup classes](worklogs/dense-catalan-rows-and-their-affine-schreier-actions.md) · [Exact singular surfaces and the sphere filling](worklogs/crossing-row-singularities-and-open-book-fillings.md)

At odd width q=2m+1, a fixed maximum-genus page now has registered products to an entire copy of Sym(m). Multiplying by any noncrossing permutation costs O(q) tetrahedra, uniformly at every state. An explicit routing reaches any of the m! states in at most 2 ceil(log₂ m)−1 layers for m≥2. Thus walks with Cat(m) choices per step already have genuine S³ completions of size O(rq)+B(q). A direct jump to an arbitrary state has a linear-size common meridian compression; the paired disk feet still need to be matched when the handles are restored. [Cayley graph and tetrahedron costs](worklogs/a-cayley-graph-of-maximum-genus-rows-with-linear-product-transitions.md) · [Defect intersection and common meridians](worklogs/hurwitz-genus-defects-and-complementary-homology-caps.md)

For the (m−1)! states indexed by full cycles, a shortest transposition word cuts the registered product into two genus-(m−1) handlebodies along exactly three disks. One half has an O(q) marked triangulation for every cycle. On the other half a complete disk system costs O(q+Σ dᵢ), where dᵢ is the shorter distance between the transposed sites on the fixed circle. A subentropy mesh bound for this one remaining handlebody on a sufficiently large family would settle the lower bound. [Disk wall and weighted product proof](worklogs/a-disk-wall-and-one-linear-handlebody-for-transposition-words.md)

For the star factorization of every full cycle, the second handlebody is itself a product on a sphere with m boundary circles. Its planar faces use a different selection of the actual boundary strips. The meridian words on all the exterior strips are explicit. In a basis given by the planar cuffs, successive suffix words differ by the interval between two targets in the remaining rank order. The unresolved cost is matching the two planar markings. [Planar product and rail formulas](worklogs/a-planar-product-and-exact-rail-words-for-star-transitions.md)

There is a weaker requirement for a sphere construction. With n=m−1, a single integer from 1 to n on each of n indexed strips recovers the full star permutation. These integers are linking numbers with one distinguished knot in a sphere closure. Every such vector has a direct O(n log(n+1)) sphere realization. A sufficiently large family with logarithmic count growing faster than its realization cost would give the lower bound. [Exact scalar inverse and 46,233 direct checks](worklogs/rank-one-even-rail-exponents-recover-every-permutation.md) · [Closure and direct sphere construction](worklogs/a-single-linking-functional-for-the-star-rails.md)

The indexing can also be eliminated for the general sphere-to-permutation reduction. With n data components and one distinguished unknot, an unordered list of absolute linking numbers no greater than n²+2n recovers the entire two-bank permutation. Starting with a sphere, the construction and the reverse count cost only a constant factor in tetrahedra and an exponential factor in multiplicity. The quadratic size of the allowed integers is optimal up to constants for encoding all n! permutations by n unordered integers. [Quadratically bounded unordered linking numbers](worklogs/quadratic-unordered-linking-numbers-for-permutation-ports.md)

For a sorted list of nonnegative integers \(s_1,\ldots,s_n\), put \(s_0=0\). One unknot and an \(n\)-component unlink in a sphere realize these absolute linking numbers using \(O(n+\sum_i\log(1+s_i-s_{i-1}))\) tetrahedra. Binary torus patterns realize each gap and a band sum adds their contributions. The bound charges for the gaps on the same scale as their encoding. [Construction and independent audit](worklogs/binary-gap-linking-registers-via-torus-patterns.md)

Rotating a wall disk in the construction with two cheap halves yields an independent family. For k=dℓ sites and a fixed permutation P with d cycles of length ℓ, exactly (d−1)! ℓ^(d−1) full cycles have dth power P. Their O(k)-size handlebodies share their incoming page and boundary registration. The outgoing page distinguishes the roots. [Rotated disks, root count and verified boundary calculation](worklogs/rotated-wall-disks-and-fixed-power-handlebody-sources.md)

Both original boundary pages in the rotated construction inject on fundamental groups. Normally killing the incoming image leaves F_(d−1) ∗ C_ℓ. For ℓ≥2, d generator replacements are necessary even for normal generation. Exactly d outgoing strips realize the repair on the boundary. The repaired surface is a product face. When the P-orbits are consecutive clock blocks and P advances by one in each, the whole marked handlebody has an S³ filling of size O(k+p(τ)), where p(τ) is the ball-tangle cost of the cycle on the d blocks. This gives O(k+d log(d+1)) for every root. The block-order cost still prevents an unbounded log-count per tetrahedron. [Boundary repair and sphere filling](worklogs/a-boundary-product-and-sphere-fillings-for-fixed-power-roots.md) · [Normal quotient and earlier graph repair](worklogs/incompressible-cheap-pages-and-their-normal-quotient.md) · [Regular neighbourhood in each cheap half](worklogs/bottom-disk-wall-products-in-the-cheap-halves.md)

Two different stationary sheet pairings give a clock with \(2^{n-1}(n-1)!\) full-cycle roots on \(2n\) sites. In one rotation both boundary pages are planar and have linear-size ball caps. For each \(n\), the resulting manifold \(\#^{n-1}(S^1\times S^2)\mathbin{\#}\mathbb{RP}^3\) has at least \(\exp(n\log n-O(n))\) pairwise non-isomorphic uncoloured triangulations with \(O(n)\) tetrahedra. A finite set of marks recovers the two pairings and the root, with at most \(4n\) choices of orientation and origin. With a different rotation and a spare site, one strip connecting the end pages suffices for their union to surject on the handlebody group, although its rank is still twice the ambient rank. [Paired sheet construction, inverse and manifold identification](worklogs/paired-four-cycle-banks-and-a-factorial-projective-sum-family.md) · [One-strip group calculation](worklogs/one-connector-surjection-for-paired-stationary-banks.md)

The paired Hamiltonian construction also admits a primitive boundary surface for every root. With two planar end pages on $2n$ active sites, exactly $n+1$ direct connecting strips suffice, and each of the $n$ first-bank pairs must have one. A separate choice of primitive surface gives a sphere containing the paired construction at cost $O(n+p(\tau))$, where $p(\tau)$ realizes the permutation of the $n$ pairs. For consecutive fixed-power blocks, several roots with a common block order can share a single such tangle in one sphere. [Primitive surfaces and the filling](worklogs/primitive-mixed-pages-for-the-paired-hamiltonian-banks.md) · [Necessary and sufficient connector classes](worklogs/which-end-disks-must-be-connected-in-a-primitive-page.md) · [Shared cap for a fixed block order](worklogs/parallel-fixed-power-pieces-share-one-cap.md)

When each stationary pairing forms a Hamilton cycle with the phase reversal, two direct strips suffice for a primitive surface at every full-cycle root. In the aligned family its two selected end genera are given by transposition lengths, with an explicit zero-or-one correction on the outgoing end. This gives a sphere containing the registered root in \(O(n+L\log(2+L))\) tetrahedra, where \(L=|\gamma^{-1}\delta|+|(\tau^{-1}\gamma\tau)^{-1}\delta|\). The genus estimate alone does not give an unbounded logarithmic count per tetrahedron. [Two-strip theorem](worklogs/two-strip-primitive-pages-for-transverse-paired-banks.md) · [Exact genera, sphere cost and count](worklogs/transposition-length-and-sphere-cost-of-two-transverse-pages.md)

Doubling the site set allows every rooted cyclic pair \((\gamma,c)\) in this family. Its three-matching graph may be knotted in a supplied sphere. A triangulated pair of size \(T\) yields the registered root in a sphere at cost \(O(n+T)\). At \(q=|\gamma^{-1}c|\) the primitive surface has genus between \(q\) and \(q+3\), and the number of rooted inputs is an explicit unsigned Stirling number divided by \(\binom{n+1}{2}\) for even \(q\). Every \(N\)-tetrahedron sphere has a recoverable encoding at \(n=24N+9,\ q=16N+6\) with a linear-size spatial host. Thus even a fixed linear-genus sector contains the original growth problem. [Host transfer](worklogs/two-bridge-ports-and-doubled-cyclic-graph-hosts.md) · [Sector counts and encoding of arbitrary spheres](worklogs/exact-sectors-of-the-doubled-two-strip-roots.md)

A fixed five-string tangle on \(6q+1\) sheets has a prescribed spherical boundary action with exactly \(3^q\) extensions, each a ball. Doubling it gives \(9^q\) covers with source \(S^3\), of which \(9^q-3^q\) lie outside the specified fold to the meridional free quotient. These covers supply an exponential lower bound for ordinary unmarked source triangulations. [Boundary action, enumeration and proof of the complete fibre](worklogs/exact-three-choice-fibres-of-a-fixed-tangle.md)

For arbitrary stationary permutations in this two-wall construction, half their total excess over shortest transposition paths equals the total genus of the incoming page plus the free rank that survives coning its components separately. The finite-group planar caps have exactly \({\rm Cat}_\ell^{2d}\) stationary pairs for a fixed wall rotation with \(d\) cycles of length \(\ell\). For commuting pairings on \(2n\) sites, the natural double-cover construction retains \(n!/(m!(n-2m)!)\) rooted records and has quotient \(\#^m(S^1\times S^2)\), where \(m\) counts the exchanged pairs of orbits. [Length, genus and the componentwise cap calculation](worklogs/stationary-permutation-length-and-page-genus.md) · [Double-cover construction and its quotient](worklogs/deck-quotients-of-the-paired-bank-closed-family.md)

For a partial matching \(\beta\) with \(m\) pairs on a clock \(Y\), doing the matching transpositions first exposes \(m\) removable copies of \(S^1\times S^2\) in separate bounded pieces. The remaining manifold is exactly \(\#^{2g}(S^1\times S^2)\), where \(2g=m+1-\#\mathrm{cycles}(\beta Y)\). Its triangulation retains the matching and clock in \(O(n)\) tetrahedra. Filling the cuff cylinders lets one compute this topology by cutting along spheres at regular time levels. [Relative replacements](worklogs/matching-first-prefixes-have-removable-local-handle-summands.md) · [Common wall chart and exact residual topology](worklogs/nonminimal-cheap-halves-have-a-linear-common-wall-chart.md#exact-topology-from-capped-time-slices)

The cycle join gives at least ((q/4)!)^(4q)/q² conjugacy classes of index-q² subgroups of one fixed group. Every action has a marked sphere realization at O(q² log q) tetrahedra. For noncrossing reads the unmarked sphere itself recovers both coordinates and outputs, with at most 8q² registrations. The missing bound is a realization of sufficiently many distinct actions below the q² log q cost. [Subgroup count and the two sphere constructions](worklogs/opposite-edge-reads-with-unlabelled-cell-coordinates.md)

A signed pillow construction on O(q) tetrahedra releases Θ(q log q) in the sum of log edge degrees. All (q/4)! permutations of its destination choices give the same final face table. Recovering the pairing across the reset is therefore essential. In the four-cycle join, a surviving path between distant sites requires changing the shared pages on at least one intervening arc, under the stated physical-edge and cyclic-order hypotheses. [Exact reset and collision](worklogs/signed-transfer-of-a-pocket-on-a-restored-lookup-edge.md) · [Separation by two intact pages](worklogs/intact-join-pages-force-a-global-change-for-a-long-reset.md)

The [Euler-tour probability identity](worklogs/euler-tour-sphere-probability-and-automorphism-weights.md) gives a common test for the two alternatives. Sample a uniform matching of 2N rooted stations and coherent affine face maps, and let p_N be the probability of a sphere. The sequence N p_N^(1/N) is bounded exactly in the exponential case. A lower bound (a_N/N)^N with unbounded a_N already gives the required margin.

The [alternating two-cycle construction](worklogs/alternating-two-full-cycle-actions-with-sparse-sphere-hosts.md) reduces the lower target to expanding, maximal-subgroup conjugacy classes of one fixed group. Each class in the constructed family has a linear-size sphere host and a complete disk system with at most three crossings per ordinary tube. The full sphere input can be recovered after arbitrary sheet renaming. When only k ordinary tubes have more than two crossings, the number of chart registrations at size t is at most exp(O(t))(2k−1)!!. An unbounded logarithmic count per cell requires k log(k+1)/t unbounded. [Forest reconstruction](worklogs/degree-two-belt-forests-determine-disk-pairings.md)

The latest lower-bound construction realizes at least (d−1)!/d sheet-conjugacy classes over one fixed prepared base with a single singular vertex. All corresponding truncated tables are explicit genus-(d−1) handlebodies and admit sphere fillings. The proven cost of retaining the input in a sphere is O(d log d). A size of o(d log d) for exp(Ω(d log d)) records would prove superexponential growth. [Exact branch graph and filling reduction](worklogs/the-planar-branch-graph-and-its-compression-body-covers.md)

There are exponentially many members of the reduced four-coloured sphere class along an explicit arithmetic progression. The fixed cyclic unknot construction supplies primitive blocks in every degree. An ordered chain of them admits a primitive double branched cover with at most 48N ways to recover the ordered block types from N uncoloured tetrahedra. [All-degree blocks](worklogs/primitive-cyclic-unknot-lifts-and-the-four-cut-test.md) · [Chain inverse and exact size](worklogs/primitive-cyclic-promotion-of-registered-sphere-chains.md)

For the original unlabelled generalized spheres, \(\liminf_{N\to\infty}S_N^{1/N}\ge4.620351020714\ldots\). The all-size count uses a recoverable four-colour edge substitution and an infinite stock of Hamiltonian-pair atoms. [Proof of the constant](worklogs/four-colour-meandric-atom-enrichment.md)

The exponential-versus-superexponential alternative is equivalent to the same alternative for the contracted four-coloured sphere graphs with every four-edge cut isolating a chamber. For each such nontrivial graph the normalized coset action directly supplies the cut test, and the six families of alternating cycles contain at least twelve four-cycles. The cut reduction includes a logarithmic cost for nonadjacent second attachment faces. Neither the topological reduction nor the strict generating-function gap determines the growth of this remaining stock. [Four-edge cut theorem and Schreier criterion](worklogs/cyclic-four-edge-cuts-and-the-sphere-registration-clock.md) · [Atom radius gap and sufficient lower-bound recodings](worklogs/four-colour-sphere-atom-series-and-the-radius-gap.md)

A single expanding sphere with O(n log(n+1)) tetrahedra carries all (2n−1)!! Euler matching patterns on 2n stations by varying the tour and its selected tetrahedra. That cost is optimal for a single universal host. A sublogarithmic-overhead construction distributed across many distinct spheres could still give the desired lower bound, even using patterns that have no sphere gluing on their original n chambers. [Universal sphere and counting inverse](worklogs/every-matching-is-a-pattern-of-a-sphere-euler-tour.md)

## Exact subgroup formulation

Put \(\Gamma=A_4*_{C_3}S_3\). Let \(A_N\) count actual torsion-free index-\(12N\) subgroups whose edge-meridian words normally generate the subgroup. By the established dictionary these are precisely the sphere triangulations with a marked oriented flag. Each oriented unmarked triangulation contributes between one and \(12N\) actual subgroups; forgetting orientation identifies at most two oriented classes. Consequently
\[
 S_N\le A_N\le24N S_N.
\]
Thus \(A_N\le C^N\) for some constant is equivalent to \(\lambda<\infty\). A sequence of actual-subgroup counts with \(\log A_{N_j}/N_j\to\infty\) proves \(\lambda=\infty\). Arbitrary subgroups are allowed; normality is not part of this condition. Counts of labelled permutation representations need a separate normalization and cannot be substituted for \(A_N\). [Dictionary and the normal-generation criterion](sphere-subgroup-upper-bound.md)

The fixed Coxeter-group reductions provide additional equivalent targets, including torsion-generated finite-index subgroups and natural alternating or symmetric coset actions in a fixed parent. Those equivalences may transfer either upper bounds or lower constructions when their stated size and reconstruction bounds are retained. They do not predict the answer. [Torsion-generated subgroups](sphere-subgroup-towers.md) · [Fixed parent](fixed-parent-sphere-count.md) · [Prime-degree reduction](prime-degree-split-meridian.md)

## What would disprove the exponential bound

It suffices to construct \(\exp(kf(k))\) candidates with \(f(k)\to\infty\), each producing a sphere with at most \(Ck\) tetrahedra, and with at most \(\exp(C'k)\) candidates producing any one unlabelled triangulation. Then
\[
 \sum_{N\le Ck}S_N\ge\exp(kf(k)-C'k).
\]
Pigeonholing over the at most \(\lfloor Ck\rfloor\) possible sizes gives a sequence with unbounded \(\log S_N/N\), and refutes every exponential upper bound. This argument needs no padding to an exact size.

The construction must establish four facts: the action satisfies the mother-group relations and the required freeness; the actual edge meridians normally generate the stabilizer; its index is linear in the size parameter; and the claimed number of outputs survives conjugacy, reflection and any other decoding multiplicity. An equivalent topological construction can verify the sphere condition directly. Merely imposing vanishing first homology is insufficient.

A lower bound such as \(\exp(cN\log\log N)\) would already settle the question negatively. A bound \(N^{cN}\) is not required. Conversely, \(k!\) candidates costing \(\Theta(k\log k)\) tetrahedra yield only an exponential lower bound on that scale. Subdivision, decorations and routing costs therefore have to be included before claiming a superexponential construction.

For another concrete parameter check, Nevo–Santos–Wilson's many-spheres construction gives independent choices for subdividing \(b\) bipyramids into two or three tetrahedra. If the other cells contribute \(t\) tetrahedra, the resulting size is \(N=t+2b+k\), where \(k\) counts the three-tetrahedron choices. The total \(2^b\) choices are consequently at most \(2^{N/2}\) for every such output size. Its superexponential growth as a function of the number of vertices does not supply a superexponential lower bound as a function of tetrahedra. [Nevo–Santos–Wilson, Theorem 1.1, Corollary 1.2 and their subdivision construction](https://arxiv.org/pdf/1408.3501#page=2)

## Amplifying sparse lower-bound families to every large size

There are absolute constants \(C,C_1\) such that
\[
 S_{n+m+22}\ge\frac{S_nS_m}{C(n+m+22)^4}.
\]
To see this, choose one parameter tetrahedron in each input. Replace it by a smaller inner tetrahedron and a triangulated collar between its boundary and the old tetrahedron boundary. The four triangular prisms in this collar take three tetrahedra each, using one ordering of the original four vertices to make their face subdivisions agree. Delete the inner tetrahedron. The replacement adds eleven tetrahedra and exposes an embedded tetrahedral boundary sphere, even if the original parameter tetrahedron had boundary identifications. Glue the two new boundaries with reversed orientations. The result is the connected sum of the two spheres, hence a sphere with \(n+m+22\) tetrahedra.

For the inverse, specify the four physical seam faces among the at most \(2(n+m+22)\) faces, their side and corner choices, and the finite collar templates. Each valid seam separates the result into the two sides. The bounded collars are recovered from their boundary flags and the face adjacency table; strip them and restore the two original parameter tetrahedra with their inherited outer identifications. The number of ordered input pairs giving one output is at most \(C(n+m+22)^4\). Choices used to select a parameter tetrahedron in each input require no extra counting factor: fix one choice per input before constructing the map.

Now fix \(n\) with \(S_n>0\), put \(k=n+22\), and combine \(r\) inputs in a balanced binary tree. A node with \(a\) leaves has \(ak-22\) tetrahedra. For a balanced tree, the sum of \(\log a\) over all internal nodes is \(O(r)\): at depth \(d\) there are at most \(2^d\) nodes, each with at most \(\lceil r/2^d\rceil\) leaves. Multiplying the inverse costs at the nodes therefore gives
\[
 \log S_{rk-22}\ge r\bigl[\log S_n-4\log k-C_1\bigr].
\]
This already accounts for permutations of equal or distinct summands through the counted inverse at every merge. There is no additional factorial division.

Exact-size padding costs only a polynomial in the final size when \(n\) is fixed. Relative to its original boundary, a parameter tetrahedron can be replaced by a four-tetrahedron ball, adding three tetrahedra. It can also be replaced by a five-tetrahedron generalized ball, adding four: perform the preceding \(1\to4\) subdivision followed by a \(2\to3\) move on two children sharing an interior face, inside the parameter ball before imposing any old boundary identifications. The new interior edge is distinct from the old boundary edge with the same endpoints. This is a valid generalized ball replacement. Every integer \(d\ge6\) is a sum of threes and fours.

For all sufficiently large \(N\), take
\[
 r=\left\lfloor\frac{N+22-6}{k}\right\rfloor,
 \qquad d=N-(rk-22).
\]
Then \(6\le d\le k+5\). Use a fixed succession of the preceding replacements in one parameter tetrahedron to add \(d\) tetrahedra. The resulting patch has \(d+1\) tetrahedra. Its ordered tetrahedron images and corner identifications can be specified in at most \((24N)^{d+1}\) ways; removing a valid specified patch restores the input. Consequently
\[
 \log S_N\ge
 r\bigl[\log S_n-4\log(n+22)-C_1\bigr]
 -(d+1)\log(24N).
\]
In particular,
\[
 \liminf_{N\to\infty}\frac{\log S_N}{N}
 \ge \frac{\log S_n-4\log(n+22)-C_1}{n+22}.
\]
There is at least one sphere at every sufficiently large size, by the same padding operation. Letting \(n\) run along a subsequence attaining the limsup proves that
\[
 \lim_{N\to\infty}\frac{\log S_N}{N}\in[0,\infty]
\]
exists as an extended real number. The same limit holds for the actual sphere-subgroup counts \(A_N\), because \(S_N\le A_N\le24N S_N\).

Thus a successful construction at arbitrarily sparse sizes with unbounded logarithmic count per tetrahedron would imply \(\log S_N/N\to\infty\) at all sufficiently large exact sizes. No quantitative excess function is asserted without quantitative source bounds. This amplification does not provide the missing source family, and no priority claim is made for the argument.

## Parallel tasks

1. Construct large families of eligible subgroup actions with normal generation built in; retain the index and inverse multiplicity costs.
2. Reduce the cost per symbol in the fixed-scaffold positive-word family to \(o(\log q)\), allowing an arbitrary finite setup cost depending on \(q\). [Audited source family](fixed-scaffold-word-enrichment.md)
3. Construct recoverable class partitions by shared geometric routing, or produce geometric normal-generation gadgets with a growing entropy parameter. The full ambient three-manifold chart must be counted.
4. Apply the amplification above to any successful sparse source family. Even an arbitrarily slowly diverging logarithmic count per tetrahedron suffices. The parallel upper search asks whether every realizable family admits an exponential description.

The explicit failures of universal linear collapse witnesses and bounded-depth reconstructions rule out those proposed proofs. They do not prove superexponential growth. Likewise, exponential counts for restricted monodromy classes do not prove an exponential count for all spheres. [Collapse-witness obstruction](quadratic-spine-cylinder-obstruction.md) · [Reconstruction depth](weak-basis-insertion-depth.md) · [Support assembly and its scope](disconnected-cubic-parity-support.md)
