# Row-pair permutations and an exact column-rail contraction

The [row-copy snake](fresh-edge-row-copy-on-two-clique-sphere-seeds.md) permits factorially many row orders on one short column interval. Its two-column version also admits a legal contraction which deletes the copy layer. The contraction preserves the row order, but **does not restore the original row lookup directions**. This gives a precise positive construction and identifies which material a successful reset must change.

## Arbitrary orders of adjacent row pairs

Use the same seed with \(q\) vertices in each of the two cliques and \(N_0=q^2+5q+2\) tetrahedra. Assume \(q\geq8\) is even. Group the \(A\) vertices into fixed consecutive pairs

\[
(A_1,A_2),(A_3,A_4),\ldots,(A_{q-1},A_q).
\]

Choose any permutation of these pairs, keeping the displayed order inside each pair. Let \(a_1,\ldots,a_q\) be the resulting row list. On any previously unused consecutive column interval, start at \(a_1\) using the \(01\) carrier, and alternate the direction of the column sweep from row to row.

The first turn uses the original triangle \(0a_1a_2\). Every later turn uses \(a_{i-2}a_{i-1}a_i\). Each of these triples contains one of the fixed consecutive row pairs, so is an actual original face of the cyclic-polytope boundary. The next row vertex has not previously appeared in a write, so this face is still available on the physical carrier used by the turn. The row-copy induction is otherwise unchanged: reverse the previous row's birth-page chain, and never infer compatibility merely from true endpoint names.

Thus every one of the \((q/2)!\) pair orders is realizable. On a two-column interval the program has \(2q\) fresh-edge writes, all in one causal run, and uses

\[
N_0+4q=q^2+9q+2
\]

tetrahedra. This is an exact branching family, not a claim that its orders can be chosen independently on many intervals.

The *same* row order can be replayed on all the remaining disjoint consecutive column intervals. For each within-row carrier, every earlier turn selected the same next-\(A\) page. Both daughters retain a page with that next-\(A\) name. Hence the daughter reached by the new column strip has the required next page. The first \(01\) carrier is similarly always cut at the same \(a_1\); every daughter retains that page. Fresh column intervals do not reuse the first-row \(0B_j\) axes. This proves the repeated-order version for all sizes.

## Contract the two-column rail

Write the two columns as \(b_0,b_1\). Their original edge is one physical edge throughout the block. Each of the \(q\) copy pillows contains both \(b_0,b_1\); each of the \(q\) turn pillows, including the first write, contains exactly one. Consequently

\[
\deg(b_0b_1)=(q+2)+2q=3q+2.
\]

There is a useful exact commutation:

> Contract \(b_0b_1\) after the two-column block. The result is the seed with that consecutive column edge contracted, followed by just the \(q\) turn pillows with \(b_0,b_1\) replaced by their common name \(b\).

Here is the relative face-table proof. Contracting a consecutive edge of the cyclic-polytope boundary gives the cyclic-polytope boundary with one fewer vertex: its incident \(q+2\) tetrahedra flatten, and the other facets retain their corner maps. This happens away from the connected-sum facet. In a copy pillow the two added tetrahedra have corners \(d,a,b_0,b_1\), where \(d\) is the previous row and \(a\) the current row (the first row uses \(d=0\)). Contracting \(b_0b_1\) deletes both tetrahedra and identifies, separately on their two banks, the faces \(dab_0\) and \(dab_1\). These are exactly the face transports which remove the intervening copy step. The adjacent turn tetrahedra contain only one column corner and remain. Inductively their four face maps are those of the direct turn-only program. All outside maps stay fixed.

This also proves legality as an edge collapse: the surviving parameter table is the direct sphere table, and the only deleted stars and merged side directions are the displayed original-edge star and the copy-pillow banks. There are no other vertex identifications; the row names stay distinct. The native predicates below independently check this assertion.

The contracted seed has \(q^2+4q\) tetrahedra. The final table therefore has

\[
q^2+6q
\]

tetrahedra. The \(q\) surviving fresh edges \(ba_i\) and their turn quartets retain the row order.

Indeed the direct turn-only description has an ordinary simplicial seed and each event adds a previously absent true pair. Singleton and double quartet multiplicities recover the seed and the events, and the preceding \(ba_i\) edge forces their causal order, as in the [quartet decoder](recovering-causal-order-from-fresh-tetrahedron-quartets.md). This yields a genuine factorial family even after the contraction. Its logarithmic count is only \(\Theta(q\log q)\) against a \(\Theta(q^2)\) seed, so it is not an asymptotic improvement in sphere enumeration.

For completeness the seed relabelling loss here is bounded, not factorial. Its true graph identifies the four universal helper vertices and the two remaining clique classes. In the shortened seed their different sizes distinguish the two classes. Within either class, consecutive pairs are exactly the edges of large tetrahedral incidence (the other edges have incidence at most four). They recover a path, with at most reversal ambiguity. The helpers have at most \(4!\) permutations. Thus a bound of \(96\) on seed automorphisms suffices, and the family contains at least \((q/2)!/96\) unmarked generalized sphere tables.

## Why this contraction does not reset row access

The contraction preserves more than equal true row names. For every surviving physical \(A_iA_j\) edge, remove the column names from its cyclic page word. The resulting cyclic list of original \(A\)/helper page occurrences, and the partition of those occurrences among physical daughters, is unchanged.

In the local copy chart this is immediate: flattening the two \(dab_0b_1\) tetrahedra removes only column stations. It does not join two different \(da\) directions. The turn pillow which previously separated original \(A\)-pages remains in the direct turn-only table.

There is a general custody statement behind this example. Let \(A\) be a protected set of true vertices in a four-distinct-corner triangulation. A legal edge collapse whose endpoints both lie outside \(A\) cannot merge two distinct physical edges with endpoints in \(A\), or alter any physical face having all three corners in \(A\). Every flattened tetrahedron identifies its two faces opposite the collapsed endpoints; their common \(A\)-edge was already the same physical edge within that tetrahedron. An all-\(A\) face cannot belong to such a flattened tetrahedron and keeps its old mate. Thus the incidence partition of all-\(A\) faces at surviving \(A\)-edges is preserved. This statement applies to any sequence of such collapses; it does not cover moves which remove or retarget protected \(A\)-material.

A specific failed reset persists for every even \(q\geq8\). Number the adjacent pairs \(0,1,2,\ldots\). Use pair order

\[
(0,2,3,1,4,5,\ldots)
\]

on the first two columns. On the next two columns try

\[
(0,3,2,1,4,5,\ldots).
\]

The first pair of rows is available, but the very next turn is not. The first block split the physical \(A_1A_2\) carrier at the next-row page \(A_5\). The new column strip enters the daughter containing the original pages \(0,1,2,3,A_3,A_4\); the requested \(A_7\) page is on the other daughter. Contracting the first column rail merely erases or identifies column stations in these two words. It leaves this separation intact.

This is an obstruction to this proposed independent replay, not to all possible resets. A reset which only collapses column/auxiliary edges cannot repair it. A positive continuation must change the protected row face incidence or provide a genuinely new route between its physical daughters while retaining the recorded order.

## A bounded row-retirement move and its normal form

There is a genuinely different contraction after the column contraction. The edge \(ba_1\) belongs only to the first three turn pairs, so has degree six. It can be collapsed, identifying the column tip \(b\) with the first row \(a_1\), and deleting those six tetrahedra. The whole original column star is thereby retargeted to \(a_1\); this operation does touch protected row material.

Its exact normal form is:

1. In the contracted seed, perform just the first pillow on \(01\) and immediately collapse its fresh degree-two edge \(ba_1\). This is the ordinary whole-owner merger, with zero net tetrahedra.
2. Omit the next two turns.
3. For \(i=4,\ldots,q\), perform the turn at \(a_{i-2}a_{i-1}\) between the pages at \(a_1\) and \(a_i\). The outputs \(a_1a_i\) are now parallel true pairs, rather than fresh adjacencies.

Flattening the first three turn pairs gives these exact face maps. The first remaining input page is the original triangle \(a_1a_2a_3\); every later one is supplied by the preceding retained turn. The other page is the original \(a_{i-2}a_{i-1}a_i\) triangle. Thus the remaining turns are actual four-distinct-corner pillows. This proves the normal form for every row order above.

The output has \(q^2+6q-6\) tetrahedra. Native \(q=8,12\) tests recognize the result as \(S^3\) and compare it with this independently constructed normal form by full isomorphism signature.

This operation is **not a common-rail reset**. In particular it cannot merge the two \(01\) daughters: that edge is disjoint from the collapsed endpoints, so the custody lemma applies. The early whole-owner merger itself retains that split. Also \(a_1\) acquires the old column's neighbours and is no longer a fresh-row source for subsequent columns. Some directions incident to \(a_1\) can coalesce with their former \(b\) counterparts, but no restoration of all later row carriers is claimed.

The retained turn quartets have common vertex \(a_1\) and consecutive triples along \(a_2,\ldots,a_q\). With old and new tetrahedra distinguished by a fixed finite role, this keeps a material row-order trace up to reversal and bounded endpoint choices even though the output pairs are no longer fresh. A repeated protocol would still need an actual next-stage access invariant; the normal form supplies no independent-permutation theorem.

## Iteration: these retirements can all be moved to the beginning

There is an all-stage limitation stronger than the preceding single native test. Consider any successfully realized sequence of turn-only blocks in which:

- each block uses a new column vertex \(b\) and a new first-row vertex \(a\);
- after the block, its degree-six \(ba\) edge is collapsed as above;
- after its local normalization, every retained pillow uses only vertices from the original row set \(A\);
- the helper vertices \(0,1\) are outside \(A\).

Replace each retirement by its early degree-two owner merger. That merger may then be commuted to the beginning, past **all earlier retained pillows**.

This is an occurrence-level statement. The owner merger opens the two actual faces \(01a,01b\), creates two tetrahedra on \(0,1,a,b\), and collapses their fresh \(ab\) edge. An earlier retained pillow has four corners in \(A\), so neither its opened faces nor its new cells meet either of those two faces or that fresh edge. Apart from splitting the central \(01\) circle, the owner merger identifies only the \(0/1\) radial directions at its tips. In particular it leaves every old all-\(A\) physical edge and all-\(A\) face map literally unchanged. Retargeting the *other* old cells at \(b\) can add new parallel \(A\)-incidences, but cannot identify them with an old \(A\)-edge: the two flattened tetrahedra contain no other \(A\)-vertex. Conversely the all-\(A\) pillow does not alter the \(01\) star or either owner-merger page. Both operations therefore remain legal with the same selected occurrences in either order and have the same final face table.

Induction moves every owner merger ahead of every retained turn. Thus this repeated retirement scheme is exactly a static owner-merged seed followed by a positive all-\(A\) pillow program. Its bounded contractions do not replenish the all-\(A\) lookup partitions during the program.

The owner-merged seed has only exponentially many possibilities in the original stock size. Every unused original row or column page occurs once on the original \(01\) circle. An owner merger cuts that circle and its two selected endpoints become the common true owner on the two resulting physical circles. Later *unused* endpoints can be paired exactly when they remain on a common component. Therefore the full set of distinct row-column owner pairs is a noncrossing partial matching on the original circle. In this seed the row and column stations form two consecutive blocks; a matching between chosen subsets is forced by their opposite cyclic orders. Hence the number of such pair sets is at most

\[
\sum_s\binom{q}{s}^2=\binom{2q}{q}\leq4^q.
\]

Their application order adds no endpoint table: disjoint noncrossing cuts commute, and the final bank maps are those of the same cut regions. One may also allow a bounded local orientation role per merger without changing the exponential estimate.

This does not bound arbitrary contractions or arbitrary sphere triangulations. It reduces the specified repeated row-retirement mechanism back to the positive-pillow problem, with only an exponentially sized seed catalogue. To obtain a different mechanism, an intervention must affect an actual future all-\(A\) face or edge occurrence, or a retained pillow must use the unretired column material so that the above commutation fails. Merely changing a true vertex name outside these occurrences is insufficient.

## Exact verification

[verify_row_pair_orders_and_column_contraction.py](verify_row_pair_orders_and_column_contraction.py) checks the physical moves, the unique column rail, its native collapse predicate and spherehood, and an independently constructed turn-only table. It also compares the full original-page partition at **every** \(A\)-edge before and after contraction. The repeated order succeeds; the changed order fails on the stated turn both before and after contraction.

Run with the repository's Regina runtime:

    PYTHONPATH=/tmp/tetra-regina-runtime /Users/sasha/.venvs/global/bin/python worklogs/verify_row_pair_orders_and_column_contraction.py --q 8 12 --native --output /tmp/row-pair-check.json

The completed output is [row-pair-orders-and-column-contraction-verification.json](row-pair-orders-and-column-contraction-verification.json). At \(q=8\) the first block has 138 tetrahedra, contracts to 112, and retires its first row at 106; at \(q=12\) the corresponding counts are 254, 216, and 210. Both stages equal their independently built normal-form tables by full isomorphism signature. A further check performs a second owner merger before versus after all retained turns, with its row endpoint occurring inside those turns; the resulting full tables agree in both sizes. Every forward pillow in these checks is also compared with Regina's native move.
