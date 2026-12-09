"""Check independent reference sockets and an actual side-changing core table."""
import regina as R
from verify_doubled_fan_pair_merger import (
    from_cells, join_named, labels_after_identifications, replace_patch,
)


def core(s, t, k, side):
    other = 'B' if side == 'A' else 'A'
    cells = []
    for u in ('Up', 'Um'):
        cells += [[u, k, s, t], [u, side, k, t], [u, side, s, k],
                  [u, other, s, t]]
    return cells


def insert_socket(tri, names, s, t, k, record):
    gamma = {s, t, k}
    ports = [(i, f) for i, cell in enumerate(names) for f in range(4)
             if set(cell[:f] + cell[f+1:]) == gamma]
    assert len(ports) == 2
    first, second = ports
    assert tri.tetrahedron(first[0]).adjacentTetrahedron(first[1]).index() == second[0]
    tri.tetrahedron(first[0]).unjoin(first[1])
    start = tri.size()
    for _ in range(2):
        tri.newTetrahedron()
        names.append([record, s, t, k])
    for f in (1, 2, 3):
        join_named(tri, names, (start, f), (start+1, f))
    join_named(tri, names, first, (start, 0))
    join_named(tri, names, second, (start+1, 0))


def audit_reference(tri, names, count):
    assert tri.isValid() and tri.isClosed() and tri.isOrientable() and tri.isSphere()
    _, vertices = labels_after_identifications(tri, names)
    assert len(vertices) == len(set(vertices.values()))
    graph = {vertices[f's{i}']: set() for i in range(count)}
    for i in range(count):
        r, s, t, k = (vertices[name] for name in
                      (f'R{i}', f's{i}', f's{(i+1)%count}', f'K{i}'))
        neighbours = set()
        for cell in names:
            if f'R{i}' in cell:
                neighbours.update(vertices[x] for x in cell if x != f'R{i}')
        assert neighbours == {s, t, k}
        graph[r] = {s, t}
        graph[s].add(r)
        graph[t].add(r)
    assert all(len(adj) == 2 for adj in graph.values())
    seen, pending = set(), [next(iter(graph))]
    while pending:
        v = pending.pop()
        if v not in seen:
            seen.add(v)
            pending.extend(graph[v] - seen)
    assert len(seen) == 2*count


def check(count):
    names = [cell for i in range(count)
             for cell in core(f's{i}', f's{(i+1)%count}', f'K{i}', 'A')]
    tri = from_cells(names)
    assert tri.size() == 8*count and tri.isSphere()
    for i in range(count):
        insert_socket(tri, names, f's{i}', f's{(i+1)%count}', f'K{i}', f'R{i}')
    audit_reference(tri, names, count)
    initial_size = tri.size()
    # Transport each opening, with its original external ball kept literally.
    for i in range(count):
        s, t, k = f's{i}', f's{(i+1)%count}', f'K{i}'
        old = {frozenset(c) for c in core(s, t, k, 'A')}
        removed = [j for j, cell in enumerate(names) if frozenset(cell) in old]
        assert len(removed) == 8
        def key(cell, face, old_side):
            face_names = tuple(sorted(cell[:face] + cell[face+1:]))
            if set(face_names) == {s, t, k}:
                u = 'Up' if 'Up' in cell else 'Um'
                bank = u if old_side else ('Um' if u == 'Up' else 'Up')
                return face_names + ('bank', bank)
            return face_names
        tri, names, _ = replace_patch(tri, names, removed, core(s, t, k, 'B'), face_key=key)
        assert tri.size() == initial_size
    audit_reference(tri, names, count)
    return dict(stations=count, tetrahedra=tri.size(),
                transported_openings=count, reference_cycle_vertices=2*count)


if __name__ == '__main__':
    for count in (4, 11):
        print(check(count))
