# Two complete sparse exchanges with independently ordered bank readout

Use a circle of n material slots with front, rear and mount tetrahedra per side. The first red excursion uses slots 1 through 7; a disjoint pending excursion starts at r and ends at r+6. Identify both pairs of swept bank triangles, supplying two genuine handles before the first cap replacement. Their four-edge private cuffs are disjoint. The simultaneous exterior filling caps both and leaves a true external cone chamber on each ordinary front triangle. For n=36, r=10 and first green request 23 the folded open chart is a 174-tetrahedron genus-two handlebody and its filled chart is a 378-tetrahedron three-sphere. [Sparse material chart](verify_sparse_rear_hub_reset.py) · [Multi-cuff filling](verify_active_released_loop_caps.py)

The first cap bypass, rear contractions and detachment leave the pending cap's four original triangles, its two transverse arm carriers and its old red spoke. Prepare the second six-side interval by a 16-tetrahedron support on the eight requested rear-link edges. Insert the closed six-cell green slit from its upper private tip to its chosen remote public slot. An old edge on the remaining red handle has true degree 14. In its circular link the two outside banks pass from X through their front and maintained poles to two occurrences of the same fresh terminal t. Cutting the link at those two terminal occurrences and installing a four-tetrahedron pillow archives the other sector. Its active edge has cyclic link

    F_left, Z_left, t, s, t, Z_right, F_right, X.

The closed height-two fold restores one outside FX edge. The four new distal material faces and a contact triangle attach to the four **original** pending cap faces. The resulting nine-face disk admits the same native marked bypass as the first. Both rear resets complete; the first path's edge carriers survive. The two output paths each have 46 edges and 47 distinct vertices. Their vertex sets are disjoint. Every unspent front row is joined along its material face to the corresponding rear row. [Staged two-exchange checker](verify_two_sparse_private_handle_exchanges.py)

| n | Red starts | Requested green slots, in time order | Main sphere after second fold | Main sphere after last detachment | Unspent slots |
|---:|---|---|---:|---:|---:|
| 36 | 1, 10 | 23, 30 | 565 | 734 | 20 |
| 36 | 1, 10 | 30, 23 | 565 | 730 | 20 |
| 48 | 1, 23 | 17, 37 | 637 | 802 | 32 |

The second rear detachment can see the first detachment's parallel edges to the mount. In the first line its link path goes through two distinct directions to the mount separated by the previous pillow, and uses six edges. The staged checker does not assume the one-request four-edge cost in later charts.

## Reading both ordered inputs

Each spent excursion supplies two disjoint four-edge cuffs, one in the front and one in the rear. The [integral link checker](verify_two_sparse_through_labels.py) verifies all of the following in the final main spheres of the table.

* For each public red root, among all edges incident there, exactly one goes to any vertex of any of the four cuffs. It has degree 11 and reaches the associated rear cuff. The public red root itself is specified by the fixed chronological bank.
* For each requested public green station, exactly one incident edge goes to any of those four cuffs. It has degree 7 and reaches the associated front cuff. The station is specified by its position on the public green bank.
* Each endpoint of each 46-edge path has a two-edge route to the common exterior pole X. Its interior avoids all material bank and pole vertices, all cuffs and both measured paths. Closing each path by its two routes gives two simple cycles. Their only common vertex is X.

Use the orientations in the checker. Rows of the following matrix correspond to the two closed through paths. Columns denote the front and rear cuffs at the first exchange, then at the second. Solving the integral linking equations on the final three-sphere gives

    1  1  0  0
    0  0  1  1

in every row of the table. The station incidence identifies the two banks independently of this calculation. Sorting the rear columns by their fixed red order and the front columns by public green order therefore distinguishes 23 then 30 from 30 then 23. The two marked cycles do not need chronological labels: their sets of nonzero columns pair the requested stations. A finite colour on their union suffices to distinguish its components after deleting X, since their remaining paths are vertex-disjoint. No selectable clasp is used in this calculation.

These fixtures establish a two-request readout. Extending the number of requests at controlled total cost requires retaining the earlier measured paths or their integral readings through later rear resets. In particular, this test does not bound the accumulation of prior detachment sectors in subsequent link paths.

## Three preinstalled private handles

The [schedule checker](verify_sparse_private_handle_schedules.py) installs every future red handle and fills its actual cap before the first request. After each request it carries the remaining cap faces, separate arms and physical old red seam into the next exchange. With 52 sites and red roots 1, 10 and 19 it recovers the full three-by-six through-linking matrix for every assignment of the green sites 32, 38 and 45. Columns are in front/rear pairs in chronological order. The matrix has units in the two columns of the corresponding donor and zeros elsewhere. Each through path still has 46 edges. Regina's unmarked isomorphism tests distinguish all six spheres, including all four comparisons between equal-size outputs.

| Green order | Final tetrahedra | Link-path lengths at the three rear detachments |
|---|---:|---|
| 32, 38, 45 | 1091 | 4, 6, 6 |
| 32, 45, 38 | 1091 | 4, 6, 6 |
| 38, 32, 45 | 1091 | 4, 4, 8 |
| 38, 45, 32 | 1087 | 4, 6, 4 |
| 45, 32, 38 | 1087 | 4, 4, 6 |
| 45, 38, 32 | 1083 | 4, 4, 4 |

The [proper path-pillow inverse](the-lower-disk-of-unrestored-rear-detachments.md) isolates a geometric cost of these particular detachments. Regaining the common rear directions while preserving previous readings changes the hypotheses of that inverse.
