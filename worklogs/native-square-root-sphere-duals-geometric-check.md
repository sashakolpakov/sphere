# Native geometric check of the square-root sphere duals

The [square-root theorem](square-roots-of-the-station-involution-and-sphere-duals.md) passes an independent native face-table check on **every one of the 1,616 successful eight-tetrahedron witnesses**. Each output has exactly 32 tetrahedra and Regina recognizes every output as S³.

The [verifier](verify_native_square_root_sphere_duals.py) does not import the subgroup-census code. For an old tetrahedron v it creates four new tetrahedra T(v,f), f=0,1,2,3, using label f for the new interior point. It glues internal face g of T(v,f) to T(v,g) by the transposition (f g). Outer facet f is glued by the original affine face map to the corresponding tetrahedron on the other side. It then checks every native face destination and every full four-vertex map against these rules.

An independent Hierholzer traversal of the old physical facet pairs supplies its Euler circuit. The incoming and outgoing facet occurrences at station i label the new tetrahedra 2i and 2i+1. The code checks the exact physical facet used by every step of the resulting Hamiltonian cycle x, rather than just looking for an adjacent vertex with the right name. Removing these physical x edges leaves two neighbours at each new vertex. Reading those actual adjacencies gives one square in each old chamber, with opposite pairs (2i,2i+1).

For all 2⁸ orientations of the eight squares it constructs y, checks y²(j)=j xor 1, and compares the complete undirected Schreier edge multiset of {x,y} with the actual stellar dual. Multiplicities are retained. Contracting the local squares and discarding the internal Hamiltonian diagonals also recovers the original quartic edge multiset, including loops and parallel edges.

| Check | Completed |
|---|---:|
| Successful N=8 witnesses reconstructed and canonically matched | 1,616 |
| Actual 32-tetrahedron stellar tables built | 1,616 |
| Native stellar face maps checked | 206,848 |
| Complete signed-action dual-edge multiset comparisons | 413,696 |
| Original witnesses reconfirmed by `isSphere()` | 1,616 |
| Starred outputs confirmed by `isSphere()` | 1,616 |
| Inputs with old self-gluings / outputs with dual parallel edges | 1,418 |
| Canonical unstar reconstructions recovering the full old table | 1,616 |
| Equal old/starred automorphism orders | 1,616 |
| Four-cliques found, all planted blocks | 12,928 |
| Distinct unlabelled starred dual graphs | 1,616 |

Every output is additionally valid, connected, closed, orientable and non-ideal, with integral H₁ zero. The cell counts satisfy V'=V+8, E'=E+32 and F'=F+48, as required by the eight stellar subdivisions. Direct sphere recognition completed for every output; no recognition was skipped or replaced by a homology test.

The extended Regina 7.4 run took about 90.0 seconds. The [exact result JSON](native-square-root-sphere-duals-n8.json) retains the old and new isomorphism signatures, flag-to-native-tetrahedron maps, station matchings, actual square cycles, automorphism orders and inverse-check results for every witness. Its source checkpoint hash is `e5b9517f281682e18e1dc0cf0ba0d51e4ec5fb35a9a804c7dabebd06e21ad4ce`, matching the [completed support census](exact-euler-matching-support-at-eight-tetrahedra.md).

This checks one independently derived Euler tour for each successful canonical support and all square orientations for that tour. It does not enumerate every Euler tour, every sphere gluing on a support, or every degree-32 subgroup action. No new gluing search or permutation-group order computation was performed. The scope is the actual geometric dictionary, independent of the subgroup enumeration.

## The unlabelled inverse

Here vertex degree means the number of tetrahedral corner occurrences, counting repeated appearances in the same tetrahedron. Every old corner appears in exactly three starred tetrahedra, so every old vertex degree is multiplied by three. Each new centre has degree four. Thus the degree-four vertices in a stellar output are precisely the new centres, without needing any construction marks.

The four physical edge directions from a centre recover the four parameter corners of its old tetrahedron. They remain distinct directions even if some old corners represent the same global vertex. Each of the centre's four incident tetrahedra omits one direction; this identifies its old outer facet. Transporting these direction labels through the actual outer gluing recovers the full old affine face map, not just the dual edge. Consequently unstar is canonical on stellar images. Every old automorphism extends uniquely across the stellar subdivision, and every new automorphism preserves the centres and descends to the recovered old table. Hence the full automorphism groups are naturally isomorphic.

The code performs this reconstruction after rebuilding the starred triangulation from its canonical isomorphism signature, which erases the construction's tetrahedron and local-corner labels. All 1,616 reconstructed old signatures agree, and all 1,616 full automorphism orders agree.

There is a separate inverse on bare dual graphs. Every new dual vertex has its three planted K₄ neighbours and at most one neighbour outside that block. A four-clique using more than one planted block would force a vertex to have at least two outside neighbours: partitions 3+1, 2+2, 2+1+1 and 1+1+1+1 all do so. Therefore the four-cliques of the underlying simple graph are exactly the planted blocks. Subtract one physical edge between every pair in each block, then contract the blocks. The remaining cross-block edges give the old dual edges, and surplus parallel edges within a block give the old loops.

All 12,928 planted blocks are recovered this way from the actual starred duals. Canonical facet-pairing encodings show that the 1,616 resulting undirected multigraphs are distinct. Conversely the starred graph depends only on the original quartic graph, so it is independent of its sphere gluing, chosen Euler tour, or square orientations. The theorem supplies at least one full-image signing on every supported input graph. It follows that the 32,326,244 star-supported full-image subgroup classes in the independent subgroup census forget to exactly these **1,616** undirected dual graphs.

For connected original graphs with more than one vertex, even forgetting multiplicity does not merge two such graph types. Within a planted K₄ there are either four external exits, or two degree-three vertices and two external exits. The latter two degree-three vertices identify the unique old loop and hence its missing parallel edge. Two old loops would isolate the block from every other old vertex. This stronger observation concerns graph types; automorphism preservation above is the separate face-table statement.
