# A relative bypass for a joint two-sheet strip

Let P be the two-edge path u--b--v and let J be a disjoint embedded interval from s to t with d>=2 edges. All displayed vertices and simplices are parameter occurrences; applying the lemma to a native triangulation requires an actual relative chart with these incidences. The input ball is P*J, with 2d tetrahedra.

Write e=[u,v] for a new edge and C=J union [s,t] for the polygonal circle. Replace the input by

    (P * [s,t]) union (e * J) union (e * [s,t]).

The new cells number 2+d+1=d+3. In particular this bypass has linear cost in the number of short portal/pocket edges, independently of the lengths of any working data arms outside its support.

## Boundary and ball proof

The join e*C is a three-ball: it is the join of an interval and a circle. Its boundary is the suspension (u*C) union (v*C). The two boundary triangles u s t and v s t form a disk. The separate two-tetrahedron ball P*[s,t] has the same disk in its boundary. Glue the two balls along that disk. The result is a ball whose boundary is

    (u*J) union (v*J) union (P*{s,t}).

This is exactly the labelled boundary of the old P*J. Every exterior facet map is therefore retained. No recognition calculation or bound on the surrounding edge valences is needed for this relative assertion.

The new st edge is internal and has the three-tetrahedron star

    u b s t,    b v s t,    u v s t.

Thus the faces u s t and v s t use the same actual new st edge, with the prescribed u/v and s/t boundary germs. The new uv edge has link C. Distinct pre-existing edges with the same endpoint names outside the support are not to be identified with either new edge.

## Application proposed for disposable guard pockets

After ordinary unmarked mergers across dummy opposite-class pockets, the proposed native chart has an actual joint B-side strip [V+,B,V−]*J. Across a real data block, J uses a single old portal edge. Across a dummy pocket it uses its two fine edges l--g--r. For k pockets in one maximal real block this would give d=3k+1, rather than the number of data stations in the real arms.

The bypass would then remove all those pockets from the opposite child's active list at once. Only one genuine opposite-parity fold remains across the block's endpoints s,t. An archive edge Tg created using the private A/C side, and an old witness edge Qg, have retained exterior occurrences because their tetrahedra are outside the joint B-side strip. Their actual exterior status and the existence of the claimed strip must be checked on the prepared native chart. A drawing of a portal path or repeated vertex names is insufficient.

This lemma supplies the relative ball and the exact skip faces once that chart is present. It does not supply the dummy passive sockets, the endpoint variants, the mirrored parity, or the full iterative reference invariant. Those remain part of the [pocket construction](disposable-guard-pockets-and-clock-entropy.md).
