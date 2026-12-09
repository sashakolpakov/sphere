# Independent leaf cuts and disjoint cap triples

Take a binary cap construction of height h with K original entries per leaf, K≥2h+2. Choose h gaps in each leaf after positions 2,4,…,2h, using one-based indexing, and independently permute its h strict ancestor levels onto these gaps. At a level-j merge cut the gap assigned to j in every original leaf on each side, in addition to all previous increasing-run boundaries. A child with r leaves has r increasing runs. The instruction supplies exactly r new cuts, giving the required 2r packets. Continue with the usual left-packet, cap, right-packet merge.

An originally adjacent pair in one leaf remains consecutive in time until its own gap is cut. An intact pair lies inside an increasing run and travels in one child packet unless specifically split. Other packet insertions cannot separate it. Thus every independently specified new gap is available, even when the assignments from different leaves fall inside the same old run. The two sides of a used cut belong thereafter to different increasing runs, since old run boundaries persist. In the final word each leaf occupies exactly h+1 distinct time runs, in h+1 intervals of consecutive ranks.

The h assigned gaps split each leaf into indivisible chunks of at least two entries. These chunks already exist as intact subwords at every intermediate stage. At a leaf every run starts and ends with such a chunk. A new optional cut is between chunks. Consequently each child packet starts and ends with a complete chunk: its endpoints are either inherited old run endpoints or the two sides of a newly selected leaf gap. A new parent run starts with the left packet and ends with the right packet, which proves the invariant at the next level.

Every last-left entry x is the last point of its leaf chunk and is now permanently followed by its cap. No later cut can break that bond, since all optional cuts lie within original leaves and a mandatory boundary never splits an old increasing run. Thus x cannot again be last-left. It cannot be first-right either: its chunk has at least two points and x is not its first. The same argument with the two ends reversed applies to every first-right entry. A cap always has its original two immediate neighbours and never occurs as an endpoint. Therefore every cap triple consists of two original leaf entries and its new cap, and **all cap triples over the full hierarchy are vertex-disjoint**.

The compulsory atom partition consists of these triples and the remaining singleton leaf entries. Its squared mass sum is at most 3n deterministically. Every nontrivial ascending time adjacency is internal to a cap triple. Every ascending empty rectangle is consequently adjacent in rank or time as in the [bounded cap proof](increasing-packets-with-linear-funnel.md). A last-left entry can split into a rank successor and a time successor but has at most one distinct ascending predecessor. A first-right entry can have two distinct predecessors but only one ascending successor. All rank bands are increasing chains. A cap's two possible time neighbours lie in opposite original leaf subtrees of its construction node.

The usual recursive decoder identifies the cap rank band, both projected child words, and the cut boundaries for each child at each level. Following those boundaries to their original leaves recovers every private permutation without marks. Thus the family contains exactly (h!)^(2^h) ordinary permutations on n=2^h(K+h) entries. K=2h+2 gives log multiplicity Ω(n log h). For uniform choices the ordered levels along a leaf's h gaps form an independent uniform permutation. Each leaf has the corresponding ordinary random Cartesian tree. Distinct leaf assignments are independent; a consistent specification of tᵢ distinct level/gap pairs in each leaf i has probability equal to the product of the reciprocals of h(h−1)⋯(h−tᵢ+1).

More generally, take m≥h predesignated separated gaps with all end chunks of size at least two, and choose independent uniform injections of h levels into these m slots. Only h slots actually split the final leaf, so the same triple theorem holds. One can take m=Ch and K≥2m+2. The number of codes is now ((m)(m−1)⋯(m−h+1))^(2^h), and the probability of any consistent prescribed slots at t levels is at most (m−h+1)^(−t), including across leaves by independence.

This supplies independent gap priorities and bounded atoms. It does not bound the weighted donor cycle integral. In particular the disjointness of the three-point time junctions does not bound the number of active cards transported at them.

## Exact parameters and independent review

For the minimal separated choice K=2h+2, the construction has

    n = (3h+2) 2^h,
    Lambda = 5h 2^h + 1,
    number of caps = h 2^h,
    log(number of words) = 2^h log(h!).

Root independently checked the intact-pair induction, whole-chunk endpoint
invariant, and recursive recovery of each assigned level from the ordinary
word. Two gaps can lie in one child run; this causes no problem because
the number of packets is the number of old runs plus the number of new
cuts, rather than one prescribed cut per run. There are exactly h*2^h
disjoint triples, leaving 2^(h+1) singleton entries. Thus the squared atom
mass sum is exactly (9h+2)*2^h. In particular no probabilistic atom estimate
is needed for this family.

The full increasing-visibility graph consists of the increasing chains in
the original leaf and cap rank bands, and the two ascending time edges
inside each cap triple. Different bands contribute no further increasing
rank-adjacent edge: at either boundary of a cap band the putative rank
successor occurs earlier in time. There are 2^(h+1)-1 bands. Their chain
edges form a forest. At each construction node, any one cap-to-left-child
time edge and one cap-to-right-child time edge connect the three already
connected band groups. Induction gives a spanning tree after choosing two
such edges at each internal node. The full visibility graph consequently
has cycle rank (2h-2)*2^h+2.

For the weighted occupied owner graph, retaining just its rank-chain edges
is still a forest, even when some potential gates have weight zero. Hence
the sum of the weights of all time edges is an upper bound for the optimal
rejected weight R. This is only a sufficient reduction; it may discard
many expensive edges that the maximum-weight forest could retain. No bound
on that sum, or on R, is inferred from the number of disjoint triples.

## The two blockers of a leaf gap

Let x,x+1 be consecutive ranks in an original leaf whose gap was cut at level j. The first left-child ancestor at or above j, if it exists, puts a cap U immediately after x. U is the least query rank above x+1 strictly between the times of x and x+1. There is no such upper query if no left-child ancestor exists. Dually the first right-child ancestor at or above j puts a cap immediately before x+1 and supplies the greatest intervening lower query, if it exists.

For a cut already on the left, the local intervening word consists of this first cap followed by one right packet. For a cut on the right the initial intervening word is wholly below the leaf and x is a run end. It stays an exposed run end in every subsequent right-child embedding. At the first left embedding its own left packet is immediately followed by U; the previously intervening material is below the leaf, every later cap of that same node in the gap is larger and all its right child entries exceed all its caps. Still higher insertions are outside that entire rank band and cannot improve its minimum above the gap. The argument for the lower blocker reverses the two ends. At a cap cᵢ with i>1 the upper blocker between cᵢ₋₁ and cᵢ is the first point of the previous right packet: locally the gap contains precisely that increasing right packet followed by the increasing left packet below both caps, and higher insertions again lie outside the node.

Consequently the upper blocker levels along a leaf are obtained by applying the fixed nondecreasing map j ↦ first left-child level at or above j to its permuted gap labels, with an infinity convention at the end. At equal finite blocker levels their actual cap ranks increase in leaf order. For a b card transported intact into a leaf by a time donor at the i-th gap, any target representative it carries lies above Uᵢ. If that same intact card survives to be promoted across the k-th gap by a rank donor, it must have stayed below Uⱼ at every intervening rank transfer through k. Leaving for an upper cap leaves this whole lower leaf band permanently. Hence Uᵢ is a strict suffix minimum of the blocker list ending at k. Card births and visits begin new episodes. This restricts the possible packets of origin but does not bound their widths.

## A lower bound for the raw count of record transitions

For each increasing rank-successor pair r,r+1, take the open time interval
between its members, discard ranks greater than r, and enumerate its
left-to-right maxima. Count consecutive maxima that are consecutive in
the original time order and have nonconsecutive ranks. Let W be the sum
over these rank-successor pairs. This statistic counts potential changes
of the neighbouring frame in a policy that merges rank arrows and keeps
time-arrow frames. Consecutive changes may cancel before the frame is used.

On the separated full family above, W is at least a constant times
h²2^h, independently of all leaf priorities. To see this, take any
height-j construction node X and let m=2^(j−1) be the number of leaves
in its left child. Write its packets as Lᵢ,cᵢ,Dᵢ. In the parent word the
open gap from cᵢ₋₁ to cᵢ comprises Dᵢ₋₁ above cᵢ₋₁ and the increasing
Lᵢ below cᵢ₋₁. Ancestor insertions have ranks outside X. Those above
X disappear when taking the indicated subword, and those below X cannot
obscure a left-packet record. Thus every consecutive pair inside Lᵢ
whose time bond stays intact is a consecutive pair of maxima for this gap.

The left child contains m(j−1) old caps. For each such cap c except the
first cap of its own construction node, the permanently attached
last-left entry followed by c is a nonconsecutive-rank pair. Indeed the
previous cap rank lies strictly between the two ranks. The whole time
bond stays in one Lᵢ. There are at most m−1 first caps to discard. L₁
contains at most m−1 old caps in total, since it is increasing within
one old run and the different caps of any one construction node stay
separated by its inherited mandatory run boundaries. The other left
packets therefore supply at least m(j−3)+2 contributions to W from X.
The rank pairs indexing these contributions belong to X's own cap band,
so different construction nodes charge different pairs. Summing over
2^(h−j) nodes of each height j≥4 proves the bound. When K=2h+2 this
is Ω(nh), including on the balanced Cartesian subfamily.

This rules out pricing a unit for every one of those record transitions
in a proof seeking a polylogarithmic-in-h mean cost. It places no lower
bound on actual wrapper traffic or on the weighted owner cycle integral:
a transferred frame can cease to lie on the target route before the next
rank endpoint is processed. The calculation uses h assigned cuts per
original leaf.
