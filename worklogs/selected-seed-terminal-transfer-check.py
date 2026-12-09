"""Check the two marked boundary maps and the folded source sleeve in Regina.

Tokens 1 and 2 are V corners. Tokens 3 and 4 are current-source corners.
The order of the two face strings in each join specifies its vertex map.
"""

from collections import defaultdict
from itertools import combinations
import json

import regina


class Block:
    def __init__(self, labels):
        self.tri = regina.Triangulation3()
        self.labels = {}
        self.tets = {}
        self.add(labels)

    def add(self, labels):
        for name, corners in labels.items():
            assert len(corners) == len(set(corners)) == 4
            self.labels[name] = corners
            self.tets[name] = self.tri.newTetrahedron()

    def join(self, left, right, source, target=None):
        target = target or source
        lhs, rhs = self.labels[left], self.labels[right]
        first, = set(lhs) - set(source)
        last, = set(rhs) - set(target)
        image = dict(zip(source + first, target + last))
        perm = regina.Perm4(*(rhs.index(image[x]) for x in lhs))
        self.tets[left].join(lhs.index(first), self.tets[right], perm)

    def boundary(self):
        faces = set()
        vertices = defaultdict(set)
        directed_edges = defaultdict(set)
        for name, tet in self.tets.items():
            corners = self.labels[name]
            for opp in range(4):
                if tet.adjacentTetrahedron(opp) is not None:
                    continue
                indices = [i for i in range(4) if i != opp]
                face = ''.join(sorted(corners[i] for i in indices))
                assert face not in faces
                faces.add(face)
                for i in indices:
                    vertices[tet.vertex(i).index()].add((face, corners[i]))
                for i, j in combinations(indices, 2):
                    local_edge = regina.Edge3.edgeNumber[i][j]
                    edge = tet.edge(local_edge).index()
                    order = tet.edgeMapping(local_edge)
                    x, y = corners[order[0]], corners[order[1]]
                    directed_edges[(edge, 0)].add((face, x + y))
                    directed_edges[(edge, 1)].add((face, y + x))
        return {
            'faces': frozenset(faces),
            'vertices': frozenset(frozenset(o) for o in vertices.values()),
            'directed_edges': frozenset(frozenset(o) for o in directed_edges.values()),
        }

    def describe(self):
        assert self.tri.isValid() and self.tri.isOrientable() and self.tri.isBall()
        return {'ball': True, 'tetrahedra': self.tri.size(),
                'isosig': self.tri.isoSig(), 'vertices': self.tri.countVertices(),
                'boundary_triangles': self.tri.countBoundaryTriangles()}


def uncapped_input():
    block = Block(dict(L='aZ12', M1='aZ13', M2='aZ24', N='aZ34',
                       R='ZX34', W='Xw34', A='aw34', D1='b13X', D2='b24X',
                       S1='b3Xw', S2='b4Xw'))
    for side, pole, source in [('1', '1', '3'), ('2', '2', '4')]:
        block.join('L', 'M' + side, 'aZ' + pole)
        block.join('M' + side, 'N', 'aZ' + source)
        block.join('D' + side, 'S' + side, 'b' + source + 'X')
        block.join('S' + side, 'W', source + 'Xw')
    # The original r--s edge is on the perimeter of both source donor disks.
    block.join('M1', 'M2', 'Z13', 'Z24')
    block.join('D1', 'D2', '13X', '24X')
    block.join('S1', 'S2', 'bXw')
    for left, right, face in [('N', 'R', 'Z34'), ('R', 'W', 'X34'),
                              ('W', 'A', 'w34'), ('A', 'N', 'a34')]:
        block.join(left, right, face)
    block.join('R', 'R', 'ZX3', 'ZX4')
    return block


def output_core():
    block = Block(dict(R='ZX12', W='Xw12', A='aw12', S1='b1Xw', S2='b2Xw'))
    for side in ['1', '2']:
        block.join('S' + side, 'W', side + 'Xw')
    block.join('S1', 'S2', 'bXw')
    block.join('W', 'A', 'w12')
    block.join('W', 'R', 'X12')
    block.join('R', 'R', 'ZX1', 'ZX2')
    return block


def add_cap_pair(block, side, pole, source):
    a_cap, b_cap = 'CA' + side, 'CB' + side
    block.add({a_cap: 'a' + pole + source + 'w',
               b_cap: 'b' + pole + source + 'w'})
    block.join('A', a_cap, 'a' + pole + 'w')
    block.join('S' + side, b_cap, 'b' + pole + 'w')
    block.join(a_cap, b_cap, pole + source + 'w')


def uncapped_output():
    block = output_core()
    add_cap_pair(block, '1', '1', '3')
    add_cap_pair(block, '2', '2', '4')
    return block


def capped_input():
    block = uncapped_input()
    block.add(dict(J='a4wv', K='b4wv', P='a24v', Q='b24v'))
    for left, right, face in [('A', 'J', 'a4w'), ('S2', 'K', 'b4w'),
                              ('M2', 'P', 'a24'), ('D2', 'Q', 'b24'),
                              ('J', 'K', '4wv'), ('P', 'Q', '24v'),
                              ('J', 'P', 'a4v'), ('K', 'Q', 'b4v')]:
        block.join(left, right, face)
    return block


def capped_output():
    block = output_core()
    add_cap_pair(block, '1', '1', '3')
    block.add(dict(J='a2wv', K='b2wv'))
    block.join('A', 'J', 'a2w')
    block.join('S2', 'K', 'b2w')
    block.join('J', 'K', '2wv')
    return block


def folded_sleeve():
    block = Block(dict(A='aH12', B='Hy12', C='au12', D='uy12'))
    for left, right, face in [('A', 'B', 'H12'), ('C', 'D', 'u12'),
                              ('A', 'C', 'a12'), ('B', 'D', 'y12')]:
        block.join(left, right, face)
    block.join('B', 'B', 'Hy1', 'Hy2')
    block.join('D', 'D', 'uy1', 'uy2')
    return block


def edge(block, cell, vertices):
    corners = block.labels[cell]
    return block.tets[cell].edge(
        regina.Edge3.edgeNumber[corners.index(vertices[0])][corners.index(vertices[1])]
    )


def main():
    report = {'scope': 'Local marked blocks', 'regina': regina.versionString()}
    for name, before, after in [('uncapped', uncapped_input(), uncapped_output()),
                                ('capped', capped_input(), capped_output())]:
        lhs, rhs = before.boundary(), after.boundary()
        matches = {key: lhs[key] == rhs[key] for key in lhs}
        data = {'input': before.describe(), 'output': after.describe(),
                'same_boundary': matches}
        for block in [before, after]:
            rank = edge(block, 'R', 'ZX')
            assert rank.degree() == 1 and not rank.isBoundary()
        if name == 'uncapped':
            assert matches == {'faces': True, 'vertices': False, 'directed_edges': False}
            for key, difference in [('input_only', lhs['directed_edges'] - rhs['directed_edges']),
                                    ('output_only', rhs['directed_edges'] - lhs['directed_edges'])]:
                data[key + '_directed_edge_orbits'] = sorted(sorted(group) for group in difference)
        else:
            assert all(matches.values())
            data['boundary_faces'] = sorted(lhs['faces'])
            # The input donor triangles Z-V-s and X-V-s have the same actual Vs.
            assert edge(before, 'M1', '13') == edge(before, 'D1', '13')
        report[name] = data
    sleeve = folded_sleeve()
    report['removable_source_sleeve'] = sleeve.describe()
    assert sleeve.tri.countBoundaryTriangles() == 4
    assert sleeve.tri.countVertices() == 5
    assert not sleeve.tets['B'].vertex(sleeve.labels['B'].index('y')).isBoundary()
    print(json.dumps(report, indent=2))


if __name__ == '__main__':
    main()
