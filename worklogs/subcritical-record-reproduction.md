# The lower bound can tolerate imperfect record cleanup

The [disposable-pocket plan](disposable-guard-pockets-and-clock-entropy.md) seeks to register every old guard without creating a new unpaired reference event. A quantitative deficit in record reproduction would also suffice for a superexponential lower bound.

Let B=2^h and n=Theta(Bh). At each temporal node, the logical children inherit ordered subsequences of the current guards. Choose the child containing at least half of the pending guards to be physical class zero, where the registration module is available. The other child carries its unregistered guards forward. This costs one phase bit per temporal node and does not restrict the data pivots.

Write P_d for the total pending guards before level d, p_d for those registered there, and b_(d+1) for new events belonging to the original data program. Suppose b_d<=C B, and cleanup of the p_d guards creates at most (1-delta)p_d new unpaired events, where 0<delta<=1 may depend on h. All new events must satisfy the same physical cap/order/guard invariant as the old ones. Locally paired cleanup events do not count as pending, but their cost is charged below.

Then p_d>=P_d/2 and

    P_(d+1) <= P_d - delta p_d + b_(d+1)
             <= (1-delta/2) P_d + b_(d+1).

With initial P_0=O(B), summing the first inequality gives sum_d p_d=O(n/delta). Therefore sum_d P_d=O(n/delta), the total number of newly created events is O(n/delta), and the terminal queue is O(B/delta). This is a geometric-series/potential argument, not a probabilistic estimate.

## Decoding deferred guards

For each birth cohort, the guards not registered at a step all continue into the single physical-class-one child. Its current order splits into a registered subsequence and one continuing subsequence. Once their two orders are supplied, an interleaving costs at most one bit per guard at that visit. Summed over all cohorts and visits this is O(n/delta) bits.

Give each registered or terminal guard its delay in unary. The total unary length is bounded by births plus pending visits, hence O(n/delta). The registering temporal node and the delay determine the unique birth ancestor in the binary temporal tree. Phase bits identify physical children. Thus the ordered lists can be assigned to their birth cohorts without naming an arbitrary old node for every guard. This requires an actual ordered archive list at registration, an actual final order for terminal pending guards, and persistence of their reference incidences or an independently paired local inverse.

The birth rail within a temporal node must also be determined by a bounded role label, as in the original two-sheet construction, or have an independently charged registration. An arbitrary extra choice of one of N old rails for each new cleanup event would cost logarithmically many bits per event and is not supplied by the unary age code. Any such additional cost must be included in a(h) below.

Alternatively, at O(B/delta) terminal records arbitrary terminal pairings cost O((B/delta) log(B/delta))=O(n/delta) bits in the regime delta^(-1)=o(log h). This fallback does not replace the order-transfer hypothesis at internal levels.

## The allowable loss for a thin superexponential margin

Suppose the original data family has exp(c n log h) distinct clock records. Suppose all additional tetrahedra and inverse-description bits cost at most a(h) per pending visit/event, including local source corrections, and the baseline carrier costs O(n). The total size and ambiguity budget is O(a(h)n/delta), with a(h)>=1. Consequently this route gives a superexponential sphere lower bound whenever

    a(h)/delta = o(log h).

After fixed-palette erasure, local inverse choices, deferred-order coding and size pigeonholing, the logarithmic count is at least c n log h - O(a(h)n/delta). At N=O(a(h)n/delta), its rate per tetrahedron diverges at least on the scale delta log h/a(h).

For example, a bounded-cost batch of k old records that leaves at most k-1 new unpaired records has delta=1/k. Any k=o(log h) retains a superexponential margin. If the batch's per-record geometry or inverse costs O(log k), the sufficient condition becomes k log k=o(log h). The batch operation and the same record invariant for its outputs must be proved; a numerical deficit in anonymous objects is not enough.

No such contracting geometric batch is claimed here. The result specifies how much imperfection the final construction can afford, so the search need not insist on zero new events or an exactly linear-size carrier.
