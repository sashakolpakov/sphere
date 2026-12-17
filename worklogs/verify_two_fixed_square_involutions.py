"""Build the restricted permutation for actual tetrahedron face pairings.

Pass the compiled syncplan_link_rotations.cpp solver and use Regina bindings.
"""

import argparse
from collections import Counter, defaultdict
from itertools import combinations

from regina import engine as regina

from syncplan_link_rotations import solve
from verify_triangular_partition_sphere_transfer import partition, planar_connected, sphere_table


def stacked_boundary(tri):
    local = {0: (0, 1, 2, 3)}
    internal = set()
    queue = [0]
    for t in queue:
        tet = tri.tetrahedron(t)
        for f in range(4):
            other = tet.adjacentTetrahedron(f).index()
            if other in local:
                continue
            glue = tet.adjacentGluing(f)
            vertices = [None]*4
            for j in range(4):
                vertices[glue[j]] = 3+len(local) if f == j else local[t][j]
            local[other] = vertices
            queue.append(other)
            internal.update(((t, f), (other, glue[f])))
    faces = {}
    for t, vertices in local.items():
        for f in range(4):
            if (t, f) not in internal:
                faces[t, f] = tuple(sorted(vertices[j] for j in range(4) if j != f))
    assert len(faces) == 2*tri.size()+2
    return local, faces


def expanded_rows(tri):
    local, faces = stacked_boundary(tri)
    face_mate, old_letter = {}, {}
    across, on_edge = {}, defaultdict(list)
    positive = set()
    for (t, f), corners in sorted(faces.items()):
        tet = tri.tetrahedron(t)
        glue = tet.adjacentGluing(f)
        other = tet.adjacentTetrahedron(f).index()
        mate = other, glue[f]
        face = t, f
        if face not in old_letter:
            positive.add(face)
            old_letter[face] = old_letter[mate] = len(positive)
        for edge in combinations(corners, 2):
            on_edge[edge].append(face)
            other_edge = tuple(sorted(local[other][glue[local[t].index(c)]] for c in edge))
            face_mate[face, edge] = mate, other_edge
    # The dual of the link is the primal graph of the ball boundary.
    parent = {v: v for edge in on_edge for v in edge}

    def root(v):
        while parent[v] != v:
            v = parent[v]
        return v

    crossings = {}
    for edge, pair in sorted(on_edge.items()):
        a, b = pair
        across[a, edge], across[b, edge] = b, a
        count = 2 + ((a in positive) != (b in positive))
        x, y = map(root, edge)
        if x != y:
            parent[x] = y
            count += 2
        crossings[edge] = count
    used, rows = set(), []
    for start in face_mate:
        if start in used:
            continue
        here = start
        expanded = []
        start_forward = here[0] in positive
        while here not in used:
            face, _ = here
            other, edge = face_mate[here]
            used.update((here, (other, edge)))
            expanded.append(old_letter[face])
            expanded.extend([0]*crossings[edge])
            here = across[other, edge], edge
        assert here == start
        if not start_forward:
            expanded = expanded[1:] + expanded[:1]
        assert len(expanded) >= 4 and len(expanded) % 2 == 0
        rows.append(expanded)
    assert sum(len(row) for row in rows) <= 18*(tri.size()+1)
    return rows, len(positive)


def square_table(rows, old_letters, solver):
    last = old_letters
    squares = []
    for row in rows:
        while len(row) > 4:
            last += 1
            squares.append((*row[:3], last))
            row = [last, *row[3:]]
        squares.append(tuple(row))
    q = len(squares)
    c_offset = 4*q
    complex_data = dict(vertices=3, edges=[(0, 1)]*(2*q) + [(1, 2)]*(2*q)
                        + [(2, 0)]*(last+1), faces=[])
    for i, square in enumerate(squares):
        for slot, letter in enumerate(square):
            a = 2*i + slot//2
            b = 2*q + 2*i + int(slot in (1, 2))
            complex_data['faces'].append([(a, 1), (b, 1), (c_offset+letter, 1)])
    result = solve(complex_data, solver)
    assert result['compatible'] and result['link_components'] == q+2
    perms = [[0]*(4*q) for _ in range(3)]
    for e, ends in enumerate(complex_data['edges']):
        slots = [side//3 for side in result['rotations'][2*e]]
        for x, y in zip(slots, slots[1:]+slots[:1]):
            perms[ends[0]][x] = y
    a, b, c = map(tuple, perms)
    assert all(a[b[i]] == b[a[i]] != i for i in range(4*q))
    assert planar_connected(a, c) and planar_connected(b, c)
    sizes = Counter(partition(c))
    assert sorted(sizes.values()) == sorted([sum(row.count(0) for row in rows)]
                                            + [3]*old_letters + [2]*(last-old_letters))
    return sphere_table((a, b, c)), q


def run(solver):
    fixtures = [regina.Example3.threeSphere(), regina.Example3.sphere(),
                regina.Example3.simplicialSphere(), regina.Example3.lens(5, 2),
                regina.Example3.lens(3, 1), regina.Example3.s2xs1()]
    for tri in fixtures:
        rows, old = expanded_rows(tri)
        result, q = square_table(rows, old, solver)
        assert q <= 9*(tri.size()+1)
        assert result.isValid() and result.homology() == tri.homology()
        result.simplify()
        assert result.isSphere() == tri.isSphere()
        print('input, square count, homology, sphere:', tri.isoSig(), q, tri.homology(), tri.isSphere())


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('solver')
    run(parser.parse_args().solver)
