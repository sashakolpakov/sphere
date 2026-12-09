# A path-priced joint two-handle stage in an actual sphere cap

Let a triangulated S^3 be written X union B along a triangulated sphere
S, where B is an ACTUAL marked ball. Its complementary closure X is
also a ball. Give four pairwise disjoint small triangular foot disks
inside specified faces f_0,...,f_3 of S, with their actual relative
charts. Pair the feet in either prescribed way to make two handles.
Finite markings outside the foot interiors may be retained.

Let K be an embedded boundary-dual tree connecting the four face
charts, and let L count its vertices and edges, including the short
tracks from those charts to the foot disks. There is a refinement
and collar insertion of additive size O(L+1), relative to the old
outside chart, which realizes:

* two one-handles attached to X at exactly the prescribed feet;
* their simultaneous genus-two handlebody complement;
* explicit complete meridian systems with geometric intersection
  matrix the 2-by-2 identity.

The result is still the original S^3 as a PL manifold. In particular
the two generators are cancelled jointly by an actual geometric
construction, not just by an abstract rank calculation. One can use

    L <= C[1+sum_(i=1)^3 dist_dual(f_0,f_i)].             (1)

The distances refer to physical face charts in the supplied sphere,
not to equal vertex names in a quotient.

## 1. A bounded-width boundary route for the two pairs

Take a thin regular neighbourhood P of the dual tree in S, enlarged
slightly so that all four foot disks lie in its interior. It is a
disk with O(L) chart size. Two arcs joining the prescribed pairs of
interior foot disks can be chosen disjointly in P. One direct method
routes the first pair along the tree and routes the second in its
small parallel neighbourhood. Where necessary it goes around an end
of the first arc, which is possible because the endpoints are at
interior disks rather than fixed alternating points on the outer rim
of P. There are only two arcs, so each tree strip and vertex disk
needs only boundedly many parallel tracks. Their total subdivision
and crossing count with the old sphere chart is O(L).

Push the interiors of both arcs slightly into B. Each has its own
bridge disk to its boundary route, and the two bridge disks are
disjoint. Thus this is a genuine trivial two-string tangle relative
to the four feet. It places no arbitrary permutation of a large
family of strands inside one unpriced chart.

## 2. The two complementary disk systems

Let H_1,H_2 be disjoint tube neighbourhoods of the pushed-in arcs.
Transfer these tubes from B to X. The new outside

    X'=X union H_1 union H_2

is a genus-two handlebody. Its two handle cocores form one complete
meridian system. The new inside

    Y=closure(B minus (H_1 union H_2))

is also a genus-two handlebody. The bridge disks, trimmed along the
tubes, give a complete meridian system in Y: cutting along them
undoes the two boundary-parallel tubes and leaves a ball. Each
trimmed bridge disk meets the corresponding tube cocore boundary
once and misses the other one. Hence the geometric intersection
matrix is the identity. The original decomposition of S^3 has merely
been repartitioned; no sphere recognition assumption enters.

Both tube cores, all four foot charts, the new interface surface,
and the two disk systems can be retained as marked subcomplexes.

## 3. Relative meshing and the permanent cost

Insert a positive-height collar over P, tapered to height zero on
its outer rim. Its bottom chart is the actual old P chart and its
upper chart includes the two boundary routes and foot disks. The
two disk charts, joined along their common rim, bound a ball; cone
its boundary or use the corresponding disk-prism construction.
All its boundary data have O(L) size. This supplies a fresh relative
chart without subdividing the entire old star of a high-degree edge.

In that collar, the two disjoint bridge disks have bounded local
product templates per route segment. Mesh their tube neighbourhoods,
the trimmed disks and the remaining pieces by products and cones on
their polygonal boundaries. There are O(L) total incidences. The old
three-dimensional cells away from the inserted collar keep their
face tables. The collar is a genuine relative ball attachment, so
the operation preserves the old ambient manifold and finite marks.

The path and disk stock is permanent if it is needed to expose the
next sphere cap. Counting only the two tube cores would omit it.
Iterating the construction with actual current routes of sizes L_j
gives the honest cumulative inequality

    T_final <= T_initial+C sum_j(1+L_j).                (2)

Each stage has an explicit ball after cutting on its new disks, so
the geometric operation is repeatable. This statement does not say
that the distances in the successive marked cap charts stay small.

## 4. What this supplies for the pair-birth matching route

If the two new source handles have been identified with these four
actual foot charts, (1)--(2) supply a constructive sphere filling and
its cost. Any transport from a source u/v corner to a foot disk must
be included in K or supplied as an already priced relative chart.
An abstract common vertex or a short path through a high-degree cone
point is not by itself that transport.

This gives a concrete target for a reusable hub: maintain actual
registered routes with total sum L_j below the matching entropy.
No such invariant is proved here. In a bounded-degree boundary dual
graph, a radius-r ball has only exp(O(r)) face charts, so ordinary
short-path access to a fixed hub alone has only O(r) address entropy.
A further saving must share or replace the bridge-disk chart across
different stages while retaining the source registration.
