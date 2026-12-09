# A fixed surface carrier from the actual material graph

The clock agent independently audited the linear local-neighbourhood templates, the nonseparating-arc induction for arbitrary pairings on separate port circles, and the dyadic normal-cost/counting identity. This establishes the carrier and the cost function, without a small-cost theorem for the clock's true matchings.

Let T be an N-tetrahedron triangulation of S3, including the generalized face-pairing setting. Mark a subgraph K of its actual one-skeleton, and finitely many incident edge germs to serve as ports. Assume bounded marking multiplicity per native incidence, so all marks use O(N) finite-role bits. There is a known compact triangulated surface F, the boundary of a regular neighbourhood of K, with O(N) triangles and those ports, determined by T and the marks. Its genus need not be small. This supplies an admissible fixed surface for the normal-coordinate inverse; it does not provide the paired reference arcs.

## Native construction and inverse data

Use a fixed number of derived subdivisions to make the triangulation and selected graph simplicial. In a generalized sphere table the first derived chambers have rank-distinct vertices and embedded closures; a further derived subdivision resolves the remaining multiple cells. A loop edge and parallel edges are thereby represented as honest embedded graph paths. The subdivision has an absolute number of small tetrahedra per original tetrahedron and carries the selected graph by a finite local marking.

Take a derived regular neighbourhood of that graph. Equivalently, use a small ball at each selected vertex and a tube along each selected edge, with disjoint attachment disks in the vertex balls. This is the regular neighbourhood of an embedded graph, hence a handlebody in each connected component, whether or not that handlebody is knotted in the ambient sphere. Its boundary comes from finitely many local templates in each subdivided tetrahedron. There are therefore O(N) boundary triangles. A graph component of cycle rank g has boundary genus g; isolated vertex components contribute spheres.

A specified incident germ outside K has a definite intersection with a small vertex-ball boundary. Give it a port in its corresponding boundary chart. Multiple local roles, including two ends of a nonselected edge, are retained as separate occurrences. Bounded multiplicity permits a fixed local refinement that puts every port in the interior of its own boundary edge after deleting a tiny port disk, if necessary. Deleting these disks also uses O(N) triangles. This convention yields the compact surface and proper-arc endpoints required by the normal-coordinate lemma.

Every tube, boundary identification and port is obtained from actual marked tetrahedron incidences. No arbitrary matching of separate link surfaces is supplied. Canonically traverse a rooted face table and use its fixed local subdivision templates to specify the surface. Selecting the graph and the finite port roles costs exp(O(N)); the root has only O(N) choices. Thus the surface itself adds no superlinear inverse entropy.

## Application target and the remaining geometric requirement

The carrier can be made connected without any anonymous surface matching: add an actual spanning tree of the ambient one-skeleton to K, marking its edges in the same finite palette. This still has O(N) incidence complexity. On a connected surface with one port on each of 2m distinct boundary circles, EVERY pairing of the ports has simultaneous disjoint proper simple arcs. To see this, connect one paired pair by a proper simple arc and cut along it. An arc joining distinct boundary components is nonseparating, so the cut surface stays connected. Its endpoints were on the two now used circles; all other port circles remain distinct and untouched. Repeat for the remaining pairs and then glue back the cuts. Thus for this connected, separately punctured carrier, existence of some arc representative is automatic. The unresolved issue is its coordinate cost. This statement does not say that the matching is determined by the surface.

For a matching pi define its logarithmic normal cost in the FIXED recovered triangulation F to be the minimum, over simultaneous normal arc representatives of pi, of

    L_F(pi) = sum_e floor(log_2(1+n_e)).

This has the exact discrete tail formula

    L_F(pi) = sum_{j>=1} number of edges e with n_e >= 2^j-1

for any minimizing representative's counts. An edge-count vector has a self-delimiting code of E+2L bits, where E is the number of edges. Therefore at most 2^(E+2L+1) matching candidates have cost at most L. This is a direct integral of dyadic load levels, with no analytic interval-pairing estimate. The minimum exists because the nonnegative integer costs form a nonempty set; computational tractability is not asserted. The clock inverse would be affordable if its true matchings admitted L_F=O(n), or more generally a sufficiently small fraction of their c n log h entropy. Topological existence alone supplies no such estimate.

For the clock model a candidate K consists of the actual binding poles and AC rails, the retained AQ marker loops, and selected actual temporal-frame edges such as the old working-hub to archive edge. Actual H/D spokes may be included when they supply necessary endpoint locations. Selecting a printed historical name is not enough: each chosen vertex, edge and endpoint must be a physical occurrence in the final table. In particular the carrier can have O(n) handles without a separate factorial-genus charge, because it is already recovered from the output. The previous band-pairing theorem, whose completed surface is unknown, had a different information requirement.

If the true parent/leaf pairings have simultaneous disjoint proper arcs in this F with normal counts n_e, their additional inverse entropy is

    O(N + sum_e log(1+n_e)).

This follows from the independently audited normal-coordinate reconstruction. Actual arc existence, endpoint identities and the logarithmic-load bound are still required. A short walk in K does not prove a short or inexpensive route on F: a high-degree vertex ball has many port holes, and the tube around one old edge can have many native angular sectors. Likewise, choosing an arbitrary new triangulation adapted to the unknown pairing would hide the missing information. The admissible triangulation here is the fixed one derived from the output and its finite marks.
