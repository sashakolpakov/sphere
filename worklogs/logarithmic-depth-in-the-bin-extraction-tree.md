# Full word entropy with short paths in the original extraction tree

The exterior tree produced by
[one-sided bin extraction](one-sided-subregister-extraction-and-late-bin-pooling.md#a-surviving-exterior-tree-connecting-all-local-receipts)
has short total source-to-root distance on a full-entropy family.
This is a statement about that actual INITIAL tree after extraction
and export. It does not assert that terminal pooling retains its
directions, or that its paths remain legal after pooling operations.

## The tree is recursive minimum extraction, including ties

Write the m source labels as w_1,...,w_m in {1,...,g}, and extract
bins in increasing order. On any current interval, its first
nonempty visit removes all occurrences of that interval's minimum
label. Its children are the surviving intervals between these
removed sites, ignoring inert padding. Empty rounds create no node.
Thus the working-node tree is the recursive minimum tree with all
ties removed at one visit. The physical tree has one additional
archive leaf at each such node, as proved in the extraction note.

For a source position p of label a, let d(p) count the working
nodes on its path, including its own extraction node. For b<a,
that path contains a node of label b exactly when the component
containing p after deletion of every label <b contains a b. This
is equivalent to at least one of the following two events: scanning
left from p, the first encountered label <=b is b; or scanning
right, the first encountered label <=b is b. A scan reaching an
end of the source interval without such a label contributes no
event. There is at most one ancestor of each label.

## A uniform harmonic bound

Choose the word uniformly from {1,...,g}^m. Conditional on w_p=a
and b<a, the first label <=b in either scan, conditional on being
encountered, is uniform in {1,...,b}. Hence the ancestor event has
probability at most 2/b, by a union bound. No independence of the
two scans is needed. Therefore

    E[d(p) | w_p=a] <= 1 + 2 H_(a-1),
    E sum_p d(p) <= m (1 + 2 H_(g-1)).

The SAME inequalities hold for the uniform balanced family with
m=gr and exactly r copies of every label. Conditional on w_p=a,
the counts of labels 1,...,b are still equal. Permuting those b
label names preserves the conditional measure and the event that
the scan encounters one of them. Its first encountered name is
therefore uniform. This proves the scan bound without an iid
assumption or an asymptotic approximation.

The extra archive-leaf edge increases each source path length by
one. Let Q_0 be the sum of these lengths over sources, counting
an archive once for each source assigned to it. Then

    E Q_0 <= m (2 + 2 H_(g-1)).

At least half the balanced words consequently satisfy

    Q_0 <= 2m (2 + 2 H_(g-1)) = O(m log(g+1)).

Their number is at least

    (1/2) m!/(r!)^g >= g^m / [2(m+1)^(g-1)].

Thus at every fixed g the selected family retains entropy rate
log g as r tends to infinity. This is a statement about words and
their actual extraction trees; the still-unpooled archive vertices
do not yet supply their bin-equivalence labels to an inverse.

Recovering only the UNLABELLED partition of the ordered sources
into bins would suffice for this entropy calculation. Each such
partition has at most g! assignments of the g label names, even
though the selected half-family need not be invariant under those
assignments. Hence the selected words give at least

    g^m / [2 g! (m+1)^(g-1)]

different unlabelled bin partitions. At fixed g this still has
entropy rate log g. This observation does not supply the missing
physical equivalence relation between local archives.

## What can be charged to these paths, and what cannot

Every nonempty archive represents at least one source. Hence the
sum of unweighted root-to-archive distances is also at most Q_0.
For each bin choose a minimum-depth archive as its representative.
Joining every other archive of that bin to this representative
along the ORIGINAL tree has total path length at most twice the
sum of its archive depths. Summing over bins gives at most 2Q_0.
These are specified paths in the already proved physical tree;
their traversals may overlap.

If a terminal pooling construction could follow these paths with
O(m+g) fixed cells, row pieces and compatible bank runs, bounded
physical edge multiplicity, and only a constant factor extra
traffic, shared-turn shortening would give

    O((m+g) [1 + log log(g+4)]).

With a correct bin inverse this would suffice for superexponential
sphere growth. The harmonic estimate discharges the initial-tree
traffic part of that proposal on a rich family. The simultaneous
geometric pooling, preservation or paid repair of its paths, the
actual interface count, and the final inverse remain requirements.
In particular, a logarithmic initial depth is not being substituted
for the length of a changed material route.

Root derived the tied-minimum characterization, balanced-measure
symmetry argument, and entropy selection.

The word agent independently audited the exact tree and all the
counting steps. Removing every tied minimum at one visit gives
exactly the stated remaining source intervals; inert processed
endpoints add no later node. A b ancestor is equivalent to a b
before the first smaller-label barrier in at least one direction.
The permutation symmetry of labels 1,...,b remains valid after
conditioning on w_p=a in the balanced model. The physical archive
distance is d(p)+1, since the initial working root has depth zero.
The multinomial maximum and Markov selection give the stated
half-family bound. For a minimum-depth representative t and any
other archive u in its bin, dist(u,t)<=depth(u)+depth(t)
<=2 depth(u); summing and using at least one source per archive
proves the 2Q_0 bound, also for singleton bins. These are distances
in the initial physical tree only. The review does not infer
bounded simultaneous multiplicity or custody after pooling.
