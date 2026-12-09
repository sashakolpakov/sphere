"""Check the four-cell merge at an occupied far spoke, including every surviving route."""
import json

import regina as R

from iterated_owner_resets import Carrier, vertex
from maintained_owner_routes import gap_audit, path_to, port, root_paths
from one_sided_hub_refunds import write


def check_spoke(carrier, tree, used, sources, targets):
    """Replay one merge on a copy, leaving the supplied later-write fixture intact."""
    original = carrier.tri
    tri = R.Triangulation3(original)
    clone = carrier.transport(tri, lambda tet: tri.tetrahedron(tet.index()))
    edge = tri.edge(used)
    star = {emb.simplex().index() for emb in edge.embeddings()}
    assert edge.degree() == len(star) == 4
    end = {edge.vertex(k).index() for k in range(2)}
    newest = vertex(clone.hubs[-1])
    assert newest in end and end <= {vertex(corner) for corner in clone.hubs}
    # Each bigon and each pillow has a different fresh member. The old
    # non-radial edges are allowed to coincide through the exterior.
    fresh_bigons, fresh_pillows = set(), set()
    for emb in edge.embeddings():
        cell, p = emb.simplex(), emb.vertices()
        young = next(k for k in (p[0], p[1]) if cell.vertex(k).index() == newest)
        old = p[1] if young == p[0] else p[0]
        fresh_pillows.add(cell.triangle(old).index())
        fresh_bigons.update(cell.edge(R.Edge3.edgeNumber[young][other]).index()
                            for other in (p[2], p[3]))
    assert len(fresh_bigons) == len(fresh_pillows) == 4
    mapped = {}
    for f in tree:
        face = tri.triangle(f)
        if any(face.edge(j) == edge for j in range(3)):
            mapped[f] = None
            continue
        outside = [e for e in face.embeddings() if e.simplex().index() not in star]
        assert outside
        mapped[f] = outside[0].simplex(), outside[0].face()
    _, before = root_paths(clone, tree, port(clone, sources[0])[0])
    paths = {key: [e[2] for e in path_to(before, port(clone, key)[0])] for key in targets}
    assert tri.hasCollapseEdge(edge)
    old_size = tri.size()
    clone.hubs = []  # The four-cell move discards some private chart handles.
    assert tri.collapseEdge(edge) and tri.size() == old_size - 4
    new_ids = {f: handle[0].triangle(handle[1]).index() for f, handle in mapped.items()
               if handle is not None}
    assert len(set(new_ids.values())) == len(new_ids)
    faces = set(new_ids.values())
    _, after = root_paths(clone, faces, port(clone, sources[0])[0])
    for key, old in paths.items():
        observed = [e[2] for e in path_to(after, port(clone, key)[0])]
        assert observed == [new_ids[f] for f in old if f in new_ids]
    clone.audit()
    gap_audit(clone, faces)
    return sum(any(f not in new_ids for f in path) for path in paths.values())


def replay(order=(0, 3, 1, 2, 4)):
    count = len(order)
    carrier = Carrier.initial(2 * count)
    targets = [count + key for key in order]
    tree, checked = set(), []
    for stage, target in enumerate(targets):
        sources, future = list(range(stage + 1, count)), targets[stage + 1:]
        carrier, tree, *_ = write(carrier, tree, stage, target, sources, future)
        if not future:
            continue
        new = vertex(carrier.hubs[-1])
        old = {vertex(corner) for corner in carrier.hubs[:-1]}
        for edge in carrier.tri.edges():
            ends = {edge.vertex(k).index() for k in (0, 1)}
            if new in ends and ends & old:
                affected = check_spoke(carrier, tree, edge.index(), sources, future)
                checked.append(dict(stage=stage, targets=len(future), shortened=affected))
    assert any(e['shortened'] for e in checked)
    return checked


if __name__ == '__main__':
    print(json.dumps(replay(), indent=2))
