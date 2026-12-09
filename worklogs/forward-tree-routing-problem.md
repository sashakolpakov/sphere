# The exact forward-tree cost problem

The remaining lower-bound problem can be posed without tetrahedra. This note
specifies the particular ordered-tree process realized by
[`maintained_owner_routes.py`](maintained_owner_routes.py), rather than treating
an arbitrary search-tree algorithm as a geometric construction. The independent
implementation is [`forward_tree_model.py`](forward_tree_model.py).

## State and operation

The state is a rooted plane tree with unit edge lengths. Unary vertices count.
A vertex may carry an interval of still-unqueried right keys; its native pages
are terminal germs, not traversed edges. Initially one root vertex carries all
keys. The source entrance is before these keys in the fixed order.

To query x, trace the root-to-vertex path supporting x's interval. Write its
length as d and its stations as v_0,...,v_d. Split the selected interval at x,
discarding x. Make two copies of the path. Every off-path subtree, and every
unselected interval on a path station, lies entirely below or entirely above x
in key order; attach it to the corresponding copy. The near bank is the lower
side. Its copy of v_0 is the new root. Attach three fresh vertices to make the
four-edge entrance path

    v_0^near -- G_near -- M -- G_far -- v_0^far.

On both banks use anchors 0,d and the powers of two strictly between them.
Delete the bank edge immediately before every positive anchor. Connect each
positive anchor directly to its bank's G vertex. The initial interval already
connects through its v_0. Prune everything supporting no remaining target.
For d=0 only the entrance path and the two split target intervals are needed.

The query costs d+2 fan tetrahedra. Each strictly internal anchor costs one
native chord move, hence two more tetrahedra. The endpoint anchor is supplied
by the other native page of the fresh owner, with no extra chord.

This operation retains all actual corridor lengths. The two copies are not
identified, and edges through suppressed logical search keys are not free.

## Why the ordered model is material

The [native-gap proof](ordered-owner-gaps-and-cartesian-corridors.md) gives the
initial order and the bank assignment of each old branch. In either end disk,
the forward intervals and noncrossing chords form a tree joining its boundary
ports. Disjoint terminal collars extend its leaves to those ports, so their
cyclic order is inherited from the disk boundary. The entrance bridge splices
the two lists in the same order. The induction therefore preserves the model's
ordered off-path subtrees even though it changes Cartesian parenthood.

The material implementation transports both actual flanks of each old face
through the reset, follows the unique maintained-tree path, and constructs the
specified bank intervals and chords. It checks the protected aperture gap,
all source directions, all target blocks, sphere recognition and matching
records. With `--model-check` it compares every surviving target's **entire
root path word** after every write, including all b syllables and both owner
directions. The checker also builds a bijection between model node identities
and physical radial-edge IDs across all remaining paths. This verifies shared
prefixes and the whole rooted tree, rather than only matching names. The
balanced 15-key and shuffled 12-key fixtures agree exactly:
their total fan lengths are 112 and 76, with 34 and 21 chords respectively.
These executions check the correspondence, not asymptotic growth.

## A stronger historical invariant

Give each fresh G_near, G_far and M direction its own birth token. Copies
inherit that token. For a fixed future key y, if a historical non-b token u
survives on its route, the complete suffix from u to y is unchanged from u's
birth, including its unit length. In particular u never gains new target
descendants.

Indeed the new route is a fresh entrance prefix, followed by a forward
subinterval of the old access path, then the untouched off-path suffix. A
retained u in that subinterval has all of its old suffix to y. A retained u
in the off-path component is untouched. If an anchor omits any later part
of the old suffix, it also omits u. Targets in the queried terminal interval
use the endpoint anchor, so no old non-b ancestor survives above their new
terminal directions. This proves the statement inductively.

The exception for b is essential: the current source b direction receives
fresh children. The model checks complete birth suffixes for every surviving
non-b token and target in its small audited executions, distinguishing the
two same-owner birth directions.

This invariant explains why counting branching copies alone is insufficient:
different surviving targets can use different copies of the same immutable
old suffix. Their total traversal cost still needs an amortized argument.

## Sufficient quantitative bounds

Let Q be total fan cost and s total chord count over n queries. Always

\[
s=O(n\log(2+Q/n)).
\]

The [four-occurrence proof](rooted-fan-multiplicity.md) and the later
[recursive sector replacement](recursive-shortening-of-native-fan-turns.md)
give the stronger final-size estimate

\[
N=O\left((n+s)\left[1+\log\left(2+\frac{Q+s}{n+s}\right)\right]\right).
\]

Putting L=1+log(2+Q/n) gives N=O(nL^2). For a family with logarithmic
count Omega(n log n), it is therefore enough to prove

\[
Q=n\exp\bigl(o(\sqrt{\log n})\bigr).
\]

In particular any fixed polylogarithmic traffic estimate
Q=O(n log^C n) would give N=O(n (log log n)^2). The earlier sufficient
condition based only on a square-root archive replacement was stronger
than now necessary. A uniform bound on a factorial family, or the bound
in expectation for uniform permutations, would suffice. In the latter
case Markov's inequality retains at least half the permutations at twice
the expectation. An arbitrary Q=n^(1+o(1)) is not enough for this dyadic
chord budget: its logarithmic factor also appears in s and is squared
in the displayed sufficient estimate.

No such traffic estimate is proved here. A logarithmic bound for each individual
access is false for unrestricted permutations: query k,k-1,...,0 first in a
larger target interval. Each of these accesses has d=0, while targets above k
acquire another four-edge entrance prefix. Their next access has d=4(k+1).
This is compatible with a small total cost; it specifically requires an
amortized, rather than a pointwise-depth, proof.

## A potential over birth tokens, rather than their copies

For each historical non-b birth token u let m_u be the number of unqueried
targets whose current path contains u. Distinguish the two owner directions
and the connector. A target uses each such token at most once. Copies have
disjoint surviving target sets; an old non-b token never gains an outside
target. Thus m_u is nonincreasing from birth, irrespective of how many
physical radial copies it has.

Set Phi=sum_u log(1+m_u), omitting tokens not yet born. Every query creates
at most three tokens and hence adds at most 3 log(n+1) at birth. Let Delta
range over the decreases caused by queries, pruning and the installed
anchors on pre-existing tokens, before adding the new birth contribution.
Then the pathwise total satisfies

    sum Delta Phi <= 3n log(n+1).

If a particular update removes d previously surviving targets from a token
with old mass m, its contribution to this decrease is
log((m+1)/(m-d+1)) >= d/(m+1). The same bound therefore controls the sum of
these fractional mass losses. It is unaffected by a rank split which only
separates the surviving set between two copies.

This is a finite potential budget, not an access lemma. Removing only the
queried target from a large cohort can make an arbitrarily small drop.
A routing proof must still relate visited unit edges to the larger cohort
losses caused by actual anchors. The distinction from summing log masses
over copies is essential: creating two copies can increase that other sum.
