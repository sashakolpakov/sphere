# Extending an existing receipt from separated link directions

The [tree write](receipt-writes-along-trees-in-a-single-vertex-link.md) creates a new vertex whose incident faces record a connected tree in a vertex link. An already existing vertex can extend receipts from several different positions in that link, at two tetrahedra per new step. The roots may even lie in different parts of the link triangulation.

To specify a step, take distinct material vertices \(q,u,v,w\), a particular true edge \(qu\), and two face occurrences on it, \(quw\) and \(quv\). The native \(0\to2\) between these slots creates a true \(wv\) edge and true \(qwv,uwv\) faces. It splits the specified \(qu\) and preserves the other true edges. The new \(qwv\) uses the pre-existing \(qw\) and \(qv\) from the selected faces. This last detail permits a change of pole: the new face supplies a contact at the true \(vw\) for a subsequent step based at \(v\).

In particular one can start at several already present contacts with the same material \(w\), growing disjoint link trees in any order. At a branch, the daughter of \(qu\) incident to the requested outgoing face still has a \(quw\) sector: each of the two daughters has one copy of this sector. No assignment of numerical names to the separate \(qw\) directions is required. The implementation takes the two actual slots of the current true edge for each step.

The [native replay](verify_batch_stars_in_a_vertex_link.py) starts from an embedded tree write, separates four directions leading to the same material vertex, and selects four previously nonadjacent stations from different directions. It realizes all four new edges in eight tetrahedra and checks that the earlier edges at that material survive in the resulting sphere.
