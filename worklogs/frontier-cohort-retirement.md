# Lifetime lookup cost from the frontier at birth

Use the [single random phase](one-random-phase-reduction.md) or the direct native gap with forward anchors. At the birth of a new nonworking token, some of its occupied structural child cohorts can be designated for retirement at their first traversal. Such a cohort is **pending** until that traversal. Its original child edge survives intact at a single copy of its parent until the first query in the cohort. On that query a landmark at the child removes the cohort from all future routes through that parent. Local payloads need not be singletons.

For a current nonroot station \(u\), inspect its descendant tree downwards. Count one port for its own nonempty native payload, if present. At each outgoing edge that still leads through a pending designated cohort, count one port and stop on that branch. At every other child continue the search. Equivalently, if \(p(u)\) denotes the indicator of a nonempty local payload, the current frontier count satisfies
\[
f(u)=p(u)+\sum_{c\ \mathrm{pending}}1
             +\sum_{c\ \mathrm{unmarked}} f(c).
\]
Stopping at a local payload does not stop the exploration into other structural children of the same station. A child frontier here is evaluated on its actual current copy and current pending edges. The formula counts occurrences of the exposed ports. The subtrees of different structural children are disjoint.

For a newly born non-\(b\) token \(v\), use the snapshot **after** choosing its designated slots and denote this number by \(f_{\rm birth}(v)\). Future marks or cancellations are not used to make the snapshot. Then
\[
\#\{\text{later lookup visits to all copies of }v\}
\ \le\ f_{\rm birth}(v).
\]
In fact, for any later target whose path still contains \(v\), the suffix from \(v\) to that target's original native terminal is the unchanged sequence of birth edges on the corresponding copies. Trace this path in the birth snapshot to its first port. If it is a pending designated edge, a current visit must traverse that slot before it has been retired. The first such query retires it and no following visit to \(v\) can use this same port. If the port is a native payload, consider the first query in that *birth gap*. Before it, every still-pending member of the gap follows one path to the same terminal occurrence. If the path no longer contains \(v\), it never regains the token. Otherwise the native endpoint landmark detaches the terminal from the prefix containing \(v\) on both banks. Thus the split gap's two residual payloads cannot produce a second charge. The token being priced is non-\(b\), so it is not itself that terminal. These arguments also apply when operations outside the birth subtree have already bypassed \(v\) on some targets.

Summing the inequality over the at most three new non-\(b\) connector tokens per write bounds all non-\(b\) visits by \(\sum_v f_{\rm birth}(v)\). A lookup edge never joins two \(b\) occurrences: the blue endpoints of each physical lookup face are distinct. Thus a path has at most one more \(b\) occurrence than non-\(b\) occurrences. Including the two native closing pages, the aggregate ordinary fan length in the direct one-gap initialization satisfies
\[
Q\le 2\sum_v f_{\rm birth}(v)+O(k).
\]
The bound is deterministic for the realized schedule and flags.

The value \(f(c)\) may be used to rank structural children at a new owner. For example, designate every slot for degrees at most \(D\), and the largest \(1+\lfloor d/8\rfloor\) by child frontier at higher degrees. Compute the connector children before their parents; existing child frontiers use the current partial table. The selection uses only present-state data. The [linear chord bound](linear-chord-cohort-retirement.md) counts requests, so it applies with the same constants to this choice. Pending heavy frontiers contribute one apiece in the recurrence, while unprotected children contribute the sum of their actual exposed ports. A bound of \(o(k\log^2 k)\) on the expected sum of the birth frontiers would suffice for the sphere count with fixed \(D\). Such an amortized estimate remains open.

## Executable certificate

The [exact routing model](forward_tree_model.py) now stores `pending` on each incoming designated edge and recomputes `frontier` by the displayed recurrence. The [phase checker](random_phase_routing.py) clears a pending edge when its first hit supplies an anchor, registers the three fresh connectors from children to parents, and checks the lifetime bound separately for every phase-born token. `--rank-frontier` selects cohorts using the current frontier instead of their target mass. In a direct phase it also checks the explicit aggregate inequality `phase_length <= 2 * non_b_visits + 2 * count`.

The implementation passed 640 executions combining direct and separator initializations, geometric and native-only marks, both geometric denominators 1 and 3, sizes 2 through 32, two seeds, four retirement modes, and both cohort rankings. These checks cover pending-edge persistence, immutable birth suffixes, the lifetime certificate, and the slot/chord budgets. They verify the stated finite invariants; they do not establish an asymptotic bound for the frontier sum.

The additional `--audit-components` option (direct, native-only phase) uses [exact rational arithmetic](frontier_component_potential.py) to check the weighted comparison recurrence below, the actual before/split/after potential identity, component-visit accounting, and the per-write birth-frontier bound. It passed 363 positive integer weight lists and 60 policy executions across five sizes, two seeds, three degree thresholds, and both cohort rankings. The reported signed debt is a diagnostic of the remaining quantity to bound, not a fitted rate.

## How many components does a lookup enter?

For the distinct policy that marks every child whose frontier exceeds a given threshold, a large inherited residual can be followed until its frontier becomes small. Its subsequent merger into a new list needs a separate charge. [Threshold fragmentation](threshold-frontier-fragmentation.md)

Remove all still-pending designated edges from the current lookup tree. Each resulting component counts its own payloads and the outgoing designated slots on its boundary as visible ports. The target determines a path of components: in each nonlast component it chooses one designated slot, and in the last one it chooses its native payload. Every such slot is consumed on its first traversal. Thus the total number of component visits in the entire execution is at most \(P+k\), where \(P\) counts the original designations, including any that subsequently require no extra diagonal. For the fixed-degree fractional policy this is \(O_D(k)\) deterministically.

With no other internal marks, consider the old visible ports of a visited component. All except the one consumed move to its less-than or greater-than bank according to their ranks. An intact designated cohort cannot split across these banks on a query outside it, and the same holds for an untouched native gap. A consumed native gap can supply new child payloads; those are new ports in this accounting. At a new hub, residual groups from different previously visited components can enter the same unmarked component. Thus a surviving port can share a component again with ports that a previous search separated.

For comparison, suppose a fixed component initially carries \(r\) disjoint ports of positive target masses \(m_1,\ldots,m_r\) in rank order, and thereafter each pivot simply separates the two remaining lists, with no merging or addition of ports. Under a uniform order of the underlying targets, ports \(i<j\) share a list when one of them is chosen exactly when the first hit in \([i,j]\) is at an endpoint. The probability is \((m_i+m_j)/(m_i+\cdots+m_j)\). Summing the \(m_j\) term for fixed \(i\) gives at most \(\log((\sum_jm_j)/m_i)\) by the cumulative-sum integral inequality, and the other term has the symmetric bound. The expected sum of the sizes of the lists searched is therefore \(O(r\log(k+1))\). The component-visit count in the actual lookup process does not control the effect of its merges.

## An exact potential for the adaptive merges

For the actual ordered visible-port list of each active component set
\[
\Phi(C)=\sum_{i<j}\frac{m_i+m_j}{m_i+\cdots+m_j}.
\]
Use zero for an empty or singleton list. At a write let \(j_C\) be the chosen port of each visited component \(C\). Temporarily discard that port and regard the lists strictly to its left and right as separate. Keep each unvisited component list unchanged in this comparison. Write \(\Phi_{\rm split}\) for the sum of potentials in this temporary collection and \(\Delta_t=\Phi_{\rm actual\ after}-\Phi_{\rm split}\). Thus \(\Delta_t\) includes the native child payloads, fresh designated ports, all endpoint connections, and all partial mergers. It has no imposed sign.

Conditioned on the preceding state and on visiting \(C\), the query is a uniformly random remaining target under its root. Its port has probability proportional to its target mass. The random-pivot comparison argument above, or its one-step recursion, gives
\[
\mathbb E\left[\Phi(C)-\Phi(C_{<j_C})-\Phi(C_{>j_C})\mid C\text{ visited, preceding state}\right]=|C|-1,
\]
where \(|C|\) is the number of visible ports. Summing with the visit indicators uses no independence between nested components. Telescoping over all writes yields the exact identity
\[
\mathbb E\sum_t\sum_{C\text{ visited at }t} (|C|-1)
   =\Phi_{\rm initial}-\mathbb E\Phi_{\rm final}
      +\mathbb E\sum_t\Delta_t.
\]
In the direct one-gap initialization both endpoint potentials are zero.

Let \(W_t=\sum_{C\text{ visited at }t}|C|\) and let \(P_t\) count the new designations. Every previously visible port exposed below a fresh connector after this write either came from a visited component or is newly created. A pending edge into an unvisited component retains its parent-side boundary, so ports inside it cannot become newly visible without crossing that boundary. Each old surviving visible port is allocated to only one bank copy. At most two new native payloads and \(P_t\) marked structural ports are created. Therefore each of the at most three connector frontiers is at most \(W_t+P_t+2\). Together with the linear totals for \(P_t\) and the number of component visits this gives
\[
\mathbb E\sum_v f_{\rm birth}(v)
  \le O_D(k)+3\,\mathbb E\sum_t\Delta_t
\]
in the direct fixed-\(D\) policy. The possible factor three allows a still-exposed occurrence to be counted from multiple fresh ancestors. The remaining estimate concerns the **signed net potential created by regrouping**. The small number of component visits alone does not bound this sum.

## A reachable comb with positive regrouping cost

Start the direct one-gap policy on keys \(0,1,\ldots,2q\). Assume every connector of structural degree one designates its sole child, as in the fixed-\(D\) policy. First query the odd keys in decreasing order, from \(2q-1\) to \(1\). Each query hits the payload at the working root, hence has source-to-terminal distance zero. The new far daughter of that root carries the even singleton just above the pivot, together with the previous connector chain on that side. The new connector path has three degree-one tokens, and all three outgoing structural edges are pending. Induction leaves a comb with \(q\) such headers. Its even payloads occur in increasing rank order from the working root to the end of the comb. Each of its unmarked components has one or two visible ports: where there is a tooth they are its even singleton and the continuation, and intermediate headers have just the continuation.

Query the largest key \(2q\). All \(3q\) pending edges are first-hit, so in particular each old far \(b\) daughter is a marked station on this route. The \(q\) smaller singleton teeth now lie on the near bank. The root retains its zero payload and the fresh near owner receives one child for each other surviving singleton. Designating a new edge to one of these singleton children exposes one unit-mass structural port; leaving it unmarked exposes one unit-mass native payload. Thus the new root component has exactly \(q\) unit-mass ports, for every choice of designations at the new owner. Every old component was visited and its temporary split lists were empty or singletons. Therefore \(W_t=4q+1\) and
\[
\Delta_t=2\sum_{d=1}^{q-1}\frac{q-d}{d+1}
        =2((q+1)H_q-2q)=\Theta(q\log q).
\]

The same pre-state also rules out a uniform constant bound on \(\mathbb E[\Delta_t\mid\text{state}]/\mathbb E[W_t\mid\text{state}]\). On querying \(2j\), all \(j\) smaller singleton teeth enter the new root component as a consecutive block of unit masses. The larger ranks are beyond this block, so they do not enter denominators for its internal pairs. Every old visited list still has at most two ports, hence zero split potential, and old unvisited components stay behind their original pending edges. Thus \(\Delta_t\ge2((j+1)H_j-2j)\) for \(j\ge1\), and \(W_t\le4q+1\). A uniform next query has \(j\ge q/2\) with probability at least one half. This is a conditional one-write effect. The history leading to the specified comb is constrained and its long last access spends many distinct designated ports, so it does not contradict a smaller total expectation over a random whole execution.
