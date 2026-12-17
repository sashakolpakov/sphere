"""Check the cubical frame inverse and the logarithmic stacked-link marker."""

from collections import defaultdict, deque
from itertools import combinations
from math import comb
from unittest.mock import patch

from regina import engine as regina

import verify_klein_tetrahedral_amalgam as cube
from verify_full_wreath_native_doubling import compose
from verify_removed_exceptional_cycle import orbit_sets


def owners(parts):
    return {i: k for k, part in enumerate(parts) for i in part}


def frame_markings(steps):
    a, b, t, s = steps
    boxes = owners(orbit_sets([a, b, s]))
    sides = orbit_sets([a, b])
    side = owners(sides)
    odd = owners(orbit_sets([a, s]))
    even = owners(orbit_sets([b, s]))
    vertices = defaultdict(set)
    neighbours = defaultdict(set)
    sides_of_box = defaultdict(list)
    face_vertices = []
    transfers = []
    for f, flags in enumerate(sides):
        j = boxes[flags[0]]
        sides_of_box[j].append(f)
        transfer = {}
        for i in flags:
            p, q = (0, odd[i]), (1, even[i])
            vertices[j].update((p, q))
            neighbours[p].add(q)
            neighbours[q].add(p)
            transfer[p] = 0, odd[t[i]]
            transfer[q] = 1, even[t[i]]
        face_vertices.append(set(transfer))
        transfers.append(transfer)

    for root in vertices[0]:
        reached = {0: root}
        queue = deque([0])
        consistent = True
        while queue and consistent:
            j = queue.popleft()
            for f in sides_of_box[j]:
                opposite_flag = t[sides[f][0]]
                other = boxes[opposite_flag]
                point = reached[j]
                if point in face_vertices[f]:
                    target = transfers[f][point]
                else:
                    near, = neighbours[point] & face_vertices[f]
                    opposite_face = side[opposite_flag]
                    target, = neighbours[transfers[f][near]] - face_vertices[opposite_face]
                if other not in reached:
                    reached[other] = target
                    queue.append(other)
                elif reached[other] != target:
                    consistent = False
                    break
        if consistent:
            assert len(reached) == len(vertices)
            yield {i for f, flags in enumerate(sides)
                   if reached[boxes[flags[0]]] not in face_vertices[f] for i in flags}


def checked_cube_table(source):
    old_inverse = cube.recover_input

    def check(steps, internal_flags):
        assert set(internal_flags) in frame_markings(steps)
        return old_inverse(steps, internal_flags)

    with patch.object(cube, 'recover_input', check):
        return cube.cube_table(source)


def stacked_link(t, subset):
    s = 6 * t + 40
    # Orient the four triangles as the boundary of the initial tetrahedron.
    triangles = {tuple(sorted(f)): f for f in
                 ((1, 2, 3), (0, 3, 2), (0, 1, 3), (0, 2, 1))}
    moves = []

    def add(face):
        key = tuple(sorted(face))
        a, b, c = triangles.pop(key)
        tip = len(moves) + 4
        for child in ((a, b, tip), (b, c, tip), (c, a, tip)):
            triangles[tuple(sorted(child))] = child
        moves.append((key, tip))
        return tip

    for i in range(s - 1):
        assert add((i + 1, i + 2, i + 3)) == i + 4
    for j in subset:
        i = 6 + 6 * j
        add((i, i + 1, i + 3))
    for i, target_degree in ((s - 20, 13), (s - 8, 15)):
        h0, h1 = i + 1, i + 3
        for _ in range(target_degree - 6):
            h0, h1 = h1, add((i, h0, h1))
    return list(triangles.values()), moves


def dart_table(triangles):
    faces = [tuple((tri[j], tri[(j + 1) % 3]) for j in range(3)) for tri in triangles]
    number = {dart: 3 * i + j for i, face in enumerate(faces) for j, dart in enumerate(face)}
    x, v = [], []
    for face in faces:
        for j, (a, b) in enumerate(face):
            x.append(number[face[(j + 1) % 3]])
            v.append(number[(b, a)])
    return x, compose(v, compose(x, v))


def rooted_record(x, y, root):
    order, number = [root], {root: 0}
    record = []
    for site in order:
        for target in (x[site], y[site]):
            if target not in number:
                number[target] = len(order)
                order.append(target)
            record.append(number[target])
    return tuple(record)


def signature(x, y, component=None):
    if component is None:
        component = range(len(x))
    # The centralizer preserves the unique 13-cycle inside this component.
    listed = []
    seen = set()
    for site in component:
        if site in seen:
            continue
        circuit = []
        while site not in seen:
            seen.add(site)
            circuit.append(site)
            site = y[x[site]]
        listed.append(circuit)
    thirteen = [c for c in listed if len(c) == 13]
    if len(thirteen) != 1 or sum(len(c) == 15 for c in listed) != 1:
        return None
    return min(rooted_record(x, y, r) for r in thirteen[0])


def marked_boundary(t, subset):
    _, moves = stacked_link(t, subset)
    old = tuple(range(4))
    other, centre = 4, 5
    cells = {frozenset({other, *face}) for face in combinations(old, 3)}
    cells.update(frozenset({centre, *face}) for face in combinations(old, 3))

    def physical(vertex):
        return vertex if vertex < 4 else vertex + 2

    for face, tip in moves:
        parent = frozenset({centre, *(physical(j) for j in face)})
        cells.remove(parent)
        cells.update((parent - {i}) | {physical(tip)} for i in parent)
    tri = regina.Triangulation3()
    sorted_cells = sorted(tuple(sorted(tet)) for tet in cells)
    tetrahedra = tri.newTetrahedra(len(cells))
    pending = {}
    for index, tet in enumerate(sorted_cells):
        for i in range(4):
            face = tet[:i] + tet[i + 1:]
            if face not in pending:
                pending[face] = index, i
                continue
            other_index, other_i = pending.pop(face)
            other_tet = sorted_cells[other_index]
            gluing = [other_i if j == i else other_tet.index(tet[j]) for j in range(4)]
            tetrahedra[index].join(i, tetrahedra[other_index], regina.Perm4(*gluing))
    assert not pending
    return tri


def main():
    for source in (regina.Example3.threeSphere(), regina.Example3.lens(5, 2),
                   regina.Example3.s2xs1(), regina.Example3.poincare()):
        checked_cube_table(source)
    t = 8
    records = set()
    for subset in combinations(range(t), t // 2):
        triangles, _ = stacked_link(t, subset)
        x, y = dart_table(triangles)
        assert len(orbit_sets([x, y])) == 1
        sig = signature(x, y)
        assert sig is not None
        records.add(sig)
    assert len(records) == comb(t, t // 2)
    source = marked_boundary(2, [1])
    u, v, x = checked_cube_table(source)
    y = compose(v, compose(x, v))
    assert len(orbit_sets([u, x, y])) == 1
    target_x, target_y = dart_table(stacked_link(2, [1])[0])
    mirror_x = [0] * len(target_x)
    mirror_y = [0] * len(target_y)
    for i in range(len(target_x)):
        mirror_x[target_x[i]] = i
        mirror_y[target_y[i]] = i
    target = {signature(target_x, target_y), signature(mirror_x, mirror_y)}
    hits = sum(signature(x, y, c) in target for c in orbit_sets([x, y]))
    assert hits == 1
    print(f'{len(records)} distinct retained marker types; unique physical component on '
          f'{len(u)} sheets; propagation recovered all five original cube-side markings.')


if __name__ == '__main__':
    main()
