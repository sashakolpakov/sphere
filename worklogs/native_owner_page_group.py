"""Group native owner lookup pages on their common bV rail and replay writes."""
from collections import Counter
import json

import regina as R

from iterated_owner_resets import Carrier, vertex
from maintained_owner_routes import face_addresses, forward_write, gap_audit, path_to, port, root_paths
from radial_branch_transfer import edge_handle, read_edge
from radial_child_group import split_pillow_edge


def group_native_range(carrier, tree, left, right, sources, targets):
    """Move the native after-sector pages of owners [left,right) to one daughter."""
    tri = carrier.tri
    start = tri.size()
    root = port(carrier, sources[0])[0]
    centre = port(carrier, left)[0]
    assert port(carrier, right)[0] == centre
    group_targets = {owner for owner in targets if left <= owner < right}
    assert group_targets and all(port(carrier, i)[0] == centre for i in group_targets)
    previous_paths = {}
    _, old_parents = root_paths(carrier, tree, root)
    for i in targets:
        previous_paths[i] = len(path_to(old_parents, port(carrier, i)[0]))

    old_faces = face_addresses(tri, tree)
    old_seed_corners = {i: set(t.index() for t in c.values())
                        for i, (c, _) in carrier.seeds.items()}
    cuts = [port(carrier, owner) for owner in (left, right)]
    first_tip = edge_handle(tri.edge(cuts[0][1]))
    faces = [tri.triangle(e[2]) for e in cuts]
    for face in faces:
        assert all(e.simplex().description().startswith('native|b|V|')
                   for e in face.embeddings())
        assert not any('w' in e.simplex().description() for e in face.embeddings())
    local = [next(j for j in range(3) if f.edge(j).index() == centre) for f in faces]
    assert tri.move02(faces[0], local[0], faces[1], local[1])
    new = split_pillow_edge(tri, start, vertex(carrier.v), read_edge(first_tip))
    carrier.hubs.append((new[0, 0], 3))
    assert tri.size() == start + 4
    assert all(old_seed_corners[i] == {t.index() for t in cells.values()}
               for i, (cells, _) in carrier.seeds.items())
    updated = {tri.tetrahedron(sides[0][0]).triangle(sides[0][1]).index()
               for sides in old_faces.values()}
    bridge = {new[bank, 0].triangle(2).index() for bank in range(2)}
    assert len(bridge) == 2
    updated.update(bridge)
    outer, = {port(carrier, i)[0] for i in sources}
    _, parents = root_paths(carrier, updated, outer)
    for i in targets:
        assert len(path_to(parents, port(carrier, i)[0])) == previous_paths[i] + 2 * (i in group_targets)
    assert carrier.target_rail() == outer
    for i in group_targets:
        assert port(carrier, i)[0] != outer
    carrier.audit()
    gap_audit(carrier, updated)
    return updated


def run():
    # Distinct native flanks for a parent interval, its two strict subintervals,
    # and a disjoint interval; spare owners stay as unspent guards.
    carrier, tree = Carrier.initial(22), set()
    sources = list(range(6))
    targets = [7, 9, 11, 13, 15, 18]
    ranges = [(6, 16), (8, 10), (12, 14), (17, 19)]
    for left, right in ranges:
        tree = group_native_range(carrier, tree, left, right, sources, targets)
    _, parents = root_paths(carrier, tree, port(carrier, sources[0])[0])
    initial_depths = [len(path_to(parents, port(carrier, i)[0])) for i in targets]
    assert initial_depths == [2, 4, 2, 4, 2, 2]
    hits = Counter()
    rows = []
    for source, target in zip(sources, [9, 18, 13, 7, 15, 11]):
        _, parents = root_paths(carrier, tree, port(carrier, source)[0])
        path = path_to(parents, port(carrier, target)[0])
        path_labels = Counter(carrier.tri.tetrahedron(j).edge(R.Edge3.edgeNumber[p][q]).index()
                              for _, _, _, (j, _, p, q) in path)
        for index, (tet, corner) in enumerate(carrier.hubs):
            assert corner == 3
            uses = path_labels[tet.edge(R.Edge3.edgeNumber[1][3]).index()]
            assert uses in (0, 2)
            hits[index] += uses
        targets.remove(target)
        carrier, tree, length, chords, multiplicity = forward_write(
            carrier, tree, source, target, sources[source + 1:], targets,
            source, depths=[], grouped=True)
        carrier.audit()
        rows.append((source, target, length, chords, multiplicity))
    refunds = []
    while carrier.hubs:
        index = len(carrier.hubs) - 1
        tet, corner = carrier.hubs[-1]
        edge = tet.edge(R.Edge3.edgeNumber[1][corner])
        star = {e.simplex().index() for e in edge.embeddings()}
        assert star == {e.simplex().index() for e in tet.vertex(corner).embeddings()}
        assert edge.degree() == len(star) == 4 + hits[index]
        assert carrier.tri.hasCollapseEdge(edge)
        carrier.hubs.pop()
        previous = carrier.tri.size()
        assert carrier.tri.collapseEdge(edge)
        assert previous - carrier.tri.size() == len(star)
        carrier.audit()
        refunds.append(len(star))
    rims = core_rims(carrier)
    assert all(len(set(rim)) == len(rim) for ends in rims for rim in ends)
    return dict(initial_depths=initial_depths, rows=rows, refunds=refunds,
                simple_core_lengths=[len(ends[0]) for ends in rims])


def core_rims(carrier):
    """Read the two cyclic lists of physical radial directions at each core."""
    pole = vertex(carrier.v)
    cores = {}
    for tet in carrier.tri.tetrahedra():
        if tet.description().split('|')[0] not in ('fill-fan', 'chord-stage'):
            continue
        red = [i for i in range(4) if tet.vertex(i).index() == pole]
        assert len(red) == 2
        edge = tet.edge(R.Edge3.edgeNumber[red[0]][red[1]])
        cores[edge.index()] = edge
    rims = []
    for core in cores.values():
        ends = []
        for end in (0, 1):
            directions = [
                e.simplex().edge(R.Edge3.edgeNumber[e.vertices()[end]][e.vertices()[2]]).index()
                for e in core.embeddings()
            ]
            # A repeated rim vertex need not repeat a physical one-red face.
            faces = [e.simplex().triangle(e.vertices()[1-end]).index()
                     for e in core.embeddings()]
            assert len(set(faces)) == len(faces)
            ends.append(directions)
        rims.append(ends)
    assert cores
    return rims


def repeat_after_refund():
    """A root group whose second forward fan pinches a single rim."""
    carrier = Carrier.initial(12)
    sources = [0, 1, 2, 3]
    targets = [5, 6, 7, 8, 9, 10]
    tree = group_native_range(carrier, set(), 4, 11, sources, targets)
    for source, target in ((0, 6), (1, 5)):
        _, parents = root_paths(carrier, tree, port(carrier, source)[0])
        route = path_to(parents, port(carrier, target)[0])
        assert len(route) == 2
        middle = carrier.tri.edge(route[0][1])
        blue, = {middle.vertex(j).index() for j in (0, 1)} - {vertex(carrier.v)}
        expected = carrier.hubs[0] if source == 0 else carrier.owners[0]
        assert blue == vertex(expected)
        targets.remove(target)
        carrier, tree, *_ = forward_write(
            carrier, tree, source, target, sources[source + 1:], targets, source,
            depths=[], grouped=True)
    assert all(len(set(rim)) == len(rim) for ends in core_rims(carrier) for rim in ends)
    tet, private = carrier.hubs.pop()
    edge = tet.edge(R.Edge3.edgeNumber[1][private])
    assert carrier.tri.collapseEdge(edge)
    carrier.audit()
    repeated = [rim for ends in core_rims(carrier) for rim in ends
                if len(set(rim)) < len(rim)]
    assert len(repeated) == 1
    rim, = repeated
    assert len(rim) == 4 and len(set(rim)) == 3 and rim[1] == rim[3]
    return rim


if __name__ == '__main__':
    print(json.dumps(dict(directory=run(), repeated_rim=repeat_after_refund())))
