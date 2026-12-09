# Level sweeps reduce the problem to fresh-prefix cost

Use the paired child interleavings on n=2^h-1 right keys. Binary-tree level d
has k=2^d queries and starts with k target gaps. Each gap is queried once in
that level. Except at the final level, each splits into two nonempty gaps.

Freeze the current nonroot tree at the start of each level. Use the
[frozen-suffix sweep policy](frozen-lookup-tree-sweep.md) on its old suffix:
anchor the first and last old stations and every old branching or payload
station. In the fresh prefix use dyadic stations measured from the actual
source root. Keep the ordinary endpoint anchors. All chunks attach forward,
so the ordered-bank and four-occurrence proofs continue to apply. This is
`Model.freeze()` and `Model.write(..., sweep=True)` in
[`forward_tree_model.py`](forward_tree_model.py).

## Old names expire

All unqueried keys in one native gap have the same route. Its first query
uses the endpoint anchor to connect both new child gaps directly to the fresh
owner. Every older non-b token disappears from those routes. The
[immutable-suffix invariant](forward-tree-routing-problem.md) prevents its
return or acquisition of targets in other gaps.

After a complete level, no frozen non-b token remains. Frozen b copies may
survive as isolated payload terminals, at most 2k of them. An old-to-old edge
cannot survive, since its blue endpoints are distinct and at least one is
non-b. The working root and its subsequent copies are classified fresh.

Even for the original dyadic policy, during level d all non-b tokens on
target routes were born in levels d or d-1: every gap present at a token's
birth is queried by the end of the next level. This does not bound route cost.

## Exact level charges

Let E_d be the starting unit-edge count and F_d the total number of traversed
fresh-to-fresh prefix edges, excluding the entry into the old suffix. The
sweep lemma gives
\[
Q_d\le F_d+E_d+3k.
\]
The additive term allows one entry edge and two native closing pages per query.

Initially only the root is fresh. A query traversing f fresh edges visits
f+1 fresh nodes; copying them increases the fresh-node count by at most f+1.
The bridge adds three more nodes. Pruning only decreases these counts. At the
end there are at most 1+F_d+4k fresh nodes and 2k frozen payload terminals.
Consequently
\[
E_{d+1}\le F_d+6k,
\qquad Q\le 2\sum_d F_d+9n,
\]
where the second inequality follows by summing and using E_0=0. This reduces
total material cost to fresh-prefix cost; it does not estimate that cost.

Old-suffix marks cost O(k) chords per level, hence O(n) altogether. The number
S_d of dyadic fresh-prefix marks satisfies
\[
S_d=O(k\log(2+F_d/k)).
\]
The initial fresh root has O(k) child slots, and fresh hubs receive O(k+S_d)
new slots, including the old-suffix marks. The
[branching-surplus argument](paired-order-cartesian-depth.md#branch-copies-under-forward-oriented-shortcut-chunks)
therefore bounds births of fresh branching copies by B_d=O(k+S_d). It does
not charge their unary corridors.

## The remaining sufficient lemma

The statement
\[
F_d=O(B_d\log(k+2))
\]
is **unproved** for this process. If established, writing f=F_d/k gives
f=O(log(k+2) log(2+f)), hence
\[
F_d=O(k\log(k+2)\log\log(k+3)).
\]
Summing over geometrically growing levels would yield
Q=O(n log n log log n) and s=O(n log log n). The bounded-multiplicity archive
estimate would then give
\(N=O(n\sqrt{\log n}\log\log n)=o(n\log n)\), sufficient for the factorial
matching family to yield superexponential sphere growth. That last conclusion
still depends on the displayed unproved fresh-prefix estimate.

The logarithmic factor in that proposed lemma is stronger than necessary.
For any fixed \(\epsilon>0\), even
\(F_d=O(B_d\log^{2-\epsilon}(k+2))\) would suffice. The same substitution
would give \(Q=O(n\log^{2-\epsilon}n\log\log n)\) and
\(N=O(n\log^{1-\epsilon/2}n\log\log n)=o(n\log n)\).

## Checks

`run_level_sweep()` verifies both level inequalities, disappearance of frozen
non-b nodes, terminal status of surviving frozen b nodes, and all birth suffixes
in small audited runs. The 15-key fixture has Q=103 and 36 chords. Its fresh
costs are 0,0,9,26 and its ending tree sizes are 4,9,17,0. These certify the
operations and accounting in that execution only.

The same 15-key sweep has also been executed on the actual tetrahedral carrier
with `maintained_owner_routes.py --count 15 --level-sweep --model-check`.
It reproduces Q=103 and 36 chords, with observed blue-edge multiplicity at most
two. Every intermediate ideal/reset and sphere check passes, as do the owner
records, protected apertures and archive checks. After each nonfinal write a
bidirectional identity map verifies an isomorphism between the entire model
tree and the physical radial-direction tree, preserving every target. This
tests the material implementation of the policy; it does not prove the missing
fresh-prefix estimate.

## One same-rank continuation

For the fresh-prefix accounting, assign each still-pending query of the current level weight one at its current terminal. Count only that phase's terminals, pruning zero-weight branches for this argument. For a positive-mass node \(v\), define \(r(v)=\lfloor\log_2 m(v)\rfloor\), where \(m(v)\) is the number of pending phase queries below it. A positive-rank class here means a class of **positive-mass** nodes; rank zero is included. Each constant-rank run on a rooted query path is contiguous by monotonicity of subtree mass. Consider such a run of old occurrences in the visited fresh prefix, excluding the working root. Here “old occurrence” means present immediately before this write, independently of the colour used for a frozen phase snapshot.

Across both banks, at most one forward chunk can contain any copies of this run that retain its rank. Let \(a\) be its uppermost old station and \(r\) its rank. Each surviving nonroot copy carries only descendants of its corresponding old station, so its phase terminals belong to the old subtree of \(a\). In one bank chunk the copied stations form a single forward chain. Nonroot stations from the run in two different bank chunks have disjoint descendant sets: the chunks attach at their lower-depth ends to the new entrance structure without any edge from one such old station into another chunk. Two same-rank surviving copies in different chunks would therefore require at least \(2\cdot 2^r\) distinct old terminals below \(a\), whereas \(m(a)<2^{r+1}\). This also covers two distinct banks of the same old chunk. Inside the unique possible chunk the same-rank survivors form a contiguous portion of its old run. The working root is excluded because its new attachment includes the other bank subtrees.

This bounds the number of continuations **at the old rank**. A long unary run can still place copies at lower ranks in several chunks. Charging their lengths, or bounding the aggregate number of resulting visits, is an additional step. The one-continuation property does not establish the fresh-prefix cost inequality.

## Cost at one ordered separator

Fix one gap \(z\) between spatial positions in the level, independently of the current query. A station is mixed when its remaining phase descendants include a target on each side of \(z\). Distinct children have disjoint ordered descendant intervals, so at most one is mixed. All mixed stations form a root chain while both sides are nonempty. Its fresh portion is a root prefix by the frozen-suffix invariant.

Let \(H\) count fresh mixed stations before a write, and \(j\) count those visited. The search meets the leading \(j\) members of the chain. Suppose a visited fresh station at old depth \(d\) has its surviving copies at new depths at most \(\beta d+C\), with \(\beta<1\) (dyadic lower anchoring suffices). A mixed tail off the search remains an intact attached subtree whose attachment was at old depth at most \(j-1\). It has at most \(H-j\) fresh mixed stations. Every visited mixed copy has new depth at most \(\beta j+C\). Old pure nonroot stations cannot become mixed, and new connecting stations have bounded depth. Consequently
\[
H'\le H-(1-\beta)j+O(1).
\]
When one side loses its last target the new chain is empty. Initially only the working root is fresh. Summing over the level, at most \(O(k)\) traversed fresh occurrences are mixed across this particular fixed separator. The argument also counts unary stations on its mixed chain.

A station can lie over a single phase target or straddle a different gap. Summing separately over all spatial positions would give a quadratic bound. A multiscale argument must account for the active prefix above each narrower spatial block, and for changes to that block's entrance when a new anchor separates two of its hanging subtrees.

## When an untouched child loses its branching parent

In the fresh-node leaf-deletion accounting use the positive-mass projection, and regard each phase terminal as a leaf. Consider a visited nonroot branching station \(v\) of degree \(d\ge2\), where degree here counts its children. There is one selected forward child. The other \(d-1\) old child slots distribute disjointly to the two bank copies. Either bank may also retain a forward continuation. Suppose a daughter is unary and its sole child slot is an *old off-path* slot. The other daughter has at most \(d-2\) old off-path slots and at most one forward slot. If it branches, its degree is at most \(d-1\). If it does not branch, neither surviving copy contributes to the branching-degree sum.

Let \(P\) be the sum of the child counts over branching fresh stations. The first case decreases the contribution of the old station by at least one and has only one daughter of the specified kind. The second case removes its whole branching contribution and can pay for both such daughters if necessary. A split that has at most one branching daughter never increases the old contribution. If both daughters branch their total degree is at most \(d+1\); the increase of at most one is covered by the birth of an additional branching copy. Off-path stations keep their child slots. Fresh hubs and the extra attachment at the working root contribute only their newly supplied slots. Summing over a phase bounds the number of these off-path unary daughters by the initial branching-degree sum, newly supplied slots, and branching-copy births, together \(O(k+S+B)\) in the level construction.

A daughter with one off-path child and no forward continuation also has to be the final surviving station of its bank chunk. The count does not bound the length of the incoming corridor that can be concatenated with that old child slot. A daughter whose only slot is a forward continuation need cause no decrease in \(P\), and an unbranched path can still be copied toward two later attachment stations.
