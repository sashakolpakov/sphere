# Fixed dirty reversals, surviving bundles and source-facing data

At a dirty prefix with 2m live whole arms, reverse their spatial order AND the order within each fine arm before applying the ordinary open pooling table, if this prefix has the reversed phase. This is the reflection of the entire relative chart. In the original order S_0,...,S_(2m−2) the old rule selected right at even S, left at odd S. After reflection the rule selects left at even S and right at odd S, since S_j becomes S_(2m−2−j). The former odd data arms go to the continuing dirty child. The interiors of the old empty reserves still enter the first-pooling child, since the standard local four-arc rule is applied in the reflected coordinates, including the reflected source orientation. The unmatched outer reserve, if any, now escapes at the original left end. This changes the actual semantic clock program. For fixed choices the counting argument is given in [the phase-table theorem](fixed-dirty-phases-preserve-clock-entropy.md).

Here is an alternative inverse to using a uniform all-one terminal suffix. The closed spatial stadium is unnecessary. In the open register at most one old bundle escapes the regular pools at each temporal node. The outgoing unmatched bundle is the whole final passive tail past all remaining data in the reflected register. Under the ordinary two outer truncations of the [end-rail word proof](clean-leaf-clock-from-a-terminal-suffix.md), a gate at the other end misses its interiors. All later steps retain the unselectable tail in the appropriate extreme arm, either first or last in their chosen orientation. It therefore follows one child at every subsequent split, without division. Further joins concatenate new words at its ends. The original escaped subword is still consecutive (with orientation determined by the successive input reversals) in one final ordered rail. An eventual exterior closure replacing its old end occurrence with another must leave the marked interior sectors between the same two endpoints; this is the same hypothesis as in the open four-arc proof. Empty or endpoint-only tails need no marker list.

There are O(B) such escape events in the whole binary time tree. At terminal depth each register has at most a constant number of spatial packets, so there are O(B) surviving final bundle roots too. For each such root or escape, supply its actual terminal rail and the two extreme sectors of its consecutive occurrence interval, its source or retirement temporal node, type and orientation. All named vertices, edges, tetrahedron sectors and time nodes have O(N+B) choices. With N polynomial in n, this costs O(B log(N+B))=O(n) bits for B=2^h,n=Bh. The geometric inclusion of an escaped word is essential here: separately naming every sector or assuming a sequence of disjoint sectors is contiguous would have a different cost.

A root's inorder of first-pool markers gives its plane perfect binary tree when augmented by one plane forest shape. The concatenation law left subtree,new marker,right subtree is valid in the locally chosen oriented register. A reversal of the containing register reverses a whole inherited bundle, without changing its internal association. Decode recursively by the fixed phase word (or at most one orientation bit per subtree, O(n) total). Each merge's height above the equal-depth leaves gives its birth generation on the given dirty spine. The O(B) valid root/escape labels replace trying to guess an age independently at each of O(n) markers. Globally ordered leaf lists are recovered by reversing the deterministic adjacent pairing schedules at each root's named step, including which end escaped. This is a conditional inverse for the ordinary first-pooling markers and qualified fringe decorations, not an age rule for arbitrary dirty-opposite markers travelling with data.

## Why a phase is not a free data/record switch

For a given old reserve, its interior and a bordering external data slot are on opposite sides of the actual inward endpoint meridian. Choosing a different dirty phase can postpone using that endpoint by consuming its fellow. If this endpoint IS consumed while the old reserve is to enter the ordinary first pool, the external slot goes to the other child. Merely calling that other child dirty cannot simultaneously preserve the original first-pool transfer. The conditional probabilities for a favourable phase at successive contacts must refer to the actual favourable-run history; a post hoc short average over arbitrary runs is insufficient.

There is also an endpoint limitation in the one-sided collapsed family. Suppose the chosen target stays the nearest data slot to one boundary of its arm, and on that side each subsequent release to a clean packet is an interpacket seam. That target is then the first or last data in EACH such clean packet, up to the fixed finite padding. Splitting a clean packet at any other data pivot leaves the target at the same outside end of its retained half; dirty phases move or reflect whole arms and cannot put a different unqueried point between it and that end. Returning that side at an interpacket seam again puts it at the packet end. Disjoint bounded interval compression retains Omega(h/K) representatives on both sides of a Gaussian clean pivot, apart from a bounded number of its own deferred positions, since every other collapsed block of at most K positions still has a representative. For large h the chosen target cannot be that pivot as long as the stated endpoint property holds. A general design therefore needs a release onto an internal seam on this side, a transfer that breaks the maintained endpoint relation, or a different program. This is not a claim that the same endpoint property holds across arbitrary modified sources.

## Independent review

Root checked that S_j maps to S_(2m-2-j), preserving seam-index
parity and reversing left/right endpoint roles, while reversing
the 2m arms exchanges their parity. It checked the O(B) count of
escaped and terminal bundle roots and the O(B log(N+B)) endpoint,
time-node and orientation code. The whole-tail and no-interior-cut
hypotheses are essential: this argument cannot name an arbitrary
collection of detached markers as one interval. Given those actual
intervals, reversing whole inherited bundles and recording finite
orientation choices preserves the plane-tree birth-generation rule.

Root also checked the endpoint trap under its stated hypotheses.
Whole-arm moves and cuts at other data cannot insert a new data
site beyond the target on its protected side. If every subsequent
clean appearance places that side at a packet end, the target
cannot realize a pivot with Omega(h/K) remaining representatives
on that side. This does not rule out an internal release or a
source modification that explicitly changes the endpoint relation.
