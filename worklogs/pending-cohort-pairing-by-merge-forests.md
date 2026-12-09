# Recovering all generations on a pending spine by plane forests

The [terminal-suffix argument](clean-leaf-clock-from-a-terminal-suffix.md) can identify the clean ancestor of an entire pending spine, rather than the birth time of just a clean-query marker. A binary merge forest can then recover the different birth times on that spine without an independent age label at every marker. This note separates the combinatorial inverse from its remaining material readout requirements.

## Ordered merge process

Start with L ordered one-marker bundles. At each step pair adjacent bundles from the left. Replace each pair by

    left bundle, one NEW marker, right bundle.

If one bundle is unpaired at the right end, retire it to a protected end suffix. Continue with the new bundles, and eventually stop with an ordered list of active bundles. A retired bundle is never divided and never receives another marker of this process. Irrelevant markers from other processes may occur between its markers; the stated order concerns the indicated markers alone.

The process defines a plane full binary forest. Its leaves are the initial markers; its internal vertices are the new merge markers. The word in each bundle is its tree's inorder traversal. A bundle that retires at an earlier step is to the RIGHT of every bundle still active after that step. Consequently the initial spatial order of the final forest is:

    final active bundles, then retired bundles in reverse retirement order.

At most exp(O(M)) ordered plane forest shapes have M total vertices. Given the concatenated inorder list of the M actual marker occurrences and one shape, there is a unique assignment of those occurrences to its vertices. No permutation of marker names is transmitted.

Every active bundle after step j has a perfect binary tree of height j: this follows by induction because ALL its two inputs came from step j-1. Retiring an unpaired bundle does not change the heights of the others. Thus the birth step of an internal marker is its tree height above the original leaves; leaves have step zero. An arbitrary guessed shape can be rejected unless both children at every internal vertex have equal heights and the resulting forest satisfies the stated retirement rule. Using all plane forests is only an exponential overcount.

## Finding the pending spine from a terminal address

In the clean/dirty clock program let t be a clean prefix and let a=t b, b in {0,1}, be one of its two dirty children. Its maximal pending spine consists of a,a0,a00,... . A pending marker may be an initial clean-born marker, or may be introduced by a first pooling at ANY dirty node on this spine.

Under the proved ordinary end transport, its final address is

    a 0^R 1^S = t b 0^R 1^S.

For an initial marker R>=1 unless a was already terminal. A dirty-born marker has R>=1 automatically, because its birth pooling already outputs to child zero. All nonroot clean t end in 1. Therefore the beginning of the last zero-run gives at most two candidates for |t|; adding the root and an already-terminal child gives at most four possible t, and b is then the next address letter. This is a bounded list of pending SPINES for every marker, including dirty-born markers. It does not give the individual dirty birth time on its own.

For M markers, choose their candidate spines at cost at most 4^M. For one chosen spine a, group its terminal subsequences by R. A smaller R is an earlier retirement and belongs farther right in the reconstructed order. Concatenate these subsequences in decreasing R, reading each terminal word in its recorded positive orientation. At maximal R, any final active roots and a last-step retired root share the same terminal rail; their actual order there supplies the required order. A forest shape now recovers every marker's birth step j. Initial leaves were born at t. An internal vertex of height j>=1 was born at the dirty prefix a0^(j-1).

This gives exp(O(M)) possible age-and-order assignments in total. The forest code uses the terminal occurrence order and a constant candidate list per occurrence. It does not charge M independent choices among h ancestor depths.

## Matching to historical records

Suppose the output also supplies, on the actual historical rail of each temporal node, the ordered other halves of these records. Distinguish the two geometric parities and any finite local endpoint roles. If the birth operation matches the live and historical lists in order, up to a known or finite orientation choice, then the recovered birth prefixes and within-cohort orders pair ALL these pending records with their historical halves. At a dirty node use the first-pooling cohort; its opposite births in the clean child are a different class. Wrong counts or incompatible local types are rejected.

Naming O(B) temporal nodes, terminal and historical rails, and their origins and orientations costs exp(O(B log n))=exp(O(n)) when n=Bh and B=2^h. Finite flags on O(n) material occurrences, the candidate-spine choices and the forests also cost exp(O(n)). Hence these hypotheses give exponential ambiguity for all pending-record pairings, including internal dirty generations.

## Native AC bridge tokens and scope

A particularly direct candidate half-record is the actual short bridge in the AC link: AC H_x H_y for a reduced first bridge, or the two AC tetrahedra meeting at its middle V direction for an unreduced opposite bridge. These are bounded local patterns in the final material, with a known grouping of the two tetrahedra in the latter case. Their spent endpoint witnesses are never selected again. Ordinary later temporal sheets contain no AC edge, shields contain no AC-interior face, and later source/trunk apertures use other witness occurrences. Under this ordinary-source invariant the bridge patterns persist and their order can be read on the final AC rail.

For regular pooling, the old left reserve interior, the newly inserted first bridge and the old right reserve interior occur in that order in the new reserve. This is the local word hypothesis above. The open-end suffix theorem gives the retirement rule. The central bridge bank lies on the historical middle rail in the original source order. These facts suggest applying the forest decoder directly to actual AC bridge halves, so that vanished large shield cells and a separate timestamp on each small cap are unnecessary.

There are still explicit material obligations when this is used in an enriched lower construction. Its modified sources must preserve these bridge patterns, their placement inside the designated pending reserves, and the end-word invariant. A cap or a special Q/data attachment must have a proved finite association with its bridge half if the desired clock readout uses that cap. This note does not infer such an association from vertex names, and it does not decode the dirty-opposite records born inside clean data arms. Those records are not governed by this binary pooling forest. Nor does a pairing theorem alone identify original base slots without the causal or reference-graph inverse required by the construction.

## Independent audit and ordinary bridge incidences

At a fixed step all active trees have equal height. Removing the last unmatched tree leaves that invariant intact. The final list followed by earlier escaped blocks in reverse escape order is the original left-to-right forest. If a last-step escape and survivors share a rail, their order on that rail is correct by the [open tail calculation](clean-leaf-clock-from-a-terminal-suffix.md). This verifies the stated exponential bound including the root and terminal-child cases.

In the ordinary register the first bridge has one AC H_x H_y tetrahedron on each bank. The unreduced opposite bridge has two H_x V+ AC and V+ H_y AC tetrahedra meeting at their actual V+AC facet. Later temporal sheets omit AC, a shield has no AC-interior face, and later ordinary source/trunk cuts omit these spent bridge interiors. At inward r_1,l_2 the old left interior, new first bridge and old right interior occur in order. Thus ordinary native pending bridge placements satisfy the tree hypothesis. Enriched sources still require their own custody check.

## Opposite markers at the next clean interpacket boundaries

At a dirty node d consider an opposite seam lying BETWEEN two packets in its clean child d1. Require the next clean boundary cut g to use an available endpoint of this seam's empty connector [l,r]. The adjacent clean arms are R_i and L_(i+1). If g=l, its immediate successor is r. The first bridge over R_i uses r as its right shield buffer. The old g-to-r passive interior is the right fringe of this new pending connector. If g=r, its immediate predecessor is l. The opposite bridge over L_(i+1) uses l as left retained buffer and the old l-to-g interior precedes the new bridge in the connector. These are the actual between-cut AC subarcs followed by the four-arc calculation, untouched by the front shield. Charge O(B) open-end and terminal cases independently.

Each new clean bridge has just one interpacket-boundary end. Its pending forest leaf can therefore carry at most ONE designated opposite bridge from the immediately preceding dirty level. Mark that old bridge separately from any other passive entries in the fringe. Its terminal address is the address of the new leaf. Filter to the chosen pending spine and decorate each initial forest leaf by its optional preceding/following marker; all later inorder pooling/retirement is unchanged. The bounded candidate-spine choices and finite leaf decorations cost exp(O(n)). The decorated forest identifies the encompassing clean bridge's ordered historical slot, hence its one former interpacket boundary and the designated opposite event of dirty parent d. This also requires the old historical opposite bridge list on its actual parent rail. An internal seam of a single clean packet need not encounter a gate in this transition. Arbitrary selected special r sites need not fall in the interpacket class.

## Indexing a subsequent first-source report

Let m be the number of clean packets at a fixed parent t. Its chosen initial child b has real arms F_0,...,F_(m−1) in positive order. An interior clean first bridge corresponds to seam S_j between F_j and F_(j+1). When the physical first child is L, its contributing data pivot belongs to packet j. For the R-first layout, the data pivot is at the other end and belongs to packet j+1. The fixed layout and an end/side bit distinguish the two possible ordered parents.

In the next dirty transition the k-th first source consumes S_(2k) and S_(2k+1). Its archive order and endpoint role thus identify old j up to two candidates. If a special report is materially associated to this subsequent first bridge, its recovered age gives clean t one step earlier and its position gives k. This is a causal ordered-parent readout at bounded ambiguity per report. That bridge must actually be pending or independently registered after an enriched rear.

Without additional spatial shifts, the number of immediately following zero dirty transitions for data in either half of parent i is the number of trailing binary zeros of i, cut off at terminal depth. At each dirty transition, even i gives new index floor(i/2) in the continuing dirty child; odd releases to the clean child. Include i=0 among the exceptional end positions. Thus across all clean nodes with Q total pivots at most Q/2^K+O(B) parent positions have K or more initial zero transitions. Any q>=c n distinct candidate parents retain a linear subcollection of bounded delay for a sufficiently large constant K. This does not force a particular residue. For even i the opposite join across F_i lies between O_(i/2−1) and O_(i/2) in the odd output. In the usual consecutive pairing this is interpacket exactly when i/2 is even, whereas immediate odd release from arm i/2 in the continuing child requires i/2 odd.
