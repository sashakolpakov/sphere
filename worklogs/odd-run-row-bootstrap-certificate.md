# Registering opposite rows by odd runs through already registered rows

Take the two planar contracted charts M_0 and M_1 of a bipartite four-colour crystallization on 2s native vertices. They come from the 023 and 123 spheres by contracting the 23 circles to row disks. Keep every native slot in each disk's cyclic order. The charts contain the colour-0 and colour-1 matching edges, respectively. There are k rows, each with an even number 2l of slots, and the sum of their l is s.

Matching a row between the charts and giving its cyclic offset and direction registers all its native slots. All row offsets and directions together have only exp(O(s)) possibilities: for a row of length 2l there are at most 4l choices, and sum log(4l)=O(s). The alternating 23 phases and the ordinary finite chart roles also have linear cost.

For the following combinatorial bootstrap, view a 01 circle as a cyclic list of the 23 rows visited by its native vertices. Start with a set of r known rows. One may add a row t whenever some 01 circle has t as its only unknown row in its ACTUAL support and has a nonzero signed visit count at t, counting white minus black slots. Odd multiplicity at t is sufficient, but not necessary. No deletion or geometric modification of the triangulation is involved.

If this process registers every row from some r seeds, the number of unlabelled inputs of size 2s having such a certificate is at most

    C^s r!

for an absolute C. The root-set choices and all local alignments are included. This supplies an exponential sector whenever r=O(s/log(2+s)). It is not asserted that every sphere admits that many seeds.

## One forcing witness

At the step that registers t, the witness circle has total signed count zero and nonzero signed count at t. Its known-row slots therefore have nonzero total signed count. Every consecutive even-length run has equally many black and white slots and contributes zero. At least one maximal consecutive run of known-row slots must consequently have odd length L. Its two adjacent slots both belong to t, since t is the only unknown row in this circle. The two edges exiting the run have opposite colours: its L-1 internal edges are an even alternating sequence.

Mark the first slot of this run in M_0, its backward exit colour b, and L. The first slot's own row is already registered. Follow its colour-b edge to obtain one outside row in chart M_b. Starting from the same slot, follow the alternating edges in the other direction through the L known slots, translating slots between charts using their registered row alignments. The last exit has colour 1-b and reaches the other occurrence of t in M_(1-b). Thus the two exits identify t in the two charts. They need not hit the same native slot: the stored cyclic offset and direction register the whole new row.

Only the prescribed L-1 interior steps are traversed before the last exit. This length matters when intermediate slots lie in several different known rows. A decoder may use this mark as soon as all the interior row translations needed for those steps are available. On a valid certificate, both exits then belong to the same true target row. If that row is already registered, the mark is redundant.

## Linear certificate cost and an order-free decoder

A witness circle can register at most one new row in the bootstrap: after its last unknown support row has been added it has no further unknown row. Choose one witness circle per nonseed addition. These circles are distinct and partition subsets of the native slots, so their marked runs have distinct start slots and

    sum of marked run lengths L <= 2s.

Marking the start slots and exit colours costs O(s) bits. Unary lengths, or compositions of a total at most 2s across these marks, also cost O(s). No column identifiers, lists of intermediate row names, or chronological registration order are transmitted.

Mark the r seed rows in each rooted planar chart and transmit their bijection at cost r!. Give every source row its cyclic alignment parameter. Thereafter scan the marked starts in a fixed canonical order. Apply the first mark whose starting row and all L internal slots can be read. Its two opposite-colour exits register the target row, unless that row has already been registered. Discard an inconsistent code. Inductively, every alignment read from a valid certificate agrees with the input: its already known translations are correct, so the fixed marked run and its two actual exits are correct. There is always a usable mark if unknown rows remain, since the first remaining step in the original bootstrap has all its required rows already registered. The original order is used only to prove this fact, not to decode.

Rooted planar maps with O(s) edges, the row phases, root subsets, run marks, lengths and row alignment parameters together have exp(O(s)) possibilities. After all rows are aligned, the two charts recover the original four-colour graph. Forgetting roots only reduces the number of unlabelled outputs. This proves the stated bound.

## The two-row forest as a special case

For a rational homology-sphere crystallization with k>1, the opposite signed incidence matrix has rank k-1 over Q, zero column sums and kernel generated by the all-ones vector. Consequently every proper subset of its columns is independent. A column supported on exactly two rows has the form a(e_r-e_t), with a nonzero: a zero column would contradict that independence. Columns of actual support one are excluded for the same reason. If p>=1 columns have actual support at least three, the remaining k-p columns are nonzero scalar multiples of graph incidence columns and form a forest on k row vertices, with p components. One root per component lets the signed bootstrap traverse this forest. If p=0, omitting any one column leaves a spanning tree and one root suffices. The k=1 case is already exponentially bounded by the two single-row planar charts and their cyclic alignment.

Thus the forest case gives C^s p! for p>=1, and C^s for p=0. This is the odd-run mechanism independently found by the upper agent. The general bootstrap formulation allows longer runs through several already registered rows, while keeping their total certificate length linear. Its missing universal ingredient is a small row seed set or an equally cheap initial registration family.

## Reusing a return with a laminar interval certificate

There is a stronger bootstrap with the SAME count C^s r!. At any stage, take a maximal consecutive component of known slots on ANY 01 circle. If it has odd length and its two exterior neighbours belong to the same unknown row t, add t. Other unknown rows may occur elsewhere on that circle. A circle can now be used repeatedly, and the sum of the witness lengths need not be linear.

The following finite marks replace the lengths. Orient every 01 circle canonically by taking colour 0 from black to white and colour 1 from white to black. At the first slot of every chosen witness run place an opening parenthesis; at its last slot place a closing parenthesis. At a singleton run the opening is read before the closing on that same slot. Store these marks at native slots in M_0. No return identifiers or arbitrary vertex addresses are included.

On a fixed circle the sets of known slots grow monotonically. Their connected components can grow and merge but cannot split. The chosen witness intervals are therefore disjoint or nested. Furthermore no slot can be a chosen first endpoint twice: after its first use the preceding slot's row has been added and remains known. The same argument applies to last endpoints. Thus at most one opening and one closing occur at a slot, so all marks have O(s)-bit cost. There is also a common linear cut for these cyclic intervals: the target of the last chosen witness on this circle was unknown at every earlier witness, and none of its slots belongs to any chosen run. Cut at any such slot for the proof. No cut position is transmitted.

For a marked start whose row is registered, follow the canonical 01 direction and count the nested parentheses, reading an opening before a closing at each slot. The first return of the counter to zero gives precisely its chosen end. Translate from one chart to the other only at registered rows. Postpone this start if an unregistered interior row prevents following the run. Marks from earlier processed runs remain in place, since a later outer run must still read its nested parentheses. Stop and reject malformed candidate data if a traversal repeats the start without closing.

The incoming edge at the start and the outgoing edge at the matched end have opposite colours because the intended run is odd. They identify the target row in the two charts as before. The reader checks the parity and alignment consistency. The target may already be registered, in which case the mark is redundant. As in the length decoder, correct known alignments determine the whole fixed witness path and its true exits, regardless of which usable start is processed first. The earliest original forcing step whose target is still unknown always has all its interior rows registered, so some usable witness remains until registration is complete.

This gives an order-free decoder with only finite slot marks, the seed matching and the same cyclic row parameters. It proves C^s r! for the stronger rule, including nested repeated uses of long and branching returns. The signed last-unknown rule above is a special case. No universal bound on the stronger rule's required seed count is asserted.

More generally the seed bijection need not be transmitted as an arbitrary permutation. If the two marked input maps determine a candidate family of at most K seed partial bijections, and a suitable member followed by this bootstrap registers every row, the count is at most K C^s. A universal exponential estimate would therefore also follow from a universally available seed family of size exp(O(s)), even if its members register linearly many rows initially. Such a family is not supplied by the decoder theorem.

## Independent reviews

The upper agent independently checked the original root proof with explicit run lengths, including readiness, seed roots, row phases and the sum-of-lengths budget. It then supplied the laminar repeated-return rule. Root independently checked that monotone known components give laminar intervals, that an endpoint cannot be selected twice, and that a last-used target supplies an untransmitted cut of each cyclic parenthesis system. The finite-mark decoder retains nested old marks and postpones unknown interior rows, so it requires neither run lengths nor a registration schedule.

Root also checked the signed incidence convention against the actual opposite presentation: entries are white minus black native occurrences. The nonzero signed-count argument therefore broadens the initial mod-two forest proof to rational homology spheres. It does not assume that all nonzero signed entries are odd.
