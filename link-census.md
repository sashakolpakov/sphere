# Census of oriented one-vertex triangulations by vertex link

| Tetrahedra | Rooted planar links | Unrooted links | Even cusp multiplicities | Realizable links | Oriented realizations | Flag-rooted realizations |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 32 | 6 | 3 | 3 | 5 | 24 |
| 2 | 4096 | 191 | 22 | 12 | 20 | 170 |
| 3 | 786432 | 22078 | 372 | 86 | 110 | 2154 |
| 4 | 184549376 | 3848001 | 13942 | 689 | 769 | 26610 |

| Tetrahedra | Links with 0 realizations | With 1 | With 2 | With 3 | With 4 | With 6 |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 3 | 1 | 2 | 0 | 0 | 0 |
| 2 | 179 | 6 | 5 | 0 | 1 | 0 |
| 3 | 21992 | 69 | 13 | 1 | 3 | 0 |
| 4 | 3847312 | 626 | 56 | 3 | 1 | 3 |

From a link root, pair the first free dart with a discovered dart on its own ribbon-boundary cycle or with the first dart of a new triangle. Joining distinct boundary components of the connected partial graph creates genus that cannot be removed. Reroot the planar maps to obtain their oriented isomorphism classes. Pair equal-width cusps with reversed cyclic orders, test the cubic relation, and take orbits under link automorphisms. [Surface-first enumerator](dessin_census.py)

Independently enumerate connected face pairings up to tetrahedral permutations and even local frame changes, try all compatible face maps, construct the link from corner incidences and canonically label the gluing. The two directions agree for every nonempty oriented fibre through three tetrahedra. The separate four-tetrahedron census agrees with Regina on every oriented fibre. Forgetting the orientation gives 3, 11, 58 and 397 realizations through four tetrahedra. [Four-tetrahedron census](link-counterexamples.md) · [Face-pairing enumerator](face_pairing_census.py) · [Per-link cross-check](compare_censuses.py)

Three width profiles have both realizable and unrealizable links at size two, and 34 profiles have both outcomes at size three. This disproves characterization by the multiset of cusp widths.

From this directory run:

```sh
python3 -B verify_exposure.py
python3 -B dessin_census.py --tetrahedra 1
python3 -B dessin_census.py --tetrahedra 2
python3 -B dessin_census.py --tetrahedra 3
python3 -B compare_censuses.py 1 2 3
python3 -B dessin_census.py --bipyramid 12
```

See the [bipyramid theorem](bipyramid.md) for an infinite family.

## A polynomial obstruction for a prescribed link

Consider every possible pairing of two equal-width cusps together with its cyclic offset. The prescribed dart matches join triangles of the link into parts of tetrahedra. A surviving assignment must embed each connected part into the four corner triangles of a consistently oriented tetrahedron. Place one oriented dart and propagate the placements. The rotational symmetry group is transitive on the twelve choices of initial dart.

Discard an assignment if some other cusp cannot be covered by any compatible assignment on disjoint cusp ends. Compatibility requires that the two partial sets of dart matches together embed componentwise in tetrahedra. Repeat until no more assignments disappear. Finally test for a perfect matching on the graph of surviving cusp pairs. A genuine realization supplies compatible witnesses for its assignments at every iteration, and supplies the final perfect matching. There are at most quadratically many pair-and-offset assignments. Each comparison propagates labels on at most linearly many darts, and the final graph admits polynomial-time matching.

| Tetrahedra | Cusp parity | Single-pair graph test | With partial cubic relation | With pairwise support | Realizable |
|---:|---:|---:|---:|---:|---:|
| 1 | 3 | 3 | 3 | 3 | 3 |
| 2 | 22 | 13 | 12 | 12 | 12 |
| 3 | 372 | 168 | 152 | 86 | 86 |

| 4 | 13942 | 4185 | 3262 | 692 | 689 |

Pairwise support is insufficient. All three failures first occur at four tetrahedra. Each has a complete matching whose assignments are compatible two at a time, while none has a matching satisfying the cubic relation. [Certificates and independent census](link-counterexamples.md)

The [obstruction program](link_obstructions.py) accepts the tetrahedron counts as arguments. It tests whether a supplied link might extend. For an already specified gluing, recognizing manifoldness takes linear time by scanning the modular orbits.
