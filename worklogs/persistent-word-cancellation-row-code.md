# Repeated nonabelian row forcing with persistent cancellation blocks

This extends the [within-chart jump decoder](nonabelian-row-registration-by-within-chart-jumps.md). It allows repeated use of one 01 return, and does not transmit run lengths, cancellation times, or a registration schedule. It retains the actual cost of pairing jump endpoints inside rows.

Use the two transposed planar charts M_0 and M_1 of a bipartite four-colour crystallization on 2s native vertices. Their vertices are the 23 rows. Give each native 01 circle its canonical orientation, taking colour 0 from black to white and colour 1 from white to black. A row's registration identifies all its slots across the two charts by a cyclic offset and direction.

Start with r registered rows and allow the following monotone process on the true input.

1. A cancelled native interval remains contracted permanently. If two surviving occurrences of the same UNREGISTERED row have opposite signs, and every surviving occurrence between them is in a registered row, one may cancel the two occurrences and the full intervening native interval. Previously cancelled blocks inside this interval remain recorded inside it. This is an adjacent inverse-letter cancellation after registered letters are set to the identity. Cyclic cancellations are allowed.
2. On the effective circle after these contractions, an odd maximal run of registered-row slots with both exterior neighbours in the same unregistered row t may register t. Other unknown rows can occur elsewhere on the return. A row once registered stays registered.

Suppose some history reaches every row. Let j_(u,i) count the endpoints of the history's chosen cancellation pairs in row u and chart i, where chart i is determined by the exterior-edge colour of that cancelled interval. Then these inputs have a certificate count bounded by

    r! exp[O(s + sum_(u,i) j_(u,i) log(1+j_(u,i)))].

Here sum j_(u,i)<=2s. In particular the extra cost is linear if the numbers of jump endpoints per row and chart are uniformly bounded. A decoder-known seed family of size K may replace r!, exactly as in the physical row decoder. No universal bound on the seed family or jump cost is claimed.

## The monotone set of resolved native slots

At any stage let R contain all slots whose rows are registered, together with all native intervals already cancelled. This set only grows. Each new cancellation has its two endpoints outside R and its entire interior in R. Its endpoints are never surviving slots again, so every native slot is a cancellation endpoint at most once.

A maximal effective run of registered slots lies in one component C of R on its native circle. Expand the contracted intervals to identify this component: its exterior neighbours are precisely the surviving unregistered slots bounding the effective run. The first and last SURVIVING slots of the run lie in registered rows. Record the native interval I between those two slots; cancelled blocks at the two ends of C, if present, are omitted from I. Every earlier cancellation block is wholly inside I or disjoint from it, since its interior contains no surviving endpoint of I.

If a later cancellation meets C, it contains all of C: its endpoints are outside the then-current R, which contains C. Thus it cannot cut across I. If it contains C, all surviving old slots of I disappear together from later effective walks. Otherwise those old slots remain one uninterrupted registered run. A later maximal registered run either contains this old run, or is disjoint from it. The chosen witness intervals I and all cancellation intervals therefore form one laminar family on each circle.

There is no cyclic-root ambiguity. Stop making cancellations on a circle after its last use as a forcing witness; this never affects operations on other circles. Choose an exterior target slot that survives at this last use. Its row was unknown at every earlier use, and this slot was never cancelled. All chosen witness and cancellation intervals avoid it. Cutting there proves the laminar statements for ordinary linear intervals. The decoder need not know or transmit this cut.

## Each witness endpoint also needs only a finite mark

Mark an opening parenthesis at a witness's first surviving native slot and a closing parenthesis at its last. At a singleton read opening before closing. No slot can be a first endpoint twice. After a witness is used, its preceding surviving target slot becomes registered and joins the same component of R. A later cancellation cannot remove that predecessor while keeping the old first slot: it would have to cut a component of R. If the first slot itself is cancelled, it can never be chosen again. The same reasoning applies to last endpoints.

Moreover a witness endpoint cannot later become a cancellation endpoint, because its row is already registered. It cannot have been an earlier cancellation endpoint either, because it is a surviving slot. Thus these marks require only a fixed finite alphabet at native slots. Retain all old parentheses after their witness has been processed.

## All jumps can be stored at once

Every cancellation interval has even native length: its endpoints have opposite bipartite signs. Its two exterior 01 edges have the same colour i. Store a paired jump between the two endpoints in their ONE common row of M_i. Traversing an exterior edge, making this jump, and traversing the other exterior edge has the effect of one colour-i edge. Adjacent blocks can be traversed as one chain of same-chart jumps.

Store every chosen pair, including nested pairs. A current outer jump skips the old blocks inside it. Starting a walk inside an old recorded interval remains possible in the original charts; no native slots have been erased from those charts. The jump endpoints are disjoint, so each table is a partial matching. There are at most (j-1)!! pairings on j chosen endpoints in a given row and chart. Subset and colour marks cost O(s), and these within-row pairing tables give the displayed extra entropy.

The crucial persistence fact is that a jump made LATER than a witness cannot change that witness's own walk. By laminarity it either misses its interval or encloses the whole interval; in the latter case its endpoints are not encountered between the witness's start and end. It cannot replace either exterior target slot by a jump endpoint, since that target row becomes registered immediately after the witness and is never an unknown cancellation endpoint thereafter. Thus both exterior exit walks are preserved as well.

When a later witness uses a jump containing earlier witness intervals, it skips their complete parenthesis pairs. Skipping a balanced parenthesis subfamily does not change the matching of the later start with its own end. A future witness never lies strictly inside an earlier witness without that earlier interval first being wholly cancelled, in which case no future surviving endpoint lies there. Consequently future parentheses also cannot disrupt an earlier witness's counter.

## Deterministic reconstruction

The two rooted planar maps, the marked seed sets, a seed matching, and every row's cyclic offset and direction cost r! exp(O(s)). Add the finite witness parentheses and the within-chart jump tables. All tables are permanent; no activation times are supplied.

For a known marked start, walk in the canonical 01 direction. On each colour edge apply all same-chart jumps encountered before reaching its next surviving slot. At a surviving slot a translation to the other chart needs that row's registration. Postpone the start if this is unavailable. Read its parentheses, opening before closing, until the counter first returns to zero. Jumping past entire balanced earlier subfamilies is harmless. Reject malformed looping or inconsistent candidate data.

On a valid code this reproduces the exact effective odd run chosen in the history. Its incoming and outgoing exits have opposite colours and identify its target row in the two charts. Apply its stored cyclic alignment; a target already registered makes the mark redundant. Correctness follows inductively from the correct known translations and the persistence fact. If unknown rows remain, the earliest original forcing step whose target remains unknown has all its required interior row translations available. Hence some usable mark exists, independently of the decoder's order.

After all rows are registered, the two charts reconstruct the original graph. The finite map and mark costs and the explicit jump pairing costs give the claimed bound. The original pure-power rule is included: after the registered letters are erased, persistent adjacent cancellations produce a nonzero pure power of t; the surviving registered slots then have nonzero signed total, so one of their runs is odd. This implication uses actual free cancellation, not merely vanishing exponent sums or trivial normal closure of all relators together.

## Independent review

The upper agent independently read the final proof and checked the cyclic, nested and adjacent-block cases. In particular it verified both exterior exit walks: between an old surviving endpoint and its target lie only older cancelled blocks, and the target can never become a later unknown cancellation endpoint. It also checked that trimming cancelled end blocks from a raw resolved component does not create interleaving witness intervals, that skipped old parentheses form balanced complete families, and that a surviving final target supplies the common cyclic cut. This audits the persistent certificate, with its within-row pairing term still present.
