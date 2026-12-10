# A quadratic fresh-edge causal run on a quadratic sphere seed

This is an all-size construction of a long **single** causal run. It does not yet provide many independently recoverable choices per move. The deterministic schedule below creates every edge of a complete bipartite graph using exactly two tetrahedra per new edge.

## Seed and native operation

For (q\geq5), take boundaries of cyclic four-polytopes with cyclic vertex lists

\[
(0,1,2,3,A_1,\ldots,A_q),\qquad
(0,1,2,3,B_1,\ldots,B_q).
\]

Their tetrahedral facets are the unions of two disjoint cyclic adjacent pairs. Remove the facet (0123) in each and identify their boundary spheres by the indicated names. The result is an honest triangulated (S^3\#S^3=S^3) with

\[
N_0=(q+4)(q+1)-2=q^2+5q+2.
\]

Each (A)-set and (B)-set is a clique, but no (A_iB_j) edge exists. The common physical edge (01) has a page at every (A_i,B_j). Every consecutive triple in either original cyclic list is a triangle.

Use the native (0\to2) pillow at an actual physical edge (uv), between actual pages (uva,uvb). It adds two tetrahedra on the four true corners (u,v,a,b), creates the edge (ab), and splits only the selected physical (uv). All old tetrahedra remain. Here every new (ab) is a previously absent true pair, and the four corners are distinct.

## The row-copy schedule

First create (A_qB_q) at axis (01). Complete row (A_q) in descending (B)-order. From (A_qB_j), use axis (0B_j) and pages at (A_q,B_{j-1}) to create (A_qB_{j-1}). The first page is supplied by the preceding pillow, the second by the original consecutive-(B) triangle. The physical (0B_j) has not previously been split. All these writes preserve the physical (0A_q) carrier.

Turn to (A_{q-1}B_1) using axis (0A_q), its final (B_1) page and the original (A_{q-1}) page. Subsequent rows alternate ascending and descending (B)-order, while the (A)-index decreases.

Here is the repeatable physical induction. Suppose row (A_{i+1}) was completed in one direction and row (A_i) begins at its last endpoint (B_j). To move to the next endpoint (B_{j'}) in the reverse direction, use axis

\[
A_{i+1}B_j
\]

with pages at (A_i) and (B_{j'}). The (A_i) page was supplied by the preceding write. The (B_{j'}) page is a birth page of that old cross edge: the old row reached (B_j) from (B_{j'}). This old cross edge was created in the preceding row, was never an axis there, and has not yet been an axis in the current row. Thus these pages meet the **same physical edge**, not merely equal true endpoint names. After the move the next old cross edge has the required new (A_i) page, proving the induction.

Throughout row (A_i), the physical within-(A) carrier (A_{i+1}A_i) is not an axis, and gains the successive current-(B) pages. At the row's end use this carrier, its last (B) page and the original triangle (A_{i+1}A_iA_{i-1}) to start row (A_{i-1}). This original face has not been opened earlier, since the future vertex (A_{i-1}) has not occurred in any previous write. The next carrier (A_iA_{i-1}) is likewise still the original unsplit physical edge. The exceptional first turn uses (0A_qA_{q-1}), as above.

Consequently all (q^2) cross pairs are created exactly once. Every quartet after the first contains the immediately preceding fresh edge, and every move is an actual native pillow on the claimed physical pages. The final sphere has

\[
N=N_0+2q^2=3q^2+5q+2
\]

tetrahedra. In particular, long causal runs do not inherently die after only (O(q)) moves.

## Recovery and counting scope

Every used quartet occurs in exactly its two birth tetrahedra: before its write it lacked the new pair, and afterward its six true pairs are present, so it cannot support another fresh-pair write. No original seed tetrahedron had that quartet. Later pillows retain the old tetrahedra.

Given a terminal edge and finite predecessor-pair flags, reverse the run by native (2\to0) moves. Once later writes have been undone, the current fresh pair again has its unique physical degree-two edge. The verifier below checks restoration of every full prefix, not just the final topology. For several contiguous runs the extra run-order gauge is at most (s!); no unrecorded chronological order is assumed free.

The displayed deterministic schedule has zero selection entropy. In particular (q^2) successful writes alone give no superexponential sphere count. What remains is independent branching which survives the row-copy carrier constraints, with its inverse charged honestly.

## Reproducible verification and measured comparison

The implementation is [measure_fresh_edge_quartet_chains.py](measure_fresh_edge_quartet_chains.py). It walks actual physical edge-link pages, applies the shared native pillow routine, and distinguishes separate physical edges with identical true names. Its `row_copy_schedule` is the formula above.

Run the completed native check with the repository's Regina runtime:

```sh
PYTHONPATH=/tmp/tetra-regina-runtime /Users/sasha/.venvs/global/bin/python worklogs/measure_fresh_edge_quartet_chains.py --q 8 --seeds 1 --seed-type cliques --policy row-copy --native --output /tmp/fresh-edge-row-copy-native.json
```

[fresh-edge-clique-row-copy-native.json](fresh-edge-clique-row-copy-native.json) records (q=8): 64 writes, 106 initial tetrahedra and 234 final tetrahedra. Every forward move agrees with an independent Regina (0\to2), and every reverse (2\to0) recognizes (S^3) and recovers the saved prefix isomorphism signature. Larger completed occurrence-model runs, without the repeated Regina comparison, are in [fresh-edge-clique-row-copy-measurements.json](fresh-edge-clique-row-copy-measurements.json): (q=16,32,64,128), with exactly (q^2) writes in each case.

The uniform, lookahead, near-max and restart measurements are separate exploratory outputs. Exact-max lookahead often sustains a quadratic number of moves, but almost all maximizing choices are unique; its raw available branch count is therefore not its entropy. For example the completed (q=128), seed-zero run made 15,512 writes with only 30.14 nats of actual selection information. The unfinished seed-one run was stopped for the repository snapshot and contributes no result. Near-max and restarted runs likewise do not currently show an asymptotic entropy-per-tetrahedron gain. Their path self-information is a diagnostic, not an endpoint-count theorem.
