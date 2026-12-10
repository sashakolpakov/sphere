# What PR 1 implies for either sphere bound

This comparison uses [PR 1 at efcbf7d](https://github.com/sashakolpakov/sphere/pull/1). Let \(S_N\) count unlabelled generalized \(S^3\) triangulations and \(H_N\) count rational homology sphere triangulations, each with \(N\) tetrahedra. The patch proof gives
\[
 \limsup_N\frac{\log S_N}{N\log N}
 \ \le\ \limsup_N\frac{\log H_N}{N\log N}\ \le\ \frac{25}{84}.
\]
This improves \(10/33\) by \(5/924\). The paper's one-hub example has limiting uniform-order seed cost \(2/7\); putting the hub first costs \(4r\) seeds at \(g=7r^2+3r\). Its unsymmetrized class multiplicities also differ at the ends of some bundles. This example provides no lower estimate for \(S_N\). [Patch theorem and example, pinned source](https://github.com/sashakolpakov/sphere/blob/efcbf7d16812a0e683c68728a9d65bc6f492d2e6/worklogs/endblock-hybrid-peeling-seed-bound.md)

## The common threshold

Let \(q_N\) be the probability that a uniform matching of the \(2N\) positions of a rooted Euler tour admits at least one sphere gluing. The existing [Euler multiplicity identity](euler-tour-sphere-probability-and-automorphism-weights.md) gives a bounded error independent of \(N\) in
\[
                 \frac{\log S_N}{N}=\log\bigl(N q_N^{1/N}\bigr)+O(1).
\]
Thus \(q_N\le (C/N)^N\) proves the exponential upper bound. A lower bound \(q_N\ge (a_N/N)^N\) along a subsequence with \(a_N\to\infty\) proves the superexponential lower bound, even for a very slowly diverging \(a_N\). The PR gives \(\limsup\log q_N/(N\log N)\le-59/84\). Even coefficient \(-1\) in that limsup would leave an \(N\log\log N\) term compatible with superexponential growth. For the upper bound the allowable error after \(-N\log N\) is \(O(N)\).

## Two ways to improve the patch decoder

Here \(G\) is the PR's split bundle graph and \(H_z\) is the local graph of classes at its vertex \(z\). A vertex of \(H_z\) corresponds to one neighbour of \(z\) in \(G\). The PR prices each component on earlier neighbours by one seed. The following estimate applies to any anchor set \(A\subseteq V(G)\). For \(z\notin A\) let \(J_z\) be the local classes facing \(A\), let \(c_z\) count the components of \(H_z[J_z]\) (zero when empty), and let \(u_z\) count the classes outside the closed neighbourhood of \(J_z\) in \(H_z\). There exists an order with
\[
   s\ \le\ |E(G[A])|+\sum_{z\notin A}(c_z+u_z/2).
\]
Put the anchors first in any order and order the other vertices uniformly. Seed components paid inside \(A\) are at most the number of earlier edges internal to \(A\), summed once. Later, at \(z\), all of \(J_z\) is active. At most \(c_z\) active components meet it. Every other active component contains an earlier class from outside its closed neighbourhood. Each such class has probability \(1/2\) of being earlier, giving the stated estimate. The existence proof uses the actual graph. The original decoder only stores the chosen seed correspondence. In the PR example the hub is a single anchor and every external \(J_z\) dominates its local star, recovering \(s\le4r\). The bound can be tested for an arbitrary collection of native patches.

A second improvement prices the *choices for the seed mates*. Fix the pre-seed metadata of the [patch decoder](patch-potentials-and-external-bundles.md), including the marked subset of seed-end classes. Make a simple graph \(L\) whose vertices are these ends. Retain as possible mates only ends at distinct original patches with equal class size and the same red-spot degrees in the supplied serial order. One may additionally try the putative registration using the recorded offsets and run forced triangle implications, deleting the candidate when it assigns two different mates to one class or gives incompatible offsets. A true pair passes all these tests. The graph is computable from the stored data, independently of the unknown answer.

Thus the unknown seed correspondence is a perfect matching of \(L\). At fixed metadata its logarithmic cost is at most
\[
 \log \#\operatorname{PM}(L)
      \ \le\ \tfrac12\sum_{v\in V(L)}\log\deg_L(v).
\]
For the inequality take two ordered perfect matchings. Their union consists of doubled edges and alternating even cycles. Orient each longer cycle so the first matching leaves its least vertex, and treat a doubled edge as a directed 2-cycle. The resulting permutation with allowed images recovers the two matchings. Counting all choices of an allowed image per vertex gives the square bound. A zero-degree vertex means there are no completions. A decoder may enumerate the compatible perfect matchings in a fixed order and then use the PR's ordinary triangle closure. This counts whole matchings and does not require transmitting an order of seeds.

A sufficient upper-bound target is that every native sphere admit a patch record with \(O(N)\) local metadata bits and \(\sum_v\log\deg_L(v)=O(N)\), with absolute constants. The record must include the patch selection or let the decoder compute it. Bounded patch size and bounded normalization degree already price the local fields linearly; the new estimate would then have to control the mate choices at that scale. With the PR's polylogarithmic patches the existing metadata estimate is \(O(N\log\log N)\), so saving seed bits alone would still leave a gap. The [nonabelian bad-bundle support theorem](nonabelian-support-of-bad-patch-bundles.md) supplies a restriction specific to genuine spheres. An [actual stalled sphere diagram](simply-connected-patch-block-with-stalled-triangle-registration.md) shows why normal generation does not automatically propagate every mate.

There is also a sequential version when the initial ambiguity graph is dense. From the same marked subset, take the least seed end whose mate has not yet been forced. List its compatible unpaired marked mates in an order computable from the chart and all registrations so far. Tentatively installing a candidate and closing any forced triangles may now reject it using several earlier registrations. Transmit the positive rank \(j_i\) of the true choice in this list and propagate before moving to the next least unresolved seed end. Ends forced by earlier choices require no bits. This decodes without a transmitted schedule. A self-delimiting binary integer code uses \(1+2\lfloor\log_2 j_i\rfloor\) bits for the step (and a singleton list can be taken for free). Hence a proof of \(\sum_i\log(1+j_i)=O(N)\) for a decoder-compatible ordering and some valid marked subset at linear metadata cost also suffices. This rank sum is a quantity one can measure on true sphere diagrams. A choice of ordering depending on untransmitted mates would invalidate the bound.

## Where a lower count could enter

There is now a sphere-intersection construction in which the single-cycle test succeeds for every input matching separately. Given a fixed-point-free involution on \(p\) sites, distinguish one occurrence at the cut of a doubled word. The resulting first-return map is conjugate to the full \(p\)-cycle. The unlabelled cyclic word determines the input chord diagram up to rotations and reversal. Consequently, for any selected family of \(M\) involutions whose ordered tangles cost at most \(t\), there are at least \(M/(2p)\) unlabelled cyclic patterns, all with sphere realizations of size \(O(p+t)\). The remaining lower-bound question is whether \((\log M)/(p+t)\) can tend to infinity. [Shifted runs, decoding and sphere cost](doubled-circle-words-and-shifted-run-returns.md)

On a fixed cubic plane map \(G_n\) with \(6n\) edges, PR 1 bounds the number of full-mod-two-rank planar-dipole tables by \(\exp((8/15)n\log n+O(n))\). The [shortest-cycle seed and component argument](half-seeds-and-component-localization-in-planar-dipoles.md) improves that coefficient to \(1/2\). At most an \(\exp(-\tfrac12 n\log n+O(n))\) fraction of all raw face matchings can support one of these tables. The rational-rank coefficient is \(2/3\). These are upper estimates on candidate populations. A full-rank fixture can have nontrivial facial group. In the seed-zero chart, the first non-native determinant-seven fixture has signed facial relators
\[
 ad,\ c^{-1}b^2,\ cd^2a^{-1},\ d^{-1}a^{-1},\
 ac^{-1}b^{-1},\ b^{-2}c,\ ca^{-1}b,\ d^{-1}c^{-1}ad^{-1}.
\]
Eliminating \(d=a^{-1}\), \(c=b^2\) and \(a=b^3\) leaves \(b^{-7},b^7\) and identity words. Its group is cyclic of order seven. [Dipole theorem and fixtures, pinned source](https://github.com/sashakolpakov/sphere/blob/efcbf7d16812a0e683c68728a9d65bc6f492d2e6/worklogs/planar-dipole-cycle-closure-matching-bound.md)

For a constructive lower bound, let \(A_n\) count **distinct actually supplied** candidate tables on one fixed rooted \(G_n\), and \(p_n\) be the fraction passing the connected-planar surface and trivial facial group tests. The [plane-map inverse](cubic-plane-edge-triples-and-the-sphere-group.md) gives \(S_{24n}\ge A_np_n/(576n)\). Proving \(\log A_n+\log p_n=\omega(n)\) on a sequence therefore suffices. The \(8/15\) theorem gives neither factor from below. A different option is to start with the factorial family whose two full cycles and symmetric monodromy are guaranteed, then estimate its small-host probability. That option has an all-sphere inverse as well. [One-face symmetric family and exact hosting threshold](symmetric-monodromy-on-the-one-face-chord-sector.md)

For the lower direction there is a concrete restriction on how to certify \(P=1\). If the original facial words successively force generators to be the identity solely by deleting already killed names, then the same witnesses recover all eliminated dipole matchings backwards. With zero residual rows this whole class has at most \(2^{29n+1}\) tables on fixed \(G\). Separately, if only \(k\) generators visit three distinct paired relators, the full-rank count is at most \(2^{41n}5^k(4k-1)!!\). Thus short conjugating words or entirely raw triangular presentations cannot by themselves retain a factorial number of tables in these sectors. A lower construction using this model needs a large enough residual system and enough generators visiting three distinct dipoles. [Raw-word inverse](literal-facial-peeling-and-residual-dipole-seeds.md) · [Three-dipole variable count](half-seeds-and-component-localization-in-planar-dipoles.md#how-many-generators-use-three-different-dipoles)
