# Unrooted helper-tree compression and direct partition receipts

An unrooted helper-tree strategy records partitions in an actual sphere
at exact cost 2s per selected s-edge subtree. The unchanged opposite link
and true source-neighbour sets give an intrinsic inverse. Unlike the
earlier moving-root strategy, the next subtree need not contain the root
created by the preceding operation. There is an exact amortization:
degree-two helper visits are paid for when those helpers disappear.
Only branching junctions used with two directions remain in the additional
cost. If all such junctions have degree at most D, total cost is O(Dm).

The [direct partition theorem and its subgroup inverse](unrooted-partition-writes-without-archiving.md) specialize this accounting to group records.
First, the [whole-contour archive](free-contour-after-a-matching-batch.md)
gives the same helper update with a literal matching-edge record. No
sublogarithmic passage-cost bound on a sufficiently rich family is asserted.

## One native path-compression step

Keep an embedded plane helper tree H in the actual working link of U.
Its leaves are precisely the unused true source sites, all distinct.
Every other vertex is a helper direction. Helpers can have repeated true
names, but are distinct vertices of this link. Keep degree-two helper
vertices; suppressing them is not assumed free. There are no helper leaves.
Initially one can use the source star in the indexed suspension sphere,
so H has O(m) edges for m sites.

For a prescribed pair x,y, use their unique path P in H. Let s be its
number of actual edges. Both endpoints are leaves; its internal vertices
are helpers. In this strategy s is at least two. Apply the whole-contour
archive to this tree and its one chosen pair. The pair is automatically
noncrossing, and its exact surplus is 8s tetrahedra.

In the new free 2s-gon F, use a fan from one fresh interior helper h rather
than a triangulation with no interior vertices. A disk with that interior
vertex has 2s triangles instead of 2s-2. Its two cones therefore add four
more tetrahedra. The full cost of the operation is

    8s + 4.

At an internal vertex v of P, the two path directions divide its remaining
incident tree edges into two plane sectors. Retain a copy of v for each
nonempty sector, together with its off-path branches. Connect that copy
to h by the corresponding fan edge. Omit all the old edges of P from the
retained helper tree, including their two new bank occurrences, and omit
the two processed source leaves. This only changes which existing edges
are used for future access; it does not delete those edges from the sphere.

Every component of H minus P has exactly one attachment to P, since H was
a tree. The selected fan edges connect these components through h without
a cycle. Hence the result is another embedded helper tree. Recursively
discard helper leaves and their edges from the retained tree. Pruning h
can expose another helper leaf, so this is not restricted to h alone.
The remaining tree spans exactly the unused sources. When no sites remain
the retained tree is empty.

The two new bank directions of an old helper may have the same true name.
They are not identified as working directions. The fan edges are drawn
in the actual parameter polygon and meet only at the fresh h, so this
causes no tree or crossing ambiguity. Subsequent operations use that
actual tree. The original V source chart and every old U-free record edge
remain unchanged by the whole-contour theorem. Thus the final true source
endpoints recover the entire matching with the same finite inverse
ambiguity as the indexed construction.

## Degree-two visits amortize exactly

Let E_j be the number of edges of the retained helper tree before step j.
For each internal vertex v of P_j, let h_v be the number of its nonempty
off-path sectors. Thus h_v is zero, one, or two. Write

    C_j = sum_(v internal to P_j) h_v.

Before optional pruning, the new tree has exactly

    E_j - s_j + C_j

edges: the s_j old path edges are omitted, off-path edges are retained,
and one new fan edge is kept for each nonempty sector. If p_j edges are
discarded by pruning, then

    E_(j+1) = E_j - s_j + C_j - p_j.

Consequently

    sum_j s_j = E_0 - E_final + sum_j C_j - sum_j p_j
              <= E_0 + sum_j C_j.

Let B_j count the internal vertices of P_j having degree at least three
in the retained tree H_j. Every internal degree-two vertex has no
off-path branch and contributes zero to C_j. Every branching vertex
contributes at most two. Therefore

    sum_j s_j <= E_0 + 2 sum_j B_j.                         (1)

For a full matching on m sites there are m/2 operations. Its sphere host
has size

    O(m + sum_j B_j),                                      (2)

with an absolute constant and the literal material matching inverse.
This is a positive geometric reduction, not an estimate that the last
sum is linear. A branching vertex can reappear as sector copies, and
the fresh fan can itself have high degree.

## Batches pay only for branch junctions used as passages

The same recurrence applies to a noncrossing batch of k pairs. Take the
minimal subtree T of H spanning its 2k selected source leaves. Require
the matching to be noncrossing in T's actual contour. The whole-contour
archive plus a fresh interior fan costs exactly

    8s + 4k,

where s is the number of edges of T. Each internal vertex v now has
deg_T(v) sectors. Keep one copy for each nonempty off-T sector and attach
it to the new fan root. The old off-T components attach once, so the
result is again a helper tree on the remaining leaves. The plane order
of those leaves is the old order with the processed leaves omitted.

Let B_j now count the vertices with deg_T(v)=2 but deg_H(v)>=3. These
are branching junctions of the old tree that the batch merely passes
through. They contribute at most two sectors each. A vertex with
deg_H(v)=deg_T(v)=2 contributes zero. At the vertices with deg_T(v)>=3,
the total number of sectors is at most the sum of their T-degrees. A
tree with 2k leaves has at most 2k-2 branching vertices, and

    sum_(deg_T(v)>=3) deg_T(v) <= 6k-6.

Therefore the new-edge count C_j satisfies

    C_j <= 2B_j + 6k_j - 6.

Summing the same edge recurrence yields

    sum_j s_j <= E_0 + 2 sum_j B_j + 6 sum_j k_j.

For a full matching, sum_j k_j=m/2, so (2) holds with this more selective
definition of B_j. Junctions at which a batch takes three or more
directions have their total cost charged to that batch's endpoints.
Only old branching junctions used with two directions remain in the
additional sum. This gives a concrete target for structured high-arity
batches, but does not bound how often such passage visits occur.

## The difference from the earlier rooted script

For the minimal subtree containing a prescribed current root, each old
fragment has a distinguished parent edge. Access consumes that parent
direction along with selected child directions. Its original ordered
child list then only splits into decreasing sublists. That was the key
monotonicity in the earlier exponential script bound.

An unrooted leaf-to-leaf path can instead enter and leave through two
old child directions while leaving the old parent edge in an off-path
sector. The sector copy retains that edge and gains a new edge to h.
Thus the old proof cannot simply treat the new edge as a replacement
of the old parent. This observation does not disprove some different
short encoding; it identifies the missing premise if one tries to apply
that particular rooted argument.

For this strategy, an asymptotic improvement would follow from a family
of exp(Omega(m log m)) distinct matchings admitting schedules with

    sum_j B_j = o(m log m).

The schedule may be chosen separately for each input, since the records
are anonymous pairs and retain no chronological labels. The full link
also has edges omitted from the retained helper tree; using those is
an additional option, outside recurrence (1).

## Direct partition receipts

In the [direct partition construction](unrooted-partition-writes-without-archiving.md), the slit receipt itself serves as fan centre. A group of b_j chosen leaves costs exactly 2s_j, with C_j ≤ 2B_j + 3b_j − 6. Starting from the m-spoke star in C4*C_m, the full t-block record has

    N = 4m + 2 sum_j s_j ≤ 12m + 4 sum_j B_j − 12t.

The source-neighbour sets and cyclic index survive in the unmarked sphere. The linked proof identifies the corresponding conjugacy classes in the fixed rank-two free group.

## Saturating large junctions gives a linear degree-dependent bound

Fix D>=3. Suppose every passage junction of every selected subtree has
degree at most D in the retained helper tree. In other words, whenever
a selected subtree visits a helper of degree greater than D, it uses at
least three directions there. Then

    sum_j B_j = O(Dm),

and the direct partition-receipt construction has O(Dm) tetrahedra.
This is a sufficient combinatorial condition; no high-entropy family
satisfying it is claimed.

To prove the bound, give every current helper of degree d between three
and D credit d-2. At a passage junction, the two off-path sectors have
sizes a,b with a+b=d-2. A nonempty sector of size a gives a copy of
degree a+1 and credit max(a-1,0). Thus total outgoing credit is d-2-h,
where h is the number of nonempty sectors. Since d>=3, h>=1. Every
passage consumes at least one credit and its copies still have degree
at most D.

Credit can enter the low-degree pool from the following sources.

* Initially there are O(m) helpers, each contributing at most D-2.
* A vertex used with r=deg_T(v)>=3 gives at most r sector copies.
  Each new low-degree copy contributes at most D-2. Over all batches,
  the sum of these r is at most sum_j(3b_j-6)<=3m.
* A fresh fan contributes at most D-2 credit when its degree is at most D.
* Pruning can lower an old degree-D+1 vertex to D. The only possible
  initial helper leaf is the fresh fan, so recursive pruning follows
  one chain. It lowers the degree of at most one surviving branching
  vertex. Charge at most D-2 new credit for this event per batch.

All other degree changes are already covered by passage or branching
sector splits. Removing a low-degree vertex only discards credit. There
are at most m/2 batches, so the total supply is O(Dm), proving the claim.
For the literal initial star its contribution is zero unless m<=D.

This isolates a possible high-arity construction: retain many partitions
while ensuring that large helper junctions are used in at least three
directions, with D=o(log t). The latter threshold would combine with the
partition count above to give superexponential sphere growth. Large fan
degree alone does not imply this saturation condition.

## Independent checks

The routing agent independently checked the off-tree sector attachments,
the new plane tree, the edge recurrence and the batch degree sum. It also
checked preservation of cyclic leaf order; crossings between pairs from
different batches are allowed. The receipts agent pointed out that
helper-leaf pruning must be recursive, which is included above. No
empirical estimate or asymptotic passage-visit bound is used in this note.
The routing agent also independently checked the degree-D credit proof,
including the extra threshold-entry charge at the end of the pruning chain.
