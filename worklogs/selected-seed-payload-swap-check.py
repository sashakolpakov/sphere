"""Check the two payload banks with mixed, coherent, and retired-owner markings."""

from collections import defaultdict
from itertools import combinations
from pathlib import Path
import json
import runpy

import regina

base = runpy.run_path(str(Path(__file__).with_name('selected-seed-terminal-transfer-check.py')))
Block = base['Block']


def add_core(block, name, source, owner, first, second, target):
    loop = first + second
    block.add({
        name + 'R': source + owner + loop,
        name + 'W': owner + target + loop,
        name + 'A': 'a' + target + loop,
        name + 'B0': 'b' + first + owner + target,
        name + 'B1': 'b' + second + owner + target,
    })
    for pole, key in [(first, 'B0'), (second, 'B1')]:
        block.join(name + key, name + 'W', pole + owner + target)
    block.join(name + 'A', name + 'W', target + loop)
    block.join(name + 'W', name + 'R', owner + loop)
    block.join(name + 'B0', name + 'B1', 'b' + owner + target)
    block.join(name + 'R', name + 'R', source + owner + first, source + owner + second)


def before_swap():
    block = base['capped_input']()
    # Put the residual tetrahedron between the old donor and the terminal cap.
    block.tets['M2'].unjoin(block.labels['M2'].index('Z'))
    block.add({'bridge': 'a425'})
    block.join('M2', 'bridge', 'a24')
    block.join('bridge', 'P', 'a54', 'a24')

    add_core(block, 'f', '4', 'n', '2', '5', 'f')
    block.join('bridge', 'fA', 'a25')
    block.join('bridge', 'fR', '425')
    block.add({'far_a': 'a5vf', 'far_b': 'b5vf'})
    block.join('far_a', 'far_b', '5vf')
    block.join('P', 'far_a', 'a2v', 'a5v')
    block.join('Q', 'far_b', 'b2v', 'b5v')
    block.join('fA', 'far_a', 'a5f')
    block.join('fB1', 'far_b', 'b5f')
    return block


def after_swap():
    block = Block({})
    add_core(block, 'o', 'Z', 'X', '1', '2', 'f')
    add_core(block, 'f', 's', 'n', '5', '6', 'w')
    block.add({'bridge': 'as56', 'cap_a': 'a5sw', 'cap_b': 'b5sw'})
    block.join('bridge', 'fA', 'a56')
    block.join('bridge', 'fR', 's56')
    block.join('bridge', 'cap_a', 'as5')
    block.join('cap_a', 'cap_b', '5sw')
    block.join('fA', 'cap_a', 'a5w')
    block.join('fB0', 'cap_b', 'b5w')
    block.add({'near_a': 'a6wv', 'near_b': 'b6wv', 'far_a': 'a1vf', 'far_b': 'b1vf'})
    block.join('near_a', 'near_b', '6wv')
    block.join('far_a', 'far_b', '1vf')
    block.join('near_a', 'far_a', 'a6v', 'a1v')
    block.join('near_b', 'far_b', 'b6v', 'b1v')
    block.join('fA', 'near_a', 'a6w')
    block.join('fB1', 'near_b', 'b6w')
    block.join('oA', 'far_a', 'a1f')
    block.join('oB0', 'far_b', 'b1f')
    return block


def marked_boundary(block, before, coherent=False, facet_addresses=None):
    faces = set()
    induced = {}
    tetra_orientations = {0: 1}
    pending = [block.tri.tetrahedron(0)]
    while pending:
        simplex = pending.pop()
        for facet in range(4):
            adjacent = simplex.adjacentTetrahedron(facet)
            if adjacent is None:
                continue
            expected = -tetra_orientations[simplex.index()] * simplex.adjacentGluing(facet).sign()
            if adjacent.index() in tetra_orientations:
                assert tetra_orientations[adjacent.index()] == expected
            else:
                tetra_orientations[adjacent.index()] = expected
                pending.append(adjacent)
    assert len(tetra_orientations) == block.tri.size()
    vertices = defaultdict(set)
    directed_edges = defaultdict(set)
    for key, tet in block.tets.items():
        corners = block.labels[key]
        for opposite in range(4):
            if tet.adjacentTetrahedron(opposite) is not None:
                continue
            indices = [i for i in range(4) if i != opposite]
            labels = [corners[i] for i in indices]
            roles = {}
            for x in labels:
                if x in ('125' if before else '1256'):
                    roles[x] = 'V'
                elif x in '34':
                    roles[x] = 's'
                else:
                    roles[x] = x
            face = ''.join(sorted(roles.values()))
            if face in ['VVa', 'VVZ']:
                roles['1'], roles['2'] = '0', '1'
            if face in ('VXb', 'Vbj'):
                order = '12' if before or coherent else '21'
                face += str(order.index(next(x for x in labels if x in order)))
            if face in ('Vbn', 'Vbk'):
                order = '25' if before else ('65' if coherent else '56')
                face += str(order.index(next(x for x in labels if x in order)))
            assert face not in faces
            faces.add(face)
            facet_labels = [roles[corners[i]] for i in indices]
            if facet_addresses is not None:
                facet_addresses[face] = (key, ''.join(corners[i] for i in indices),
                                         ''.join(facet_labels))
            inversions = sum(x > y for x, y in combinations(facet_labels, 2))
            induced[face] = tetra_orientations[tet.index()] * (-1) ** (opposite + inversions)
            for i in indices:
                vertices[tet.vertex(i).index()].add((face, roles[corners[i]]))
            for i, j in combinations(indices, 2):
                number = regina.Edge3.edgeNumber[i][j]
                edge = tet.edge(number).index()
                order = tet.edgeMapping(number)
                start = roles[corners[order[0]]]
                end = roles[corners[order[1]]]
                directed_edges[(edge, 0)].add((face, start + end))
                directed_edges[(edge, 1)].add((face, end + start))
    return (faces, {frozenset(o) for o in vertices.values()},
            {frozenset(o) for o in directed_edges.values()}, induced)


def comparison(previous, proposed, *, coherent, mismatch_count, face_count):
    lf, lv, le, lo = marked_boundary(previous, True, coherent)
    rf, rv, re, ro = marked_boundary(proposed, False, coherent)
    assert lf == rf and len(lf) == face_count and lv == rv
    assert len(le - re) == len(re - le) == 2 * mismatch_count
    assert all({direction for _, direction in row} <= {'Vb', 'bV'} for row in (le ^ re))
    ratios = {f: lo[f] * ro[f] for f in sorted(lf)}
    assert {f for f, ratio in ratios.items() if ratio == 1} == (
        set() if coherent else {'VXb0', 'VXb1', 'Vbn0', 'Vbn1'})
    for block, old_rank in [(previous, 'R'), (proposed, 'oR')]:
        assert block.tri.isValid() and block.tri.isOrientable() and block.tri.isBall()
        assert block.tets[old_rank].edge(0).degree() == block.tets['fR'].edge(0).degree() == 1
    return {
        'before': previous.describe(),
        'proposed': proposed.describe(),
        'marked_boundary_orientation_ratios': ratios,
        'matched_boundary_face_count': face_count,
        'all_boundary_vertex_orbits_match': True,
        'before_only_directed_edge_orbits': sorted(sorted(row) for row in le - re),
        'proposed_only_directed_edge_orbits': sorted(sorted(row) for row in re - le),
    }


def add_owners(block, before):
    """Retain the two stationary source columns as part of the common exterior."""
    banks = [('X', 'j', '12', ('D1', 'D2') if before else ('oB0', 'oB1')),
             ('n', 'k', '25' if before else '56', ('fB0', 'fB1'))]
    for tip, owner, poles, cells in banks:
        left, right = 'owner' + tip + '0', 'owner' + tip + '1'
        for name, pole, cell in zip((left, right), poles, cells):
            block.add({name: 'b' + pole + tip + owner})
            block.join(name, cell, 'b' + pole + tip)
        block.join(left, right, 'b' + tip + owner)
        block.join(left, right, poles[0] + tip + owner, poles[1] + tip + owner)
    assert block.tri.isBall()


def complementary_caps(previous, proposed, transposition):
    """Cone the two disks cut between the chosen parallel bV edges, folding their rims."""
    addresses = {}
    faces, _, edge_orbits, _ = marked_boundary(previous, True, True, addresses)
    pairs = []
    for orbit in edge_orbits:
        reversed_orbit = frozenset((f, edge[::-1]) for f, edge in orbit)
        if sorted(orbit) < sorted(reversed_orbit):
            pairs.append(tuple(sorted(orbit)))
    assert len(pairs) == 3 * len(faces) // 2 and all(len(pair) == 2 for pair in pairs)
    incoming = ['Vbs', 'Vbj1', 'Vbk0']
    outgoing = ['Vbj0', 'Vbk1', 'Vbf']
    left, right = transposition
    rerouted = []
    for pair in pairs:
        pair_faces = {f for f, _ in pair}
        if pair_faces in ({incoming[left], outgoing[left]}, {incoming[right], outgoing[right]}):
            continue
        rerouted.append(pair)
    assert len(rerouted) == len(pairs) - 2
    for i, j in [(left, right), (right, left)]:
        rerouted.append(((incoming[i], 'bV'), (outgoing[j], 'bV')))

    result = []
    for block, before, rank_cell in [(previous, True, 'R'), (proposed, False, 'oR')]:
        data = {}
        marked_boundary(block, before, True, data)
        assert data.keys() == addresses.keys()
        for f, (_, _, canonical) in data.items():
            block.add({'cone' + f: '!' + canonical})
        for (fa, ea), (fb, eb) in rerouted:
            block.join('cone' + fa, 'cone' + fb, '!' + ea, '!' + eb)
        for f, (cell, physical, canonical) in data.items():
            block.join('cone' + f, cell, canonical, physical)
        assert block.tri.isClosed() and block.tri.isValid() and block.tri.isOrientable()
        assert block.tri.isSphere()
        assert block.tets[rank_cell].edge(0).degree() == block.tets['fR'].edge(0).degree() == 1
        result.append({'sphere': True, 'tetrahedra': block.tri.size(), 'vertices': block.tri.countVertices(),
                       'edges': block.tri.countEdges(), 'isosig': block.tri.isoSig()})
    return result


def main():
    previous = before_swap()
    proposed = after_swap()
    mixed = comparison(previous, proposed, coherent=False, mismatch_count=2, face_count=16)
    coherent = comparison(previous, proposed, coherent=True, mismatch_count=3, face_count=16)
    # The stationary X aperture is closed on both sides by the same facewise map.
    previous.join('D1', 'D2', 'b1X', 'b2X')
    proposed.join('oB0', 'oB1', 'b1X', 'b2X')
    capped = comparison(previous, proposed, coherent=True, mismatch_count=0, face_count=14)
    assert not previous.tets['R'].vertex(1).isBoundary()
    assert not proposed.tets['oR'].vertex(1).isBoundary()
    closures = {}
    for pair in combinations(range(3), 2):
        left, right = before_swap(), after_swap()
        add_owners(left, True)
        add_owners(right, False)
        closures[str(pair)] = complementary_caps(left, right, pair)
    print(json.dumps({'two_rail_closed_spheres_with_stationary_owners': closures,
                      'mixed_open': mixed, 'coherent_open': coherent,
                      'coherent_retired_X_relative_ball_replacement': capped}, indent=2))


if __name__ == '__main__':
    main()
