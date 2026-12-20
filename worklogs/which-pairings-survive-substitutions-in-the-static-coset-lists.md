# Which pairings survive substitutions in the static coset lists?

In the [static interval construction](static-intervals-in-the-paired-coset-mother.md)
the short alphabet alone cannot give the desired lower bound.
At most $C^B$ different orders can be recovered from a system of
length at most $B$ obtained by the following operations.

* Start at the two-list presentation after joining at the singleton
  $F$ letters. Replace subwords by new letters, keeping defining
  words. Allow signed subwords, repeated uses, and further
  substitutions in the definitions themselves. Require that
  substitution back recovers the literal earlier words up to
  cyclic shifts and inversion.
* Require connected plane rotations of turns in the final walks.
  Use the two-vertex or one-vertex convention with at most
  exponentially many choices of additional marks in $B$.

This conclusion allows arbitrary amounts of preprocessing charged
in the final length. It does not cover changing the relations by
multiplying different rows, or by freely reducing expanded words.

## A general criterion

Supply $h$ letters. Call a letter determined if one row has
exactly one still unknown occurrence, belonging to that letter.
If this determines every letter then the same holds after the
substitutions, with the original $h$ letters supplied.

For one new letter $z$ defined by $z=U$, follow the old order,
determining $z$ as soon as all the letters of $U$ are known.
If a witnessing row has changed while $z$ is unknown, each
replaced subword contained an unknown occurrence. Therefore
exactly one was replaced and it contained precisely the sole
unknown occurrence. The new row determines $z$, and the defining
row then determines the original missing letter. This proves
the criterion by induction, allowing inverse readings. Providing
$z$ early causes no problem since any later old witness can be
skipped when its letter has already been determined.

The [signed pairing scan](signed-pole-pairings-for-triangular-free-presentations.md)
therefore bounds such records by $C^B (2h-1)!!$. In either
convention store the turn rotations and links as plane maps,
orient the links in the direction of the chosen walks and give
the initial pairings, with their cyclic offsets. For every
witness mark the departing and arriving links at the determined
occurrence. No walk can witness twice. Starting at a departing
mark, follow links and known occurrence correspondences until
reaching an arriving mark. This gives two ends of the same letter
and one port correspondence, enough to register the whole letter
using a reversal bit. Defer any blocked scan. The existence of
an order guarantees success. The plane maps have exponential
inventory by the rooted tree, corners and noncrossing chords code.

## Why a single supplied letter suffices

In the notation of the [direct words](direct-four-letter-walks-for-paired-coset-cycles.md)
supply $F_{z_1}$. In the comparison on the two sets of row ends,
each fixed contact $z_j$ is a bridge. After deleting the private
leaves, the graph consists of the $z_j$ links alternating with
parallel bundles on a path. The fixed contacts all border the
same circuit, on both sides. Indeed each bundle has its parallel
two-step circuits and the remaining circuit traverses the whole
path in both directions. Restoring leaves just inserts detours
in existing circuits. The two sides at the fixed contact
have labels $F_{z_j},F_{Rz_j}$, so both equal the supplied one.
Both indices are retained, since their $L$-cycle contains the
two distinct indices. In particular the base walk at $z_j$ has
not been joined to another walk.

The fixed product $F_{z_j}^{-1}A_j$ determines $A_j$, and its
base walk $F_{z_j} B_j F_{Rz_j} A_j^{-1}$ determines $B_j$.
This registers every path letter. Ignore temporarily each
query product and the base walk starting at its private $q_t$.
These two walks are the only ones using the two private letters
$A_{q_t},B_{q_t}$. Indeed $q_t$ is a retained index. The base
walk uses both once each and the product uses just one once.
For arbitrary binary values of the remaining $F$ letters, with
the supplied letter zero, these two equations always determine
the two private values uniquely.

Every other base walk now has only its two $F$ positions to
determine. Join these two letters in an auxiliary graph. All
components must meet the supplied letter. Otherwise give one
missing component the value one, set every other nonprivate
letter to zero and solve the private equations as above. This
would be a nonzero binary assignment to the original trivial
group. Thus the base walks propagate the pairing of $F_{z_1}$
to all $F$ letters. The two private walks per query finish the
determination in product then base order. This proves the bound
with $h=1$, even when both ends of the query vary freely.

In particular applying just these substitutions to the two
independent orders on $n$ points costs $\Omega(n\log n)$ in the
worst case. To change that estimate one must alter which words
supply the determinations, or use a different base system.

[Checks of the bridge letters and propagation](verify_static_coset_pivots.py)
