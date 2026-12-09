# Exact retained-tree measurements for pairs and dense batches

These are measurements of the exact combinatorial strategy in
[unrooted pair-path compression](unrooted-pair-path-compression-through-free-contours.md).
They do not estimate the optimal use of the full working link, and do not
establish a sublogarithmic bound.

The simulator retains a separate cyclic neighbour list at every helper
direction. It never identifies copies merely because their true names
could agree. For a pair, it splits each path vertex into the nonempty
off-path sectors, then attaches those copies to the fresh fan helper in
the contour order. For a batch it computes the actual minimal Steiner
subtree and performs the same operation using its complete directed
contour. Degree-two helpers are retained. Helper leaves are omitted
recursively: pruning the fresh fan can expose further helper leaves.

Every measured update checks the tree, reciprocal adjacencies, the cyclic
order of the surviving original source labels, and the exact identity

\[
 E_{j+1}=E_j-s_j+C_j-p_j.
\]

Here \(p_j\) counts **all** recursively pruned edges. The statistics retain
\(s_j,C_j,p_j\) and the branching count separately. For pairs the latter is
the number of visited helpers of old degree at least three. For batches it
counts only helpers with subtree degree two and old degree at least three;
subtree junctions are separately recorded. Summing the actual routed edges
gives \(S=\sum s_j\), and the stated native construction has exactly
\(10m+8S\) tetrahedra for a completed matching on \(m\) sites.

## Checks independent of the measurements

The implementation is
[measure_unrooted_pair_path_writes.py](measure_unrooted_pair_path_writes.py).
Four hand states include adjacent versus opposite pairs on four sites,
a six-site example requiring three successive helper-leaf prunings, and a
two-batch eight-site example. All 90 ordered pair schedules on six sites
are checked. Reversing every pair's endpoint orientation preserves the
statistics. A separately implemented generic subtree-contour update agrees
with the pair-specific forward/backward-sector update on those schedules.

High-valence contour traversal was later optimized by caching the restricted
successors and sectors once per subtree edge. Three previously saved runs,
including an 8192-site run, were replayed and matched in every integer
field of every batch. Wall-clock times in the data span both implementations
and are not used for any mathematical comparison.

## Uniform random perfect matchings, one pair at a time

Shuffle the \(m\) labelled sites uniformly and pair consecutive entries.
This gives a uniform matching and a uniform pair order. The `minimum`
schedule instead orders those same pairs by their smaller endpoint.
Eight seeds, 0 through 7, were run for each size and schedule.

| Sites \(m\) | Random order: mean \(B/m\) | Random: mean \(S/m\) | Minimum first: mean \(B/m\) | Minimum first: mean \(S/m\) |
|---:|---:|---:|---:|---:|
| 128 | 2.152344 | 3.971680 | 1.913086 | 3.387695 |
| 256 | 2.637695 | 4.666504 | 2.318848 | 3.909180 |
| 512 | 3.266113 | 5.544189 | 2.720459 | 4.412598 |
| 1024 | 3.854614 | 6.334229 | 3.090820 | 4.914062 |
| 2048 | 4.510376 | 7.221130 | 3.435303 | 5.365601 |

All 80 completed records are in
[unrooted-pair-path-random-matching-measurements.json](unrooted-pair-path-random-matching-measurements.json).

```sh
python worklogs/measure_unrooted_pair_path_writes.py \
  --sizes 128 256 512 1024 2048 --seeds 8 \
  --output worklogs/unrooted-pair-path-random-matching-measurements.json
```

## Dense batches with an exact balanced-word inverse

Write \(m=2tr\). The first indexed half contains \(t\) consecutive blocks
of \(r\) sites. The second half carries a uniformly shuffled balanced
word with \(r\) occurrences of each colour. In colour order, pair each
first-half block with its second-half occurrences in **reverse** order.
Each batch is noncrossing in the actual surviving contour, a condition
checked by the simulator. The final matching recovers the whole second-half
word from the first-half blocks, so this source has exactly

\[
                    \frac{(tr)!}{(r!)^t}
\]

indexed inputs. No chronological batch labels are needed for this inverse.
The script is
[measure_unrooted_dense_batch_writes.py](measure_unrooted_dense_batch_writes.py).
Eight seeds were run for every table entry, with full checks after every
batch.

| Colours \(t\) | \(m=2048\): mean \(B/m\) | \(m=2048\): mean \(S/m\) | \(m=8192\): mean \(B/m\) | \(m=8192\): mean \(S/m\) |
|---:|---:|---:|---:|---:|
| 2 | 0.000000 | 1.124512 | 0.000000 | 1.125580 |
| 4 | 0.049500 | 1.289551 | 0.050858 | 1.290070 |
| 8 | 0.148743 | 1.504028 | 0.150925 | 1.504822 |
| 16 | 0.297668 | 1.773682 | 0.298141 | 1.769165 |
| 32 | 0.484375 | 2.094788 | 0.484039 | 2.080795 |
| 64 | 0.720337 | 2.474548 | 0.709137 | 2.437286 |
| 128 | 0.999634 | 2.912781 | 0.969131 | 2.828918 |
| 256 | 1.326843 | 3.431580 | 1.261108 | 3.257599 |

All 128 completed records, including every batch's exact counts and a hash
of its input word, are in
[unrooted-dense-batch-matching-measurements.json](unrooted-dense-batch-matching-measurements.json).
The file is checkpointed by atomic replacement after each completed run.

```sh
python worklogs/measure_unrooted_dense_batch_writes.py \
  --sites 2048 8192 --colours 2 4 8 16 32 64 128 256 --seeds 8 \
  --output worklogs/unrooted-dense-batch-matching-measurements.json
```

The dense batches are cheaper than the measured single-pair schedules.
For the same colour count, increasing the block size changes these ratios
only moderately. Neither observation distinguishes an eventual
\(\Theta(m\log t)\) cost from a smaller order. A lower-bound improvement
still needs a proved estimate on a sufficiently numerous source family.

The same retained-tree totals also price the [direct partition construction](unrooted-partition-writes-without-archiving.md) at 4m+2S, where S is the sum of the subtree edge counts. For the two-bank word source each colour is identified by its block on the first bank, so the unordered sets determine the same indexed word. At 8,192 sites, the average implied tetrahedron counts over eight seeds were 51,209.5 for two colours, 66,859.75 for 32 colours, and 86,140.5 for 256 colours. These are computed costs of the all-size construction; the large runs simulate the plane tree, while the independent native verifier reconstructs small sphere instances from their isomorphism signatures.
