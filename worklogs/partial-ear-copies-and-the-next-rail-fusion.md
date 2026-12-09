# A partial ear creates a real copy, but exposing its next ear spends the old one

This follows the positive mixed-ear move in
[the opposite-star note](opposite-star-ear-archives-and-data-consuming-rail-fusions.md).
It treats two requested sites B,C and a disposable dummy A. It does not
give an obstruction to arbitrary changes of the ambient source chart.

Write the alternating Ua contour as

    V0, A, V1, B, V2, C.

The Vi are physical parameter occurrences of the same true vertex V.
Choose the archive disk triangles

    V0 A V1,   V0 V1 B,   V0 B V2,   V0 V2 C.

The A and C triangles are ears. Flip aA by 3-to-2, then flip the actual
aV0V1 face by 2-to-3. This replaces

    a w V0 V1,  a B V0 V1

by

    a w B V0,  a w B V1,  w B V0 V1.

The final tetrahedron belongs to the new physical wB edge. Folding the
degree-one wA at its w end merges the first two UV directions and erases
the dummy. There are still two UV directions and two physical wB edges:
the old degree-two edge and the new degree-three edge.

## Exact continuation

The old wB edge has the two original opposite-slit caps

    a w B V1,  a w B V2.

Its 2-to-0 is legal. It identifies the two corresponding aV directions,
without merging UV directions. The aB edge now has exactly three cells:
the two new caps above and the remaining archive triangle a B V0 V2.
Thus aB admits 3-to-2. But the surviving wB edge then has **two** cells:

    w B V0 V1,  w B V0 V2.

One is the bridge from creating the spare copy; the other is the newly
exposed ear. This edge is not degree one and cannot supply the next
2-to-1 rail fusion. Its legal 2-to-0 deletes the last B incidence. The two
cells contain no U corner, so their flattening cannot identify two
physical UV edges.

The C ear remains ordinary. Its aC 3-to-2 followed by the w-end 2-to-1
finishes the UV reset, but deletes wC. The result retains B alone.
Alternatively undoing the copy-creating 2-to-3 returns the ordinary ear
accounting. These statements concern explicit continuations, not all
possible retriangulations.

[The focused verifier](verify_partial_ear_copy_continuation.py) checks
this full prescribed sequence with adjacent sites and with separated
sites (stride three), including native predicates, physical edge
multiplicities, transported true vertices, and S3 after every step.
[Results](partial-ear-copy-continuation-verification.json).

## A preserved-page invariant for the separated case

The parent's separating-page argument supplies a stronger obstruction
to modifying only this added archive. In the original join C4*Cq choose
two untouched rim sites p,q that separate B,C in cyclic order and avoid A.
Assume all eight triangles of C4*{p,q}, their old edge occurrences, and
the opposite-helper witness triangles at B,C remain unchanged. If the
UV pages at p,q again use one physical UV edge, these eight triangles
form the original embedded sphere. The unchanged witness triangles
place B and C on opposite sides. A retained path B-w-C whose interior
vertices and edges avoid that sphere is then impossible.

This applies after any local archive flips and folds satisfying that
custody, not only the prescribed continuation. Extra copies can postpone
the obstruction by keeping distinct UV directions; they cannot remove
it while both target incidences remain. Adjacent targets may have no
such unused separating p,q. A construction that changes or crosses the
old page surface is outside the argument.

The same test applies when a is an original indexed site, provided p,q
are away from the source's changed local interval. Retiring a's local
Ua/Va material alone does not change a remote separating page. A positive
indexed-anchor reset must account for those page changes or carry its
readout through a marked intersection with the separating surface.
