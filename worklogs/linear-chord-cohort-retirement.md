# A fixed online policy with a linear chord budget

Start the maintained forward tree with k native right targets in its one
initial payload gap. Query a uniform permutation, using the corresponding
one-use left owners in their reference order. All k! matching records are
available. The exact model is `Model(k)`; no odd-separator writes or earlier
unknown-cost phase are needed. The old payload can split into two residual
payloads at a query. This is already part of the material ordered-bank rule.

Fix an integer D>=1 independent of k. Use the native endpoint anchors on
every path. Do not add geometric anchors in this policy. At the birth of
each of its three non-b connector tokens, with d occupied structural child
cohorts, designate:

- all d cohorts if d<=D;
- the largest min(d,1+floor(d/8)) cohorts if d>D.

Break ties by spatial order. On the first query in each designated cohort,
anchor immediately before that token's original child. Until this visit
the child is an unchanged off-path subtree in one copy of the token.
After the visit none of its remaining targets traverses any copy of the
parent token. All requests for a write are determined from its old path.
No future query is consulted.

## Deterministic chord accounting

Let S be the actual number of internal added chords, P the number of
designated cohorts over the complete execution, and L the sum of the three
new connector degrees over all k writes. The two owners receive at most
two attachments per internal mark in total and at most four native or
connector attachments; the centre has at most one child. Thus
\[
L\le 2S+5k.
\]
For every born token, the number of its designated cohorts is at most
D+1+d/8. There are at most 3k such tokens, so
\[
8P\le L+24(D+1)k.
\]
Each designated cohort requests at most one chord; endpoint and duplicate
requests can only save chords. There are no other internal marks. Hence
\[
S\le P,\qquad
6S\le(24D+29)k.
\]
This is a bound for every input permutation, not an expected bound or an
assumption about the route lengths. More generally, an additional base
policy making S_0 marks on the same realized paths gives
6S<=8S_0+(24D+29)k.

The fraction need not be one eighth. If each higher-degree token designates
at most `1 + floor(alpha * d)` children, with fixed `0 <= alpha < 1/2`,
the same accounting gives
\[
(1-2\alpha)S\le S_0+[3(D+1)+5\alpha]k.
\]
This permits stronger retirement at any fixed fraction below one half,
with no new route-cost assumption. Approaching one half makes the bound's
constant grow; the formula alone gives no improved routing estimate.

Every visit to a designated cohort is paid once in P. A token of birth
degree at most D has no unpaid nonterminal visits. At a higher-degree token,
any undesignated structural cohort had mass O(m_birth/(d+1)) at its birth.
The rule here concerns the three connector tokens only. Departing b tokens
are included in the branching accounting below, but receive no extra
retirement flags in this implementation.

## What would now suffice for sphere growth

Let Q be the aggregate ordinary fan length. With all nodes initially fresh,
the exact route model has Q=F+2k. The
[birth-cut record lemma](random-birth-cuts-and-branch-visits.md) applies to
arbitrary native payload sizes: a local-payload hit is terminal and there
is only one per query. Its expected branching cost is O(k log k) for fixed
D, because S=O(k).

The four-occurrence theorem holds for any forward anchor list, so the
archive mesh has
\[
N=O_D(k+\sqrt{kQ}).
\]
Consequently this particular policy would prove superexponential sphere
growth if
\[
\mathbb E Q=o(k\log^2 k).
\]
Equivalently, it suffices to bound its aggregate unpaid unary cost by that
order, since branching and paid-cohort visits are already bounded more
strongly. In fact only non-b unpaid unary visits need to be estimated:
there is no b--b lookup edge, so any route has at most one more b occurrence
than non-b occurrences. If every connector birth degree were at most D,
all its structural cohorts would be designated and the total non-b visits
would be at most 3kD; the same domination would give Q=O(kD). The policy
does not guarantee that degree hypothesis.

Markov's inequality would retain at least half of the k! records
at N=o(k log k); the fixed-palette and unbased readout losses remain
exp(O(N)) times a polynomial in k.

**The required unary-cost estimate is not proved.** In particular, the
birth-mass decrease is not a current-path heavy/light decomposition: an
older child may have had a larger birth mass than a newer parent. The
linear chord budget alone does not bound Q.

## Exact implementation

Run `random_phase_routing.py --direct --no-geometric --retire-fraction`.
The default D is eight; `--small-degree` changes it. The checker audits the
displayed slot and chord inequalities, original-child transport, absence of
later visits through retired cohorts, and immutable birth suffixes.
Its 320 regression executions also cover the earlier separator setup,
geometric denominators one and three, and the previous retirement modes.
These executions validate the implementation and accounting, not the missing
asymptotic estimate.

The direct 12-write policy has also been executed on the actual tetrahedral
carrier through the explicit-anchor interface of `maintained_owner_routes.py`.
It matches Q=72 and S=27, with observed physical blue-edge multiplicity at
most two. All intermediate sphere, owner-record, aperture and full routing
tree identity checks pass. This confirms the new policy's material
implementation; it does not establish its expected route cost.
