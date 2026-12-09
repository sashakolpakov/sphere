# A sparse antichain of clocks still carries superexponential entropy

This reduction applies to the actual clean/dirty program with independent Gaussian-counted offsets. It changes the required readout, not the current geometric construction. Use the single original-base query forest from [the fixed-profile theorem](gaussian-clock-entropy-and-cheap-fixed-forest.md). Write B=2^h and n=Bh. Its family P has

    log |P| >= M log h - C_0 n,
    M = n/3 + O(B),
    sum_v log(1+L_v) <= C_1 n.

Here v runs over queried original data slots and L_v is its original-base interval size, including slots never queried. The constants are absolute. The depth of every queried slot, together with its original base and slot identity, determines the program. In particular the complete depth records on this fixed forest are distinct.

Fix an integer K. Delete every query node whose original interval has more than K slots, and call that set J. Then

    |J| <= C_1 n / log(K+1).

Its identities are fixed across P. Erasing just these depths identifies at most h^|J| complete records, irrespective of any dependence between the clocks. Thus the set R of remaining partial depth records satisfies

    log |R| >= (M-|J|) log h - C_0 n.

Choose a sufficiently large constant K, independent of h, so C_1/log(K+1)<1/12. For all sufficiently large h this lower bound is at least (n/5)log h-O(n). The particular constant 1/5 is inessential.

## Near-full entropy permits any prescribed linear-size mask

There is a stronger conclusion than a choice of a favourable rank class. The total number Q of queries satisfies Q=M+O(B), so B log h=O(n) gives

    |P| >= h^Q exp(-C_2 n).

Let A be ANY predetermined subset of the queried original slots and let q=|A|. There are at most h^(Q-q) possible depth records outside A. Pigeonholing by these complementary records leaves one subfamily P_A of size at least

    |P_A| >= h^q exp(-C_2 n)

in which every depth outside A is fixed. Its A-depth records are distinct, by the full replay inverse. The same inequality bounds the number of A-projections without first fixing complementary records. No independence is used. Thus every prescribed mask with q>=c n, for fixed c>0, retains superexponential entropy. The constant in the O(n) deficit is independent of the mask.

The surviving small query nodes form disjoint maximal rooted subtrees of the original query forest. Each is supported in the original interval at its root, of length at most K, and contains at most K query nodes. These intervals are disjoint within each base, including any unqueried slots. Choose A to consist of their ROOTS. Since these components cover Q-|J| nodes,

    q >= (Q-|J|)/K >= n/(5K)

for sufficiently large h. The selected slots form an antichain in each original-base query tree. More importantly, each selected query is the FIRST data query in its entire bounded interval. The displayed near-full-entropy bound applies to this specific mask; a favourable unknown rank is unnecessary. All nonselected query depths can be fixed on the counted subfamily. This does not fix their incoming packets, pivot offsets, or geometric charts, which may depend on earlier selected clocks.

If an actual sphere realization reads the A-depth record with exp(O(n)) ambiguity at O(n) tetrahedra, its logarithmic count is Omega_K(n log h). An overhead a(h)=o(log h) also suffices, with the corresponding finite-palette and inverse costs charged.

## The retained query can be the only query in its interval

An even more disposable mask consists of bounded-interval LEAVES of the query forest. There are linearly many such leaves for one fixed sufficiently large K. Let ell be the total number of query leaves and q_v the number of query nodes in the subtree at v. At each nonleaf choose one continuing child. The resulting disjoint downward chains partition the Q nodes into exactly ell chains, of positive lengths m_1,...,m_ell. Each node's queried subtree contains the remaining suffix of its chain. Therefore

    C_1 n >= sum_v log q_v
          >= sum_j log(m_j!)
          >= sum_j (m_j log m_j - m_j)
          >= Q log(Q/ell) - Q.

The first inequality follows from q_v<=L_v and the fixed logarithmic interval budget; the last is convexity. Since Q>=n/4 eventually, this gives

    ell >= c_0 n,       c_0 = exp(-4 C_1-1)/4 > 0.

Choose the constant K so C_1/log(K+1)<c_0/2. At most c_0 n/2 query nodes of any kind have L_v>K. Thus the fixed mask A of all query leaves with L_v<=K has q>=c_0 n/2. Its original intervals are disjoint within each base. Each such interval contains exactly one original slot that is EVER queried in the entire fixed-profile family; the other at most K-1 slots are never queried. Its selected leaf is their first and only data query.

Apply the arbitrary-mask theorem to this A. There are at least h^q exp(-C_2 n) programs after all other query depths have been fixed. Hence the lower-bound geometry may focus on these one-use bounded intervals. Retiring such an interval at its selected event loses no later queried-slot clock within it. A geometric implementation must still account for its unqueried padding, its contribution to packet lengths and routing, and the physical base/time attachments; none of these are erased by this counting lemma.

## Disjoint bounded parent/leaf pairs

The retained leaf can also have its actual query parent inside a bounded interval. At most B leaves have no query parent. At most 2C_1 n/log(K+1) leaves have a parent with original interval larger than K, since every query node has at most two children. Increase the fixed constant K so this latter number is less than c_0 n/4. Since B=o(n), at least c_0 n/2 leaves eventually have a parent whose interval has at most K slots.

Take the inclusion-maximal intervals among these eligible parents. They are disjoint within each base. Each contains at most K eligible leaves, so there are at least c_0 n/(2K) such intervals. In each choose one fixed leaf child of its parent root. Let A consist of those chosen leaves. The root is the first query in its parent interval; the selected child is the only query ever made in its own child interval. Both lie within at most K original slots, and different chosen pairs have disjoint parent intervals.

Again the arbitrary-mask bound leaves h^|A| exp(-C_2 n) programs after fixing all other depths, including every chosen parent's depth. This supplies a possible local two-clock source policy: at the parent's first split, prepare a bounded association to its selected child's source, and read it when that child is queried. It is only a combinatorial reduction. Reading a parent's depth need not identify that parent among the candidates in a later mixed packet; a collision bound or its actual archive event slot would still be needed. The fixed-depth table does not provide a geometric tether or an independent random fingerprint.

## Causal replay from ordered parent events

Use the fixed subfamily above. The decoder knows the original base registers, the common forest, the selected parent/leaf pairs and the fixed depths on their complement. At each clean temporal node suppose the realization supplies the ordered positions of its packet events, with the same packet ordering as the logical clean transition. Whenever one of these positions is the event of a selected parent, the decoder can read there the depth of its chosen leaf child. Reports at other positions can be ignored. These are requirements on actual incidences in the output or on a justified inverse reconstruction of those incidences. A free numerical annotation in a set of size h per position would consume the entropy being counted.

**The ordered reports determine the entire program.** Replay the temporal tree by increasing depth, maintaining the ordered data words in the packets. At the start of depth d, an unrevealed leaf has an unprocessed parent. On a valid input the parent's fixed depth is at least d, so the leaf's depth is strictly greater than d. Thus every possible pivot at depth d already has a known clock. At a clean packet the unique member with clock d is its pivot. The replay now knows its original identity and its actual packet position in this temporal node. If it is one of the selected parents, use the report at that position to reveal the child's clock. At a dirty node the whole-arm transfers are prescribed. These operations recover the inputs to the next depth and establish the induction. In particular the logical replay never needs to guess which base supplied an anonymous leaf report. The ordered *parent event* supplies the address at the moment when the parent becomes identifiable.

For a readout with a proved list of possibilities the same argument counts fibres. If each queried parent position offers at most D possible leaf depths, then at most D^q programs give the same reading, by branching only at those q parents. If the ordering, orientation or temporal-node naming also has F admissible presentations, multiply this bound by F. For example naming O(B) initial frames and temporal hubs in an O(n)-cell complex costs exp(O(B log n))=exp(O(n)). Naming all individual query events this way would have a different cost. With O(n) cells, F=exp(O(n)) and bounded D, the surviving count is at least h^q exp(-O(n)).

For this inverse an actual parent event must remain distinguishable among the ordered packet events incident with the same temporal archive. A common archive vertex alone gives no position for retrieving its particular report. The material problem is to preserve that event's association with the selected child's later depth, including through all intervening spatial folds. The bound K applies to the original base interval and supplies no bound on the width of the mixed packet containing it. The parent agent independently checked the causal induction and its hypotheses.

The [delayed-release inverse](causal-clock-readout-at-dirty-to-clean-release.md) weakens the timing requirement: the report may instead be read when the selected leaf first enters a clean packet after its parent query. Before then an unrevealed leaf either has an unprocessed parent or lies in a dirty packet, so it cannot obstruct a clean pivot decision. This still requires an actual, causally retrievable event port; multiple leaves at one release need their particular ports resolved. The present small-cap geometry does not yet supply that indexing or subsequent source custody.

The [one-sided selection lemma](first-live-selection-for-sparse-clock-tethers.md) allows a constant positive fraction of these pairs to suffice, if genuine geometric order choices expose favourable source banks with uniformly positive probability. Its entropy conclusion is proved separately from the availability and custody of those banks.

## Base groups and an arbitrarily thin margin

One may instead read each selected query's original base and full temporal address. The addresses recover their order within that base. To see this, the first temporal split separating two selected slots of one base must query a slot of that base between them: a dirty step or another base's pivot cannot divide their intact block, and the selected mask is an antichain. The smaller original slots go to the prescribed left child. Sorting the selected addresses in the resulting inorder therefore gives their original order. Unlike the full-record decoder, this traversal may have selected addresses in both children of an unselected node. The known fixed profile and selected mask then assign the ordered records to their original slots. The fixed complementary depths complete the replay input.

Suppose only membership in a named group of at most L original bases is read for each of the q occurrences, together with that temporal address. There are at most L^q ways to assign their particular bases. Once assigned, the preceding order rule fixes their selected-slot identities; wrong counts or incompatible histories can be discarded. Consequently the number of distinct such partial readings is at least

    (h/L)^q exp(-C_2 n).

For L<=h/g(h), with 1<g(h)<=h tending to infinity, the logarithmic count is at least q log g(h)-C_2 n. Either the bounded-component root mask or the bounded-leaf mask has q>=c n for a fixed c>0. This is superexponential per n, however slowly g grows. It would give the requested arbitrarily thin margin if these readings had a linear-size sphere realization with only exponential ambiguity. Naming the original B bases and O(B) temporal nodes costs exp(O(B log B))=exp(O(n)); the fixed profile and its one fixed complementary clock record are common to the whole family.

This still requires actual geometric base-group memberships and temporal incidences. It does not attach names to formerly anonymous output components for free. A nonconstant geometric overhead must be compared with log(h/L), rather than with log h after this additional loss.

For a one-use leaf interval, [a protected replacement query position](relocating-one-use-leaf-queries.md) may be chosen anywhere inside that interval without changing any queried node's semantic address or depth. This permits a material proxy attached to a source marker. It changes inert widths, so the original Gaussian formula is used only to count the original clocks; a scheme accepting arbitrary positive arms needs no second Gaussian estimate. Actual proxy protection and native source flanks remain geometric requirements.

The same estimate permits a bounded list of time addresses. If the actual readout gives, for each occurrence, a group of at most L bases and a set of at most D possible full temporal addresses, enumerating these assignments costs at most (LD)^q. The lower count becomes (h/(LD))^q exp(-C_2 n). With tetrahedron cost O(n a(h)) and only exponential inverse/marking cost in that size, the sufficient margin is

    log(h/(LD)) / a(h) -> infinity.

The lists must themselves be supplied by the geometric record or its proved decoder. Merely asserting that a query has h possible birth levels gives D=h and no margin. This formulation allows a genuinely proved reduction of age ambiguity by any unbounded factor to substitute for exact cohort recovery at linear cost.

## A precise bounded-interference consequence

For a maximal component interval I, at most K data-query events ever select a slot in I. Before its retained root query, all its slots travel together in a packet: another base's query or a query outside I cannot split its ordered block, and a dirty move transfers whole arms. Subsequently only queries within I split its remaining pieces, and no later clock inside I has to remain variable or be read from the output. This statement counts data cuts through the original interval, not temporal moves, guard operations, ambient edge-star changes, or reference cuts outside that interval.

Thus it is legitimate to seek a source policy that spends a bounded number of local repairs on each retained interval and protects only one selected clock there. It remains necessary to build the actual base attachment, preserve its physical reference ports under outside moves, and retain that selected archive incidence. The antichain argument supplies none of those topological assertions. It does remove the combinatorial requirement to preserve a clock at every query in the clean/dirty family currently being implemented.

## Independent review

The upper-bound agent independently checked the arbitrary-mask pigeonhole, the fixed complementary clocks, the root mask, the chain proof of linearly many leaves, the bounded-leaf and bounded-parent masks, and the grouped-base temporal-address readout. In particular the partial inorder may visit both children of an unselected node; no conditional independence of clocks is used. Root separately read and checked the causal parent-event inverse, including its list ambiguity and the distinction between a real report incidence and a free h-ary annotation. These audits establish the combinatorial reductions, with the geometric limitations stated above.
