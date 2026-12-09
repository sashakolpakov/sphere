# Opening singular links of a two-colour filling archive

The [iterated verifier](iterated_owner_resets.py) carries the six tetrahedra of every live seed, each eight-tetrahedron native target star, the native owner path and its edge occurrences, earlier reset cone tips, and the physical working target edge. At every stage it recognizes the ideal main component as a solid torus and the filled main component as a sphere. It checks every previous owner merger, all stored path edges with their endpoints, the complete stars of all unspent targets, and the single working edge. The [two-rim argument](owner-lookup-rims-and-red-spine.md) supplies paths for subsequent primitive fillings. Their lengths enter the mesh cost.

The union of all unmaterialized filling rows can have singularities after extraction. In the 32-owner fixture below, the first exception occurs at write 12. One parameter red vertex has 69 corners and an annular link. All ambient vertices still have spherical links. Opening one actual face pairing changes the annulus into a disk.

## Normalization by cutting one-red faces

Give every tetrahedron two red and two blue corners, with every two-red face paired, all edges valid, every parameter blue-blue edge on the boundary, and distinct blue ends on every such edge. Suppose every parameter vertex link is a connected orientable surface of genus zero. These conditions hold for the unmaterialized rows in a valid ambient sphere when each used rim edge retains an outside sector. Each parameter link comes from selected triangles in a sphere link, separating vertex sectors and opening omitted edges. A small regular neighborhood of these sectors embeds in the sphere, so the parameter surface is planar. In the stricter lookup protocol the blue links have a separate direct disk proof. [Red-spine analysis](owner-lookup-rims-and-red-spine.md)

An algorithm opens actual face pairs until all parameter vertices are valid. It uses only faces having one red and two blue corners. At a blue vertex it costs at most two face pairs to remove an excess link boundary circle. At a red vertex the cost of an opening is the shortest distance between two different boundary circles in the reduced link graph below.

In the link retain the edges that come from one-red faces. At a red tip each link triangle has one red and two blue vertices. Its retained edge is the blue-blue side. Every excluded red direction has a connected circular blue rim because all its two-red faces are paired. An excursion through its center can be replaced by a path around the rim. Thus the retained graph connects all boundary circles. At a blue tip each link triangle has two red vertices and one blue vertex. The removed red-red edge has a two-edge alternative in its triangle. Every blue direction here is already on the boundary, since it corresponds to a blue-blue archive edge. A shortest path between different boundary circles, minimized over all such circles, has no interior boundary vertices. The retained graph is bipartite, so this path has at most one interior vertex, hence at most two edges.

Cut the original face pairs corresponding to a shortest simple path of this kind. The path joins different boundary circles of its selected planar link; the resulting link is connected with one fewer boundary circle. At every other affected blue tip every component of the slit graph meets the boundary at a direction along a blue-blue edge. These slits cannot increase the sum of the first Betti numbers of the resulting link surfaces. First slit a forest reaching all slit vertices from the boundary, selecting one boundary root per tree. This only opens slits with free tips. Each remaining edge opens a proper arc in a planar surface. A separating arc preserves the sum of first Betti numbers, and a nonseparating one decreases it. Edge links remain circles or intervals because unjoining faces breaks circles and intervals into intervals.

First treat all bad blue links. Their total first Betti number strictly decreases at each opening. Then treat the bad red links. Each face opened has just one red tip, and the forest argument preserves the disk condition at every blue tip. This proves termination with a compact orientable parameter 3-manifold. It leaves the total length of the red paths and the cost of any subsequent system of handlebody disks to be determined. [Executable opening procedure](fan_archive_link_cuts.py)

## Reproducible stress fixtures

The generator shuffles the natural owner order using Python's seeded Random and takes successive pairs. Each row includes actual reconing relative to the exterior and a fresh audit of the owner and seed charts. Tetrahedron totals include the disposable two-tetrahedron sphere for each consumed pair.

| Owners, seed | Writes | Raw route sum | Original archive boundary triangles | Link opening lengths | Total face-pair cuts including openings | Tetrahedra after reconing |
| --- | ---: | ---: | ---: | --- | ---: | ---: |
| 32, 1729 | 12 | 66 | 86 | 1 | 7 | 680 |
| 32, 1729 | 15 | 90 | 114 | 1, 1 | 10 | 714 |
| 32, 1729 | 16 | 97 | 122 | 1, 1 | 11 | 724 |
| 48, 31337 | 24 | 178 | 182 | 1, 1 | 48 | 1146 |

For the complete 32-owner instance, the raw output uses 677 tetrahedra and materialized hubs use 766 with route sum 93. In the complete 48-owner instance the corresponding totals are 1046 and 1168, with materialized route sum 150. The shorter paths in these cases cost more tetrahedra once the hubs are materialized. These runs give no asymptotic law for lengths.

From the repository root, with the Regina Python module installed, run

```sh
PYTHONPATH=/tmp/tetra-regina-runtime:worklogs python3 worklogs/iterated_owner_resets.py --owners 32 --seed 1729 --limit 12 --certify-archive
PYTHONPATH=/tmp/tetra-regina-runtime:worklogs python3 worklogs/iterated_owner_resets.py --owners 48 --seed 31337 --certify-archive
PYTHONPATH=/tmp/tetra-regina-runtime:worklogs python3 worklogs/iterated_owner_resets.py --owners 48 --seed 31337 --materialize-hubs
```

The [relative reconing](fan_archive_compression.py) keeps the old boundary face maps. The displayed reconed sizes exceed the raw routed sizes. A sphere count needs a family whose matching entropy exceeds its routed or relative mesh cost by an unbounded factor.

## Physical edge repetition in a route

For each filled row the verifier also counts the uses of each *physical* blue-blue edge and the number of visits to each true recorded owner. In the unmaterialized case its last two tetrahedron corners give the endpoints of one rim edge. After materializing a row, either half provides the same counts. At an owner, the number of visits is half its total endpoint multiplicity. All counts below are maxima over all rows of the displayed perfect matching. Strict routes use only native b–owner and same-record owner–cone edges.

| Owners and seed | Unrestricted largest edge multiplicity | Strict largest edge multiplicity | Unrestricted largest owner visit count | Strict largest owner visit count |
| --- | ---: | ---: | ---: | ---: |
| 20, 1729 | 2 | 2 | 2 | 2 |
| 32, 1729 | 3 | 2 | 3 | 2 |
| 48, 31337 | 2 | 4 | 2 | 5 |
| 64, 413 | 4 | 4 | 4 | 4 |

The strict 48-owner route uses one physical edge four times in both its eleventh and twenty-fourth rows. This rules out a uniform bound of two for the current strict shortest-path choice. A path may visit several distinct radial directions at the same true owner while remaining simple in the cusp link.

The sampling labels may be refined to the individual sector intervals about each blue edge. These are exactly the blue-blue edges in the extracted fan-only parameter complex; two row tetrahedra sharing a one-red face still have the same label. For each label, let q count all occurrences and d its largest multiplicity in one row. Refinement reduces or preserves the weighted sum W of q times d.

| Owners, seed | Unrestricted W, physical / parameter | Strict W, physical / parameter |
| --- | ---: | ---: |
| 20, 1729 | 61 / 55 | 77 / 65 |
| 32, 1729 | 140 / 120 | 254 / 208 |
| 48, 31337 | 247 / 205 | 509 / 405 |
| 64, 413 | 490 / 402 | 817 / 657 |

The largest parameter multiplicity in the strict 48-owner schedule is still four. In both 64-owner schedules it falls from four to three. The [weighted sampling theorem](sampled-fan-archive-rectangles.md) bounds the cost of a supplied archive in terms of W. A family with sufficiently small W remains to be exhibited.

## Chronological labels with the colours exchanged

The [swapped-colour checker](verify_swapped_fan_chunks.py) retains the birth stage of each filling tetrahedron through subsequent face-table rebuilds. It reads each blue-blue sector as an interval and checks the paths of actual red directions at both blue endpoints are simple in their respective link forests. It verifies a unique minimum stage on every subinterval: after checking the unique minimum of the whole word, the only subintervals still to check lie strictly to its left or right.

The forest explains that chronological property. At stage t the construction expands distinct old vertices of a forest and inserts one edge labelled t at each expanded vertex. The path between two different such edges must traverse an older edge separating the two former vertices. Subsequent vertex expansions preserve the older path after contracting the newer edges. Thus a contiguous part of a simple tree path cannot attain its least stage twice. This applies separately inside every original blue sector and to the intervals obtained by protecting one tetrahedron per red row.

The executable makes both ends of each residual interval exceptional. It also treats both sides of every bank change as exceptional, including changes exactly at an interval cut. Each clean-to-clean bank must map bijectively to the entire neighbouring interval. On each resulting component it checks the predicted boundary count and recognizes the extracted join as a ball. After replacement it reruns the complete external face-incidence, owner and unspent-seed checks.

With 32 owners, seed 1729 and strict lookup, the 58 initial intervals have maximum length 10. Protecting one tetrahedron per red row leaves 46 intervals. Five of six sampled sets of marked stages produce nonempty replacements. The largest confirmed stack contains two intervals; six clean tetrahedra can be replaced in one of the samples. The 15-write prefix also has nonempty replacements and its two unused indexed seeds keep their working edge. For 20 owners and for the unrestricted 32-owner route all chronological and forest conditions hold; the sampled intervals there were all exceptional.

```sh
PYTHONPATH=/tmp/tetra-regina-runtime:worklogs python3 worklogs/verify_swapped_fan_chunks.py --owners 32 --seed 1729 --strict
PYTHONPATH=/tmp/tetra-regina-runtime:worklogs python3 worklogs/verify_swapped_fan_chunks.py --owners 32 --seed 1729 --limit 15 --strict
```
