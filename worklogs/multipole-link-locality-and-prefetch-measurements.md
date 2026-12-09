# Multipole link locality and charged prefetch measurements

This extends the [permutation receipt construction](antichains-from-unrestricted-trees-in-a-sphere-link.md)
using the actual links of all eligible poles. It supplies a precise
independence rule for caches and an obstruction specific to greedy pair
scheduling. The measurements do not establish a subentropy construction.

## Which cached charts change?

For a bare tree slit at p, let S be the set of true names appearing on its
selected link tree. Every old pole q outside S union {p} retains its
literal link table. The cut faces contain precisely p and the endpoints
of selected tree edges, so none contains q. The new tetrahedra contain
p, the fresh receipt, and two names from S, so none contains q either.
Thus neither its link triangles nor their edge identifications change.

As a consequence, two prescribed slits at distinct poles p,q commute,
up to the names of their fresh receipts, if each tree avoids the other
pole's true name. Their selected facets are disjoint. Cutting a face
that omits p cannot change the angular components of a physical p-edge,
and conversely. Each tree and all the component pairings used to attach
its caps therefore remain identical after the other operation. The trees
may share source names. This is a sufficient independence criterion;
an arbitrary cache query need not satisfy it.

All old source-neighbour sets also remain unchanged, including at the
working pole. A fresh receipt is the only new true neighbour. This weaker
invariant holds even when a pole's detailed link changes.

## Greedy pair scheduling prevents useful spontaneous caches

Consider the two-slit pair protocol: a shortest primary path of length s
costs 2s, followed by a four-cell selecting slit exactly when its source
set contains bystanders. Suppose the next requested pair is chosen to
minimize this current cost over all pending pairs and eligible poles.

Its primary path cannot contain both endpoints of a different pending
pair. Otherwise a proper subpath of length r<s serves that other pair at
the same pole for at most 2r+4 cells. The chosen request has bystanders,
so it costs 2s+4, strictly more. Taking a shortest path for the other pair
can only improve the displayed upper bound.

Consequently the auxiliary receipt born at a greedy primary write contains
no future requested pair. Its source-neighbour set is permanent, so it
cannot serve any later query as a working pole. Exact pair receipts are
likewise unusable for another distinct pair. A globally greedy simulation
therefore cannot discover useful new working poles spontaneously. It must
be supplied with deliberate prefetch receipts or use a different policy
to investigate that mechanism. This result concerns pair queries and
this charged protocol, not arbitrary multipole trees or schedules.

For comparison, an input-order nonanticipating policy has a simple
conditional estimate. After j pairs of a uniform n-letter permutation
have been revealed, let a cache Q contain a unmatched A sites and b
unmatched B sites. Conditional on that history, its expected number of
future requested pairs is exactly ab/(n-j). If every spontaneously built
Q has at most q source sites, the expected number of future queries that
can be served by these receipts is at most

    (q²/4) H_(n-1).

Indeed each such query must belong to the frozen source set of the cache
used, and summing the future capacities over cache births only overcounts.
The estimate excludes anticipatory choices of Q using unrevealed pairs,
including the targeted prefetch experiments below.

## Exact global occurrence model

[measure_multipole_permutation_slits.py](measure_multipole_permutation_slits.py)
stores every tetrahedron and facet pairing. It recomputes physical edges
from the actual corner equivalence relation; each pole's link vertices
are those physical radial edges. A tree slit cuts the selected facets,
computes radial components in the cut complex, and installs exactly two
caps per tree edge. It never inserts free diagonals or assumes a cached
star remains unsplit.

The native check compares the resulting isomorphism signature after each
primary move with the independent Regina occurrence splitter. It uses four
different working poles, including a prefetched receipt. It verifies
spherehood, the unchanged V index, literal locality of unaffected links,
the true-vertex count, and the final antichain readout. The final fixture
has 96 tetrahedra. All measurement runs additionally recover the requested
matching from the actual true adjacencies and check the V link after every
query.

```sh
PYTHONPATH=/tmp/tetra-regina-runtime python \
  worklogs/measure_multipole_permutation_slits.py --native-check
```

## Charged prefetch experiments

The input is a uniform permutation on n letters, on 2n alternating sites.
Each query chooses the cheapest available pole, retaining its actual
shortest path and the selecting slit when needed. `input` processes the
A sites in order. `cheapest` minimizes the current cost over pending
pairs. One optional initial prefetch selects the endpoints of q requested
pairs using the original U-link star at A, costing exactly 4q cells.
Every prefetched set contains requested pairs, so it vanishes correctly
under the minimal-set decoder after the exact pair witnesses are present.
Ties use primary length, then the pole's creation order, then request order.
These deterministic choices are part of the measured policy, not an
optimization over all equally short routes.

Three seeds, 0 through 2, were used throughout. Full-prefetch means q=n.

| n | Schedule | Mean cells, no prefetch | Mean cells, full prefetch | Mean primary length, no prefetch | Mean primary length, full prefetch |
|---:|:---|---:|---:|---:|---:|
| 16 | input | 229.333 | 259.333 | 39.333 | 33.667 |
| 16 | cheapest | 226.667 | 258.667 | 38.667 | 33.333 |
| 32 | input | 540.000 | 551.333 | 102.667 | 82.333 |
| 32 | cheapest | 525.333 | 546.667 | 101.333 | 78.667 |
| 64 | input | 1299.333 | 1252.000 | 297.000 | 225.333 |
| 64 | cheapest | 1186.667 | 1181.333 | 262.667 | 200.667 |

At n=64 under cheapest scheduling, the full cache served a mean 27.333
queries. No spontaneous primary receipt contained any later pending pair,
as the greedy lemma predicts; this was also checked directly in every
stored greedy trace.

The targeted partial-prefetch variant uses the first q requested pairs.
`prefetch-first` gives those pairs scheduling priority until they are all
written, then resumes the global cheapest policy. All setup costs are
included.

| q at n=64 | Mean cells, cheapest | Mean cells, prefetch-first | Mean cached-pole queries, cheapest | Mean cached-pole queries, prefetch-first |
|---:|---:|---:|---:|---:|
| 4 | 1216.667 | 1216.667 | 0.333 | 0.333 |
| 8 | 1226.667 | 1226.667 | 1.333 | 1.333 |
| 16 | 1221.333 | 1221.333 | 3.333 | 3.333 |
| 32 | 1201.333 | 1219.333 | 13.000 | 12.667 |

These particular partial prefetches do not repay their setup. A full cache
does produce real later use and reduces primary lengths, but the tested
net savings are small. No asymptotic conclusion is drawn.

The 60 complete runs, including individual queries and every slit, are in
[the baseline data](multipole-permutation-prefetch-measurements.json),
[targeted-prefetch data](multipole-targeted-prefetch-measurements.json), and
[priority-prefetch data](multipole-prioritized-prefetch-measurements.json).
The command-line options reproduce each experiment; for example:

```sh
python worklogs/measure_multipole_permutation_slits.py \
  --sizes 64 --policies prefetch-first --prefetch-counts 4 8 16 32 \
  --seeds 3 --output /tmp/multipole-priority-replay.json
```
