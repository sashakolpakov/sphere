# Threshold marks and inherited component fragments

Use the [linear odd-key initialization](one-random-phase-reduction.md) followed by a uniform permutation of the remaining \(k\) keys. Every native payload in that phase is a singleton. Existing source material has linear size. In the lookup phase, at the birth of a fresh connector designate a structural child precisely when its present [frontier count](frontier-cohort-retirement.md) exceeds a threshold \(B\ge1\). Evaluate the fresh connectors from children to parent. The ordinary native endpoint marks remain available. No fraction-of-degree cap is imposed on this policy.

A new connector of degree \(d\) has birth frontier at most \(Bd\), since an unmarked child contributes at most \(B\) and a marked child contributes one. Hence the sum of fresh birth frontiers is \(O(B(k+S))\), where \(S\) is the number of internal added diagonals. The initial tree in this version costs a further \(O(k)\) historical edge traversals and \(O(k)\) marks if its snapshot is swept separately. For the component argument below, give the initial nonroot component roots their own initial lists, or take the threshold policy directly on the old tree and separately price visits to surviving initial tokens. In particular the bound on fresh frontiers alone does not certify the latter option's old path cost. A once-only old sweep adds marks on old-to-old edges until the old suffix expires.

## A deterministic bound on pending components

Let G be the current number of nonempty native payload gaps and p the number of still-pending designated edges. Delete those edges to obtain p+1 components, and let f(C) count the visible ports of a component. Across these components each native gap is counted once, and each pending edge supplies one boundary port at its parent. Consequently
\[
\sum_C(f(C)-1)=(G+p)-(p+1)=G-1.
\]
A still-pending component has the same frontier as when its incoming edge was designated: no query has entered its subtree, and queries outside it transport the original child intact. Its frontier is therefore greater than B. While targets remain the root component has at least one port, giving
\[
Bp\le G-1.
\]
The empty final tree has p=0 separately. This bounds simultaneous pending edges at **all depths**, not only at one level. It is an occupancy bound and does not bound the number of edges created and consumed over the whole history.

## What an inherited large component costs

Work with ordered visible-port lists, whose entries have fixed positive masses until their first hit. A pending edge protects a component whose frontier consists of its currently visible list, and selecting this edge cuts before its child. When a path traverses several pending edges, consecutive ones cut the path between the corresponding components. At a visited component the other old visible ports divide by pivot rank between the two banks. Consider a **residual piece** that stays behind a new pending edge as an individual child, with its old port list restricted to one contiguous sublist on one side of the pivot. For the nonroot components entered on a pending edge, their two bank pieces have separate attachments at their old entry station. Every such piece of frontier greater than \(B\) is designated separately when attached to a new connector. The terminal anchor can further divide the last component; its endpoint's hanging branches occupy the segment closest to the query rank on each bank. With singleton payloads the consumed payload produces no replacement inside the old list. A further old-sweep cut can also subdivide a residual before attachment. Reading one side of the ordered original search path gives the relevant contiguous sublists. Additional subdivisions discard candidate comparisons.

Call a protected component with \(r>B\) visible ports a root of a fragment family when its list is newly assembled, initially supplied, or lacks this individual residual attachment. Follow its protected residual descendants only while each one keeps a single contiguous old sublist in this manner. Do not follow an exposed piece into a merge. All pivots in one such family come from the original \(r\) ports, and each port can be a pivot there at most once. Before a family's pivot, its actual residual interval lies in the corresponding unfinished interval of the Cartesian tree of the original ports, with first-hit times as priorities. Indeed, any previous family pivot strictly inside a later residual would have separated its two ends permanently. A first hit in an exposed fragment that left this family cannot lie strictly inside a later retained sublist either. A pivot in a retained component of frontier greater than \(B\) thus requires a Cartesian subtree of more than \(B\) original ports.

Conditionally on the state when the family is formed, order weights of the first hits by the numbers \(m_i\) of unqueried targets in its ports. Put \(K=\sum_i m_i\). Uniform future queries give the same relative first-hit order as independent exponential clocks of rates \(m_i\). The expected number of family activations is
\[
O\!\left(1+\frac rB\log\!\left(1+\frac Kr\right)\right).
\]
For completeness, an original port whose Cartesian subtree has more than \(B\) entries is the earliest of a window of at least \(B/2\) entries to one side, including itself. For windows to the right, partition the eligible indices into consecutive aligned blocks of \(\lfloor B/4\rfloor\) entries. For each nonempty eligible block the denominator in its first-hit probability contains the suffix of that block plus the full next block, except for a bounded end adjustment; an eligible index has room for its full window, so use full original blocks for this estimate. Summing the rates divided by these decreasing denominators gives at most \(\log(1+W/W')\) by the integral inequality, with \(W,W'\) the masses of a block and its successor. Since \(W'\ge\lfloor B/4\rfloor\), summing by concavity gives the displayed bound. The opposite direction is identical; bounded \(B\) follows directly from the trivial bound \(r\). If all port masses are comparable the logarithm can be replaced by a constant. The same weighted Cartesian estimate is recorded in [the cohort analysis](random-cohort-cartesian-size.md).

## The inflow of newly assembled lists

There is a complementary bound for edges leading into a fixed physical station. Its proof and the remaining sum over new births appear below.

Summing the conditional bound over all fragment-family roots gives a sufficient charge for inherited protected components. To apply it globally one must count every protected edge at its actual birth, including new roots when several small residuals are joined, fresh connector groups protected by another connector, and a residual from the unprotected working-root component if it cannot be assigned to a preceding family. Untouched pending edges retain their own previously counted families. The additional initial snapshot marks, if used, require their stated separate linear charge. Thus the proposed estimate \(\mathbb E S=O(k+k\log k/B)\) still requires an expected bound on the total of the displayed root charges (or a sharper shared accounting). The partition of a single large list is controlled; the same ports can enter several newly assembled lists over time.

In particular, the instantaneous pending-component bound does not count these repeated births. A marked edge is consumed at most once, but its residual ports may be exposed and merged again. No global bound on their births is asserted here.

## The sufficient estimate and executable policy

For this policy, once the initial old material has its linear sweep charge, the lifetime certificate gives the deterministic bound Q=O(B(k+S)). The archive estimate therefore gives
\[
N=O\bigl(\sqrt B\,(k+S)\bigr).
\]
There is no independence assumption in this step: it is a bound for each realized schedule. If the still-unproved estimate E S=O(k+k log(k)/B) held uniformly in B, then
\[
\mathbb E N=O\bigl(k\sqrt B+k\log(k)/\sqrt B\bigr).
\]
Taking B of order log(k) would give O(k sqrt(log(k))) expected tetrahedra. Markov's inequality would retain at least half of the k! records at that size, before the established exponential readout loss. This is a conditional implication, not a proved sphere-growth bound.

The [phase driver](random_phase_routing.py) implements `--retire-frontier-above B`, with bottom-up connector registration. It checks the birth-frontier estimate and, on its fully audited small runs, the component-excess identity and pending-edge capacity above. Eighty executions cover direct and singleton-gap initializations, five sizes, two seeds and four thresholds. The optional exact component-potential audit also passes on the direct runs. These are finite invariant checks, not an estimate of total shortcut growth.

The direct 20-write schedule with seed 23 and B=2 was replayed in the actual tetrahedral carrier. Its four first-hit retirements all became internal chords; total ordinary fan length was 151, and the largest observed physical blue-edge multiplicity was two. The native sphere, owner-record, aperture and complete tree-identity checks all passed. The direct multi-key replay validates this implementation; the inherited-fragment argument above retains its singleton-payload hypothesis.

## Charge a threshold edge to the birth list of its child

Fix one nonworking connector token \(v\), retain its entire ordered birth list of \(r_v\) visible ports, and let \(M_v\) be their total target mass. Every visible port of every later copy of \(v\) comes from a different still-unhit port of this one list. Different copies of \(v\) use disjoint subsets. Indeed, a target retaining \(v\) has its original suffix below \(v\). No fresh connector can appear on that suffix. An original pending port keeps its cohort and pending edge together up to the first query in it. That query removes \(v\) from the entire cohort. An original native payload likewise stays intact up to first use, when the terminal landmark removes \(v\). Operations may discard further ports from surviving copies. They cannot introduce or split one below a retained connector. Reassembly above \(v\) thus leaves the birth list that pays for it unchanged.

Consider every first traversal of a threshold-designated edge whose child is a copy of \(v\). The copy had more than \(B\) visible ports at designation and its whole subtree stayed intact until first traversal. The pivot first hits an original birth port. If two original ports still occur in this copy, no original port strictly between them was first hit earlier. Indeed, their targets lay in a common ancestor copy of \(v\) at that earlier time, whose descendant ranks form an interval. A pivot strictly between them would have put them on different banks, and copies of a fixed token never merge. Each charged pivot therefore has a subtree of more than \(B\) entries in the weighted Cartesian tree of the single birth list. Distinct consumed designations into copies of \(v\) charge distinct pivots. Conditional on birth, their expected number is zero for \(r_v\le B\), and otherwise at most
\[
O\!\left(\frac{r_v}{B}\log\!\left(1+\frac{M_v}{r_v}\right)\right).
\]
The window estimate above proves this bound. Regrouping work now enters through the frontier sizes of newly born tokens. The inequality \(r_v\le B d_v\) by itself still leaves the total structural degree dependent on the number of designated edges being estimated.

In the singleton lookup phase the same charge applies to nonworking \(b\) stations. Give every initial nonworking \(b\) its own snapshot identity, and start a new identity whenever a far daughter leaves the working root. Subsequent copies inherit this identity. A surviving suffix acquires no fresh child, and a station's own native payload, if present, has only one target. Its local hit cannot create a second charge to its original port. The working root itself never occurs as the child of a threshold mark. Initial material and any separate snapshot sweep require their own cost as above. In the direct many-key initialization an off-root \(b\) may itself be the terminal of a still-large gap, so the singleton argument does not apply verbatim. The aggregate of the displayed birth costs remains to be bounded.

## How a maximum sentinel filters a new connector's side slots

Hold the largest key \(Y\) to the last write, with the other pending keys in uniform order. Use the [sentinel lookup tree](sentinel-spine-sweep.md) and anchor both the last common station and the first off-spine station on each query when present. Every new connector lies on the route to \(Y\). At one such connector \(v\), list its *birth* off-spine children \(C_1,\ldots,C_d\) in increasing key order. The child leading to \(Y\) comes last and has no index in this list. Let \(m_i>0\) be the size of \(C_i\). Let \(T_i\) count all non-sentinel keys in the later side children and in the child leading to \(Y\). Assign any nonnegative weight \(w_i\) known at birth to \(C_i\), for example the present visible-frontier size of that side child.

Say that a birth child transfers at \(v\) if its whole old edge becomes an outgoing edge of a copy of \(v\) that leaves the spine before any query in \(C_i\). Conditional on the birth state, the expected total transferred weight is exactly
\[
\sum_{i=1}^d w_i\,\frac{T_i}{m_i+T_i}.
\]
Indeed, a query outside the subtree on its smaller side keeps the spine suffix at \(v\) untouched. A query in an earlier remaining side slot has divergence \(v\); the copy of \(v\) containing \(Y\) keeps every higher side slot intact. A query in \(C_i\) while it is still attached has the first-off-spine anchor at the entry of \(C_i\). This detaches that edge from both copies of \(v\). A query in a higher side slot or the \(Y\)-child places all of \(C_i\) on the smaller bank of the old \(v\), in a copy that has lost \(Y\). Thus transfer occurs precisely when the earliest query among the \(m_i+T_i\) eligible keys is higher. Its conditional probability is the stated ratio, including zero if only the reserved sentinel lies beyond \(C_i\). Linearity gives the formula without independence between slots.

This prices side edges that leave a connector intact. Any residual edge along the former spine and the visible lists assembled at later connectors have their own charges. The formula alone gives no uniform fractional saving on a child of small mass facing a large higher-rank tail.
