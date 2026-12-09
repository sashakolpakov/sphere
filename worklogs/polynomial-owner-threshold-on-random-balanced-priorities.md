# A polynomial owner threshold on a majority of balanced priorities

Use the [separated original-leaf construction](independent-original-leaf-cuts.md), B=2^h and n=(3h+2)B. Choose independently across leaves. Within each leaf take either the uniform permutation or a uniform increasing heap labelling of its fixed [middle-split Cartesian tree](balanced-leaf-priority-entropy.md). The latter sample space has at least (h! exp(−O(h)))^B elements. The separate depth-layered law can give a deeper residual block zero chance at the next step and is excluded from this argument.

## Controlling all child packets

Condition on the assignments through construction height d−1. The child words and old increasing runs are fixed. For a contiguous subword J of one old run, count by s_old(J) the original leaf bands for which J contains both endpoints of a remaining designated gap.

Each nonempty original leaf segment in an old increasing run is an entire block between previously chosen gaps, with the two leaf ends also treated as boundaries. Adjacent original entries on an unchosen or never-designated gap stay chronologically consecutive. The sides of any used gap stay in different increasing runs from the first split on. Each leaf band is a rank interval and so meets an increasing run in just one segment. Thus only the two ends of J can contain partial leaf blocks.

In the uniform law, a complete cuttable block is hit by the next level with probability at least 1/(h−d+1). This remains true for fixed-tree uniform heap labellings. The exposed prefix is ancestor-closed, and each maximal nonempty inorder interval of remaining gaps is precisely the inorder set of one residual component subtree. The rest is a uniform linear extension of this remaining forest. By uniform interleaving, the subtree supplies the next label with probability its size divided by h−d+1. Different leaves remain independent conditional on all their exposed prefixes.

Consequently if s_old(J)≥m, the conditional probability of no level-d cut in J is at most exp(−(m−2)/h), using one complete cuttable block in each of at least m−2 leaves. Each packet W resulting from the cuts is one of the pre-cut candidate intervals with no internal level-d cut. Its number s(W) of original leaf bands with a genuinely FUTURE designated gap wholly inside W is at most s_old(W). At each height all the old words have total length at most n, so there are at most n² candidate intervals; there are at most n heights. These estimates are uniform in the exposed history. Taking m=2+ceil(6h log(2n)), the union bound shows that with probability at least 1−n^(-2) every packet at every merge satisfies s(W)≤m=O(h²). There is no conditioning on a particular realized future cycle, gate or packet.

## The leaf owner bound in the complete material graph

At any original-leaf query q in F, take one pending y>q in each paid [upper-run population](upper-run-populations-and-owner-transfers.md) and choose the last upper pivot T<y in that run. Then q<T<y and no upper query below y occurs later before q. Distinct paid children give different upper runs and frames. Each increasing rank band contributes at most one frame: if a later larger rank of its band has already been queried, either y has itself been queried in the band, or that newer pivot supersedes T for y.

When the separation ancestor X puts T's band and F in opposite children, F is on the left and T on the right. Every X cap lies between q and T in rank, and could not have occurred after T before q, since it would supersede T for y. Hence all such T lie in the single right packet D_i immediately before the left packet containing q, with none if q is in the first left packet. This uses no hypothesis on q being a cycle vertex or on the identity of its donor.

At most 2s(D_i)+1 representatives come from D_i. Remove its s(D_i) future-cuttable leaf segments. Each removed band supplies at most one frame. Each of the at most s(D_i)+1 complementary sections stays chronologically contiguous in the full word: its consecutive increasing pairs have no possible future optional cut, and before a first separation mandatory cuts cannot divide an increasing adjacent pair. All its ranks exceed q, so that section intersects just one upper run before q and represents at most one paid child. This accounts for arbitrary later insertions in the removed bands.

The other possible bands are F itself and the cap band of each ancestor of F, at most h+1 bands. Nonancestral cap bands are already in the right-child case at their separation ancestor. All together the birth inventory at any original leaf query is at most

    h (2 max_W s(W)+1) + h+1 paid children, plus at most two free children.

## Full cycle cost

Every nontrivial increasing time edge is a spoke of a cap triple with an original leaf endpoint. If that endpoint is its recipient, its birth inventory bounds the spoke's weight. If it is the donor, the sum of all its outgoing weights is at most its birth inventory plus an absolute constant, by [owner-list conservation](cap-band-conservation-and-the-upper-cycle-tail.md). Every time spoke thus has actual weight O(h³) on the high-probability event. All remaining occupied arrows lie on the disjoint increasing rank bands, a forest. Hence β(G_{>t})=0 above C h³, including when some individual cap-chain edges are much heavier. At all smaller thresholds β=O(n) by bounded visibility degree. Integration against dt/(1+t) yields total O(n log(2+h)).

The [geometric owner-forest reconstruction](logarithmic-owner-cycle-integral.md) costs O(n log h) tetrahedra on at least half of this entropy-rich sample space. The logarithmic input count is Ω(n log h), so the result reaches the entropy scale and does not establish an unbounded rate per tetrahedron. The exceptional exponentially heavy cycle previously constructed with fixed balanced shape is consistent with this probability bound.

Root independently reviewed the pre-cut conditioning, component interleaving, partial endpoints and uniform union bound, the arbitrary-query frame localization, the intact complementary sections, and the actual leaf-endpoint weight and forest conclusions. They pass for both stated laws. The [sublinear cycle-density reduction](sublinear-threshold-cycle-density-suffices.md) gives the weaker remaining target at powers h^ε.
